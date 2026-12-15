"""Adapter for the Gemini API (google-genai SDK)."""

import time
from collections.abc import AsyncIterator

import httpx
from google import genai
from google.genai import errors, types

from app.providers.base import (
    BadRequestError,
    ContextOverflowError,
    LLMRequest,
    LLMResponse,
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    RateLimitError,
    StreamInterruptedError,
    Usage,
)

_ROLE_MAP = {"user": "user", "assistant": "model"}


class GeminiProvider:
    name = "gemini"

    def __init__(self, model: str, api_key: str, timeout_s: float = 30.0, client: genai.Client | None = None):
        self.model = model
        self._client = client or genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=int(timeout_s * 1000)),
        )

    @staticmethod
    def _params(request: LLMRequest) -> dict:
        contents = [
            types.Content(role=_ROLE_MAP[m.role], parts=[types.Part(text=m.content)])
            for m in request.messages
        ]
        config = types.GenerateContentConfig(
            system_instruction=request.system,
            temperature=request.temperature,
            max_output_tokens=request.max_tokens,
            response_mime_type="application/json" if request.response_schema else None,
            response_json_schema=request.response_schema,
        )
        return {"contents": contents, "config": config}

    async def generate(self, request: LLMRequest) -> LLMResponse:
        started = time.perf_counter()
        try:
            resp = await self._client.aio.models.generate_content(model=self.model, **self._params(request))
        except errors.APIError as e:
            raise _map_error(e) from e
        except httpx.TimeoutException as e:  # the SDK lets transport errors through as httpx exceptions
            raise ProviderTimeoutError(str(e) or type(e).__name__) from e
        except httpx.TransportError as e:
            raise ProviderUnavailableError(str(e) or type(e).__name__) from e
        return self._response(resp.text or "", resp, _finish(resp), started)

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        started, text, last, finish = time.perf_counter(), "", None, None
        try:
            async for chunk in await self._client.aio.models.generate_content_stream(
                    model=self.model, **self._params(request)):
                last, finish = chunk, _finish(chunk) or finish
                if chunk.text:
                    text += chunk.text
                    yield chunk.text
        except errors.APIError as e:
            error = _map_error(e)
            raise StreamInterruptedError(str(error), text) if text and error.retryable else error from e
        except (httpx.TransportError, httpx.StreamError) as e:
            if text:
                raise StreamInterruptedError(f"{type(e).__name__}: {e}", text) from e
            raise (ProviderTimeoutError if isinstance(e, httpx.TimeoutException) else ProviderUnavailableError)(str(e)) from e
        if finish is None:
            raise StreamInterruptedError("stream ended without a finish reason", text)
        yield self._response(text, last, finish, started)

    def _response(self, text: str, resp, finish: str | None, started: float) -> LLMResponse:
        um = resp.usage_metadata
        # thinking tokens are reported separately but are generated (and billed) as output
        out, thoughts = getattr(um, "candidates_token_count", None), getattr(um, "thoughts_token_count", None)
        return LLMResponse(
            text=text,
            truncated=finish not in (None, "STOP"),
            usage=Usage(
                input_tokens=getattr(um, "prompt_token_count", None),
                output_tokens=None if out is None and thoughts is None else (out or 0) + (thoughts or 0),
                cached_tokens=getattr(um, "cached_content_token_count", None),
            ),
            provider=self.name,
            model=getattr(resp, "model_version", None) or self.model,
            latency_ms=(time.perf_counter() - started) * 1000,
            raw=resp.model_dump(mode="json", exclude_none=True),
        )


def _finish(resp) -> str | None:
    candidates = getattr(resp, "candidates", None)
    reason = candidates[0].finish_reason if candidates else None
    return getattr(reason, "name", reason)


def _map_error(e: errors.APIError) -> ProviderError:
    code = getattr(e, "code", None)
    msg = str(e)
    if code == 429:
        return RateLimitError(msg)
    if code is not None and code >= 500:
        return ProviderUnavailableError(msg)
    if code == 400 and "token" in msg.lower() and ("exceed" in msg.lower() or "limit" in msg.lower()):
        return ContextOverflowError(msg)
    if code in (400, 404):  # 404 = unknown/retired model: retrying will not help
        return BadRequestError(msg)
    return ProviderError(msg)
