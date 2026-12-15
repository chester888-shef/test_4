import json

import pytest
from fastapi.testclient import TestClient

import scripts.scorer as scorer

FULL = {"policy": 2, "complete": 1, "promises": 1, "tone": 2}


@pytest.fixture
def client(tmp_path, monkeypatch):
    drafts = tmp_path / "calibration.jsonl"
    drafts.write_text(json.dumps({"id": "TKT-0005", "split": "dev", "config": "no-policy", "model": "m",
                                  "text": "Hello, thank you for your message, we will check it for you.", "sources": ["3.1"], "versions": 1}) + "\n")
    monkeypatch.setattr(scorer, "DRAFTS", drafts)
    monkeypatch.setattr(scorer, "SCORES", tmp_path / "scores.jsonl")
    return TestClient(scorer.app)


def test_page_is_blind_and_shows_the_rules(client):
    r = client.get("/api/items")
    item = r.json()["items"][0]
    assert "no-policy" not in r.text and "config" not in item and "split" not in item
    assert "3.1" in [s["id"] for s in item["policy"]] and item["key_points"] and item["saved"] is None


def test_scores_are_saved_as_human_and_incomplete_ones_refused(client):
    assert client.post("/api/score/TKT-0005", json={"scores": {"policy": 2}}).status_code == 422
    assert client.post("/api/score/TKT-0005", json={"scores": {**FULL, "tone": 9}}).status_code == 422
    assert client.post("/api/score/TKT-9999", json={"scores": FULL}).status_code == 404
    assert client.post("/api/score/TKT-0005", json={"scores": FULL}).json() == {"done": 1}
    saved = json.loads(scorer.SCORES.read_text())
    assert saved["scorer"] == "human" and saved["scores"] == FULL and saved["auto"] == {"language": 1}


def test_every_non_ukrainian_draft_and_every_key_point_has_a_translation():
    items = TestClient(scorer.app).get("/api/items").json()["items"]
    gold = {g["id"]: g["language"] for g in scorer.read(scorer.DATA / "labels/golden.jsonl")}
    assert len(items) == 30
    for i in items:
        assert (i["uk"] is not None) == (gold[i["id"]] != "uk"), i["id"]
        assert all(any("а" <= c <= "я" for c in p.lower()) for p in i["key_points"]), i["id"]
