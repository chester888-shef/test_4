from scripts.cost_table import call_cost, first_cheaper, ticket_cost

P = {"input": 1.0, "output": 10.0, "cache_read": 0.1, "cache_write": 1.25}


def test_call_cost_by_hand():
    assert call_cost(P, 1_000_000, 100_000) == 1 + 1
    assert abs(call_cost(P, 1_000_000, 0, read=900_000, write=0) - (0.1 + 0.09)) < 1e-9


def test_cache_makes_only_drafts_cheaper():
    triage, draft = (600, 60, 1), (3600, 100, 1)
    plain, cached = ticket_cost(P, triage, draft, False), ticket_cost(P, triage, draft, True)
    assert plain["triage"] == cached["triage"] and cached["draft"] < plain["draft"]


def test_break_even_counts_more_servers_for_more_tickets():
    # one server: $300 a month for 1000 tickets a day = $0.01 a ticket. The API costs less per ticket: never
    assert first_cheaper(300, 1000, 0.009, 0) is None
    # the API costs $0.02 a ticket = $600 a month at 1000 a day: two servers are paid off at once
    assert first_cheaper(300, 1000, 0.02, 0) == 1000
