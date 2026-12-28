# zeigarnik — Architecture

## 1. Architectural Overview

`zeigarnik` (`v0.1.2`) is a zero-runtime-dependency cognitive-momentum and context-reload toolkit built solely on Python 3.11+ standard library modules (`dependencies = []`). It targets task-initiation paralysis and context-switch amnesia through five deterministic functions in `src/zeigarnik/engine.py` backed by typed dataclasses in `src/zeigarnik/models.py`, a 6-subcommand CLI (`zeigarnik`), and a stdio JSON-RPC 2.0 MCP server (`zeigarnik-mcp`).

## 2. Processing Pipeline Diagram

```text
+-----------------------------------------------------------------------------+
|                        zeigarnik (Python 3.11+ stdlib)                      |
|                                                                             |
|  Stalled Task  |  Activation Barrier  |  Phoenix Candidates  |  Open Loops  |
|                                     |                                       |
|                                     v                                       |
|  [models.py]  Typed Dataclasses                                             |
|               (InertiaStarter, CatalystResult, PhoenixCandidate,            |
|                PhoenixReport, ScentTrail, OpenLoop, OffloadReport)          |
|                                     |                                       |
|         +---------------+-----------+-----------+---------------+           |
|         v               v                       v               v           |
|  generate_inertia_  decompose_          score_phoenix_   capture_scent_     |
|  starter()          activation_         salvage()        trail() &          |
|  (<=5m microstep)   barrier()           (reusability &   externalize_open_  |
|                     (catalyzed_ea)      strategic fit)   loops()            |
|         |               |                       |               |           |
|         +---------------+-----------+-----------+---------------+           |
|                                     v                                       |
|  [cli.py]  inertia | catalyst | phoenix | scent-trail |   [mcp_server.py]   |
|            offload | check-license                         stdio JSON-RPC   |
+-----------------------------------------------------------------------------+
```

## 3. Source Module Map (`src/zeigarnik/`)

| Module | Primary Responsibility | Key Contracts / Guarantees |
| :--- | :--- | :--- |
| `__init__.py` | Public SDK exports | Typed (`py.typed`), clean public API |
| `models.py` | `InertiaStarter`, `CatalystResult`, `PhoenixCandidate`, `PhoenixReport`, `ScentTrail`, `OpenLoop`, `OffloadReport` | JSON-serializable typed dataclasses |
| `engine.py` | `generate_inertia_starter`, `decompose_activation_barrier`, `score_phoenix_salvage`, `capture_scent_trail`, `externalize_open_loops` | Pure deterministic functions; zero side effects |
| `cli.py` | CLI entrypoint (`zeigarnik`) | `inertia`, `catalyst`, `phoenix`, `scent-trail`, `offload`, `check-license` |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`zeigarnik-mcp`) | Bounded stdio framing; no stdout log leakage |

## 4. Core Capabilities

1. **2-Minute Inertia Starter (`generate_inertia_starter`)**: Collapses intimidating tasks (e.g., 45-minute migration validators) into a concrete micro-action with `duration_minutes <= 5`.
2. **Arrhenius Barrier Catalyst (`decompose_activation_barrier`)**: Models task-initiation friction using `ea` and `catalyst_factor`, returning a reduced `catalyzed_ea < original_ea`.
3. **Phoenix Salvage Scorer (`score_phoenix_salvage`)**: Ranks abandoned prototypes using `reusability`, `strategic_fit`, and `age_days`.
4. **Working-Memory Scent Trail (`capture_scent_trail`)**: Captures `(file_path, symbol, next_step)` into a deterministic `trail_digest` for fast context reload after interruptions.
5. **Open-Loop Offloading (`externalize_open_loops`)**: Converts floating mental commitments (`OpenLoop(title, urgency)`) into a structured `OffloadReport`.

## 5. Core Design Invariants

