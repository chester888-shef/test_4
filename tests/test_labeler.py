"""Labeling tool API: queue composition, blind fields, audit of pre-fill changes, atomic persistence."""

import pytest
from fastapi.testclient import TestClient

import scripts.labeler as lab


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(lab, "LABELS", tmp_path / "golden.jsonl")
    monkeypatch.setattr(lab, "QUEUE", tmp_path / "queue.json")
    return TestClient(lab.app)


def test_queue_first_100_contains_key_points_and_both_splits(client):
    q = client.get("/api/queue").json()
    assert len(q) == len(lab.TICKETS) and len({x["id"] for x in q}) == len(q)
    first = q[:lab.TARGET_LABELED]
    assert sum(x["needs_key_points"] for x in q) == 30
    assert sum(x["needs_key_points"] for x in first) == 30
    splits = {x["split"] for x in first}
    assert splits == {"dev", "test"}


def test_prefill_has_no_category_or_priority(client):
    tid = client.get("/api/queue").json()[0]["id"]
    pf = client.get(f"/api/ticket/{tid}").json()["prefill"]
    assert set(pf) == {"language", "fields"}  # blind: no category/priority/sentiment hints


def test_save_records_changed_prefill_fields(client):
    tid = next(i for i, m in lab.METAS.items() if m["fields_intent"]["order_id"])
    pf = client.get(f"/api/ticket/{tid}").json()["prefill"]
    fields = dict(pf["fields"], order_id="TL-000000")
    r = client.post(f"/api/label/{tid}", json={"category": "billing", "priority": "P2", "sentiment": "neutral",
                                               "language": pf["language"], "fields": fields, "seconds_spent": 12})
    assert r.status_code == 200
    saved = lab.read_labels()[tid]
    assert saved["audit"]["changed_from_prefill"] == ["order_id"]
    assert saved["audit"]["labeler"] == "human" and saved["split"] in ("dev", "test")


def test_invalid_category_rejected(client):
    tid = client.get("/api/queue").json()[0]["id"]
    r = client.post(f"/api/label/{tid}", json={"category": "spam", "priority": "P2", "sentiment": "neutral",
                                               "language": "en", "fields": {}})
    assert r.status_code == 422
