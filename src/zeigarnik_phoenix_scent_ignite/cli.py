"""CLI entrypoint for zeigarnik-phoenix-scent-ignite."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import (
    capture_scent_trail,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
    score_phoenix_salvage,
)
from .license_guard import check_license
from .models import OpenLoop, PhoenixCandidate


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="zeigarnik-phoenix-scent-ignite",
        description="Activation-Energy & Cognitive Context-Reload Engine",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_in = sub.add_parser("inertia", help="Generate 2-minute Zeigarnik starter")
    p_in.add_argument("--task", required=True)
    p_in.add_argument("--est-minutes", type=int, default=30)

    p_cat = sub.add_parser("catalyst", help="Decompose Arrhenius activation barrier")
    p_cat.add_argument("--task", required=True)
    p_cat.add_argument("--ea", required=True, type=float)
    p_cat.add_argument("--temp", type=float, default=1.0)

    p_ph = sub.add_parser("phoenix", help="Score abandoned ideas/branches for salvage")
    p_ph.add_argument("--candidates-json", required=True, type=Path)

    p_sc = sub.add_parser("scent-trail", help="Capture working-memory scent trail")
    p_sc.add_argument("--file", required=True)
    p_sc.add_argument("--symbol", default="")
    p_sc.add_argument("--next-step", required=True)

    p_off = sub.add_parser("offload", help="Externalize shutdown open loops")
    p_off.add_argument("--loops-json", required=True, type=Path)

    p_lic = sub.add_parser("check-license", help="Check OSS MIT license status")
    p_lic.add_argument("--token", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run CLI and return POSIX exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "inertia":
        res = generate_inertia_starter(args.task, est_minutes=args.est_minutes)
        print(json.dumps(res.to_dict(), indent=2))
        return 0

    if args.command == "catalyst":
        c_res = decompose_activation_barrier(args.task, ea=args.ea, temperature=args.temp)
        print(json.dumps(c_res.to_dict(), indent=2))
        return 0

    if args.command == "phoenix":
        raw = json.loads(args.candidates_json.read_text(encoding="utf-8"))
        cands = [
            PhoenixCandidate(
                name=str(x["name"]),
                reusability=float(x["reusability"]),
                strategic_fit=float(x["strategic_fit"]),
                age_days=float(x["age_days"]),
            )
            for x in raw
        ]
        p_res = score_phoenix_salvage(cands)
        print(json.dumps(p_res.to_dict(), indent=2))
        return 0

    if args.command == "scent-trail":
        s_res = capture_scent_trail(args.file, args.symbol, args.next_step)
        print(json.dumps(s_res.to_dict(), indent=2))
        return 0

    if args.command == "offload":
        raw = json.loads(args.loops_json.read_text(encoding="utf-8"))
        loops = [
            OpenLoop(
                title=str(x["title"]),
                urgency=int(x["urgency"]),
                context_note=str(x.get("context_note", "")),
            )
            for x in raw
        ]
        o_res = externalize_open_loops(loops)
        print(json.dumps(o_res.to_dict(), indent=2))
        return 0

    if args.command == "check-license":
        print(json.dumps(check_license(args.token).to_dict(), indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
