"""Token budget: how the context window of ONE model is shared between the parts of a request.

    window = system + current message + reserved output  (fixed: never cut)
           + policy + history                             (flexible: a strategy makes them fit)

The numbers come from the model's own token counter (app/tokens.py), never from "characters / 4".
"""

import asyncio
import time
from collections.abc import Callable
from dataclasses import dataclass

from app.providers.base import ContextOverflowError


@dataclass(frozen=True)
class ModelLimits:
    name: str
    window: int               # input + output, tokens
    max_output: int
    tpm: int | None = None    # tokens per minute of the account (input + output), None = no limit worth planning for
    source: str = ""


# Measured 2026-12-16 from the providers' model APIs (Groq: also the rate-limit headers). See D-028.
LIMITS = {
    "gemini-3.5-flash-lite": ModelLimits("gemini-3.5-flash-lite", 1_048_576 + 65_536, 65_536, None,
                                         "Gemini models.get: input 1048576, output 65536"),
    "openai/gpt-oss-20b": ModelLimits("openai/gpt-oss-20b", 131_072, 65_536, 8_000,
                                      "Groq /models: context_window 131072; header x-ratelimit-limit-tokens 8000"),
    # Artificially small, to prove that the budget works when the context really is scarce.
    "small-8k": ModelLimits("small-8k", 8_192, 1_024, 8_000, "test configuration"),
}

SAFETY = 0.05  # counters are exact for known templates, but a new template or a tool schema adds tokens


@dataclass(frozen=True)
class Budget:
    model: str
    window: int
    output: int
    system: int
    current: int
    policy: int    # allowance, tokens
    history: int   # allowance, tokens
    reserve: int   # safety margin

    @property
    def total(self) -> int:
        return self.system + self.current + self.policy + self.history + self.output + self.reserve


def plan_budget(limits: ModelLimits, count: Callable[[str], int], system: str, current: str, policy_full: str,
                history_full: str, output: int = 800, policy_share: float = 0.5) -> Budget:
    """Fixed parts first. What is left goes to policy and history; whatever one of them does not need, the other gets.
    Raises ContextOverflowError BEFORE any call when even the fixed parts do not fit: such a request can only fail."""
    output = min(output, limits.max_output)
    reserve = int(limits.window * SAFETY)
    fixed = count(system) + count(current) + output + reserve
    free = limits.window - fixed
    if free < 0:
        raise ContextOverflowError(f"{limits.name}: the fixed parts need {fixed} tokens, the window is {limits.window}")
    need_policy, need_history = count(policy_full), count(history_full)
    policy = min(need_policy, max(int(free * policy_share), free - need_history))
    history = min(need_history, free - policy)
    return Budget(limits.name, limits.window, output, count(system), count(current), policy, history, reserve)


class TokenRateLimiter:
    """Client-side tokens-per-minute limit (token bucket). A request that fits the window can still be refused by the
    provider if the minute's tokens are gone, so we wait here instead of collecting a 429."""

    def __init__(self, tpm: int, clock: Callable[[], float] = time.monotonic, sleep=asyncio.sleep):
        self.tpm, self.clock, self.sleep = tpm, clock, sleep
        self.available, self.updated = float(tpm), clock()

    def _refill(self) -> None:
        now = self.clock()
        self.available = min(self.tpm, self.available + (now - self.updated) * self.tpm / 60)
        self.updated = now

    async def acquire(self, tokens: int) -> float:
        """Wait until `tokens` may be spent; returns the seconds waited."""
        if tokens > self.tpm:
            raise ContextOverflowError(f"one request of {tokens} tokens is above the per-minute limit of {self.tpm}")
        self._refill()
        waited = 0.0
        if self.available < tokens:
            waited = (tokens - self.available) * 60 / self.tpm
            await self.sleep(waited)
            self._refill()
        self.available -= tokens
        return waited
