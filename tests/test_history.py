from app.history import Msg, render, sliding_window

ten = lambda text: 10  # every message costs 10 tokens
M = [Msg("customer", f"m{i}") for i in range(1, 5)]


def test_sliding_keeps_the_newest_that_fit_in_normal_order():
    assert sliding_window(M, 25, ten) == M[2:]


def test_sliding_everything_fits():
    assert sliding_window(M, 1000, ten) == M


def test_sliding_nothing_fits():
    assert sliding_window(M, 5, ten) == []


def test_sliding_stops_at_the_first_message_that_does_not_fit():
    cost = {"customer: new": 10, "customer: long": 50, "customer: old": 5}.get
    msgs = [Msg("customer", "old"), Msg("customer", "long"), Msg("customer", "new")]
    assert sliding_window(msgs, 20, cost) == [Msg("customer", "new")]  # "old" would fit, but would leave a hole


def test_sliding_counts_the_role_too():
    seen = []
    sliding_window([Msg("agent", "hi")], 100, lambda t: seen.append(t) or 1)
    assert seen == ["agent: hi"]


def test_render():
    assert render(M[:2]) == "customer: m1\n\ncustomer: m2"


# ---------- strategies 2 and 3 (need your sliding_window for the summary case) ----------

import pytest  # noqa: E402

from app.history import Chunk, cosine, dedup, handbook_chunks, pick, rolling_summary  # noqa: E402

words = lambda text: len(text.split())
strip_quote = lambda text: "\n".join(l for l in text.splitlines() if not l.startswith(">")).strip()


def test_dedup_keeps_only_new_text():
    msgs = [Msg("customer", "hi"), Msg("agent", "hello\n> hi"), Msg("customer", "> only a quote")]
    assert dedup(msgs, strip_quote) == [Msg("customer", "hi"), Msg("agent", "hello")]


async def test_summary_is_not_called_when_dedup_is_enough():
    async def never(*a):
        raise AssertionError("no model call expected")
    text, info = await rolling_summary([Msg("customer", "a b\n> old old old")], 10, words, never, strip_quote)
    assert text == "customer: a b" and info["summary_calls"] == 0


async def test_summary_rolls_over_batches_and_keeps_the_newest_raw():
    calls = []

    async def summarize(prev, text, n):
        calls.append((prev, text))
        return f"S{len(calls)}"
    msgs = [Msg("customer", f"w{i} " * 5) for i in range(10)]   # 6 words each with the role
    text, info = await rolling_summary(msgs, 24, words, summarize, lambda t: t, batch=3)
    assert info["kept"] == 2 and info["summarized"] == 8 and info["summary_calls"] == 3
    assert [c[0] for c in calls] == ["", "S1", "S2"]             # each step starts from the previous summary
    assert text.startswith("Summary of the earlier conversation: S3") and "w9" in text and "w7" not in text


def test_handbook_chunks_carry_their_section_title():
    md = "# Book\n## 3.1 Refunds\nintro\n### Rule\nrefund in 7 days\n### Example\nsay this\n## 4.1 Cancel\ntext"
    chunks = handbook_chunks(md)
    assert [c.title for c in chunks] == ["3.1 Refunds", "3.1 Refunds / Rule", "3.1 Refunds / Example", "4.1 Cancel"]


def test_pick_takes_the_most_similar_that_fit_in_natural_order():
    chunks = [Chunk("policy", i, f"t{i}", "x " * 3) for i in range(4)]
    vectors = [[1, 0], [0, 1], [0.9, 0.1], [0.5, 0.5]]
    chosen = pick([1, 0], chunks, vectors, allowance=9, count=words)  # each chunk costs 4 words
    assert [c.order for c in chosen] == [0, 2]
    assert cosine([1, 0], [1, 0]) == pytest.approx(1)
