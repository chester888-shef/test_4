"""Day-1 probe: which models the keys can access, real usage fields, rate-limit headers,
and whether cached tokens are reported. Costs ~6 small requests per provider.

Usage:  python -m scripts.probe_quotas [gemini] [groq]   (reads .env; no args = all with keys)
Output: runs/probe_<timestamp>.json  (raw facts, no interpretation)
"""

import asyncio
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

from app.config import get_settings
from app.providers import build_provider
from app.providers.base import LLMRequest, Message, ProviderError

# ~2-3k tokens of stable prefix: implicit caching usually needs >= 1024 tokens.
STABLE_PREFIX = ("Refund policy clause: refunds are possible within 14 days of purchase "
                 "for annual plans and 7 days for monthly plans. ") * 120


async def list_models(name: str, settings) -> list[str]:
    async with httpx.AsyncClient(timeout=20) as client:
        if name == "groq":
            r = await client.get(f"{settings.groq_base_url}/models",
                                 headers={"Authorization": f"Bearer {settings.groq_api_key}"})
            r.raise_for_status()
            return sorted(m["id"] for m in r.json()["data"])
        if name == "gemini":
            r = await client.get("https://generativelanguage.googleapis.com/v1beta/models",
                                 params={"pageSize": 200}, headers={"x-goog-api-key": settings.gemini_api_key})
            r.raise_for_status()
            return sorted(m["name"].removeprefix("models/") for m in r.json()["models"]
                          if "generateContent" in m.get("supportedGenerationMethods", []))
    return []


async def groq_rate_headers(settings) -> dict:
    """One tiny call, keep only x-ratelimit-* headers (Groq exposes limits this way)."""
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(
            f"{settings.groq_base_url}/chat/completions",
            headers={"Authorization": f"Bearer {settings.groq_api_key}"},
            json={"model": settings.groq_model, "max_tokens": 5,
                  "messages": [{"role": "user", "content": "Say ok"}]},
        )
        return {"status": r.status_code,
                **{k: v for k, v in r.headers.items() if k.lower().startswith(("x-ratelimit", "retry-after"))}}


async def call(provider, request: LLMRequest) -> dict:
    try:
        resp = await provider.generate(request)
        return {"ok": True, "model": resp.model, "latency_ms": round(resp.latency_ms, 1),
                "input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens,
                "cached_tokens": resp.usage.cached_tokens, "text": resp.text[:80]}
    except ProviderError as e:
        return {"ok": False, "error_type": type(e).__name__, "error": str(e)[:300]}


async def probe(name: str, settings) -> dict:
    out: dict = {"provider": name}
    try:
        out["models"] = await list_models(name, settings)
    except httpx.HTTPError as e:
        out["models_error"] = str(e)[:300]
    if name == "groq":
        out["rate_limit_headers"] = await groq_rate_headers(settings)

    provider = build_provider(name, settings)
    out["configured_model"] = provider.model
    out["hello"] = await call(provider, LLMRequest(
        messages=[Message("user", "Reply with exactly: ok")], max_tokens=200, operation="probe"))

    # Caching probe: same long prefix twice, then a broken prefix.
    def req(prefix: str, q: str) -> LLMRequest:
        return LLMRequest(messages=[Message("user", prefix + "\n\nQuestion: " + q)],
                          max_tokens=200, operation="probe")

    out["cache_stable_1"] = await call(provider, req(STABLE_PREFIX, "How many days for monthly plans?"))
    await asyncio.sleep(2)
    out["cache_stable_2"] = await call(provider, req(STABLE_PREFIX, "How many days for annual plans?"))
    out["cache_broken"] = await call(provider, req("X" + STABLE_PREFIX, "How many days for annual plans?"))
    return out


async def main():
    settings = get_settings()
    targets = [n for n, key in (("gemini", settings.gemini_api_key), ("groq", settings.groq_api_key)) if key]
    if sys.argv[1:]:
        targets = [t for t in targets if t in sys.argv[1:]]
    if not targets:
        raise SystemExit("No API keys in .env (GEMINI_API_KEY / GROQ_API_KEY).")
    result = {"probed_at": datetime.now(timezone.utc).isoformat(),
              "results": [await probe(n, settings) for n in targets]}
    path = Path("runs") / f"probe_{int(time.time())}.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    for r in result["results"]:
        print(f"\n== {r['provider']} ({r['configured_model']}) ==")
        print("models:", len(r.get("models", [])), r.get("models_error", ""))
        for k in ("hello", "cache_stable_1", "cache_stable_2", "cache_broken"):
            print(f"{k:15}", {x: r[k].get(x) for x in ("ok", "latency_ms", "input_tokens", "cached_tokens", "error_type")})
        if "rate_limit_headers" in r:
            print("rate limits:", r["rate_limit_headers"])
    print(f"\nSaved: {path}")


if __name__ == "__main__":
    asyncio.run(main())
