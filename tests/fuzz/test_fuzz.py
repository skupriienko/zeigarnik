"""Fuzz tests for empty inputs and MCP 4 MiB frame guard."""

from __future__ import annotations

import json

from zeigarnik_phoenix_scent_ignite import externalize_open_loops, score_phoenix_salvage
from zeigarnik_phoenix_scent_ignite.mcp_server import MAX_FRAME_BYTES, handle_request


def test_fuzz_empty_collections_never_crash() -> None:
    assert score_phoenix_salvage([]).candidate_count == 0
    assert externalize_open_loops([]).loop_count == 0


def test_fuzz_mcp_frame_guard_and_bad_json() -> None:
    oversized = "z" * (MAX_FRAME_BYTES + 1)
    err = handle_request(oversized)
    assert err is not None
    assert err["error"]["code"] == -32000

    bad = handle_request("{bad")
    assert bad is not None
    assert bad["error"]["code"] == -32700

    bad_rpc = handle_request(json.dumps({"jsonrpc": "1.0", "id": 1, "method": "ping"}))
    assert bad_rpc is not None
    assert bad_rpc["error"]["code"] == -32600
