"""reversenotes — a finding requires a prior hypothesis note."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Notebook:
    entries: list[dict] = field(default_factory=list)
    findings: list[dict] = field(default_factory=list)

    def note(self, hypothesis: str, address: str, disproved: bool, evidence: str) -> None:
        if not hypothesis.strip() or not address.strip() or not evidence.strip():
            raise ValueError("hypothesis, address, and evidence required")
        self.entries.append(
            {
                "hypothesis": hypothesis.strip(),
                "address": address.strip(),
                "disproved": bool(disproved),
                "evidence": evidence.strip(),
            }
        )

    def claim(self, finding: str, address: str) -> dict:
        if not finding.strip():
            raise ValueError("finding required")
        notes = [entry for entry in self.entries if entry["address"] == address.strip()]
        if not notes:
            raise RuntimeError("notebook entry required before claim")
        record = {"finding": finding.strip(), "address": address.strip(), "notes": len(notes)}
        self.findings.append(record)
        return record
