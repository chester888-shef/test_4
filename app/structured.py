"""Structured LLM output: JSON Schema in the request → Pydantic validation → retry with the error → fallback.

Two different failures are handled in two different ways:
- the model answered, but the answer is invalid → ask the SAME provider again and show it the validation error;
- the provider itself failed (429, 5xx, timeout) → move on to the NEXT provider.
Backoff and the circuit breaker belong to the reliability layer, not here.
"""

from dataclasses import dataclass, field, replace
from typing import Any, Generic, TypeVar

from pydantic import BaseModel, ValidationError

from app.providers.base import InvalidOutputError, LLMProvider, LLMRequest, LLMResponse, Message, ProviderError

T = TypeVar("T", bound=BaseModel)
MAX_ATTEMPTS = 3  # per provider: 1 try + 2 corrections


@dataclass
class Attempt:
    provider: str
    model: str
    outcome: str  # valid | invalid | <ProviderError class name>
    detail: str = ""
    input_tokens: int | None = None
    output_tokens: int | None = None
    latency_ms: float | None = None
    cache_hit: bool = False


@dataclass
class StructuredResult(Generic[T]):
    value: T
    attempts: list[Attempt] = field(default_factory=list)


class StructuredOutputError(Exception):
    """No provider returned a valid object. The caller must have a safe default."""

    def __init__(self, attempts: list[Attempt]):
        super().__init__("; ".join(f"{a.provider}:{a.outcome}" for a in attempts))
        self.attempts = attempts


def json_schema_of(model: type[BaseModel]) -> dict:
    """Pydantic schema with $ref inlined, every field required and docstrings dropped (they would cost tokens)."""
    schema = model.model_json_schema()
    defs = schema.pop("$defs", {})

    def walk(node: Any) -> Any:
        if isinstance(node, list):
            return [walk(x) for x in node]
        if not isinstance(node, dict):
            return node
        if "$ref" in node:
            return walk(defs[node["$ref"].rsplit("/", 1)[1]])
        # "properties" maps FIELD NAMES to schemas: a field called "title" must survive
        out = {k: ({name: walk(sub) for name, sub in v.items()} if k == "properties" else walk(v))
               for k, v in node.items() if k not in ("title", "default", "description")}
        if out.get("type") == "object":
            out["required"] = list(out.get("properties", {}))
            out["additionalProperties"] = False
        return out

    return walk(schema)


def _explain(e: ValidationError) -> str:
    return "\n".join(f"- {'.'.join(map(str, err['loc'])) or 'reply'}: {err['msg']}" for err in e.errors())


async def generate_structured(providers: list[LLMProvider], request: LLMRequest, model: type[T],
                              context: dict | None = None, max_attempts: int = MAX_ATTEMPTS) -> StructuredResult[T]:
    attempts: list[Attempt] = []
    request = replace(request, response_schema=json_schema_of(model))
    for provider in providers:
        messages = list(request.messages)  # a new provider starts clean, without another model's mistakes
        for _ in range(max_attempts):
            try:
                resp: LLMResponse = await provider.generate(replace(request, messages=messages))
            except InvalidOutputError as e:  # the provider rejected the model's answer: same as an invalid answer
                attempts.append(Attempt(provider.name, provider.model, "invalid", str(e)[:300]))
                continue
            except ProviderError as e:
                attempts.append(Attempt(provider.name, provider.model, type(e).__name__, str(e)[:300]))
                break
            record = Attempt(resp.provider, resp.model, "valid", "", resp.usage.input_tokens, resp.usage.output_tokens,
                             resp.raw.get("original_latency_ms", resp.latency_ms), bool(resp.raw.get("cache_hit")))
            attempts.append(record)
            try:
                value = model.model_validate_json(resp.text, context=context)
                await resp.validated(True)
                return StructuredResult(value, attempts)
            except ValidationError as e:
                record.outcome, record.detail = "invalid", _explain(e)
                await resp.validated(False)
            messages = messages + [
                Message("assistant", resp.text or "(empty reply)"),
                Message("user", "Your reply is invalid:\n" + record.detail + "\nReturn the corrected JSON object only."),
            ]
    raise StructuredOutputError(attempts)
