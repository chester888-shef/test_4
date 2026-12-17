import asyncio
import json

import pytest
from fastapi.testclient import TestClient

from app.config import Settings
from app.gate import Gate, Overloaded
from app.main import Routes, app, build_routes
from app.providers import parse_route
from app.providers.fake import FakeProvider
from app.providers.logging import MemorySink
from app.reliability import reliable

TICKET = {"subject": "Hi", "messages": [{"role": "customer", "body": "The board does not load since this morning, please help."}]}


async def test_gate_limits_active_and_waiting():
    gate = Gate(max_active=1, max_waiting=1, max_wait_s=1)
    await gate.enter()
    second = asyncio.create_task(gate.enter())
    await asyncio.sleep(0)
    with pytest.raises(Overloaded, match="queue_full"):
        await gate.enter()
    gate.leave()
    await second
    assert (gate.active, gate.waiting) == (1, 0)


async def test_waiting_has_an_end_and_the_place_is_not_lost():
    gate = Gate(max_active=1, max_waiting=5, max_wait_s=0.01)
    await gate.enter()
    with pytest.raises(Overloaded, match="waited_too_long"):
        await gate.enter()
    gate.leave()
    async with gate:
        assert gate.active == 1
    assert (gate.active, gate.waiting) == (0, 0)


def test_overload_is_a_503_with_retry_after_and_the_stream_frees_its_place():
    with TestClient(app) as client:
        app.state.routes = Routes([FakeProvider()], [FakeProvider()])
        for _ in range(3):  # more requests than places: each one must give its place back
            app.state.gate.max_active = 1
            assert client.post("/draft", json=TICKET).status_code == 200
        assert app.state.gate.active == 0
        app.state.gate = Gate(max_active=0, max_waiting=0, max_wait_s=0)
        for path in ("/triage", "/draft"):
            r = client.post(path, json=TICKET)
            assert r.status_code == 503 and r.headers["retry-after"] and r.json()["reason"] == "queue_full"


def test_deadline_covers_the_whole_request():
    with TestClient(app) as client:
        slow = FakeProvider(latency_s=5)
        app.state.routes, app.state.deadline_s = Routes([slow], [slow]), 0.05
        assert client.post("/triage", json=TICKET).status_code == 504
        r = client.post("/draft", json=TICKET)
        assert r.status_code == 200 and "deadline exceeded" in r.text and app.state.gate.active == 0


def test_routes_small_model_for_triage_stronger_for_drafts():
    s = Settings(_env_file=None, gemini_api_key="k", groq_api_key="k", triage_route="groq:openai/gpt-oss-20b, gemini",
                 draft_route="gemini:gemini-3.1-flash-lite,groq:openai/gpt-oss-20b")
    r = build_routes(s, MemorySink())
    assert [p.model for p in r.triage] == ["openai/gpt-oss-20b", "gemini-3.5-flash-lite"]
    assert [p.model for p in r.draft] == ["gemini-3.1-flash-lite", "openai/gpt-oss-20b"]
    assert r.triage[0] is r.draft[1]  # one model, one circuit breaker


def test_route_without_a_key_is_skipped_and_a_wrong_one_is_an_error():
    s = Settings(_env_file=None, gemini_api_key="k", groq_api_key="", triage_route="groq:openai/gpt-oss-20b,gemini")
    assert [p.name for p in build_routes(s, MemorySink()).triage] == ["gemini"]
    assert parse_route("") == []
    with pytest.raises(ValueError):
        parse_route("nobody:model")


def test_production_never_falls_back_to_a_free_api_by_itself():
    s = Settings(_env_file=None, gemini_api_key="k", groq_api_key="k", default_provider="self-hosted")
    assert [p.name for p in build_routes(s, MemorySink()).draft] == ["self-hosted"]
    route = "bedrock:eu.anthropic.claude-haiku-5-5,bedrock:eu.amazon.nova-2-lite-v1:0"
    assert parse_route(route)[1] == ("bedrock", "eu.amazon.nova-2-lite-v1:0")


def test_long_thread_is_cut_before_the_call(monkeypatch):
    from app.main import get_settings
    body = "The export of our board fails again and we lose time every day. " * 25
    thread = [{"role": "customer", "body": "My order is TL-424960. " + body}] + [
        {"role": "customer" if i % 2 else "agent", "body": f"Message {i}. {body}"} for i in range(60)]
    with TestClient(app) as client:
        monkeypatch.setattr(get_settings(), "context_window", 8_192)
        model = FakeProvider()
        app.state.routes = Routes([model], [model])
        assert client.post("/triage", json={"messages": thread}).status_code == 200
        sent = json.loads(model.calls[0].messages[0].content)["ticket"]
        assert "TL-424960" in sent and "Message 59" in sent and "Message 3." not in sent
        assert client.post("/triage", json={"messages": [{"body": "Слово за словом. " * 3000}]}).status_code == 413


def test_hanging_model_still_leaves_time_for_a_draft_from_the_fallback():
    """Same proportions as in production: one timeout is half of the deadline (30 s and 60 s), /draft makes two calls."""
    s = Settings(_env_file=None)
    scale = 0.5 / s.llm_timeout_s
    hanging, spare = FakeProvider("first", timeout_s=0.5), FakeProvider("spare")
    hanging.hanging = True
    spare.reply_draft = ("Hello, thank you for writing to us. A colleague will look at your case and reply to you here "
                         "soon. Tasklane Support")
    with TestClient(app) as client:
        route = [reliable(hanging), reliable(spare)]
        app.state.routes, app.state.deadline_s = Routes(route, route), s.request_deadline_s * scale
        for _ in range(6):
            assert "event: done" in client.post("/draft", json=TICKET).text
    assert len(hanging.calls) == 5  # one per ticket, then the circuit breaker stops asking
