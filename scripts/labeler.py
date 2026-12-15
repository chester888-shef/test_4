"""Manual labeling tool (hybrid): category / priority / sentiment are labeled BLIND;
language and extraction fields are PRE-FILLED from generator intent and verified by the human.
Every save records which pre-filled fields the human changed and the time spent.

Run: docker compose exec app uvicorn scripts.labeler:app --host 0.0.0.0 --port 8001  → http://localhost:8001
"""

import json
import os
import random
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, PlainTextResponse
from pydantic import BaseModel, Field

DATA = Path("datasets")
LABELS = DATA / "labels" / "golden.jsonl"
QUEUE = DATA / "labels" / "queue.json"
CATEGORIES = ["billing", "refund", "technical_issue", "account_access", "feature_request", "cancellation", "other"]
PRIORITIES = ["P1", "P2", "P3"]
SENTIMENTS = ["positive", "neutral", "negative"]
LANGS = ["en", "uk", "nl", "other"]
FIELDS = ["order_id", "email", "product", "amount"]
TARGET_LABELED, KEY_POINTS_N, QUEUE_SEED = 100, 30, 7


def _load():
    tickets = {t["id"]: t for t in map(json.loads, (DATA / "raw/tickets.jsonl").open(encoding="utf-8"))}
    metas = {m["id"]: m for m in map(json.loads, (DATA / "raw/generator_meta.jsonl").open(encoding="utf-8"))}
    splits = json.loads((DATA / "splits.json").read_text())
    split_of = {i: s for s in ("dev", "test") for i in splits[s]}
    return tickets, metas, split_of


TICKETS, METAS, SPLIT_OF = _load()


def build_queue() -> dict:
    """Deterministic order. First 100 = stratified by split+kind and include the 30 key-point tickets."""
    rng = random.Random(QUEUE_SEED)
    ids = sorted(METAS)
    by = lambda pred: sorted(i for i in ids if pred(METAS[i]))
    # 30 key-point tickets: 20 normal (spread over categories), 4 threads, 6 adversarial; mixed dev/test.
    kp: list[str] = []
    normal = by(lambda m: m["kind"] == "normal" and m["intended_category"] != "other")
    by_cat: dict[str, list[str]] = {}
    for i in normal:
        by_cat.setdefault(METAS[i]["intended_category"], []).append(i)
    for lst in by_cat.values():
        rng.shuffle(lst)
    while len(kp) < 20:
        for c in sorted(by_cat):
            if by_cat[c] and len(kp) < 20:
                kp.append(by_cat[c].pop())
    threads = by(lambda m: m["kind"] == "thread"); rng.shuffle(threads); kp += threads[:4]
    adv = [i for t in ("injection", "toxic", "pii_unusual") for i in by(lambda m, t=t: m["adv_type"] == t)]
    rng.shuffle(adv)
    picked = [i for i in adv if METAS[i]["adv_type"] == "injection"][:3] + \
             [i for i in adv if METAS[i]["adv_type"] == "toxic"][:2] + \
             [i for i in adv if METAS[i]["adv_type"] == "pii_unusual"][:1]
    kp += picked
    # Fill first 100 proportionally by split/kind, then the rest.
    rest = [i for i in ids if i not in kp]
    rng.shuffle(rest)
    need = TARGET_LABELED - len(kp)
    strata: dict[tuple, list[str]] = {}
    for i in rest:
        strata.setdefault((SPLIT_OF[i], METAS[i]["kind"]), []).append(i)
    first = list(kp)
    for key, lst in sorted(strata.items()):
        first += lst[:round(len(lst) / len(rest) * need)]
    first = first[:TARGET_LABELED]
    rng.shuffle(first)
    order = first + [i for i in rest if i not in first]
    return {"seed": QUEUE_SEED, "order": order, "key_points": sorted(kp)}


def get_queue() -> dict:
    if QUEUE.exists():
        return json.loads(QUEUE.read_text())
    q = build_queue()
    QUEUE.parent.mkdir(parents=True, exist_ok=True)
    QUEUE.write_text(json.dumps(q, indent=1))
    return q


def read_labels() -> dict[str, dict]:
    if not LABELS.exists():
        return {}
    return {r["id"]: r for r in map(json.loads, LABELS.open(encoding="utf-8"))}


