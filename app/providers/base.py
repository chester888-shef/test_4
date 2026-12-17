from collections.abc import AsyncIterator, Awaitable, Callable
from dataclasses import dataclass, field
from typing import Literal, Protocol


@dataclass(frozen=True)
class Message:
    role: Literal["user", "assistant"]
    content: str


@dataclass(frozen=True)
class LLMRequest:
    messages: list[Message]
    system: str | None = None
    temperature: float = 0.0
    max_tokens: int = 1024
    operation: str = "unspecified"
    prompt_version: str | None = None
    response_schema: dict | None = None  # JSON Schema the reply must follow; None = free text
    request_id: str | None = None  # ties together all calls made for one ticket (logs only)
    cache_prefix: bool = False  # ask the provider to cache the system prompt (price/latency only, not the answer)


@dataclass(frozen=True)
class Usage:
    input_tokens: int | None  # ALL input tokens, cached ones included (adapters normalise to this)
    output_tokens: int | None
    cached_tokens: int | None = None  # None = provider did not report it (not the same as 0)
    cache_write_tokens: int | None = None  # tokens stored in the prompt cache by this call (Bedrock bills them)


@dataclass(frozen=True)
class LLMResponse:
    text: str
    usage: Usage
    provider: str
    model: str
    latency_ms: float
    raw: dict = field(default_factory=dict, repr=False)
    truncated: bool = False  # cut off (max_tokens, content filter): the model did not finish the answer
    # set by the call log: tells it later whether our checks accepted this answer ("valid" | "invalid")
    report_validation: Callable[[str], Awaitable[None]] | None = field(default=None, repr=False, compare=False)

    async def validated(self, ok: bool) -> None:
        if self.report_validation:
            await self.report_validation("valid" if ok else "invalid")


class LLMProvider(Protocol):
    name: str
    model: str

    async def generate(self, request: LLMRequest) -> LLMResponse: ...

    def stream(self, request: LLMRequest) -> AsyncIterator["str | LLMResponse"]:
        """Text pieces, then exactly one LLMResponse with the full text. A broken stream raises
        StreamInterruptedError; it never ends quietly with a shorter text."""
        ...



class ProviderError(Exception):
    retryable: bool = False


class RateLimitError(ProviderError):
    retryable = True

    def __init__(self, message: str, retry_after_s: float | None = None):
        super().__init__(message)
        self.retry_after_s = retry_after_s


class ProviderTimeoutError(ProviderError):
    retryable = True


class ProviderUnavailableError(ProviderError):
    retryable = True


class ContextOverflowError(ProviderError):
    retryable = False


class BadRequestError(ProviderError):
    retryable = False


class StreamInterruptedError(ProviderError):
    """The stream broke in the middle. Retrying means starting over: the partial text is not a valid answer."""
    retryable = True

    def __init__(self, message: str, partial_text: str = ""):
        super().__init__(message)
        self.partial_text = partial_text


class CircuitOpenError(ProviderError):
    """The call was not made: the circuit breaker considers this provider down. Try another one, not again."""
    retryable = False


class InvalidOutputError(ProviderError):
    """The provider refused the MODEL'S answer (e.g. Groq strict mode: the output did not match the schema). The request
    was fine, so this is handled like an invalid answer: ask the same model again, do not count it against the provider."""
    retryable = False
