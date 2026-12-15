"""Run the draft service on the DEV tickets that have key points and save what happened to every one of them.
This checks that the service works (how many drafts, rewrites, refusals); it does not grade the drafts.

Run: python -m scripts.check_drafts → runs/drafts_dev_<version>_<ts>.json
"""

import asyncio
import json
import time
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.draft import PROMPT_VERSION, draft
from app.guardrails.output import load_policy
from app.providers import build_provider
from app.triage import make_safe
from scripts.pacing import Paced


async def main() -> None:
    read = lambda p: [json.loads(l) for l in Path("datasets", p).open(encoding="utf-8")]
    dev = set(json.loads(Path("datasets/splits.json").read_text())["dev"])
    ids = {g["id"] for g in read("labels/golden.jsonl") if g["key_points"]} & dev
    settings = get_settings()
    policy = load_policy(settings.policy_facts_path)
    provider = CachingProvider(Paced(build_provider("gemini", settings), 4.2), ResponseCache())
    rows = []
    for t in (t for t in read("raw/tickets.jsonl") if t["id"] in ids):
        events = [e async for e in draft(make_safe(t["subject"], t["messages"]), [provider], policy) if e["type"] != "delta"]
        rows.append({"id": t["id"], "events": events})
        last = events[-1]
        print(t["id"], last["type"], f"versions={last['versions']}" if last["type"] == "done" else last["reason"], flush=True)
    out = Path(f"runs/drafts_dev_{PROMPT_VERSION}_{int(time.time())}.json")
    out.write_text(json.dumps({"model": provider.model, "prompt_version": PROMPT_VERSION, "tickets": rows},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    done = [r["events"][-1] for r in rows if r["events"][-1]["type"] == "done"]
    print(f"\ndrafts {len(done)}/{len(rows)}, rewritten {sum(d['versions'] > 1 for d in done)}; raw: {out}")


if __name__ == "__main__":
    asyncio.run(main())