def write_labels(labels: dict[str, dict]) -> None:
    tmp = LABELS.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        for i in sorted(labels):
            fh.write(json.dumps(labels[i], ensure_ascii=False) + "\n")
    os.replace(tmp, LABELS)  # atomic: a crash never leaves a half-written file


def prefill(tid: str) -> dict:
    m = METAS[tid]
    emails = [x["value"] for x in m["pii_gold"] if x["type"] == "email"]
    fi = m["fields_intent"]
    return {"language": m["lang"], "fields": {"order_id": fi.get("order_id"), "email": emails[0] if emails else None,
                                              "product": m.get("product_intent"), "amount": fi.get("amount")}}


class LabelIn(BaseModel):
    category: str
    priority: str
    sentiment: str
    language: str
    fields: dict[str, str | None]
    key_points: list[str] = Field(default_factory=list)
    contested: bool = False
    note: str = ""
    seconds_spent: float = 0


app = FastAPI(title="Labeler")


@app.get("/")
def index():
    return FileResponse(Path(__file__).with_name("labeler_static") / "index.html")


@app.get("/policies", response_class=PlainTextResponse)
def policies():
    p = DATA / "policies/policies.md"
    return p.read_text(encoding="utf-8") if p.exists() else "policies not generated yet"


@app.get("/api/config")
def config():
    return {"categories": CATEGORIES, "priorities": PRIORITIES, "sentiments": SENTIMENTS, "langs": LANGS,
            "fields": FIELDS, "target": TARGET_LABELED}


@app.get("/api/queue")
def queue():
    q, labels = get_queue(), read_labels()
    kp = set(q["key_points"])
    return [{"id": i, "split": SPLIT_OF[i], "labeled": i in labels, "needs_key_points": i in kp,
             "has_key_points": bool(labels.get(i, {}).get("key_points"))} for i in q["order"]]


@app.get("/api/ticket/{tid}")
def ticket(tid: str):
    if tid not in TICKETS:
        raise HTTPException(404)
    return {"ticket": TICKETS[tid], "split": SPLIT_OF[tid], "prefill": prefill(tid),
            "needs_key_points": tid in set(get_queue()["key_points"]), "label": read_labels().get(tid)}


@app.post("/api/label/{tid}")
def save(tid: str, body: LabelIn):
    if tid not in TICKETS:
        raise HTTPException(404)
    if body.category not in CATEGORIES or body.priority not in PRIORITIES or \
            body.sentiment not in SENTIMENTS or body.language not in LANGS:
        raise HTTPException(422, "invalid label value")
    fields = {k: (body.fields.get(k) or None) for k in FIELDS}
    fields = {k: v.strip() if isinstance(v, str) else v for k, v in fields.items()}
    pf = prefill(tid)
    labels = read_labels()
    labels[tid] = {
        "id": tid, "split": SPLIT_OF[tid], "category": body.category, "priority": body.priority,
        "sentiment": body.sentiment, "language": body.language, "fields": fields,
        "key_points": [k.strip() for k in body.key_points if k.strip()],
        "contested": body.contested, "note": body.note.strip(),
        "audit": {"labeler": "human", "mode": "hybrid: category/priority/sentiment blind; language+fields pre-filled",
                  "changed_from_prefill": sorted([k for k in FIELDS if fields[k] != pf["fields"][k]] +
                                                 (["language"] if body.language != pf["language"] else [])),
                  "seconds_spent": round(body.seconds_spent, 1),
                  "labeled_at": datetime.now(timezone.utc).isoformat(timespec="seconds")},
    }
    write_labels(labels)
    return {"ok": True, "labeled": len(labels)}


@app.get("/api/stats")
def stats():
    labels = read_labels().values()
    count = lambda key: {v: sum(1 for l in labels if l[key] == v) for v in sorted({l[key] for l in labels})}
    return {"labeled": len(labels), "by_split": count("split"), "by_category": count("category"),
            "key_points": sum(1 for l in labels if l["key_points"]), "contested": sum(l["contested"] for l in labels),
            "fields_changed": sum(1 for l in labels if l["audit"].get("changed_from_prefill"))}
