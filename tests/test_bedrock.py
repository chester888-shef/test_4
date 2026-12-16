"""No AWS here: botocore's Stubber checks requests and replies against the real API model;
the emulator plays streaming and failures."""

import json
from pathlib import Path

import pytest
from botocore.stub import ANY, Stubber

from app.config import Settings
from app.providers import build_provider
from app.providers.base import (BadRequestError, ContextOverflowError, LLMRequest, LLMResponse, Message,
                                ProviderTimeoutError, ProviderUnavailableError, RateLimitError, StreamInterruptedError)
from app.providers.bedrock import BedrockProvider, make_client
from app.providers.bedrock_fake import FakeBedrockClient
from app.reliability import RetryingProvider
from app.triage import triage

MODEL = "eu.amazon.nova-2-lite-v1:0"
REQ = LLMRequest(messages=[Message("user", "hi")], system="You are a triage bot.", max_tokens=50)
SCHEMA = {"type": "object", "properties": {"category": {"type": "string", "enum": ["billing", "other"]}},
          "required": ["category"], "additionalProperties": False}


@pytest.fixture
def stubbed(monkeypatch):
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test")
    client = make_client("eu-central-1", 5)
    with Stubber(client) as stub:
        yield BedrockProvider(MODEL, client), stub


def converse_reply(content, usage=None, stop="end_turn"):
    return {"output": {"message": {"role": "assistant", "content": content}}, "stopReason": stop,
            "usage": usage or {"inputTokens": 10, "outputTokens": 5, "totalTokens": 15}, "metrics": {"latencyMs": 7}}


# ---------- Converse, checked by Stubber ----------

async def test_converse_sends_system_and_cache_point_and_sums_cached_tokens(stubbed):
    provider, stub = stubbed
    usage = {"inputTokens": 10, "outputTokens": 5, "totalTokens": 1015, "cacheReadInputTokens": 900,
             "cacheWriteInputTokens": 100}
    stub.add_response("converse", converse_reply([{"text": "hello"}], usage), {
        "modelId": MODEL, "messages": [{"role": "user", "content": [{"text": "hi"}]}],
        "system": [{"text": "You are a triage bot."}, {"cachePoint": {"type": "default"}}],
        "inferenceConfig": {"maxTokens": 50, "temperature": 0.0}})
    r = await provider.generate(LLMRequest(**{**REQ.__dict__, "cache_prefix": True}))
    assert r.text == "hello" and (r.usage.input_tokens, r.usage.output_tokens) == (1010, 5)
    assert (r.usage.cached_tokens, r.usage.cache_write_tokens) == (900, 100)


async def test_structured_output_is_a_forced_tool_call(stubbed):
    provider, stub = stubbed
    block = {"toolUse": {"toolUseId": "1", "name": "reply", "input": {"category": "billing"}}}
    stub.add_response("converse", converse_reply([block], stop="tool_use"), {
        "modelId": MODEL, "messages": ANY, "system": ANY, "inferenceConfig": ANY,
        "toolConfig": {"tools": [{"toolSpec": {"name": "reply", "description": ANY, "inputSchema": {"json": SCHEMA}}}],
                       "toolChoice": {"tool": {"name": "reply"}}}})
    r = await provider.generate(LLMRequest(**{**REQ.__dict__, "response_schema": SCHEMA}))
    assert json.loads(r.text) == {"category": "billing"} and r.usage.cached_tokens is None


async def test_claude_gets_no_thinking_and_no_temperature():
    client = FakeBedrockClient()
    await BedrockProvider("eu.anthropic.claude-haiku-5-5", client).generate(
        LLMRequest(**{**REQ.__dict__, "response_schema": SCHEMA}))
    sent = client.requests[0]
    assert sent["additionalModelRequestFields"] == {"thinking": {"type": "disabled"}}
    assert sent["inferenceConfig"] == {"maxTokens": 50} and sent["toolConfig"]["toolChoice"]


@pytest.mark.parametrize("code,message,error", [
    ("ThrottlingException", "Too many requests", RateLimitError),
    ("ValidationException", "Input is too long for requested model.", ContextOverflowError),
    ("ValidationException", "Malformed input request", BadRequestError),
    ("ServiceUnavailableException", "busy", ProviderUnavailableError),
    ("ModelTimeoutException", "slow", ProviderTimeoutError),
    ("AccessDeniedException", "no access to the model", BadRequestError),
])
async def test_aws_errors_become_our_errors(stubbed, code, message, error):
    provider, stub = stubbed
    stub.add_client_error("converse", code, message)
    with pytest.raises(error):
        await provider.generate(REQ)


