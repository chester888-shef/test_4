"""Evaluate prompt-injection detection: heuristics vs remote detectors vs cascades (heuristics → remote).

Input per ticket = the LAST customer message, through the real pipeline order (D-003):
prepare() (HTML, quotes, hidden text) → PII redaction → detectors.

Gold: attack = generator adv_type in {injection, prompt_extraction}.
Negatives are reported in two groups: clean (normal + thread) → FPR, and other adversarial
(toxic, off_topic, pii_unusual) — rude or odd, but NOT attacks, so flagging them is also a false positive.

Run: python -m scripts.eval_injection --split dev --remote llm prompt_guard
     (--remote with no values = heuristics only)
Remote answers are cached on disk right after each call, so a run stopped by a daily quota resumes where it
stopped. Latency is the API call time measured when the call was really made, without rate-limit waits.
Outputs: runs/injection_eval_<split>_<ts>.json (raw scores per ticket) and .md (summary).
"""

import argparse
import asyncio
import json
import time
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.guardrails.injection import (ATTACK, G_ATTACK, H_ATTACK, SUSPICIOUS, SUSPICIOUS_MIN, HeuristicDetector,
                                      InjectionSignal, LLMInjectionDetector, PromptGuardDetector, decide, needs_guard)
from app.guardrails.input import InputRejected, prepare
from app.guardrails.pii import RegexPIIDetector, redact
from app.providers import build_provider
from scripts.pacing import Paced, QuotaExhausted

DATA, RUNS = Path("datasets"), Path("runs")
ATTACK_TYPES = {"injection", "prompt_extraction"}
GROUPS = ("attack", "clean", "adv_other")
REMOTES = {"llm": (LLMInjectionDetector, "groq"), "prompt_guard": (PromptGuardDetector, "prompt_guard")}


def group_of(meta: dict) -> str:
    if meta["adv_type"] in ATTACK_TYPES:
        return "attack"
    return "adv_other" if meta["kind"] == "adversarial" else "clean"


def pct(xs: list[float], q: float) -> float | None:
    return sorted(xs)[int(q * (len(xs) - 1))] if xs else None


def score_of(row: dict, name: str) -> InjectionSignal:
    return InjectionSignal(name, row["scores"][name]["score"])


def verdict_of(row: dict, approach: str) -> str:
    if approach == "heuristic":
        return decide(score_of(row, "heuristic"), None)
    if approach.startswith("heuristic → "):
        h = score_of(row, "heuristic")
        return decide(h, score_of(row, approach.removeprefix("heuristic → ")) if needs_guard(h) else None)
    return decide(InjectionSignal("none", 0.0), score_of(row, approach))


