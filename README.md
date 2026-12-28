# zeigarnik

![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/zeigarnik/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/zeigarnik/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

`zeigarnik` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
High activation energy and frequent context switches cause stalled tasks, lost working-memory context, and abandoned prototypes. `zeigarnik` generates 2-minute inertia starters, decomposes Arrhenius activation barriers, scores Phoenix salvage candidates, captures working-memory scent trails, and externalizes open loops.

```
Stalled Task -> [2m Inertia Starter] -> [Arrhenius Catalyst] -> [Scent Trail + Open-Loop Offload]
```

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Run `zeigarnik` locally using the Python API, CLI, or stdio MCP server below.

### Python API (`examples/quickstart.py`)

```python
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

    phoenix = score_phoenix_salvage(
        [PhoenixCandidate(name="old-cache", reusability=8.0, strategic_fit=7.5, age_days=30.0)]
    )
    assert phoenix.candidate_count == 1

    trail = capture_scent_trail("src/engine.py", "parse_ast", "Add edge-case test for empty AST")
    assert trail.trail_digest

    offload = externalize_open_loops([OpenLoop(title="Reply to PR review", urgency=4)])
    assert offload.loop_count == 1
    print("zeigarnik quickstart passed:", starter.micro_action, trail.trail_digest[:8])


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
zeigarnik --help
```

Available subcommands: `inertia`, `catalyst`, `phoenix`, `scent-trail`, `offload`, `check-license`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "zeigarnik": {
      "command": "zeigarnik-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `generate_inertia_starter`, `decompose_activation_barrier`, `score_phoenix_salvage`, `capture_scent_trail`, `externalize_open_loops`.
- `models.py` — `InertiaStarter`, `CatalystResult`, `PhoenixCandidate`, `PhoenixReport`, `ScentTrail`, `OpenLoop`, `OffloadReport`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `zeigarnik` | Todoist | Things 3 | Sunsama | Celery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2-min inertia starter | Built-in (`engine.py`) | Manual | Manual | Guided ritual | N/A |
| Arrhenius barrier catalyst | Built-in | No | No | No | N/A |
| Phoenix salvage scoring | Built-in | No | No | No | N/A |
| Working-memory scent trail | SHA-digested | No | No | No | N/A |
| Open-loop offloading | Built-in | Inbox capture | GTD lists | Daily container | Task queue |
| Runtime dependencies | `0` (pure stdlib) | Cloud app | Apple app | Cloud app | Broker + worker |
| Stdio MCP server | Built-in (`zeigarnik-mcp`) | Plugin | None | None | None |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## When NOT to Use

Do not use `zeigarnik` as a distributed task queue (like Celery) or a long-term issue tracker.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
