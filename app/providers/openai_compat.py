"""Adapter for any OpenAI-compatible Chat Completions endpoint:
Groq, OpenRouter, and a future self-hosted vLLM/TGI server."""

import time
from collections.abc import AsyncIterator

import httpx
import openai

from app.providers.base import (
    BadRequestError,
    ContextOverflowError,
    InvalidOutputError,
    LLMRequest,
    LLMResponse,
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    RateLimitError,
    StreamInterruptedError,
    Usage,
)

_CONTEXT_MARKERS = ("context_length", "context length", "maximum context", "too many tokens")


class OpenAICompatProvider:
    def __init__(
        self,
        name: str,
        model: str,
        api_key: str,
        base_url: str,
        timeout_s: float = 30.0,
        http_client: httpx.AsyncClient | None = None,
        extra_body: dict | None = None,
        reasoning_tokens: int = 0,
    ):
        # some models think before they answer, and the server counts these hidden tokens against max_tokens; without
        # extra room the visible answer is cut off (7 of 14 test drafts of gpt-oss-20b, D-031)
        self.reasoning_tokens = reasoning_tokens
        self.extra_body = extra_body  # options of one server or model, e.g. {"reasoning_effort": "none"}
        self.name = name
        self.model = model
        # max_retries=0: retries belong to our reliability layer, not hidden inside the SDK.
        self._client = openai.AsyncOpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout_s,
            max_retries=0,
            http_client=http_client,
        )

    def _params(self, request: LLMRequest) -> dict:
        messages = [{"role": "system", "content": request.system}] if request.system else []
        messages += [{"role": m.role, "content": m.content} for m in request.messages]
        params = {"model": self.model, "messages": messages, "temperature": request.temperature,
                  "max_tokens": request.max_tokens + self.reasoning_tokens}
        if self.extra_body:
            params["extra_body"] = self.extra_body
        if request.response_schema:
            params["response_format"] = {"type": "json_schema", "json_schema": {
                "name": "reply", "strict": True, "schema": request.response_schema}}
        return params

    async def generate(self, request: LLMRequest) -> LLMResponse:
        started = time.perf_counter()
        try:
            resp = await self._client.chat.completions.create(**self._params(request))
        except openai.APIError as e:
            raise _map_error(e) from e
        choice = resp.choices[0]
        return self._response(choice.message.content or "", resp.usage, choice.finish_reason, resp.model, started,
                              resp.model_dump())

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        started, text, usage, finish, model = time.perf_counter(), "", None, None, None
        try:
            async for chunk in await self._client.chat.completions.create(
                    **self._params(request), stream=True, stream_options={"include_usage": True}):
                usage, model = chunk.usage or usage, chunk.model or model
                if not chunk.choices:
                    continue
                finish = chunk.choices[0].finish_reason or finish
                piece = chunk.choices[0].delta.content
                if piece:
                    text += piece
                    yield piece
        except (openai.APIError, httpx.TransportError) as e:
            error = _map_error(e) if isinstance(e, openai.APIError) else ProviderUnavailableError(str(e))
            raise StreamInterruptedError(str(error), text) if text and error.retryable else error from e
        if finish is None:
            raise StreamInterruptedError("stream ended without a finish reason", text)
        yield self._response(text, usage, finish, model, started, {"finish_reason": finish})

    def _response(self, text: str, u, finish: str | None, model: str | None, started: float, raw: dict) -> LLMResponse:
        details = getattr(u, "prompt_tokens_details", None) if u else None
        return LLMResponse(
            text=text,
            usage=Usage(
                input_tokens=u.prompt_tokens if u else None,
                output_tokens=u.completion_tokens if u else None,
                cached_tokens=getattr(details, "cached_tokens", None) if details else None,
            ),
            provider=self.name,
            model=model or self.model,
            latency_ms=(time.perf_counter() - started) * 1000,
            raw=raw,
            truncated=finish not in (None, "stop", "tool_calls"),
        )


def _map_error(e: openai.APIError) -> ProviderError:
    if isinstance(e, openai.RateLimitError):
        return RateLimitError(str(e), _retry_after(e.response))
    if isinstance(e, openai.APITimeoutError):
        return ProviderTimeoutError(str(e))
    if isinstance(e, openai.APIConnectionError):
        return ProviderUnavailableError(str(e))
    if isinstance(e, openai.BadRequestError):
        if any(m in str(e) for m in ("json_validate_failed", "Failed to generate JSON", "tool_use_failed")):
            return InvalidOutputError(str(e))
        overflow = any(m in str(e).lower() for m in _CONTEXT_MARKERS)
        return (ContextOverflowError if overflow else BadRequestError)(str(e))
    if isinstance(e, openai.APIStatusError) and e.status_code < 500:
        return ProviderError(str(e))
    return ProviderUnavailableError(str(e))


def _retry_after(response: httpx.Response | None) -> float | None:
    if response is None:
        return None
    value = response.headers.get("retry-after")
    try:
        return float(value) if value else None
    except ValueError:
        return None
