"""AWS Bedrock adapter: Converse and ConverseStream through boto3.

boto3 is blocking, so every call runs in a worker thread and does not stop the event loop.
boto3's own retries are switched off: retrying is the job of app/reliability.py, otherwise the two multiply.
"""

import json
import time
from collections.abc import AsyncIterator

import anyio.to_thread
import boto3
import urllib3.exceptions
from botocore.config import Config
from botocore.exceptions import (BotoCoreError, ClientError, ConnectTimeoutError, HTTPClientError,
                                 NoCredentialsError, ParamValidationError, ReadTimeoutError)

from app.providers.base import (BadRequestError, ContextOverflowError, LLMRequest, LLMResponse, ProviderError,
                                ProviderTimeoutError, ProviderUnavailableError, RateLimitError,
                                StreamInterruptedError, Usage)

TOOL = "reply"
_CONTEXT_MARKERS = ("too long", "too many input tokens", "maximum context", "exceeds the context", "input length")
_END = object()


def make_client(region: str, timeout_s: float):
    """Credentials come from the standard AWS chain (IAM role, SSO profile), never from our code or settings."""
    return boto3.client("bedrock-runtime", region_name=region, config=Config(
        connect_timeout=5, read_timeout=timeout_s, retries={"total_max_attempts": 1, "mode": "standard"}))


class BedrockProvider:
    def __init__(self, model_id: str, client, name: str = "bedrock"):
        self.name, self.model, self._client = name, model_id, client

    def _params(self, request: LLMRequest) -> dict:
        params: dict = {
            "modelId": self.model,
            "messages": [{"role": m.role, "content": [{"text": m.content}]} for m in request.messages],
            "inferenceConfig": {"maxTokens": request.max_tokens, "temperature": request.temperature},
        }
        if "anthropic.claude" in self.model:
            # Recent Claude models think by default, and thinking is incompatible with a forced tool call and with a
            # changed temperature (the API answers 400). So: thinking off, temperature left at the model's default.
            # Works for models where thinking can be disabled (Haiku 5.5), see docs/BEDROCK.md.
            params["additionalModelRequestFields"] = {"thinking": {"type": "disabled"}}
            del params["inferenceConfig"]["temperature"]
        if request.system:
            params["system"] = [{"text": request.system}]
            if request.cache_prefix:  # the prefix up to here is cached, if the model's minimum length is met
                params["system"].append({"cachePoint": {"type": "default"}})
        if request.response_schema:  # structured output = one tool the model is forced to call
            params["toolConfig"] = {
                "tools": [{"toolSpec": {"name": TOOL, "description": "Return the result.",
                                        "inputSchema": {"json": request.response_schema}}}],
                "toolChoice": {"tool": {"name": TOOL}}}
        return params

    async def generate(self, request: LLMRequest) -> LLMResponse:
        params, started = self._params(request), time.perf_counter()
        try:
            resp = await anyio.to_thread.run_sync(lambda: self._client.converse(**params))
        except Exception as e:
            raise _map_error(e) from e
        blocks = resp["output"]["message"]["content"]
        tool = next((b["toolUse"] for b in blocks if "toolUse" in b), None)
        text = json.dumps(tool["input"], ensure_ascii=False) if tool else "".join(b.get("text", "") for b in blocks)
        return self._response(text, resp.get("usage", {}), resp.get("stopReason"), started)

    async def count_tokens(self, request: LLMRequest) -> int:
        """Bedrock's CountTokens: the same input as Converse, counted by the model's own tokenizer, free of charge.
        On the emulator the number is only an estimate (docs/BEDROCK.md)."""
        params = self._params(request)
        converse = {k: params[k] for k in ("messages", "system", "toolConfig") if k in params}
        try:
            resp = await anyio.to_thread.run_sync(
                lambda: self._client.count_tokens(modelId=self.model, input={"converse": converse}))
        except Exception as e:
            raise _map_error(e) from e
        return resp["inputTokens"]

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        """Yield text pieces, then one LLMResponse with the full text and usage."""
        params, started = self._params(request), time.perf_counter()
        text, usage, stop = "", {}, None
        try:
            resp = await anyio.to_thread.run_sync(lambda: self._client.converse_stream(**params))
        except Exception as e:
            raise _map_error(e) from e
        events = iter(resp["stream"])
        while True:
            try:
                event = await anyio.to_thread.run_sync(lambda: next(events, _END))
            except ClientError as e:  # Bedrock reported an error inside the stream (throttling, model error, ...)
                error = _map_error(e)
                raise StreamInterruptedError(str(error), text) if text and error.retryable else error from e
            except Exception as e:    # the connection itself broke
                raise StreamInterruptedError(f"{type(e).__name__}: {e}", text) from e
            if event is _END:
                break
            if "contentBlockDelta" in event:
                piece = event["contentBlockDelta"]["delta"].get("text", "")
                if piece:
                    text += piece
                    yield piece
            elif "messageStop" in event:
                stop = event["messageStop"]["stopReason"]
            elif "metadata" in event:
                usage = event["metadata"]["usage"]
        if stop is None:  # the stream ended quietly, but the model never said it was done
            raise StreamInterruptedError("stream ended without messageStop", text)
        yield self._response(text, usage, stop, started)

    def _response(self, text: str, u: dict, stop: str | None, started: float) -> LLMResponse:
        read, write = u.get("cacheReadInputTokens"), u.get("cacheWriteInputTokens")
        fresh = u.get("inputTokens")  # Bedrock counts cached tokens separately; we report the total
        return LLMResponse(
            text=text, provider=self.name, model=self.model, latency_ms=(time.perf_counter() - started) * 1000,
            usage=Usage(None if fresh is None else fresh + (read or 0) + (write or 0), u.get("outputTokens"), read, write),
            raw={"stopReason": stop, "usage": u}, truncated=stop not in (None, "end_turn", "tool_use", "stop_sequence"))


def _map_error(e: Exception) -> ProviderError:
    msg = str(e)
    if isinstance(e, ClientError):
        # the same error is "ThrottlingException" in a reply and "throttlingException" inside a stream
        code = e.response.get("Error", {}).get("Code", "").lower()
        if code in ("throttlingexception", "toomanyrequestsexception"):
            return RateLimitError(msg)
        if code == "modeltimeoutexception":
            return ProviderTimeoutError(msg)
        if code in ("internalserverexception", "serviceunavailableexception", "modelnotreadyexception",
                    "modelerrorexception", "modelstreamerrorexception"):
            return ProviderUnavailableError(msg)
        if code == "validationexception" and any(m in msg.lower() for m in _CONTEXT_MARKERS):
            return ContextOverflowError(msg)
        return BadRequestError(msg)  # validation, access denied, unknown model: a retry cannot help
    if isinstance(e, (ReadTimeoutError, ConnectTimeoutError)):
        return ProviderTimeoutError(msg)
    if isinstance(e, (ParamValidationError, NoCredentialsError)):
        return BadRequestError(msg)
    if isinstance(e, (HTTPClientError, BotoCoreError, urllib3.exceptions.HTTPError)):
        return ProviderUnavailableError(msg)
    raise e  # a bug in our own code must stay visible