1. **Zero Runtime Dependencies**: `pyproject.toml` declares `dependencies = []` — runs purely on Python 3.11+ stdlib.
2. **Strict Typing & Mutation Testing**: Configured with `mypy --strict` and `mutmut` targeting `src/zeigarnik`.
3. **Deterministic Digests**: `capture_scent_trail` always produces the same `trail_digest` for identical context tuples.
4. **Local-Only Privacy**: Personal open loops and project drafts never leave the local machine.

## 6. AIAG-VDA FMEA (Failure Mode and Effects Analysis)

| ID | Failure Mode | Potential Effect | S | O | D | RPN | Mitigation & Control |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| F1 | Empty task title passed to starter | Blank `micro_action` returned | 4 | 2 | 1 | 8 | Input validation in `generate_inertia_starter` |
| F2 | Invalid `catalyst_factor` outside `(0, 1]` | `catalyzed_ea` not lower than `original_ea` | 5 | 2 | 1 | 10 | Bounds check in `decompose_activation_barrier` |
| F3 | Empty `PhoenixCandidate` list | Zero-division or empty ranking crash | 4 | 2 | 1 | 8 | Safe empty `PhoenixReport` return |
| F4 | Missing `next_step` in scent trail | Weak resumption cue after switch | 5 | 3 | 2 | 30 | Typed required argument in `capture_scent_trail` |
| F5 | Mistaken for distributed task queue | Unreliable background execution | 7 | 1 | 2 | 14 | Explicit non-goal under `When NOT to Use` |
| F6 | Mistaken for long-term issue tracker | Lost team task history | 6 | 2 | 2 | 24 | Explicit non-goal: stateless utility only |

## 7. CLI & MCP Integration Surface

- **CLI**: `zeigarnik inertia`, `catalyst`, `phoenix`, `scent-trail`, `offload`, `check-license`.
- **MCP Server**: `zeigarnik-mcp` over stdio JSON-RPC 2.0 for coding and productivity agents.

## 8. Verification & Quality Gates

- **Test Suite**: `pytest -q`
- **Lint & Strict Typing**: `ruff check` (`E`, `F`, `I`, `UP`, `B`, `SIM`) and `mypy --strict`
- **Mutation Testing**: `mutmut` targeting `src/zeigarnik`
- **Runnable Example**: `python examples/quickstart.py`
- **Related Docs**: `docs/spec.md`, `docs/COMPETITIVE_RESEARCH.md`

## 9. Scope Boundaries

`zeigarnik` is **not** a distributed task queue (like Celery) and **not** a long-term issue tracker (like Jira or Linear).

## 10. Operational Notes

- Call `capture_scent_trail()` right before switching away from a deep debugging session so reloading context takes seconds instead of ~23 minutes.
- Run `python examples/quickstart.py` to verify all five engines end to end.

## 11. Glossary

- **Zeigarnik Effect**: Tendency for unfinished or interrupted tasks to occupy working memory more persistently than completed ones.
- **Open Loop**: Any uncaptured or unresolved commitment consuming prospective memory.
- **Scent Trail**: Minimal structured pointer (`file`, `symbol`, `next_step`) reducing context-switch resumption cost.

## 12. Related Specifications

- Technical specification: `docs/spec.md`
- Competitive comparison: `docs/COMPETITIVE_RESEARCH.md`
- License: `MIT` (`LICENSE`)

*Verified for `zeigarnik` `v0.1.2` (`MIT`).*

## 13. Example Quickstart Summary

- `generate_inertia_starter("Write migration validator", est_minutes=45)` returns `duration_minutes <= 5`.
- `decompose_activation_barrier("Refactor parser", ea=10.0, catalyst_factor=0.4)` returns `catalyzed_ea < original_ea`.
- `capture_scent_trail("src/engine.py", "parse_ast", "Add edge-case test for empty AST")` emits a deterministic `trail_digest`.
- `externalize_open_loops([OpenLoop(title="Reply to PR review", urgency=4)])` produces an urgency-structured `OffloadReport`.

*Run `python examples/quickstart.py` to verify locally.*
