from scripts.cost_table import api_tco, call_cost, first_cheaper, server_tco, ticket_cost

P = {"input": 1.0, "output": 10.0, "cache_read": 0.1, "cache_write": 1.25}


def test_call_cost_by_hand():
    assert call_cost(P, 1_000_000, 100_000) == 1 + 1
    assert abs(call_cost(P, 1_000_000, 0, read=900_000, write=0) - (0.1 + 0.09)) < 1e-9


def test_cache_makes_only_drafts_cheaper():
    triage, draft = (600, 60, 1), (3600, 100, 1)
    plain, cached = ticket_cost(P, triage, draft, False), ticket_cost(P, triage, draft, True)
    assert plain["triage"] == cached["triage"] and cached["draft"] < plain["draft"]


def test_break_even_counts_more_servers_for_more_tickets():
    assert first_cheaper(300, 1000, 0.009, 0) is None
    assert first_cheaper(300, 1000, 0.02, 0) == 1000


def test_token_scale_moves_cost_both_ways():
    triage, draft = (600, 60, 1), (3600, 100, 1)
    base = ticket_cost(P, triage, draft, False)["total"]
    assert ticket_cost(P, triage, draft, False, token_scale=1.2)["total"] > base
    assert ticket_cost(P, triage, draft, False, token_scale=0.8)["total"] < base


def test_cache_coverage_interpolates_between_no_cache_and_full_cache():
    triage, draft = (600, 60, 1), (3600, 100, 1)
    no = api_tco(P, triage, draft, True, volume=3000, share=0.05, cache_coverage=0)
    half = api_tco(P, triage, draft, True, volume=3000, share=0.05, cache_coverage=0.5)
    full = api_tco(P, triage, draft, True, volume=3000, share=0.05, cache_coverage=1)
    assert full < half < no


def test_server_tco_counts_more_servers_above_one_server_capacity():
    ec2 = {"instances": {"gpu": {"on_demand": 2.0}}}
    two = server_tco(ec2, "gpu", "on_demand", 1000, 1000, 0)
    three = server_tco(ec2, "gpu", "on_demand", 1000, 3000, 0)
    assert two["instances"] == 2 and three["instances"] == 3
    assert three["gpu_per_month_usd"] == 1.5 * two["gpu_per_month_usd"]
