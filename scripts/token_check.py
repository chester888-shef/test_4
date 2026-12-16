"""How wrong is "characters / 4"? Compare token estimates with what the provider really billed (usage).

Uses answers already in the cache, so it makes no generate calls:
- Gemini: the triage requests of the dev split (evals/responses/dev_gemini), counted with count_tokens;
- Groq gpt-oss-20b: the injection-detector requests of dev, counted with the local tokenizer.
Run: python -m scripts.token_check → runs/token_check_<ts>.json
"""

import asyncio
import json
import statistics
import time
from pathlib import Path

from google import genai

from app.cache import ResponseCache, cache_key
from app.config import get_settings
from app.guardrails.injection import LLMInjectionDetector
from app.guardrails.input import prepare
from app.guardrails.pii import RegexPIIDetector, redact
from app.providers.base import LLMRequest, Message
from app.structured import json_schema_of
from app.tokens import chars_div_4, gemini_tokens, gpt_oss_tokens
from app.triage import PROMPT_VERSION, SYSTEM, TriageOutput, make_safe
from evals.run import load
from scripts.pacing import QuotaExhausted  # noqa: F401  (same pacing rules as other experiments)


def triage_request(t: dict) -> LLMRequest:
    safe = make_safe(t["subject"], t["messages"])
    return LLMRequest(messages=[Message("user", json.dumps({"ticket": safe.source.text}, ensure_ascii=False))],
                      system=SYSTEM, max_tokens=1024, prompt_version=PROMPT_VERSION,
                      response_schema=json_schema_of(TriageOutput))


def injection_request(t: dict) -> LLMRequest:
    msg = [m for m in t["messages"] if m["role"] == "customer"][-1]
    clean, pii = prepare(msg["body"], msg["content_type"]), RegexPIIDetector()
    payload = json.dumps({"email": redact(clean.text, pii).text,
                          "hidden_text_found_in_html": [redact(h, pii).text for h in clean.hidden_texts]},
                         ensure_ascii=False)
    from app.guardrails.injection import _LLM_SYSTEM
    return LLMRequest(messages=[Message("user", payload)], system=_LLM_SYSTEM, max_tokens=600,
                      prompt_version=LLMInjectionDetector.PROMPT_VERSION)


def summary(rows: list[dict], est: str) -> dict:
    errors = [(r[est] - r["billed"]) / r["billed"] * 100 for r in rows]
    return {"mean_error_pct": statistics.mean(errors), "mean_abs_error_pct": statistics.mean(map(abs, errors)),
            "worst_pct": max(errors, key=abs)}


async def main() -> None:
    settings = get_settings()
    tickets = load("dev")[0]
    langs = {m["id"]: m["lang"] for m in map(json.loads, Path("datasets/raw/generator_meta.jsonl").open(encoding="utf-8"))}
    out = {"gemini": [], "gpt-oss-20b": []}
    stored, work = ResponseCache(Path("evals/responses/dev_gemini")), ResponseCache()
    client = genai.Client(api_key=settings.gemini_api_key)
    for t in tickets:
        req = triage_request(t)
        resp = stored.get(cache_key("gemini", "gemini-3.5-flash-lite", req))
        if resp and resp.usage.input_tokens:
            out["gemini"].append({"id": t["id"], "lang": langs[t["id"]], "billed": resp.usage.input_tokens, "chars_div_4": chars_div_4(req),
                                  "count_tokens_api": await gemini_tokens(client, "gemini-3.5-flash-lite", req)})
            await asyncio.sleep(0.2)
        req = injection_request(t)
        resp = work.get(cache_key("groq", settings.groq_model, req))
        if resp and resp.usage.input_tokens:
            out["gpt-oss-20b"].append({"id": t["id"], "lang": langs[t["id"]], "billed": resp.usage.input_tokens, "chars_div_4": chars_div_4(req),
                                       "tokenizer": gpt_oss_tokens(req)})
    result = {"measured_at_unix": int(time.time()), "note": "billed = usage.input_tokens of a real call (cache)",
              "summary": {m: {e: summary(rows, e) for e in rows[0] if e not in ("id", "billed", "lang")} | {"n": len(rows)}
                          for m, rows in out.items() if rows}, "rows": out}
    for m, rows in out.items():
        result["summary"][m]["chars_div_4_by_language"] = {l: summary([r for r in rows if r["lang"] == l], "chars_div_4") for l in sorted({r["lang"] for r in rows})}
    path = Path(f"runs/token_check_{result['measured_at_unix']}.json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(result["summary"], indent=1)); print("raw:", path)


if __name__ == "__main__":
    asyncio.run(main())
