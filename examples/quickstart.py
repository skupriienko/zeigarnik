"""Quickstart example for zeigarnik."""
from zeigarnik import (
    OpenLoop,
    PhoenixCandidate,
    capture_scent_trail,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
    score_phoenix_salvage,
)


def main() -> None:
    starter = generate_inertia_starter("Write migration validator", est_minutes=45)
    assert starter.duration_minutes <= 5

    cat = decompose_activation_barrier("Refactor parser", ea=10.0, catalyst_factor=0.4)
    assert cat.catalyzed_ea < cat.original_ea

    phoenix = score_phoenix_salvage([PhoenixCandidate(name="old-cache", reusability=8.0, strategic_fit=7.5, age_days=30.0)])
    assert phoenix.candidate_count == 1

    trail = capture_scent_trail("src/engine.py", "parse_ast", "Add edge-case test for empty AST")
    assert trail.trail_digest

    offload = externalize_open_loops([OpenLoop(title="Reply to PR review", urgency=4)])
    assert offload.loop_count == 1
    print("zeigarnik quickstart passed:", starter.micro_action, trail.trail_digest[:8])


if __name__ == "__main__":
    main()