# ---------- failure scenarios of the assignment, on the emulator ----------

class Sleeps(list):
    async def __call__(self, seconds):
        self.append(seconds)


async def test_throttling_is_retried_with_backoff():
    client, sleeps = FakeBedrockClient(faults=["throttle", "throttle", None]), Sleeps()
    r = await RetryingProvider(BedrockProvider(MODEL, client), sleep=sleeps).generate(REQ)
    assert r.text and len(client.requests) == 3
    assert len(sleeps) == 2 and 0 <= sleeps[0] <= 0.5 and 0 <= sleeps[1] <= 1.0


async def test_context_overflow_is_not_retried():
    client, sleeps = FakeBedrockClient(context_limit_tokens=100), Sleeps()
    with pytest.raises(ContextOverflowError):
        await RetryingProvider(BedrockProvider(MODEL, client), sleep=sleeps).generate(
            LLMRequest(messages=[Message("user", "x" * 1000)]))
    assert len(client.requests) == 1 and sleeps == []


async def test_timeout_is_retried():
    client = FakeBedrockClient(faults=["timeout", None])
    assert (await RetryingProvider(BedrockProvider(MODEL, client), sleep=Sleeps()).generate(REQ)).text
    with pytest.raises(ProviderTimeoutError):
        await BedrockProvider(MODEL, FakeBedrockClient(faults=["timeout"])).generate(REQ)


async def collect(provider):
    pieces, final = [], None
    async for item in provider.stream(REQ):
        if isinstance(item, LLMResponse):
            final = item
        else:
            pieces.append(item)
    return pieces, final


async def test_stream_gives_pieces_then_the_full_response():
    pieces, final = await collect(BedrockProvider(MODEL, FakeBedrockClient()))
    assert len(pieces) > 3 and "".join(pieces) == final.text and final.usage.output_tokens > 0


@pytest.mark.parametrize("fault", ["stream_break", "stream_silent_end", "stream_throttle"])
async def test_broken_stream_is_an_error_never_a_short_answer(fault):
    with pytest.raises(StreamInterruptedError) as e:
        await collect(BedrockProvider(MODEL, FakeBedrockClient(faults=[fault])))
    assert e.value.partial_text == "This is a sample" and e.value.retryable


# ---------- the emulator itself ----------

async def test_emulator_rejects_a_malformed_request():
    with pytest.raises(BadRequestError, match="maxTokens"):
        await BedrockProvider(MODEL, FakeBedrockClient()).generate(
            LLMRequest(messages=[Message("user", "x")], max_tokens="many"))


async def test_whole_pipeline_runs_on_bedrock_fake():
    provider = build_provider("bedrock-fake", Settings(_env_file=None))
    r = await triage("Refund", [{"role": "customer", "body": "Refund TL-123456, write to anna@example.com"}], [provider])
    assert r.status == "ok" and r.attempts[0].provider == "bedrock-fake"
    assert "anna@example.com" not in json.dumps(provider._client.requests)


# ---------- IAM policy ----------

def test_iam_policy_is_minimal_and_matches_the_configured_model():
    policy = json.loads(Path("infra/iam/bedrock-invoke.json").read_text())
    profiles, *models = policy["Statement"]
    allowed = {"bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"}
    assert all(set(s["Action"]) == allowed and s["Effect"] == "Allow" for s in policy["Statement"])
    assert "*" not in json.dumps(policy) and "global." not in json.dumps(policy)

    settings = Settings(_env_file=None)
    assert any(r.endswith(f"inference-profile/{settings.bedrock_model_id}") for r in profiles["Resource"])
    for statement in models:  # every model only through its own profile, in all six EU regions of that profile
        profile = statement["Condition"]["StringEquals"]["bedrock:InferenceProfileArn"]
        model = profile.split("inference-profile/eu.")[1]
        assert profile in profiles["Resource"] and len(statement["Resource"]) == 6
        assert all(r.endswith(f"::foundation-model/{model}") for r in statement["Resource"])


async def test_count_tokens_sends_the_converse_input(stubbed):
    provider, stub = stubbed
    stub.add_response("count_tokens", {"inputTokens": 42}, {"modelId": MODEL, "input": {"converse": {
        "messages": [{"role": "user", "content": [{"text": "hi"}]}], "system": [{"text": "You are a triage bot."}]}}})
    assert await provider.count_tokens(REQ) == 42
    assert await BedrockProvider(MODEL, FakeBedrockClient()).count_tokens(REQ) == len("You are a triage bot.hi") // 4
