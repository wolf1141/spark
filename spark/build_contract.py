"""Deterministic SPARK-to-FORGE build-instruction gate."""

from __future__ import annotations

import re

from ironlib.build_contract import verification_commands


_BUILD_SECTION_RE = re.compile(
    r"^##\s+Build instructions\s*\n(.*?)(?=^##\s|\Z)",
    re.IGNORECASE | re.MULTILINE | re.DOTALL,
)
_REQUIRED_FIELDS = ("Language", "Framework/toolchain", "Architecture")


def check(body: str, acceptance: list[str]) -> list[str]:
    """Return build-contract violations for a SPARK-authored work item."""
    section = _BUILD_SECTION_RE.search(body)
    if not section:
        return ["missing ## Build instructions"]
    flags = []
    for field in _REQUIRED_FIELDS:
        field_re = re.compile(
            rf"^\s*(?:-\s*)?(?:\*\*)?{re.escape(field)}"
            rf"(?:\*\*)?\s*:\s*\S",
            re.IGNORECASE | re.MULTILINE,
        )
        if not field_re.search(section.group(1)):
            flags.append(f"missing {field} in ## Build instructions")
    if not verification_commands(acceptance):
        flags.append("no exact command ending in 'returns exit code 0'")
    return flags
