"""Compare the candidate review sheet with the golden labels."""

from __future__ import annotations

import json
from pathlib import Path

SHEET = Path("datasets/labels/review_sheet.md")
GOLDEN = Path("datasets/labels/golden.jsonl")
FIELDS = ("order_id", "email", "product", "amount")
LABELS = ("category", "priority", "sentiment")


def parse_sheet(path: Path) -> list[dict[str, str | None]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = None
    rows = []
    for line in lines:
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            if cells and cells[0] == "ID":
                header = [c.lower() for c in cells]
            continue
        if all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        row = dict(zip(header, cells))
        for key, value in row.items():
            if value == "null":
                row[key] = None
        rows.append(row)
    if not rows:
        raise SystemExit("No rows found in review sheet")
    return rows


def load_golden(path: Path) -> dict[str, dict]:
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        rows[row["id"]] = row
    return rows


def norm_amount(value: str | None) -> str | None:
    if value is None:
        return None
    return value.replace(" ", "").replace("€", "")


def value(row: dict, field: str):
    if field in FIELDS:
        return row["fields"][field]
    return row[field]


def show(value: str | None) -> str:
    return "null" if value is None else value


def main() -> None:
    reviewer = parse_sheet(SHEET)
    golden = load_golden(GOLDEN)

    counts = {key: 0 for key in (*LABELS, *FIELDS)}
    counts["fields"] = 0
    disagreements = []

    for row in reviewer:
        ticket_id = row["id"]
        gold = golden[ticket_id]
        fields_match = True
        for label in LABELS:
            mine, theirs = row[label], value(gold, label)
            if mine == theirs:
                counts[label] += 1
            else:
                disagreements.append((ticket_id, label, mine, theirs))
        for field in FIELDS:
            mine, theirs = row[field], value(gold, field)
            if field == "amount":
                same = norm_amount(mine) == norm_amount(theirs)
            else:
                same = mine == theirs
            if same:
                counts[field] += 1
            else:
                fields_match = False
                disagreements.append((ticket_id, field, mine, theirs))
        if fields_match:
            counts["fields"] += 1

    total = len(reviewer)
    for key in (*LABELS, *FIELDS):
        print(f"{key}: {counts[key]}/{total}")
    print(f"fields (all four): {counts['fields']}/{total}")
    print("Disagreements:")
    if not disagreements:
        print("  none")
    for ticket_id, field, mine, theirs in disagreements:
        print(f"  {ticket_id}, {field}: reviewer={show(mine)}, golden={show(theirs)}")


if __name__ == "__main__":
    main()
