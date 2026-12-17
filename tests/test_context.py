import pytest

from app.context import LIMITS, Budget, ModelLimits, TokenRateLimiter, fit_thread, limits_for, plan_budget
from app.providers.base import ContextOverflowError

words = lambda text: len(text.split())  # a counter that is easy to check by eye
LIM = ModelLimits("tiny", window=100, max_output=30)  # reserve = 5


def test_fixed_parts_first_then_the_rest_is_shared():
    b = plan_budget(LIM, words, system="s " * 10, current="c " * 5, policy_full="p " * 100, history_full="h " * 100,
                    output=30)
    assert (b.system, b.current, b.output, b.reserve) == (10, 5, 30, 5)
    assert b.policy + b.history == 50 and b.policy == 25 and b.total == 100


def test_what_one_part_does_not_need_goes_to_the_other():
    b = plan_budget(LIM, words, "s " * 10, "c " * 5, policy_full="p " * 100, history_full="h " * 8, output=30)
    assert (b.history, b.policy) == (8, 42)


def test_everything_fits_nothing_is_cut():
    b = plan_budget(LIM, words, "s", "c", "p " * 3, "h " * 4, output=10)
    assert (b.policy, b.history) == (3, 4)


def test_impossible_request_is_refused_before_any_call():
    with pytest.raises(ContextOverflowError, match="window is 100"):
        plan_budget(LIM, words, "s " * 60, "c " * 30, "", "", output=30)


def test_output_is_capped_by_the_model():
    assert plan_budget(LIM, words, "s", "c", "", "", output=500).output == 30


def test_real_limits_are_recorded_with_their_source():
    assert LIMITS["small-8k"].window == 8192 and all(m.source for m in LIMITS.values())


async def test_token_rate_limiter_waits_instead_of_getting_a_429():
    now, slept = [0.0], []

    async def sleep(s):
        slept.append(s)
        now[0] += s

    lim = TokenRateLimiter(6000, clock=lambda: now[0], sleep=sleep)
    assert await lim.acquire(4000) == 0           # 2000 left in this minute
    assert await lim.acquire(4000) == pytest.approx(20)  # 2000 more needed: 6000/min → 20 s
    now[0] += 60
    assert await lim.acquire(6000) == 0           # a full minute later the bucket is full again
    with pytest.raises(ContextOverflowError):
        await lim.acquire(7000)                   # can never fit into one minute


# ---------- the budget in the service ----------

THREAD = ["customer: My order is TL-424960."] + [f"agent: reply {i} " + "word " * 100 for i in range(40)] + ["customer: Any news?"]
small = ModelLimits("small", 2_000, 500)


def test_short_thread_is_not_touched_and_not_counted():
    def never(text):
        raise AssertionError("counted without need")
    assert fit_thread(THREAD[-1:], small, never, "system", "", 100) == THREAD[-1:]


def test_long_thread_keeps_the_newest_the_current_message_and_the_order_number():
    out = fit_thread(THREAD, small, words, "system", "", 500)
    assert out[0] == f"[{42 - len(out) + 1} earlier messages left out; order numbers in them: TL-424960]"
    assert out[-1] == THREAD[-1] and out[-2] == THREAD[-2]
    assert sum(map(words, out)) + 1 + 500 <= 2_000


def test_tokens_per_minute_limit_the_request_too():
    groq = ModelLimits("groq", 131_072, 500, tpm=2_000)
    assert fit_thread(THREAD, groq, words, "system", "", 500) == fit_thread(THREAD, small, words, "system", "", 500)


def test_policy_is_never_cut():
    with pytest.raises(ContextOverflowError):
        fit_thread(THREAD, small, words, "system", "rule " * 1_600, 100)


def test_window_setting_only_makes_it_smaller():
    assert limits_for("gemini-3.5-flash-lite", 8_192).window == 8_192
    assert limits_for("small-8k", 10**6).window == 8_192
    assert limits_for("never heard of it").window == 32_768
