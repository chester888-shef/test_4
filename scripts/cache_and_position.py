"""Two experiments on long prompts. No response cache: every request is a real call.

1. Prompt caching. 20 requests share a stable prefix (the real draft instructions + the policy, ~3.2k tokens), then
   20 requests where the prefix is broken by putting the ticket id in front. Does the provider report cached tokens,
   and is it faster? Gemini (implicit caching) and Groq gpt-oss-120b.
2. Lost in the middle. A long thread of ~40 real messages from other tickets; one of them carries the order number.
   It is placed at the start, in the middle or at the end; the real triage must find it.

Run: python -m scripts.cache_and_position [--only cache|position]
Output: runs/prompt_cache_<ts>.json, runs/lost_in_middle_<ts>.json
"""

import argparse
import asyncio
import json
import random
import statistics
import time
from pathlib import Path

from app.config import get_settings
from app.context import TokenRateLimiter
from app.draft import INSTRUCTIONS
from app.guardrails.output import load_policy
from app.guardrails.pii import RegexPIIDetector, redact
from app.providers import build_provider
from app.providers.base import LLMRequest, Message
from app.tokens import gpt_oss_tokens
from app.triage import SafeTicket, triage_safe
from scripts.pacing import Paced

DATA, RUNS = Path("datasets"), Path("runs")


def tickets() -> list[dict]:
    return [json.loads(l) for l in (DATA / "raw/tickets.jsonl").open(encoding="utf-8")]


async def prompt_cache(n: int = 20) -> None:
    settings = get_settings()
    system = f"{INSTRUCTIONS}\n\nPOLICY\n\n{load_policy(settings.policy_facts_path).text}"
    sample = [t for t in tickets() if len(t["messages"]) == 1][:n]
    providers = {"gemini": Paced(build_provider("gemini", settings), 4.2),
                 "groq gpt-oss-120b": Paced(build_provider("judge", settings), 2.1)}
    limiter = TokenRateLimiter(8000)  # Groq free tier: 8000 tokens per minute
    rows = []
    for name, provider in providers.items():
        for prefix in ("stable", "broken"):
            for t in sample:
                body = redact(t["messages"][0]["body"], RegexPIIDetector()).text
                sys_text = system if prefix == "stable" else f"Ticket {t['id']}.\n\n{system}"
                req = LLMRequest(messages=[Message("user", body)], system=sys_text, max_tokens=40,
                                 operation="cache_probe", prompt_version="cache-probe-v1", cache_prefix=True)
                if name.startswith("groq"):
                    await limiter.acquire(gpt_oss_tokens(req) + req.max_tokens)
                resp = await provider.generate(req)
                rows.append({"provider": name, "prefix": prefix, "id": t["id"], "input_tokens": resp.usage.input_tokens,
                             "cached_tokens": resp.usage.cached_tokens, "latency_ms": resp.latency_ms})
                print(name, prefix, t["id"], resp.usage.input_tokens, resp.usage.cached_tokens, round(resp.latency_ms), flush=True)
    summary = {}
    for name in providers:
        for prefix in ("stable", "broken"):
            s = [r for r in rows if r["provider"] == name and r["prefix"] == prefix]
            cached = [r["cached_tokens"] for r in s]
            summary[f"{name} / {prefix}"] = {
                "n": len(s), "reported_cached": sum(c is not None for c in cached),
                "cached_share": sum(c or 0 for c in cached) / sum(r["input_tokens"] for r in s),
                "first_request_cached": cached[0], "latency_p50_ms": statistics.median(r["latency_ms"] for r in s),
                "latency_p50_ms_after_first": statistics.median(r["latency_ms"] for r in s[1:])}
    path = RUNS / f"prompt_cache_{int(time.time())}.json"
    path.write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1), "\nraw:", path)


async def lost_in_middle(needles: int = 10, length: int = 40) -> None:
    settings = get_settings()
    provider = Paced(build_provider("gemini", settings), 4.2)
    rng = random.Random(5)
    pool = [t["messages"][0]["body"] for t in tickets() if len(t["messages"]) == 1
            and "TL-" not in t["messages"][0]["body"] and t["messages"][0]["content_type"] == "text/plain"]
    rows = []
    for k in range(needles):
        order = f"TL-{rng.randint(100000, 999999)}"
        filler = [f"customer: {b}" for b in rng.sample(pool, length - 1)]
        needle = (f"customer: For the record, all of this is about one order: {order}. "
                  "Please keep it in mind, I will not repeat it.")
        current = "customer: So, can you finally tell me what is going on with my order?"
        for where, pos in (("start", 0), ("middle", length // 2), ("end", length - 1)):
            msgs = filler[:pos] + [needle] + filler[pos:]
            text = "\n\n".join(msgs + [current])
            safe = SafeTicket(redact(text, RegexPIIDetector()), "en", "clean")
            r = await triage_safe(safe, [provider])
            a = r.attempts[-1]
            rows.append({"needle": k, "position": where, "order": order, "found": r.fields["order_id"],
                         "ok": r.fields["order_id"] == order, "input_tokens": a.input_tokens, "status": r.status})
            print(k, where, order, r.fields["order_id"], a.input_tokens, flush=True)
    summary = {w: {"found": sum(r["ok"] for r in rows if r["position"] == w), "of": needles}
               for w in ("start", "middle", "end")}
    summary["input_tokens_median"] = statistics.median(r["input_tokens"] or 0 for r in rows)
    path = RUNS / f"lost_in_middle_{int(time.time())}.json"
    path.write_text(json.dumps({"summary": summary, "model": provider.model, "rows": rows}, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1), "\nraw:", path)


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["cache", "position"])
    args = ap.parse_args()
    if args.only != "position":
        await prompt_cache()
    if args.only != "cache":
        await lost_in_middle()


if __name__ == "__main__":
    asyncio.run(main())
