"""Property-based invariant tests for Arrhenius rate, Phoenix decay, and Offload."""

from __future__ import annotations

from zeigarnik_phoenix_scent_ignite import (
    OpenLoop,
    PhoenixCandidate,
    decompose_activation_barrier,
    externalize_open_loops,
    score_phoenix_salvage,
)


def test_property_catalyst_always_accelerates_positive_ea() -> None:
    for ea in (0.5, 2.0, 5.0, 10.0):
        res = decompose_activation_barrier("Task", ea=ea, temperature=1.0)
        assert res.rate_multiplier > 1.0
        assert res.catalyzed_ea < res.original_ea


def test_property_phoenix_score_decreases_with_age() -> None:
    fresh = score_phoenix_salvage([PhoenixCandidate("a", 8.0, 8.0, age_days=10.0)])
    stale = score_phoenix_salvage([PhoenixCandidate("a", 8.0, 8.0, age_days=300.0)])
    assert fresh.ranked[0]["salvage_score"] > stale.ranked[0]["salvage_score"]


def test_property_offload_sorted_descending_by_urgency() -> None:
    loops = [OpenLoop(f"Task-{u}", urgency=u) for u in (1, 5, 3, 2, 4)]
    rep = externalize_open_loops(loops)
    urgencies = [item["urgency"] for item in rep.ordered_loops]
    assert urgencies == [5, 4, 3, 2, 1]
