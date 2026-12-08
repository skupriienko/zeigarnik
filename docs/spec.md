# zeigarnik Technical Specification

**Package:** `zeigarnik` (`zeigarnik`) · **Version:** `0.1.1`

## Problem Statement

Context switching and high activation energy cause stalled tasks, forgotten working-memory state, and abandoned prototypes.

## Architecture & Modules

- `engine.py` — `generate_inertia_starter`, `decompose_activation_barrier`, `score_phoenix_salvage`, `capture_scent_trail`, `externalize_open_loops`.
- `models.py` — `InertiaStarter`, `CatalystResult`, `PhoenixCandidate`, `PhoenixReport`, `ScentTrail`, `OpenLoop`, `OffloadReport`.

## Invariants & Verification

- Catalyzed activation energy is strictly less than original `ea` for `catalyst_factor < 1.0`.
- Scent trails and open-loop offloads emit deterministic SHA-256 digests.
