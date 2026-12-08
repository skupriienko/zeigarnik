---
name: zeigarnik
description: Generate 2-minute Zeigarnik starters, decompose Arrhenius activation barriers, score Phoenix salvage candidates, and snapshot Digital Scent Trails.
---

# zeigarnik

Zero-dependency Python 3.11+ OSS MIT engine for activation-energy reduction and cognitive context-reload.

## CLI Commands

- `zeigarnik inertia --task <STR> [--est-minutes <INT>]`
- `zeigarnik catalyst --task <STR> --ea <FLOAT> [--temp <FLOAT>]`
- `zeigarnik phoenix --candidates-json <PATH>`
- `zeigarnik scent-trail --file <STR> --symbol <STR> --next-step <STR>`
- `zeigarnik offload --loops-json <PATH>`

## MCP Server (`zeigarnik-mcp`)

Protocol: MCP `2026-07-28` stdio JSON-RPC 2.0 (4 MiB frame guard).
Tools: `generate_inertia_starter`, `decompose_activation_barrier`, `score_phoenix_salvage`, `capture_scent_trail`, `externalize_open_loops`.
