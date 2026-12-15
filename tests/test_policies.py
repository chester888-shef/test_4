"""The generated handbook may only contain numbers from facts.json (grounding source of truth)."""

import json
from pathlib import Path

from scripts.generate_policies import SMALL_INDEXES, body_numbers, numbers

ROOT = Path("datasets/policies")


def test_handbook_is_complete_and_grounded():
    facts = json.loads((ROOT / "facts.json").read_text())
    allowed = numbers(" ".join(f for s in facts["sections"] for f in s["facts"])) | SMALL_INDEXES
    for s in facts["sections"]:
        text = (ROOT / "sections" / f"{s['id']}.md").read_text(encoding="utf-8")
        assert not body_numbers(text) - allowed, (s["id"], body_numbers(text) - allowed)
        assert numbers(" ".join(s["facts"])) <= body_numbers(text), s["id"]
    assert len((ROOT / "policies.md").read_text(encoding="utf-8").split()) >= 40000  # ~80 pages
