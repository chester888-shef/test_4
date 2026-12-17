"""Token budget: how the context window of ONE model is shared between the parts of a request.

    window = system + current message + reserved output  (fixed: never cut)
           + policy + history                             (flexible: a strategy makes them fit)

The numbers come from the model's own token counter (app/tokens.py), never from "characters / 4".
"""

import asyncio
import re
import time
from collections.abc import Callable
from dataclasses import dataclass, replace

from app.history import Msg, sliding_window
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
    "gemini-3.1-flash-lite": ModelLimits("gemini-3.1-flash-lite", 1_048_576 + 65_536, 65_536, None,
                                         "Gemini models.get, 2026-12-17"),
    "qwen/qwen3.8-27b": ModelLimits("qwen/qwen3.8-27b", 131_072, 16_384, 8_000, "Groq /models and headers, 2026-12-17"),
    "eu.amazon.nova-2-lite-v1:0": ModelLimits("eu.amazon.nova-2-lite-v1:0", 1_000_000, 64_000, None,
                                              "public: model card, docs/BEDROCK.md; output: our cautious value"),
    "eu.anthropic.claude-haiku-5-5": ModelLimits("eu.anthropic.claude-haiku-5-5", 1_000_000, 64_000, None,
                                                 "public: model card, docs/BEDROCK.md; output: our cautious value"),
    "gpt-oss-20b": ModelLimits("gpt-oss-20b", 16_384, 8_192, None, "infra/self-hosted: --max-model-len=16384"),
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


def limits_for(model: str, window: int = 0) -> ModelLimits:
    """An unknown model gets a small window: cutting a thread too early is better than a refused request.
    `window` (setting CONTEXT_WINDOW) makes the window smaller, for tests or to save money."""
    known = LIMITS.get(model) or ModelLimits(model, 32_768, 4_096, None, "unknown model, careful default")
    return replace(known, window=min(known.window, window)) if window else known


def fit_thread(lines: list[str], limits: ModelLimits, count: Callable[[str], int], system: str, policy: str,
               output: int) -> list[str]:
    """Cleaned messages ("customer: ...", oldest first) → the newest ones that fit. The current message is never cut.
    Order numbers from the dropped messages are kept in a note: losing them was the known weakness of a sliding window."""
    window = min(limits.window, limits.tpm or limits.window)  # more than a minute's tokens can only be refused
    if sum(len(t.encode()) for t in (system, policy, *lines)) + output <= window * (1 - SAFETY):
        return lines  # a token is at least one byte, so it surely fits: nothing to count
    *older, current = lines
    note_room = 60
    budget = plan_budget(replace(limits, window=window), count, system, current, policy, "\n\n".join(older), output)
    if budget.policy < count(policy):  # the policy is never cut: a draft without a rule would be worse than no draft
        raise ContextOverflowError(f"{limits.name}: the policy does not fit next to the current message")
    if count("\n\n".join(older)) <= budget.history:
        return lines
    messages = [Msg(*line.split(": ", 1)) for line in older]
    kept = sliding_window(messages, max(0, budget.history - note_room), count)
    dropped = messages[:len(messages) - len(kept)]
    orders = list(dict.fromkeys(re.findall(r"TL-\d{6}", " ".join(m.text for m in dropped))))[-5:]
    note = f"[{len(dropped)} earlier messages left out" + (f"; order numbers in them: {', '.join(orders)}" if orders else "") + "]"
    return [note, *(f"{m.role}: {m.text}" for m in kept), current]
