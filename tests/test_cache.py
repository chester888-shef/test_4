from dataclasses import replace

from app.cache import CachingProvider, ResponseCache, cache_key
from app.providers.base import LLMRequest, Message
from app.providers.fake import FakeProvider

REQ = LLMRequest(messages=[Message("user", "classify this")], system="You are a triage bot.",
                 operation="triage", prompt_version="triage-v1")


# ---------- YOUR PART 3: cache_key ----------

def test_key_is_stable_sha256():
    k = cache_key("gemini", "flash-lite", REQ)
    assert k == cache_key("gemini", "flash-lite", REQ)
    assert len(k) == 64 and all(c in "0123456789abcdef" for c in k)


def test_key_changes_when_the_answer_can_change():
    base = cache_key("gemini", "flash-lite", REQ)
    assert cache_key("groq", "flash-lite", REQ) != base
    assert cache_key("gemini", "flash", REQ) != base
    assert cache_key("gemini", "flash-lite", replace(REQ, system="Other prompt")) != base
    assert cache_key("gemini", "flash-lite", replace(REQ, messages=[Message("user", "other")])) != base
    assert cache_key("gemini", "flash-lite", replace(REQ, temperature=0.7)) != base
    assert cache_key("gemini", "flash-lite", replace(REQ, max_tokens=50)) != base
    assert cache_key("gemini", "flash-lite", replace(REQ, prompt_version="triage-v2")) != base


def test_key_changes_with_response_schema():
    with_schema = replace(REQ, response_schema={"type": "object"})
    assert cache_key("gemini", "flash-lite", with_schema) != cache_key("gemini", "flash-lite", REQ)


def test_key_ignores_operation_label():
    assert cache_key("gemini", "flash-lite", replace(REQ, operation="eval")) == cache_key("gemini", "flash-lite", REQ)


# ---------- wrapper (needs part 3) ----------

async def test_caching_provider_hit_miss_and_disabled(tmp_path):
    inner = FakeProvider(reply="billing")
    p = CachingProvider(inner, ResponseCache(tmp_path))
    first, second = await p.generate(REQ), await p.generate(REQ)
    assert (p.misses, p.hits) == (1, 1)
    assert second.text == first.text and second.raw["cache_hit"] and second.latency_ms == 0.0
    off = CachingProvider(inner, ResponseCache(tmp_path), enabled=False)
    assert not (await off.generate(REQ)).raw.get("cache_hit")
