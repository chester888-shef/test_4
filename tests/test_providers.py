"""Provider adapters tested without network: httpx.MockTransport for OpenAI-compatible,
a stub client for Gemini."""

import json
from dataclasses import replace
from types import SimpleNamespace

import httpx
import pytest

from app.config import Settings
from app.providers import build_provider
from app.providers.base import (
    BadRequestError,
    InvalidOutputError,
    ContextOverflowError,
    LLMRequest,
    Message,
    ProviderUnavailableError,
    RateLimitError,
)
from app.providers.fake import FakeProvider
from app.providers.logging import LoggingProvider, MemorySink
from app.providers.openai_compat import OpenAICompatProvider

REQ = LLMRequest(messages=[Message("user", "hi")], system="be brief", operation="test")


def openai_compat(handler) -> OpenAICompatProvider:
    client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return OpenAICompatProvider("groq", "m-1", "key", "https://example.test/v1", http_client=client)


def completion(cached: int | None = 5) -> dict:
    usage = {"prompt_tokens": 12, "completion_tokens": 3, "total_tokens": 15}
    if cached is not None:
        usage["prompt_tokens_details"] = {"cached_tokens": cached}
    return {
        "id": "x", "object": "chat.completion", "created": 0, "model": "m-1",
        "choices": [{"index": 0, "finish_reason": "stop",
                     "message": {"role": "assistant", "content": "hello"}}],
        "usage": usage,
    }


async def test_openai_compat_maps_request_and_usage():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen.update(json.loads(request.content))
        return httpx.Response(200, json=completion())

    resp = await openai_compat(handler).generate(REQ)
    assert seen["messages"][0] == {"role": "system", "content": "be brief"}
    assert seen["messages"][1] == {"role": "user", "content": "hi"}
    assert resp.text == "hello"
    assert (resp.usage.input_tokens, resp.usage.output_tokens, resp.usage.cached_tokens) == (12, 3, 5)


async def test_openai_compat_missing_cached_tokens_is_none_not_zero():
    resp = await openai_compat(lambda r: httpx.Response(200, json=completion(cached=None))).generate(REQ)
    assert resp.usage.cached_tokens is None


@pytest.mark.parametrize(
    "status, body, headers, expected",
    [
        (429, {"error": {"message": "rate limit"}}, {"retry-after": "7"}, RateLimitError),
        (503, {"error": {"message": "overloaded"}}, {}, ProviderUnavailableError),
        (400, {"error": {"message": "Please reduce the length: context_length_exceeded"}}, {}, ContextOverflowError),
        (400, {"error": {"message": "invalid model"}}, {}, BadRequestError),
        (400, {"error": {"message": "Failed to generate JSON", "code": "json_validate_failed"}}, {}, InvalidOutputError),
    ],
)
async def test_openai_compat_error_mapping(status, body, headers, expected):
    provider = openai_compat(lambda r: httpx.Response(status, json=body, headers=headers))
    with pytest.raises(expected) as exc:
        await provider.generate(REQ)
    if expected is RateLimitError:
        assert exc.value.retry_after_s == 7.0


async def test_gemini_maps_roles_system_and_usage():
    from app.providers.gemini import GeminiProvider

    captured = {}

    async def generate_content(model, contents, config):
        captured.update(model=model, contents=contents, config=config)
        return SimpleNamespace(
            text="hey",
            model_version="gemini-x-001",
            usage_metadata=SimpleNamespace(prompt_token_count=10, candidates_token_count=2,
                                           cached_content_token_count=None),
            model_dump=lambda **kw: {},
        )

    stub_client = SimpleNamespace(aio=SimpleNamespace(models=SimpleNamespace(generate_content=generate_content)))
    provider = GeminiProvider("gemini-x", "key", client=stub_client)
    req = LLMRequest(messages=[Message("user", "a"), Message("assistant", "b")], system="sys")
    resp = await provider.generate(req)

    assert [c.role for c in captured["contents"]] == ["user", "model"]
    assert captured["config"].system_instruction == "sys"
    assert resp.model == "gemini-x-001"
    assert (resp.usage.input_tokens, resp.usage.output_tokens, resp.usage.cached_tokens) == (10, 2, None)


async def test_logging_provider_records_success_and_error():
    sink = MemorySink()
    ok = LoggingProvider(FakeProvider(reply="fine"), sink, run_id="r1")
    await ok.generate(replace(REQ, request_id="q1"))

    failing = LoggingProvider(FakeProvider(rate_limit_prob=1.0, seed=0), sink, run_id="r1")
    with pytest.raises(RateLimitError):
        await failing.generate(REQ)

    assert [r.status for r in sink.records] == ["ok", "error"]
    assert sink.records[0].operation == "test" and sink.records[0].request_id == "q1"
    assert sink.records[1].error_type == "RateLimitError"


def test_gpt_oss_counter_adds_the_measured_template_overhead():
    from app.tokens import GPT_OSS_FIXED, HARMONY_PER_MESSAGE, chars_div_4, gpt_oss_tokens
    req = LLMRequest(messages=[Message("user", "hello")], system="be brief")
    assert gpt_oss_tokens(req) == GPT_OSS_FIXED + 2 * HARMONY_PER_MESSAGE + 2 + 1  # "be brief" = 2, "hello" = 1
    assert chars_div_4(req) == (8 + 5) // 4


def test_reasoning_models_get_room_to_think_before_the_answer():
    settings = Settings(_env_file=None, groq_api_key="k", groq_model="openai/gpt-oss-20b")
    request = LLMRequest([Message("user", "hi")], max_tokens=800)
    assert build_provider("groq", settings)._params(request)["max_tokens"] == 2300
    other = settings.model_copy(update={"groq_model": "qwen/qwen3.8-27b"})
    assert build_provider("groq", other)._params(request)["max_tokens"] == 800
