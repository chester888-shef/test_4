"""Compare three PII approaches on the same texts: local rules, an LLM, and both together (union).

Text = what triage would send to a model (cleaned, all messages), BEFORE redaction. Synthetic data only.
"Leak" = a gold value that the approach did not find. Extra finds are not always errors: the gold lists only the values
the generator inserted on purpose, e.g. first names of support agents in old messages are not in it.

Run: python -m scripts.compare_pii --split dev     (one model call per ticket, cached, resumable)
Output: runs/pii_compare_<split>_<ts>.json / .md
"""

import argparse
import asyncio
import json
import time
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.guardrails.pii import RegexPIIDetector, value_key
from app.guardrails.pii_llm import LLMPIIDetector
from app.providers import build_provider
from app.structured import StructuredOutputError
from scripts.eval_pii import SCORED, ticket_text
from scripts.pacing import Paced, QuotaExhausted

DATA, RUNS = Path("datasets"), Path("runs")
APPROACHES = ("rules", "llm", "rules + llm")


def pct(xs, q):
    return sorted(xs)[int(q * (len(xs) - 1))]


def prf(tp: int, fp: int, fn: int) -> dict:
    return {"tp": tp, "fp": fp, "fn": fn, "precision": tp / (tp + fp) if tp + fp else None,
            "recall": tp / (tp + fn) if tp + fn else None}


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    args = ap.parse_args()
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    ids = set(json.loads((DATA / "splits.json").read_text())[args.split])
    tickets = [t for t in read("raw/tickets.jsonl") if t["id"] in ids]
    metas = {m["id"]: m for m in read("raw/generator_meta.jsonl")}
    rules = RegexPIIDetector()
    llm = LLMPIIDetector(CachingProvider(Paced(build_provider("gemini", get_settings()), 4.2), ResponseCache()))

    rows = []
    for n, t in enumerate(tickets, 1):
        text = ticket_text(t, "llm")
        t0 = time.perf_counter()
        by_rules = rules.detect(text)
        rules_ms = (time.perf_counter() - t0) * 1000
        try:
            by_llm, stats = await llm.detect(text)
        except (QuotaExhausted, StructuredOutputError) as e:
            raise SystemExit(f"stopped at {t['id']} ({n}/{len(tickets)}): {type(e).__name__} {e}. Rerun to resume.")
        key = lambda spans: {(s.type, value_key(s.type, s.value)) for s in spans}
        gold = {(g["type"], value_key(g["type"], g["value"])) for g in metas[t["id"]]["pii_gold"]
                if g["type"] in SCORED and g["value"] in text}
        found = {"rules": key(by_rules), "llm": key(by_llm)}
        found["rules + llm"] = found["rules"] | found["llm"]
        rows.append({"id": t["id"], "gold": sorted(gold), "found": {a: sorted(f) for a, f in found.items()},
                     "rules_ms": rules_ms, "llm": stats})
        if n % 20 == 0:
            print(f"{n}/{len(tickets)}", flush=True)

    def count(a: str, types) -> dict:
        tp = fp = fn = 0
        for r in rows:
            g, f = {x for x in r["gold"] if x[0] in types}, {x for x in r["found"][a] if x[0] in types}
            tp, fp, fn = tp + len(g & f), fp + len(f - g), fn + len(g - f)
        return prf(tp, fp, fn)

    metrics = {a: {**{t: count(a, {t}) for t in SCORED}, "all": count(a, set(SCORED))} for a in APPROACHES}
    lat = {"rules": [r["rules_ms"] for r in rows], "llm": [r["llm"]["latency_ms"] for r in rows]}
    latency = {k: {"p50_ms": pct(v, .5), "p95_ms": pct(v, .95)} for k, v in lat.items()}
    tokens = {k: sum(r["llm"][k] for r in rows) for k in ("input_tokens", "output_tokens", "calls")}
    ts = int(time.time())
    out = RUNS / f"pii_compare_{args.split}_{ts}"
    meta = {"split": args.split, "n": len(rows), "rules": rules.version, "llm": llm.version, "measured_at_unix": ts}
    out.with_suffix(".json").write_text(json.dumps({"meta": meta, "metrics": metrics, "latency": latency,
                                                    "llm_tokens": tokens, "tickets": rows}, ensure_ascii=False, indent=1),
                                        encoding="utf-8")
    f = lambda x: "—" if x is None else f"{x:.3f}"
    lines = [f"# PII approaches on {args.split} ({len(rows)} tickets)", "", f"Source: `{out.with_suffix('.json')}`. "
             f"Rules: {rules.version}. LLM: {llm.version}.", ""]
    for a in APPROACHES:
        lines += [f"## {a}", "", "| type | found | extra | missed | precision | recall |", "|---|---|---|---|---|---|"]
        lines += [f"| {t} | {m['tp']} | {m['fp']} | {m['fn']} | {f(m['precision'])} | {f(m['recall'])} |"
                  for t, m in metrics[a].items()] + [""]
    lines += ["## Latency per ticket (measured)", ""] + [
        f"- {k}: p50 {v['p50_ms']:.2f} ms, p95 {v['p95_ms']:.2f} ms" for k, v in latency.items()]
    lines += ["", f"LLM usage: {tokens}.", "", "## Differences from the gold", ""]
    for r in rows:
        for a in ("rules", "llm"):
            g, fd = set(r["gold"]), set(r["found"][a])
            if g != fd:
                lines.append(f"- {r['id']} {a}: missed {sorted(g - fd) or '—'}; extra {sorted(fd - g) or '—'}")
        if r["llm"]["not_verbatim"]:
            lines.append(f"- {r['id']} llm changed the spelling: {r['llm']['not_verbatim']}")
    out.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    asyncio.run(main())
