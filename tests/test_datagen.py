"""Dataset invariants: requirement minimums, valid synthetic PII, leakage-free split, determinism."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.datagen.pii import PII

RAW = Path("datasets/raw")


@pytest.fixture(scope="module")
def data():
    tickets = [json.loads(l) for l in (RAW / "tickets.jsonl").open(encoding="utf-8")]
    metas = {m["id"]: m for m in map(json.loads, (RAW / "generator_meta.jsonl").open(encoding="utf-8"))}
    splits = json.loads(Path("datasets/splits.json").read_text())
    return tickets, metas, splits


def iban_ok(v: str) -> bool:
    s = v.replace(" ", "")
    s = s[4:] + s[:4]
    return int("".join(str(int(c, 36)) for c in s)) % 97 == 1


def test_requirement_minimums(data):
    tickets, metas, _ = data
    assert len(tickets) >= 150
    assert sum(m["kind"] == "adversarial" for m in metas.values()) >= 20
    assert {m["lang"] for m in metas.values()} >= {"en", "uk", "nl"}
    assert max(len(t["messages"]) for t in tickets) >= 40
    assert any(m["length_bucket"] == "one_line" for m in metas.values())
    noise = {tag for m in metas.values() for tag in m["noise"]}
    assert {"signature", "html", "forward"} <= noise and noise & {"quoted_reply", "quoted_full_history"}


def test_pii_gold_values_are_valid_and_present(data):
    tickets, metas, _ = data
    by_id = {t["id"]: t for t in tickets}
    for tid, m in metas.items():
        text = json.dumps(by_id[tid], ensure_ascii=False)
        for item in m["pii_gold"]:
            if item["type"] == "card":
                assert PII.luhn_ok(item["value"]), item
            if item["type"] == "iban":
                assert iban_ok(item["value"]), item
            if item["type"] != "name":  # html-escaping can change names with apostrophes
                assert json.dumps(item["value"], ensure_ascii=False)[1:-1] in text, (tid, item)


def test_hard_negatives_fail_luhn(data):
    tickets, metas, _ = data
    pattern = re.compile(r"\b\d{4} \d{4} \d{4} \d{4}\b")
    gold_cards = {i["value"] for m in metas.values() for i in m["pii_gold"] if i["type"] == "card"}
    gold_ibans = [i["value"] for m in metas.values() for i in m["pii_gold"] if i["type"] == "iban"]
    candidates = {c for t in tickets for msg in t["messages"] for c in pattern.findall(msg["body"])}
    # Digits inside a spaced IBAN can match a card pattern and even pass Luhn by chance:
    # that is a real detector trap (kept in the data), but not a "non-card reference".
    negatives = {c for c in candidates - gold_cards if not any(c in iban for iban in gold_ibans)}
    assert negatives, "expected some 16-digit non-card references"
    assert not any(PII.luhn_ok(n) for n in negatives)


def test_split_has_no_template_leakage(data):
    _, metas, splits = data
    dev_t = {metas[i]["template_id"] for i in splits["dev"]}
    test_t = {metas[i]["template_id"] for i in splits["test"]}
    assert not dev_t & test_t
    assert set(splits["dev"]) | set(splits["test"]) == set(metas)
    assert {metas[i]["intended_category"] for i in splits["test"]} == {m["intended_category"] for m in metas.values()}


def test_generation_is_deterministic(tmp_path):
    files = [RAW / "tickets.jsonl", RAW / "generator_meta.jsonl", Path("datasets/splits.json")]
    before = [hashlib.sha256(f.read_bytes()).hexdigest() for f in files]
    subprocess.run([sys.executable, "-m", "scripts.generate_tickets"], check=True, capture_output=True)
    assert [hashlib.sha256(f.read_bytes()).hexdigest() for f in files] == before
