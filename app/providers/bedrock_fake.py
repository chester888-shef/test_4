"""A stand-in for the boto3 bedrock-runtime client. NOT Bedrock: no AWS call is made and no Bedrock model answers.

It checks every request against the real API model shipped with botocore, so a malformed request fails here the same
way as in boto3. The answer comes from a sample that fits the schema (no network), or from a free API behind it.
`faults` is a queue of failures to play, one per call: throttle | unavailable | timeout | stream_break |
stream_silent_end | stream_throttle | None (a normal answer).
"""

import json
from collections import deque
from functools import lru_cache

import anyio.from_thread
import botocore.session
import urllib3.exceptions
from botocore.exceptions import ClientError, EventStreamError, ParamValidationError, ReadTimeoutError
from botocore.validate import ParamValidator

from app.providers.base import LLMProvider, LLMRequest, Message


@lru_cache
def _service_model():
    return botocore.session.get_session().get_service_model("bedrock-runtime")


def sample_from_schema(schema: dict):
    """The simplest value that fits a JSON Schema: first enum value, null where allowed."""
    if "enum" in schema:
        return schema["enum"][0]
    if "anyOf" in schema:
        return None if {"type": "null"} in schema["anyOf"] else sample_from_schema(schema["anyOf"][0])
    kind = schema.get("type")
    if kind == "object":
        return {k: sample_from_schema(v) for k, v in schema.get("properties", {}).items()}
    return {"array": [], "string": "", "integer": 0, "number": 0, "boolean": False}.get(kind)


def _error(code: str, message: str, operation: str) -> ClientError:
    return ClientError({"Error": {"Code": code, "Message": message}}, operation)


class FakeBedrockClient:
    def __init__(self, backend: LLMProvider | None = None, faults=(), context_limit_tokens: int = 200_000,
                 sample_text: str = "This is a sample answer from the Bedrock emulator."):
        self.backend, self.faults, self.context_limit = backend, deque(faults), context_limit_tokens
        self.sample_text, self.requests = sample_text, []

    def _answer(self, operation: str, params: dict) -> tuple[str, dict, str | None]:
        """Returns (text, usage, fault to play inside the stream)."""
        report = ParamValidator().validate(params, _service_model().operation_model(operation).input_shape)
        if report.has_errors():
            raise ParamValidationError(report=report.generate_report())
        self.requests.append(params)
        fault = self.faults.popleft() if self.faults else None
        if fault == "throttle":
            raise _error("ThrottlingException", "Too many requests, please wait before trying again.", operation)
        if fault == "unavailable":
            raise _error("ServiceUnavailableException", "Bedrock is unable to process your request.", operation)
        if fault == "timeout":
            raise ReadTimeoutError(endpoint_url="https://bedrock-runtime.fake")

        system = "\n".join(b["text"] for b in params.get("system", []) if "text" in b) or None
        messages = [Message(m["role"], "".join(b.get("text", "") for b in m["content"])) for m in params["messages"]]
        tokens = (len(system or "") + sum(len(m.content) for m in messages)) // 4  # rough: the fake has no tokenizer
        if tokens > self.context_limit:
            raise _error("ValidationException", "Input is too long for requested model.", operation)

        tools = params.get("toolConfig", {}).get("tools", [])
        schema = tools[0]["toolSpec"]["inputSchema"]["json"] if tools else None
        if self.backend is None:
            text = json.dumps(sample_from_schema(schema)) if schema else self.sample_text
            usage = {"inputTokens": tokens, "outputTokens": len(text) // 4}
        else:
            cfg = params["inferenceConfig"]
            # we are in a worker thread of BedrockProvider: run the async backend on the main event loop
            resp = anyio.from_thread.run(self.backend.generate, LLMRequest(
                messages=messages, system=system, temperature=cfg.get("temperature", 1.0), max_tokens=cfg["maxTokens"],
                response_schema=schema, operation="bedrock_fake"))
            text, usage = resp.text, {"inputTokens": resp.usage.input_tokens or 0,
                                      "outputTokens": resp.usage.output_tokens or 0}
        return text, {**usage, "totalTokens": usage["inputTokens"] + usage["outputTokens"]}, fault

    def count_tokens(self, **params) -> dict:
        """NOT the real tokenizer: chars / 4. Real Bedrock counts with the model's tokenizer (and the overhead of its
        template), so the real number differs by model; we measured that chars / 4 misses by 7-21% on other models."""
        report = ParamValidator().validate(params, _service_model().operation_model("CountTokens").input_shape)
        if report.has_errors():
            raise ParamValidationError(report=report.generate_report())
        c = params["input"]["converse"]
        text = "".join(b.get("text", "") for b in c.get("system", [])) + "".join(
            b.get("text", "") for m in c["messages"] for b in m["content"])
        return {"inputTokens": len(text) // 4}

    def converse(self, **params) -> dict:
        text, usage, _ = self._answer("Converse", params)
        content, stop = [{"text": text}], "end_turn"
        if "toolConfig" in params:
            try:
                content = [{"toolUse": {"toolUseId": "fake-1", "name": params["toolConfig"]["tools"][0]["toolSpec"]["name"],
                                        "input": json.loads(text)}}]
                stop = "tool_use"
            except json.JSONDecodeError:
                pass  # the backend answered with prose: pass it on, the validation layer must deal with it
        return {"output": {"message": {"role": "assistant", "content": content}}, "stopReason": stop, "usage": usage,
                "metrics": {"latencyMs": 0}}

    def converse_stream(self, **params) -> dict:
        text, usage, fault = self._answer("ConverseStream", params)

        def events():
            yield {"messageStart": {"role": "assistant"}}
            words = text.split(" ")
            for i, word in enumerate(words):
                if fault and i == len(words) // 2:
                    if fault == "stream_break":
                        raise urllib3.exceptions.ProtocolError("Connection broken: IncompleteRead")
                    if fault == "stream_throttle":
                        raise EventStreamError({"Error": {"Code": "throttlingException", "Message": "slow down"}},
                                               "ConverseStream")
                    if fault == "stream_silent_end":
                        return
                yield {"contentBlockDelta": {"contentBlockIndex": 0, "delta": {"text": (" " if i else "") + word}}}
            yield {"contentBlockStop": {"contentBlockIndex": 0}}
            yield {"messageStop": {"stopReason": "end_turn"}}
            yield {"metadata": {"usage": usage, "metrics": {"latencyMs": 0}}}

        return {"stream": events()}
