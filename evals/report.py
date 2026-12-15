"""Render one evaluation as Markdown and as a self-contained HTML page (same sections, same numbers)."""

import html

from evals.score import CATEGORIES


def _f(x) -> str:
    return "—" if x is None else f"{x:.3f}" if isinstance(x, float) else str(x)


def sections(meta: dict, m: dict, verdict: dict) -> list[tuple[str, list[str], tuple[list[str], list[list[str]]] | None]]:
    """(title, paragraphs, table) blocks shared by both formats."""
    run, cat = m["run"], m["labels"]["category"]
    caveat = {"dev": "Dev split: the prompt was tuned on these tickets, so the numbers are optimistic.",
              "test": "Test split: held out, prompts are never tuned on it."}[meta["split"]]
    gate_line = {None: "Regression gate: not applied (no baseline for this split and model).",
                 True: f"Regression gate: PASSED (baseline {_f(verdict['baseline'])}, now {_f(cat['macro_f1'])}, "
                       f"allowed drop {verdict['max_drop']}).",
                 False: f"Regression gate: FAILED (baseline {_f(verdict['baseline'])}, now {_f(cat['macro_f1'])}, "
                        f"allowed drop {verdict['max_drop']})."}[verdict["passed"]]
    return [
        (f"Triage evaluation: {meta['model']}, {meta['split']}",
         [f"{m['n']} tickets, prompt {meta['prompt_version']}. {caveat}", gate_line], None),
        ("Labels", [], (["label", "accuracy", "macro-F1"],
                        [[k, _f(v["accuracy"]), _f(v["macro_f1"])] for k, v in m["labels"].items()])),
        ("Category, F1 per class", [], (["class", "F1", "tickets"],
                                        [[c, _f(v["f1"]), str(v["n"])] for c, v in cat["per_class"].items()])),
        ("Confusion matrix", ["Rows: correct category. Columns: what the model said."],
         (["correct \\ model"] + CATEGORIES,
          [[g] + [str(m["confusion"][g][p] or "·") for p in CATEGORIES] for g in CATEGORIES])),
        ("Extracted fields", [f"Tickets with all four fields right: {_f(m['tickets_with_every_field_right'])}. "
                              "Exact match also counts a correctly empty field; F1 looks only at real values."],
         (["field", "exact match", "F1", "right", "wrong or invented", "missed or wrong"],
          [[k, _f(v["exact_match"]), _f(v["f1"]), str(v["tp"]), str(v["fp"]), str(v["fn"])] for k, v in m["fields"].items()])),
        ("Category accuracy by slice", ["Small slices: one ticket moves the number a lot."],
         (["slice", "right", "tickets"], [[k, str(v["right"]), str(v["n"])] for k, v in m["slices"].items()])),
        ("Run", ["Tokens and latency are measured, at the moment each answer was first received. Latency includes the "
                 "network and a free-tier API; it is not a production estimate."],
         (["measure", "value"], [[k.replace("_", " "), f"{v:.0f}" if isinstance(v, float) else str(v)] for k, v in run.items()])),
        ("Every error", [], (["ticket", "what", "correct", "model said"],
                             [[e["id"], e["what"], str(e["gold"]), str(e["pred"])] for e in m["errors"]])),
    ]


def to_markdown(blocks, raw_path: str) -> str:
    out = []
    for i, (title, paras, table) in enumerate(blocks):
        out += [("# " if i == 0 else "## ") + title, ""] + [x for p in paras for x in (p, "")]
        if table:
            esc = lambda c: c.replace("|", "\\|")
            out += ["| " + " | ".join(map(esc, table[0])) + " |", "|" + "---|" * len(table[0])]
            out += ["| " + " | ".join(map(esc, row)) + " |" for row in table[1]] + [""]
    return "\n".join(out + [f"Raw data: `{raw_path}`", ""])


CSS = """:root{color-scheme:light dark}body{font:16px/1.5 system-ui,sans-serif;max-width:62rem;margin:2rem auto;padding:0 1rem}
.scroll{overflow-x:auto}table{border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:.3rem .7rem;border-bottom:1px solid color-mix(in srgb,currentColor 20%,transparent);text-align:left}"""


def to_html(blocks, raw_path: str) -> str:
    e = html.escape
    out = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' "
           f"content='width=device-width'><title>{e(blocks[0][0])}</title><style>{CSS}</style></head><body>"]
    for i, (title, paras, table) in enumerate(blocks):
        tag = "h1" if i == 0 else "h2"
        out.append(f"<{tag}>{e(title)}</{tag}>" + "".join(f"<p>{e(p)}</p>" for p in paras))
        if table:
            out.append("<div class='scroll'><table><tr>" + "".join(f"<th>{e(c)}</th>" for c in table[0]) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>" for row in table[1])
                       + "</table></div>")
    return "\n".join(out + [f"<p>Raw data: <code>{e(raw_path)}</code></p></body></html>\n"])
