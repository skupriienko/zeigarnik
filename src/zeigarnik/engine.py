"""Core engine for Inertia, Catalyst, Phoenix, Scent Trail, and Cognitive Offload."""

from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from .models import (
    CatalystResult,
    InertiaStarter,
    OffloadReport,
    OpenLoop,
    PhoenixCandidate,
    PhoenixReport,
    ScentTrail,
)


def generate_inertia_starter(task: str, est_minutes: int = 30) -> InertiaStarter:
    """Convert a stalled task into a 2-minute frictionless Zeigarnik starter."""
    cleaned = task.strip()
    if not cleaned:
        raise ValueError("task must not be empty")
    duration = 2 if est_minutes > 2 else max(1, est_minutes)
    return InertiaStarter(
        task=cleaned,
        micro_action=f"Open workspace and draft 3-line skeleton for: {cleaned}",
        duration_minutes=duration,
        zeigarnik_hook=f"Stop intentionally mid-sentence after {duration}m to lock open-loop pull",
    )


def decompose_activation_barrier(
    task: str,
    ea: float,
    temperature: float = 1.0,
    catalyst_factor: float = 0.45,
) -> CatalystResult:
    """Model Arrhenius activation barrier Ea and decompose into catalyzed micro-steps."""
    cleaned = task.strip()
    if not cleaned:
        raise ValueError("task must not be empty")
    if ea < 0.0 or not math.isfinite(ea):
        raise ValueError("ea must be finite and >= 0")
    if temperature <= 0.0 or not math.isfinite(temperature):
        raise ValueError("temperature must be finite and > 0")
    if not (0.0 < catalyst_factor < 1.0):
        raise ValueError("catalyst_factor must be in (0, 1)")

    catalyzed_ea = round(ea * catalyst_factor, 4)
    k_orig = math.exp(-ea / temperature)
    k_cat = math.exp(-catalyzed_ea / temperature)
    rate_mult = round(k_cat / k_orig, 4) if k_orig > 0.0 else float("inf")

    steps = (
        f"1. Isolate minimal input/output contract for '{cleaned}'",
        f"2. Write one failing unit test for '{cleaned}'",
        f"3. Implement smallest passing core for '{cleaned}'",
    )
    return CatalystResult(
        task=cleaned,
        original_ea=round(ea, 4),
        catalyzed_ea=catalyzed_ea,
        rate_multiplier=rate_mult,
        steps=steps,
    )


def score_phoenix_salvage(
    candidates: list[PhoenixCandidate],
    salvage_threshold: float = 10.0,
) -> PhoenixReport:
    """Score abandoned ideas & stashed branches for salvageability."""
    ranked: list[dict[str, Any]] = []
    salvageable = 0

    for c in candidates:
        decay = 1.0 + (max(0.0, c.age_days) / 90.0)
        score = round((max(0.0, c.reusability) * max(0.0, c.strategic_fit)) / decay, 4)
        is_salvage = score >= salvage_threshold
        if is_salvage:
            salvageable += 1
        ranked.append(
            {
                "name": c.name,
                "salvage_score": score,
                "salvageable": is_salvage,
                "age_days": c.age_days,
            }
        )

    ranked.sort(key=lambda r: (-float(r["salvage_score"]), str(r["name"])))
    return PhoenixReport(
        candidate_count=len(ranked),
        salvageable_count=salvageable,
        ranked=tuple(ranked),
    )


def capture_scent_trail(file_path: str, symbol: str, next_step: str) -> ScentTrail:
    """Snapshot working-memory breadcrumb with deterministic SHA-256 digest."""
    fp = file_path.strip()
    sym = symbol.strip()
    nxt = next_step.strip()
    if not fp or not nxt:
        raise ValueError("file_path and next_step are required")
    canonical = f"{fp}|{sym}|{nxt}"
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest().upper()
    return ScentTrail(file_path=fp, symbol=sym, next_step=nxt, trail_digest=digest)


def externalize_open_loops(loops: list[OpenLoop]) -> OffloadReport:
    """Externalize shutdown open loops into a prioritized zero-residue ledger."""
    items: list[dict[str, Any]] = [
        {
            "title": lp.title.strip(),
            "urgency": max(1, min(5, lp.urgency)),
            "context_note": lp.context_note.strip(),
        }
        for lp in loops
        if lp.title.strip()
    ]
    ordered = sorted(
        items,
        key=lambda item: (-int(item["urgency"]), str(item["title"])),
    )
    canonical = json.dumps(ordered, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest().upper()
    return OffloadReport(
        loop_count=len(ordered),
        offload_digest=digest,
        ordered_loops=tuple(ordered),
    )
