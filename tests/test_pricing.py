import pytest

from app.pricing import cost_usd, price_of
from app.providers.base import LLMRequest, LLMResponse, Message, Usage
from app.providers.logging import LoggingProvider, MemorySink
from app.structured import generate_structured
from pydantic import BaseModel

MILLION = 1_000_000


def test_cost_takes_cached_and_written_tokens_apart():
    haiku = "eu.anthropic.claude-haiku-5-5"
    assert cost_usd(haiku, Usage(MILLION, 0)) == pytest.approx(0.11)
    assert cost_usd(haiku, Usage(MILLION, 0, cached_tokens=MILLION)) == pytest.approx(0.011)
    assert cost_usd(haiku, Usage(MILLION, MILLION, 0, cache_write_tokens=MILLION)) == pytest.approx(0.1375 + 0.55)


def test_model_ids_find_their_price_and_unknown_ones_do_not():
    assert price_of("eu.amazon.nova-2-lite-v1:0")["input"] == 0.429
    assert price_of("gemini-3.5-flash-lite")["output"] == 2.5
    assert price_of("openai/gpt-oss-20b") is None and cost_usd("openai/gpt-oss-20b", Usage(10, 10)) is None
    assert cost_usd("gemini-3.5-flash-lite", Usage(None, 5)) is None  # unknown tokens are not zero tokens


class Answer(BaseModel):
    n: int


class Model:
    name, model = "gemini", "gemini-3.5-flash-lite"

    def __init__(self, *texts):
        self.texts = list(texts)

    async def generate(self, request):
        return LLMResponse(self.texts.pop(0), Usage(1000, 100), self.name, self.model, 5.0)


async def test_every_call_gets_its_cost_and_the_result_of_the_check():
    sink = MemorySink()
    r = await generate_structured([LoggingProvider(Model("{}", '{"n": 1}'), sink)], LLMRequest([Message("user", "x")]), Answer)
    assert r.value.n == 1
    assert [c.validation_status for c in sink.records] == ["invalid", "valid"]
    assert sink.records[0].cost_usd == pytest.approx((1000 * 0.30 + 100 * 2.50) / 1e6)


async def test_a_broken_log_does_not_take_the_answer_away():
    class Broken:
        async def write(self, *args):
            raise ConnectionError("database is down")

        set_validation = write

    r = await generate_structured([LoggingProvider(Model('{"n": 1}'), Broken())], LLMRequest([Message("user", "x")]), Answer)
    assert r.value.n == 1
