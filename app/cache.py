"""Disk cache for LLM responses (D-002): saves free-tier quota during development and makes eval re-runs cheap.

Disabled for latency and prompt-caching measurements (a cache hit has no real latency or usage).
A cached response is marked raw["cache_hit"] = True so reports never count it as a measured call.
"""

import hashlib
import json
from collections.abc import AsyncIterator
from dataclasses import asdict
from pathlib import Path

from app.providers.base import LLMProvider, LLMRequest, LLMResponse, Usage


# ---------- YOUR PART 3: the cache key ----------

def cache_key(provider: str, model: str, request: LLMRequest) -> str:
    msg = [asdict(m) for m in request.messages]
    payload = {"provider": provider,
                "model": model,
                "system": request.system,
                "temperature": request.temperature, 
                "max_tokens": request.max_tokens, 
                "prompt_version": request.prompt_version, 
                "messages": msg}
    if request.response_schema is not None:  # added only when set, so keys of free-text requests stay valid
        payload["response_schema"] = request.response_schema
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    res = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return res


# ---------- storage + wrapper (skeleton) ----------

class ResponseCache:
    def __init__(self, root: Path = Path(".cache/llm")):
        self.root = root

    def _path(self, key: str) -> Path:
        return self.root / key[:2] / f"{key}.json"

    def get(self, key: str) -> LLMResponse | None:
        p = self._path(key)
        if not p.exists():
            return None
        d = json.loads(p.read_text(encoding="utf-8"))
        return LLMResponse(text=d["text"], usage=Usage(**d["usage"]), provider=d["provider"], model=d["model"],
                           latency_ms=0.0, truncated=d.get("truncated", False),
                           raw={"cache_hit": True, "original_latency_ms": d["latency_ms"]})

    def put(self, key: str, resp: LLMResponse) -> None:
        p = self._path(key)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps({"text": resp.text, "usage": asdict(resp.usage), "provider": resp.provider,
                                   "model": resp.model, "latency_ms": resp.latency_ms, "truncated": resp.truncated}, ensure_ascii=False),
                       encoding="utf-8")
        tmp.replace(p)


class CachingProvider:
    """Decorator over any provider. Errors are never cached."""

    def __init__(self, inner: LLMProvider, cache: ResponseCache, enabled: bool = True):
        self.inner, self.cache, self.enabled = inner, cache, enabled
        self.name, self.model = inner.name, inner.model
        self.hits = self.misses = 0

    async def generate(self, request: LLMRequest) -> LLMResponse:
        if not self.enabled:
            return await self.inner.generate(request)
        key = cache_key(self.name, self.model, request)
        cached = self.cache.get(key)
        if cached is not None:
            self.hits += 1
            return cached
        self.misses += 1
        resp = await self.inner.generate(request)
        self.cache.put(key, resp)
        return resp

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        key = cache_key(self.name, self.model, request)
        cached = self.cache.get(key) if self.enabled else None
        if cached is not None:
            self.hits += 1
            yield cached.text
            yield cached
            return
        self.misses += 1
        async for item in self.inner.stream(request):
            if isinstance(item, LLMResponse) and self.enabled:
                self.cache.put(key, item)
            yield item
