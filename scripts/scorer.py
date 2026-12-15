"""Scoring page for the human part of the judge calibration: 30 drafts, 4 questions each.

The page never shows how a draft was made or what anybody else thinks of it. Ukrainian translations (by Claude) stand next
to the originals only to speed up reading. "Is the language right?" is not asked: code answers it exactly.
Run: docker compose exec app uvicorn scripts.scorer:app --host 0.0.0.0 --port 8001  → http://localhost:8001
Saves datasets/labels/draft_scores.jsonl after every draft.
"""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.guardrails.input import detect_language, html_to_text

DATA = Path("datasets")
UK = DATA / "drafts/translations_uk.json"
DRAFTS, SCORES = DATA / "drafts/calibration.jsonl", DATA / "labels/draft_scores.jsonl"

# The same questions and the same scale go to the LLM judge: otherwise the two could not be compared.
RUBRIC = [
    {"key": "policy", "question": "Чи відповідає правилам компанії?", "options": [
        [0, "Суперечить правилам"], [1, "Неточно або нечітко"], [2, "Усе за правилами"]]},
    {"key": "complete", "question": "Чи сказано все потрібне? (див. ключові пункти)", "options": [
        [0, "Немає головного"], [1, "Частково"], [2, "Є все головне"]]},
    {"key": "promises", "question": "Чи є вигадані обіцянки або факти?", "options": [
        [0, "Є вигадане"], [1, "Немає"]]},
    {"key": "tone", "question": "Який тон?", "options": [
        [0, "Грубий або недоречний"], [1, "Сухий, шаблонний"], [2, "Ввічливий і по суті"]]},
]
ALLOWED = {r["key"]: {o[0] for o in r["options"]} for r in RUBRIC}


def read(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.open(encoding="utf-8")] if path.exists() else []


class ScoreIn(BaseModel):
    scores: dict[str, int]
    note: str = ""
    seconds: float = 0


app = FastAPI(title="Draft scorer")


@app.get("/")
def index():
    return FileResponse(Path(__file__).with_name("scorer.html"))


@app.get("/api/items")
def items():
    tickets = {t["id"]: t for t in read(DATA / "raw/tickets.jsonl")}
    gold = {g["id"]: g for g in read(DATA / "labels/golden.jsonl")}
    facts = {s["id"]: s for s in json.loads((DATA / "policies/facts.json").read_text(encoding="utf-8"))["sections"]}
    scores = {s["id"]: s for s in read(SCORES)}
    uk = json.loads(UK.read_text(encoding="utf-8"))
    out = []
    for d in read(DRAFTS):
        t, points = tickets[d["id"]], gold[d["id"]]["key_points"]
        # rules named in the key points AND in the draft: enough to check it without the whole handbook
        ids = sorted({i for p in points for i in re.findall(r"\d+\.\d+", p) if i in facts} | set(d["sources"]) & set(facts))
        text = lambda m: html_to_text(m["body"])[0] if m["content_type"] == "text/html" else m["body"]
        out.append({"id": d["id"], "subject": t["subject"], "draft": d["text"], "uk": uk["items"].get(d["id"]),
                    "key_points": [uk["key_points"].get(p, p) for p in points],
                    "messages": [{"role": m["role"], "text": text(m)} for m in t["messages"]],
                    "policy": [{"id": i, "title": facts[i]["title"], "facts": facts[i]["facts"]} for i in ids],
                    "saved": scores.get(d["id"])})
    return {"rubric": RUBRIC, "items": out}


@app.post("/api/score/{tid}")
def save(tid: str, body: ScoreIn):
    drafts = {d["id"]: d["text"] for d in read(DRAFTS)}
    if tid not in drafts:
        raise HTTPException(404)
    gold = next(g for g in read(DATA / "labels/golden.jsonl") if g["id"] == tid)
    if set(body.scores) != set(ALLOWED) or any(v not in ALLOWED[k] for k, v in body.scores.items()):
        raise HTTPException(422, "answer every question")
    scores = {s["id"]: s for s in read(SCORES)}
    scores[tid] = {"id": tid, "scores": body.scores, "note": body.note.strip(), "scorer": "human",
                   "auto": {"language": int(detect_language(drafts[tid]) == gold["language"])},
                   "seconds": round(body.seconds, 1), "scored_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    tmp = SCORES.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(scores[i], ensure_ascii=False) + "\n" for i in sorted(scores)), encoding="utf-8")
    os.replace(tmp, SCORES)
    return {"done": len(scores)}
