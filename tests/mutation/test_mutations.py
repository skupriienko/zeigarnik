"""Mutation-killing tests for input validation and boundary checks."""

from __future__ import annotations

import pytest

from zeigarnik_phoenix_scent_ignite import (
    OpenLoop,
    capture_scent_trail,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
)


def test_mutation_empty_task_rejected() -> None:
    with pytest.raises(ValueError):
        generate_inertia_starter("   ")
    with pytest.raises(ValueError):
        decompose_activation_barrier("   ", ea=2.0)


def test_mutation_invalid_ea_or_temperature_rejected() -> None:
    with pytest.raises(ValueError):
        decompose_activation_barrier("Task", ea=-1.0)
    with pytest.raises(ValueError):
        decompose_activation_barrier("Task", ea=2.0, temperature=0.0)


def test_mutation_scent_trail_requires_file_and_next_step() -> None:
    with pytest.raises(ValueError):
        capture_scent_trail("", "sym", "next")
    with pytest.raises(ValueError):
        capture_scent_trail("a.py", "sym", "")


def test_mutation_offload_clamps_urgency_and_skips_blank_titles() -> None:
    rep = externalize_open_loops([OpenLoop("", urgency=5), OpenLoop("Real", urgency=99)])
    assert rep.loop_count == 1
    assert rep.ordered_loops[0]["urgency"] == 5
