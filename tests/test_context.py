import pytest

from app.context import LIMITS, Budget, ModelLimits, TokenRateLimiter, plan_budget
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
