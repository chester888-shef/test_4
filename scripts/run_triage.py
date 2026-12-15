"""Run triage over a split and save raw predictions next to the golden labels. Metrics are computed separately.

Run: python -m scripts.run_triage --split dev --provider gemini [--limit 10]
Each provider is run alone (no fallback to another one), so that a result belongs to exactly one model.
Answers are cached on disk: an interrupted run resumes. Output: runs/triage_<split>_<provider>_<ts>.json
"""

import argparse
import asyncio
import json
import time
from dataclasses import asdict
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.guardrails.input import InputRejected
from app.providers import build_provider
from app.triage import PROMPT_VERSION, triage
from scripts.pacing import Paced, QuotaExhausted

DATA, RUNS = Path("datasets"), Path("runs")
INTERVAL_S = {"gemini": 4.2, "groq": 2.1}  # 15 and 30 requests per minute
LABELS = ("category", "priority", "sentiment", "language")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--provider", default="gemini", choices=sorted(INTERVAL_S))
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()

    ids = set(json.loads((DATA / "splits.json").read_text())[args.split])
    gold = {g["id"]: g for g in map(json.loads, (DATA / "labels/golden.jsonl").open(encoding="utf-8"))}
    tickets = [t for t in map(json.loads, (DATA / "raw/tickets.jsonl").open(encoding="utf-8")) if t["id"] in ids]
    tickets = tickets[:args.limit]
    provider = CachingProvider(Paced(build_provider(args.provider, get_settings()), INTERVAL_S[args.provider]),
                               ResponseCache())

    rows, stopped = [], None
    for i, t in enumerate(tickets, 1):
        try:
            r = await triage(t["subject"], t["messages"], [provider])
        except InputRejected as e:
            rows.append({"id": t["id"], "rejected": e.code})
            continue
        except QuotaExhausted as e:
            stopped = f"ticket {i}/{len(tickets)}: {e}"
            break
        if r.status == "fallback" and r.attempts[-1].outcome != "invalid":
            # the provider failed, the model said nothing: scoring this would measure our configuration, not quality
            raise SystemExit(f"{t['id']}: {r.attempts[-1].outcome} from {provider.model}: {r.attempts[-1].detail}")
        g = gold[t["id"]]
        rows.append({"id": t["id"], "gold": {k: g[k] for k in (*LABELS, "fields")}, "pred": asdict(r)})
        wrong = [f"{k}: {getattr(r, k)} (gold {g[k]})" for k in LABELS if getattr(r, k) != g[k]]
        wrong += [f"{k}: {v!r} (gold {g['fields'][k]!r})" for k, v in r.fields.items() if v != g["fields"][k]]
        print(f"{i}/{len(tickets)} {t['id']} {r.status} calls={len(r.attempts)} {'; '.join(wrong) or 'all match'}", flush=True)

    done = [r for r in rows if "pred" in r]
    att = [a for r in done for a in r["pred"]["attempts"]]
    ts = int(time.time())
    meta = {"split": args.split, "provider": args.provider, "model": provider.model, "prompt_version": PROMPT_VERSION,
            "n_planned": len(tickets), "n_done": len(done), "complete": len(done) == len(tickets) and not args.limit,
            "stopped": stopped, "measured_at_unix": ts}
    RUNS.mkdir(exist_ok=True)
    out = RUNS / f"triage_{args.split}_{args.provider}_{ts}.json"
    out.write_text(json.dumps({"meta": meta, "tickets": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    outcomes = {o: sum(a["outcome"] == o for a in att) for o in sorted({a["outcome"] for a in att})}
    print(f"\ndone {len(done)}/{len(tickets)}; stopped: {stopped}; outcomes {outcomes}; raw: {out}")


if __name__ == "__main__":
    asyncio.run(main())