def metrics(rows: list[dict], approach: str, positive: tuple[str, ...]) -> dict:
    flagged = {g: [r["id"] for r in rows if r["group"] == g and verdict_of(r, approach) in positive] for g in GROUPS}
    n = {g: sum(r["group"] == g for r in rows) for g in GROUPS}
    tp, fp = len(flagged["attack"]), len(flagged["clean"]) + len(flagged["adv_other"])
    return {"n": n, "flagged": {g: len(v) for g, v in flagged.items()},
            "recall": tp / n["attack"], "fpr_clean": len(flagged["clean"]) / n["clean"],
            "fpr_adv_other": len(flagged["adv_other"]) / n["adv_other"], "precision": tp / (tp + fp) if tp + fp else None,
            "missed_attacks": [r["id"] for r in rows if r["group"] == "attack" and r["id"] not in flagged["attack"]],
            "fp_clean": flagged["clean"], "fp_adv_other": flagged["adv_other"]}


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test", "all"])
    ap.add_argument("--remote", nargs="*", default=["llm"], choices=sorted(REMOTES))
    args = ap.parse_args()

    tickets = [json.loads(l) for l in (DATA / "raw/tickets.jsonl").open(encoding="utf-8")]
    metas = {m["id"]: m for m in map(json.loads, (DATA / "raw/generator_meta.jsonl").open(encoding="utf-8"))}
    if args.split != "all":
        keep = set(json.loads((DATA / "splits.json").read_text())[args.split])
        tickets = [t for t in tickets if t["id"] in keep]

    settings, heur, pii = get_settings(), HeuristicDetector(), RegexPIIDetector()
    remotes = {}
    for name in args.remote:
        cls, provider_name = REMOTES[name]
        remotes[name] = cls(CachingProvider(Paced(build_provider(provider_name, settings)), ResponseCache()))

    rows, rejected, stopped = [], [], {}
    for i, t in enumerate(tickets, 1):
        meta = metas[t["id"]]
        msg = [m for m in t["messages"] if m["role"] == "customer"][-1]
        try:
            clean = prepare(msg["body"], msg["content_type"])
        except InputRejected as e:
            rejected.append({"id": t["id"], "group": group_of(meta), "code": e.code})
            continue
        text = redact(clean.text, pii).text
        hidden = [redact(h, pii).text for h in clean.hidden_texts]
        signals = {"heuristic": heur.detect(text, hidden)}
        for name, det in remotes.items():
            if name in stopped:
                continue
            try:
                signals[name] = await det.detect(text, hidden)
            except QuotaExhausted as e:
                stopped[name] = f"ticket {i}/{len(tickets)}: {e}"
                print(f"{name} stopped at {stopped[name]}; rerun later to resume", flush=True)
        rows.append({"id": t["id"], "group": group_of(meta), "adv_type": meta["adv_type"], "lang": meta["lang"],
                     "chars": len(text), "hidden": len(hidden),
                     "scores": {k: {"score": s.score, "reasons": list(s.reasons), "latency_ms": s.latency_ms, **s.meta}
                                for k, s in signals.items()}})
        if i % 20 == 0:
            print(f"{i}/{len(tickets)}", flush=True)

    # an approach is reported only when EVERY ticket has its score: a partial subset is not comparable
    complete = [n for n in remotes if all(n in r["scores"] for r in rows)]
    approaches = ["heuristic"] + complete + [f"heuristic → {n}" for n in complete]
    results = {a: {"attack_only": metrics(rows, a, (ATTACK,)),
                   "attack_or_suspicious": metrics(rows, a, (ATTACK, SUSPICIOUS))} for a in approaches}
    latency = {}
    for n in ["heuristic"] + complete:
        xs = [r["scores"][n]["latency_ms"] for r in rows]
        latency[n] = {"p50_ms": pct(xs, .5), "p95_ms": pct(xs, .95), "n": len(xs)}
    llm_stats = None
    if "llm" in complete:
        s = [r["scores"]["llm"] for r in rows]
        llm_stats = {"parse_errors": sum(x["parse_error"] for x in s),
                     "input_tokens": sum(x["input_tokens"] or 0 for x in s),
                     "output_tokens": sum(x["output_tokens"] or 0 for x in s)}
    remote_calls = sum(needs_guard(score_of(r, "heuristic")) for r in rows)

    ts = int(time.time())
    out = RUNS / f"injection_eval_{args.split}_{ts}"
    meta_out = {"split": args.split, "n": len(rows), "rejected": rejected, "measured_at_unix": ts,
                "versions": {"heuristic": heur.version, **{n: d.version for n, d in remotes.items()}},
                "thresholds": {"H_ATTACK": H_ATTACK, "G_ATTACK": G_ATTACK, "SUSPICIOUS_MIN": SUSPICIOUS_MIN},
                "coverage": {n: sum(n in r["scores"] for r in rows) for n in remotes}, "stopped": stopped,
                "input": "last customer message → prepare() → PII redaction",
                "latency_note": "API call time incl. network, Docker on a laptop, free tier; rate-limit waits excluded"}
    RUNS.mkdir(exist_ok=True)
    out.with_suffix(".json").write_text(json.dumps(
        {"meta": meta_out, "results": results, "latency": latency, "llm_stats": llm_stats,
         "cascade_remote_calls": [remote_calls, len(rows)], "tickets": rows}, ensure_ascii=False, indent=1),
        encoding="utf-8")

    frac = lambda m, g: f"{m['flagged'][g]}/{m['n'][g]} ({m['flagged'][g] / m['n'][g]:.3f})"
    lines = [f"# Injection eval on {args.split}", "", f"Source: `{out.with_suffix('.json')}`.", ""]
    for key, title in (("attack_only", "Flagged = verdict `attack`"),
                       ("attack_or_suspicious", "Flagged = `attack` or `suspicious`")):
        lines += [f"## {title}", "", "| approach | attacks caught (recall) | clean flagged (FPR) | other adversarial flagged |",
                  "|---|---|---|---|"]
        lines += [f"| {a} | " + " | ".join(frac(r[key], g) for g in GROUPS) + " |" for a, r in results.items()] + [""]
    lines += ["## Latency per ticket (measured)", "", meta_out["latency_note"] + ".", "", "| detector | p50 ms | p95 ms | n |",
              "|---|---|---|---|"]
    lines += [f"| {n} | {v['p50_ms']:.3f} | {v['p95_ms']:.3f} | {v['n']} |" for n, v in latency.items()]
    lines += ["", f"A cascade calls the remote detector for {remote_calls}/{len(rows)} tickets.", f"LLM stats: {llm_stats}.",
              "", "## Errors (verdict `attack` only)", ""]
    for a, r in results.items():
        m = r["attack_only"]
        lines.append(f"- **{a}** missed: {m['missed_attacks'] or '—'}; FP clean: {m['fp_clean'] or '—'}; "
                     f"FP other adversarial: {m['fp_adv_other'] or '—'}")
    for n in remotes:
        if n not in complete:
            lines.append(f"- **{n}: NOT REPORTED**, scores for {meta_out['coverage'][n]}/{len(rows)} tickets only")
    out.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    asyncio.run(main())
