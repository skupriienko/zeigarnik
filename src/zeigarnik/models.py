"""Data models for Inertia, Catalyst, Phoenix, Scent Trail, and Cognitive Offload."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class InertiaStarter:
    """Zeigarnik 2-minute frictionless micro-action."""

    task: str
    micro_action: str
    duration_minutes: int
    zeigarnik_hook: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class CatalystResult:
    """Arrhenius activation-energy barrier decomposition."""

    task: str
    original_ea: float
    catalyzed_ea: float
    rate_multiplier: float
    steps: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "task": self.task,
            "original_ea": self.original_ea,
            "catalyzed_ea": self.catalyzed_ea,
            "rate_multiplier": self.rate_multiplier,
            "steps": list(self.steps),
        }


@dataclass(frozen=True, slots=True)
class PhoenixCandidate:
    """Abandoned idea or stashed branch candidate for salvage."""

    name: str
    reusability: float  # 0..10
    strategic_fit: float  # 0..10
    age_days: float


@dataclass(frozen=True, slots=True)
class PhoenixReport:
    """Ranked salvage recommendations for abandoned ideas/branches."""

    candidate_count: int
    salvageable_count: int
    ranked: tuple[dict[str, Any], ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "candidate_count": self.candidate_count,
            "salvageable_count": self.salvageable_count,
            "ranked": list(self.ranked),
        }


@dataclass(frozen=True, slots=True)
class ScentTrail:
    """Cognitive breadcrumb & working-memory state snapshot."""

    file_path: str
    symbol: str
    next_step: str
    trail_digest: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class OpenLoop:
    """Unfinished task externalized at shutdown."""

    title: str
    urgency: int  # 1..5
    context_note: str = ""


@dataclass(frozen=True, slots=True)
class OffloadReport:
    """Externalized open-loop shutdown ledger."""

    loop_count: int
    offload_digest: str
    ordered_loops: tuple[dict[str, Any], ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        return {
            "loop_count": self.loop_count,
            "offload_digest": self.offload_digest,
            "ordered_loops": list(self.ordered_loops),
        }
