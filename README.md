# zeigarnik-phoenix-scent-ignite

[![CI](https://github.com/skupriienko/zeigarnik-phoenix-scent-ignite/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/zeigarnik-phoenix-scent-ignite/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

Zero-dependency activation-energy and context-reload engine: inertia starters, barrier decomposers, salvage scoring, and scent trails.

## Why It Exists & Architecture

Resuming interrupted engineering work or decomposing high-friction tasks wastes significant cognitive bandwidth. `zeigarnik-phoenix-scent-ignite` generates micro-inertia starters, decomposes activation barriers, scores salvageable artifacts from stalled branches, captures context scent trails, and externalizes open loops.

### Module Layout

- `engine.py` — Inertia starter generator, activation-barrier decomposer, salvage scorer, scent-trail capturer, and open-loop offloader.
- `models.py` — Typed dataclasses (`InertiaStarter`, `CatalystResult`, `PhoenixReport`, `ScentTrail`, `OffloadReport`).
- `cli.py` & `mcp_server.py` — CLI (`inertia`, `catalyst`, `phoenix`, `scent-trail`, `offload`) and MCP server.

## Installation

```bash
pip install "git+https://github.com/skupriienko/zeigarnik-phoenix-scent-ignite.git"
```

## Quickstart

### CLI

```bash
zeigarnik-phoenix-scent-ignite inertia --task "Refactor auth middleware"
zeigarnik-phoenix-scent-ignite catalyst --task "Migrate database schema"
zeigarnik-phoenix-scent-ignite scent-trail --file src/auth.py --line 42 --next "Add test"
```

Available CLI subcommands: `inertia`, `catalyst`, `phoenix`, `scent-trail`, `offload`, `check-license`.

### Python API

```python
from zeigarnik_phoenix_scent_ignite.engine import generate_inertia_starter, capture_scent_trail

print(generate_inertia_starter("Refactor auth middleware"))
print(capture_scent_trail(file_path="src/auth.py", line=42, next_step="Add token expiry test"))
```

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "zeigarnik-phoenix-scent-ignite": {
      "command": "zeigarnik-phoenix-scent-ignite-mcp",
      "args": []
    }
  }
}
```

Exposed MCP tools: `generate_inertia_starter`, `decompose_activation_barrier`, `score_phoenix_salvage`, `capture_scent_trail`, `externalize_open_loops`.

All MCP tools communicate over newline-delimited JSON-RPC 2.0 on `stdio` with deterministic outputs and zero external network calls.

## Development & Verification

```bash
pytest -q
```

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
