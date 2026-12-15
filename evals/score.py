"""Turn raw predictions into metrics. Pure functions: no network, no files."""

from collections import Counter

from evals.metrics import f1_for_class, macro_f1

CATEGORIES = ["billing", "refund", "technical_issue", "account_access", "feature_request", "cancellation", "other"]
LABELS = {"category": CATEGORIES, "priority": ["P1", "P2", "P3"], "sentiment": ["negative", "neutral", "positive"],
          "language": ["en", "uk", "nl"]}
FIELDS = ["order_id", "email", "product", "amount"]


def field_scores(pairs: list[tuple[str | None, str | None]]) -> dict:
    """pairs = (gold, predicted). A wrong value is both a false positive and a miss."""
    tp = sum(g is not None and g == p for g, p in pairs)
    fp = sum(p is not None and g != p for g, p in pairs)
    fn = sum(g is not None and g != p for g, p in pairs)
    return {"exact_match": sum(g == p for g, p in pairs) / len(pairs), "tp": tp, "fp": fp, "fn": fn,
            "f1": 2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None}


def pct(xs: list[float], q: float) -> float | None:
    return sorted(xs)[int(q * (len(xs) - 1))] if xs else None


def score(rows: list[dict]) -> dict:
    """rows: {id, kind, gold: {category, ..., fields}, pred: {same, status, attempts}}"""
    out: dict = {"n": len(rows), "labels": {}, "fields": {}}
    for label, classes in LABELS.items():
        gold, pred = [r["gold"][label] for r in rows], [r["pred"][label] for r in rows]
        present = [c for c in classes if c in gold or c in pred]  # a class with no tickets has no F1
        out["labels"][label] = {"accuracy": sum(g == p for g, p in zip(gold, pred)) / len(rows),
                                "macro_f1": macro_f1(gold, pred, present),
                                "per_class": {c: {"f1": f1_for_class(gold, pred, c), "n": gold.count(c)} for c in present}}
    counts = Counter((r["gold"]["category"], r["pred"]["category"]) for r in rows)
    out["confusion"] = {g: {p: counts[g, p] for p in CATEGORIES} for g in CATEGORIES}

    for f in FIELDS:
        out["fields"][f] = field_scores([(r["gold"]["fields"][f], r["pred"]["fields"][f]) for r in rows])
    out["fields"]["all fields together"] = field_scores(
        [(r["gold"]["fields"][f], r["pred"]["fields"][f]) for r in rows for f in FIELDS])
    out["tickets_with_every_field_right"] = sum(
        all(r["gold"]["fields"][f] == r["pred"]["fields"][f] for f in FIELDS) for r in rows) / len(rows)

    out["slices"] = {}
    for name, key in (("language", lambda r: r["gold"]["language"]), ("kind", lambda r: r["kind"])):
        for value in sorted({key(r) for r in rows}):
            part = [r for r in rows if key(r) == value]
            right = sum(r["gold"]["category"] == r["pred"]["category"] for r in part)
            out["slices"][f"{name} = {value}"] = {"right": right, "n": len(part)}

    attempts = [a for r in rows for a in r["pred"]["attempts"]]
    lat = [a["latency_ms"] for a in attempts if a["latency_ms"] is not None]
    out["run"] = {
        "valid_first_try": sum(r["pred"]["attempts"][0]["outcome"] == "valid" for r in rows),
        "sent_to_human_fallback": sum(r["pred"]["status"] == "fallback" for r in rows),
        "calls": len(attempts), "input_tokens": sum(a["input_tokens"] or 0 for a in attempts),
        "output_tokens": sum(a["output_tokens"] or 0 for a in attempts),
        "latency_p50_ms": pct(lat, .5), "latency_p95_ms": pct(lat, .95)}
    out["errors"] = [{"id": r["id"], "what": k, "gold": r["gold"][k], "pred": r["pred"][k]}
                     for k in LABELS for r in rows if r["gold"][k] != r["pred"][k]]
    out["errors"] += [{"id": r["id"], "what": f, "gold": r["gold"]["fields"][f], "pred": r["pred"]["fields"][f]}
                      for f in FIELDS for r in rows if r["gold"]["fields"][f] != r["pred"]["fields"][f]]
    return out
