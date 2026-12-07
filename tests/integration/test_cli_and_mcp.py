"""Integration tests for CLI subcommands and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from zeigarnik_phoenix_scent_ignite.cli import main as cli_main
from zeigarnik_phoenix_scent_ignite.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_end_to_end(tmp_path: Path) -> None:
    assert cli_main(["inertia", "--task", "Write tests", "--est-minutes", "20"]) == 0
    assert cli_main(["catalyst", "--task", "Build CLI", "--ea", "3.0"]) == 0
    assert cli_main(["scent-trail", "--file", "a.py", "--next-step", "Add test"]) == 0

    cands = tmp_path / "cands.json"
    cands.write_text(
        json.dumps([{"name": "exp-1", "reusability": 9.0, "strategic_fit": 8.0, "age_days": 30}]),
        encoding="utf-8",
    )
    assert cli_main(["phoenix", "--candidates-json", str(cands)]) == 0

    loops = tmp_path / "loops.json"
    loops.write_text(json.dumps([{"title": "Review PR", "urgency": 4}]), encoding="utf-8")
    assert cli_main(["offload", "--loops-json", str(loops)]) == 0
    assert cli_main(["check-license"]) == 0


def test_integration_mcp_stdio_session() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "generate_inertia_starter",
                "arguments": {"task": "Refactor auth", "est_minutes": 30},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "capture_scent_trail",
                "arguments": {
                    "file_path": "src/auth.py",
                    "symbol": "verify_jwt",
                    "next_step": "Check expiry",
                },
            },
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0

    lines = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert lines[1]["result"] == {}
    assert len(lines[2]["result"]["tools"]) >= 4
    assert lines[3]["result"]["structuredContent"]["duration_minutes"] == 2
    assert len(lines[4]["result"]["structuredContent"]["trail_digest"]) == 64
