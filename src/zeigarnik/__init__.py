"""Activation-Energy & Context-Reload Engine (Inertia, Catalyst, Phoenix, Scent, Offload)."""

from .engine import (
    capture_scent_trail,
    decompose_activation_barrier,
    externalize_open_loops,
    generate_inertia_starter,
    score_phoenix_salvage,
)
from .license_guard import LicenseStatus, check_license
from .models import (
    CatalystResult,
    InertiaStarter,
    OffloadReport,
    OpenLoop,
    PhoenixCandidate,
    PhoenixReport,
    ScentTrail,
)

__all__ = [
    "CatalystResult",
    "InertiaStarter",
    "LicenseStatus",
    "OffloadReport",
    "OpenLoop",
    "PhoenixCandidate",
    "PhoenixReport",
    "ScentTrail",
    "capture_scent_trail",
    "check_license",
    "decompose_activation_barrier",
    "externalize_open_loops",
    "generate_inertia_starter",
    "score_phoenix_salvage",
]

__version__ = "0.1.1"
