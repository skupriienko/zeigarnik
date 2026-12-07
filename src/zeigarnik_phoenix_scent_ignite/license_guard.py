"""OSS MIT license status helper for zeigarnik-phoenix-scent-ignite."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class LicenseStatus:
    """License status for OSS MIT distribution."""

    enforced: bool
    authorized: bool
    tier: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def check_license(token: str | None = None) -> LicenseStatus:
    """Return permissive MIT OSS license status."""
    _ = token
    return LicenseStatus(
        enforced=False,
        authorized=True,
        tier="oss-mit",
        reason="Open-source MIT license active",
    )
