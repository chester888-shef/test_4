"""Cost of one call from its tokens and the public prices in pricing/*.json (each with a date and a source).

None = we have no price for this model. It is never replaced with a guess or with zero."""

import json
from functools import lru_cache
from pathlib import Path

from app.providers.base import Usage

PRICES_DIR = Path(__file__).resolve().parent.parent / "pricing"


@lru_cache
def prices() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for name in ("bedrock_eu-central-1.json", "free_apis.json"):
        out |= json.loads((PRICES_DIR / name).read_text(encoding="utf-8"))["models"]
    return out


def price_of(model: str) -> dict | None:
    """Bedrock ids carry the region group and a version: "eu.amazon.nova-2-lite-v1:0" is "amazon.nova-2-lite"."""
    bare = model.removeprefix("eu.")
    return next((p for known, p in prices().items() if bare == known or bare.startswith(known + "-v")), None)


def cost_usd(model: str, usage: Usage) -> float | None:
    """input_tokens holds ALL input tokens (app/providers/base.py), so the cached ones are taken out first."""
    p = price_of(model)
    if p is None or usage.input_tokens is None or usage.output_tokens is None:
        return None
    read, write = usage.cached_tokens or 0, usage.cache_write_tokens or 0
    fresh = usage.input_tokens - read - write
    return (fresh * p["input"] + read * p.get("cache_read", p["input"]) + write * p.get("cache_write", p["input"])
            + usage.output_tokens * p["output"]) / 1e6
