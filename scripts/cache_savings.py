"""What would a Bedrock cachePoint after the system prompt save on drafts? CALCULATED, not measured on Bedrock.

Inputs:
- measured: tokens of our draft requests on Gemini (runs/drafts_dev_*.json) and the size of the stable prefix
  (instructions + policy), counted with Gemini count_tokens. Nova and Claude tokenizers differ, so this is a proxy;
- public: prices from pricing/bedrock_eu-central-1.json (AWS Price List API, with date and URL);
- assumed: 3000 tickets a day, all in 10 working hours. With a 5-minute cache life the prefix is written at most once
  per 5-minute window: 120 writes a day, the other requests read it.
Run: python -m scripts.cache_savings → runs/cache_savings_<ts>.json
"""

import asyncio
import glob
import json
import os
import statistics
import time
from pathlib import Path

from google import genai

from app.config import get_settings
from app.draft import INSTRUCTIONS
from app.guardrails.output import load_policy
from app.tokens import GEMINI_FIXED

PER_DAY, HOURS, TTL_MIN = 3000, 10, 5


async def main() -> None:
    settings = get_settings()
    prices = json.loads(Path("pricing/bedrock_eu-central-1.json").read_text())
    run = json.load(open(max(glob.glob("runs/drafts_dev_draft-v3_*.json"), key=os.path.getmtime)))
    usage = [r["events"][-1]["usage"] for r in run["tickets"] if r["events"][-1]["type"] == "done"]
    inp, out = statistics.mean(u["input"] for u in usage), statistics.mean(u["output"] for u in usage)
    system = f"{INSTRUCTIONS}\n\nPOLICY\n\n{load_policy(settings.policy_facts_path).text}"
    client = genai.Client(api_key=settings.gemini_api_key)
    prefix = (await client.aio.models.count_tokens(model=settings.gemini_model, contents=[system])).total_tokens
    writes = min(PER_DAY, HOURS * 60 // TTL_MIN)
    rows = {}
    for model, p in prices["models"].items():
        m = lambda tokens, price: tokens / 1e6 * price  # noqa: E731
        no_cache = m(inp, p["input"]) + m(out, p["output"])
        rest = inp - prefix
        read = m(prefix, p["cache_read"]) + m(rest, p["input"]) + m(out, p["output"])
        write = m(prefix, p["cache_write"]) + m(rest, p["input"]) + m(out, p["output"])
        with_cache = (writes * write + (PER_DAY - writes) * read) / PER_DAY
        rows[model] = {"per_1000_drafts_usd": {"without_cache": no_cache * 1000, "with_cache": with_cache * 1000},
                       "per_month_usd_3000_a_day": {"without_cache": no_cache * PER_DAY * 30,
                                                    "with_cache": with_cache * PER_DAY * 30},
                       "saving_pct": (1 - with_cache / no_cache) * 100}
    result = {"calculated_at_unix": int(time.time()), "measured": {"input_tokens_mean": inp, "output_tokens_mean": out,
              "stable_prefix_tokens": prefix + GEMINI_FIXED, "drafts": len(usage), "source": run.get("prompt_version")},
              "assumptions": {"tickets_per_day": PER_DAY, "working_hours": HOURS, "cache_ttl_min": TTL_MIN,
                              "cache_writes_per_day": writes, "tokenizer": "Gemini tokens used as a proxy for Nova and Claude"},
              "prices": "pricing/bedrock_eu-central-1.json", "result": rows}
    path = Path(f"runs/cache_savings_{result['calculated_at_unix']}.json")
    path.write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    asyncio.run(main())
