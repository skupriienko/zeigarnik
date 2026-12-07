"""Unit tests for Inertia, Catalyst, Phoenix, Scent Trail, and Cognitive Offload."""

from __future__ import annotations

from zeigarnik_phoenix_scent_ignite import (
    OpenLoop,
    PhoenixCandidate,
    capture_scent_trail,
    check_license,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
    score_phoenix_salvage,
)


def test_generate_inertia_starter() -> None:
    res = generate_inertia_starter("Write migration guide", est_minutes=45)
    assert res.duration_minutes == 2
    assert "Write migration guide" in res.micro_action


def test_decompose_activation_barrier() -> None:
    res = decompose_activation_barrier("Refactor parser", ea=4.0, temperature=1.0)
    assert res.catalyzed_ea < res.original_ea
    assert res.rate_multiplier > 1.0
    assert len(res.steps) == 3


def test_score_phoenix_salvage() -> None:
    rep = score_phoenix_salvage(
        [
            PhoenixCandidate("old-experiment", reusability=8.0, strategic_fit=7.0, age_days=90.0),
            PhoenixCandidate("dead-fork", reusability=1.0, strategic_fit=2.0, age_days=365.0),
        ]
    )
    assert rep.candidate_count == 2
    assert rep.salvageable_count == 1
    assert rep.ranked[0]["name"] == "old-experiment"


def test_capture_scent_trail_and_offload() -> None:
    trail = capture_scent_trail("src/engine.py", "parse_xml", "Add DOCTYPE guard")
    assert len(trail.trail_digest) == 64

    off = externalize_open_loops(
        [
            OpenLoop("Low prio", urgency=1),
            OpenLoop("Fix prod timeout", urgency=5, context_note="Line 42"),
        ]
    )
    assert off.loop_count == 2
    assert off.ordered_loops[0]["title"] == "Fix prod timeout"
    assert len(off.offload_digest) == 64


def test_license_guard_oss_mit() -> None:
    status = check_license()
    assert status.authorized is True
    assert status.tier == "oss-mit"
