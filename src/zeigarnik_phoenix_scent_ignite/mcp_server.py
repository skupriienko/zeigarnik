"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for zeigarnik-phoenix-scent-ignite."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from . import __version__
from .engine import (
    capture_scent_trail,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
    score_phoenix_salvage,
)
from .models import OpenLoop, PhoenixCandidate

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_FRAME_BYTES = 4 * 1024 * 1024  # 4 MiB guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "generate_inertia_starter",
        "description": "Generate a 2-minute frictionless Zeigarnik micro-action starter.",
        "inputSchema": {
            "type": "object",
            "properties": {"task": {"type": "string"}, "est_minutes": {"type": "integer"}},
            "required": ["task"],
        },
    },
    {
        "name": "decompose_activation_barrier",
        "description": "Model Arrhenius activation barrier Ea and decompose into micro-steps.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "task": {"type": "string"},
                "ea": {"type": "number"},
                "temperature": {"type": "number"},
            },
            "required": ["task", "ea"],
        },
    },
    {
        "name": "score_phoenix_salvage",
        "description": "Score abandoned ideas and stashed branches for salvageability.",
        "inputSchema": {
            "type": "object",
            "properties": {"candidates": {"type": "array", "items": {"type": "object"}}},
            "required": ["candidates"],
        },
    },
    {
        "name": "capture_scent_trail",
        "description": "Capture working-memory breadcrumb with SHA-256 digest.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string"},
                "symbol": {"type": "string"},
                "next_step": {"type": "string"},
            },
            "required": ["file_path", "next_step"],
        },
    },
    {
        "name": "externalize_open_loops",
        "description": "Externalize shutdown open loops into a prioritized handoff ledger.",
        "inputSchema": {
            "type": "object",
            "properties": {"loops": {"type": "array", "items": {"type": "object"}}},
            "required": ["loops"],
        },
    },
]


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "generate_inertia_starter":
        return generate_inertia_starter(
            task=str(args["task"]),
            est_minutes=int(args.get("est_minutes", 30)),
        ).to_dict()

    if name == "decompose_activation_barrier":
        return decompose_activation_barrier(
            task=str(args["task"]),
            ea=float(args["ea"]),
            temperature=float(args.get("temperature", 1.0)),
        ).to_dict()

    if name == "score_phoenix_salvage":
        raw_cands = args.get("candidates")
        if not isinstance(raw_cands, list):
            raise ValueError("'candidates' must be a list")
        cands = [
            PhoenixCandidate(
                name=str(x["name"]),
                reusability=float(x["reusability"]),
                strategic_fit=float(x["strategic_fit"]),
                age_days=float(x["age_days"]),
            )
            for x in raw_cands
        ]
        return score_phoenix_salvage(cands).to_dict()

    if name == "capture_scent_trail":
        return capture_scent_trail(
            file_path=str(args["file_path"]),
            symbol=str(args.get("symbol", "")),
            next_step=str(args["next_step"]),
        ).to_dict()

    if name == "externalize_open_loops":
        raw_loops = args.get("loops")
        if not isinstance(raw_loops, list):
            raise ValueError("'loops' must be a list")
        loops = [
            OpenLoop(
                title=str(x["title"]),
                urgency=int(x["urgency"]),
                context_note=str(x.get("context_note", "")),
            )
            for x in raw_loops
        ]
        return externalize_open_loops(loops).to_dict()

    raise KeyError(f"Unknown tool: {name}")


def handle_request(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line."""
    if len(raw_line.encode("utf-8")) > MAX_FRAME_BYTES:
        return _jsonrpc_error(None, -32000, "Frame exceeds 4 MiB limit")

    try:
        msg = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = msg.get("id")
    method = msg.get("method")
    params = msg.get("params") or {}

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {
                    "name": "zeigarnik-phoenix-scent-ignite-mcp",
                    "version": __version__,
                },
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict) or "name" not in params:
            return _jsonrpc_error(req_id, -32602, "Missing tool name")
        tool_name = str(params["name"])
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Tool arguments must be an object")
        try:
            payload = _call_tool(tool_name, arguments)
        except KeyError as exc:
            return _jsonrpc_error(req_id, -32601, str(exc))
        except (ValueError, TypeError) as exc:
            return _jsonrpc_error(req_id, -32602, f"Invalid arguments: {exc}")
        return _jsonrpc_result(
            req_id,
            {
                "content": [{"type": "text", "text": json.dumps(payload)}],
                "structuredContent": payload,
                "isError": False,
            },
        )

    if req_id is None:
        return None
    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> int:
    """Run MCP 2026-07-28 stdio loop until EOF."""
    while True:
        line = stdin.readline(MAX_FRAME_BYTES + 2)
        if not line:
            break
        stripped = line.rstrip("\r\n")
        if not stripped:
            continue
        response = handle_request(stripped)
        if response is not None:
            stdout.write(json.dumps(response) + "\n")
            stdout.flush()
    return 0


def main() -> int:
    """Entrypoint for zeigarnik-phoenix-scent-ignite-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
