"""Strategies that make a long thread fit into the history allowance of the token budget (app/context.py).
Each takes the messages oldest → newest (the current message is NOT among them: it is never cut) and returns the
text that goes into the prompt."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Msg:
    role: str   # customer | agent
    text: str


def render(messages: list[Msg]) -> str:
    return "\n\n".join(f"{m.role}: {m.text}" for m in messages)


def sliding_window(messages: list[Msg], allowance: int, count: Callable[[str], int]) -> list[Msg]:
    kept = []
    used = 0
    for m in reversed(messages):           
        cost = count(f"{m.role}: {m.text}")
        if used + cost > allowance:                             
            break                           
        kept.append(m)
        used += cost
    kept.reverse()                         
    return kept


SUMMARY_PROMPT_VERSION = "summary-v1"
SUMMARY_SYSTEM = """You keep a running summary of a customer-support conversation for the agent who takes it over. \
You get the summary so far and the next messages. Return the updated summary: at most {words} words, in English, \
plain sentences. Keep every number, order or invoice id, amount, date, product and promise word for word. Keep what \
the customer asked and what support already answered. Never add anything that is not in the messages."""


def dedup(messages: list[Msg], clean: Callable[[str], str]) -> list[Msg]:
    """Each reply quotes everything before it: keep only what is new in every message."""
    out = []
    for m in messages:
        text = clean(m.text)
        if text:
            out.append(Msg(m.role, text))
    return out


async def rolling_summary(messages: list[Msg], allowance: int, count: Callable[[str], int], summarize,
                          clean: Callable[[str], str], batch: int = 6) -> tuple[str, dict]:
    """1. remove quotes; if the thread fits now, done (no model call);
    2. otherwise keep the newest messages in half of the allowance and fold the older ones into a summary,
       `batch` messages at a time: each step updates the previous summary (that is what makes it rolling).
    `summarize(summary, messages_text, words)` is the model call; it returns the new summary."""
    messages = dedup(messages, clean)
    if count(render(messages)) <= allowance:
        return render(messages), {"summary_calls": 0, "kept": len(messages), "summarized": 0}
    recent = sliding_window(messages, allowance // 2, count)
    older = messages[:len(messages) - len(recent)]
    words = max(30, int(allowance / 2 / 1.6))  # ~1.6 tokens per English word, measured on our policy text
    summary, calls = "", 0
    for i in range(0, len(older), batch):
        summary = await summarize(summary, render(older[i:i + batch]), words)
        calls += 1
    text = f"Summary of the earlier conversation: {summary}\n\n{render(recent)}"
    return text, {"summary_calls": calls, "kept": len(recent), "summarized": len(older)}


# ---------- strategy 3: retrieval of the relevant pieces (history + policy) ----------

def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm = (sum(x * x for x in a) * sum(y * y for y in b)) ** 0.5
    return dot / norm if norm else 0.0


@dataclass(frozen=True)
class Chunk:
    source: str   # history | policy
    order: int    # position in the thread, or in the handbook
    title: str
    text: str


def handbook_chunks(markdown: str) -> list[Chunk]:
    """One chunk per ### subsection, prefixed with its section title so that it still makes sense alone."""
    chunks, section, sub, lines = [], "", "", []

    def flush():
        body = "\n".join(lines).strip()
        if body and section:
            chunks.append(Chunk("policy", len(chunks), f"{section} / {sub}" if sub else section, body))
        lines.clear()

    for line in markdown.splitlines():
        if line.startswith("## "):
            flush()
            section, sub = line[3:].strip(), ""
        elif line.startswith("### "):
            flush()
            sub = line[4:].strip()
        elif not line.startswith("# "):
            lines.append(line)
    flush()
    return chunks


def pick(query_vec: list[float], chunks: list[Chunk], vectors: list[list[float]], allowance: int,
         count: Callable[[str], int]) -> list[Chunk]:
    """The most similar chunks that fit, returned in their natural order (a thread stays readable)."""
    ranked = sorted(range(len(chunks)), key=lambda i: -cosine(query_vec, vectors[i]))
    chosen, used = [], 0
    for i in ranked:
        cost = count(f"{chunks[i].title}: {chunks[i].text}")
        if used + cost <= allowance:
            chosen.append(chunks[i])
            used += cost
    return sorted(chosen, key=lambda c: (c.source, c.order))
