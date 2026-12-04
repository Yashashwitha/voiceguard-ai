from dataclasses import dataclass, asdict
from typing import Any

@dataclass
class Message:
    role: str
    text: str
    timestamp: str | None = None

@dataclass
class CallRecord:
    call_id: str
    messages: list[Message]
    agent_id: str = "unknown"
    metadata: dict[str, Any] | None = None

@dataclass
class Finding:
    rule_id: str
    category: str
    severity: str
    message_index: int
    evidence: str
    explanation: str

@dataclass
class AuditResult:
    call_id: str
    agent_id: str
    status: str
    risk_score: int
    findings: list[Finding]
    invariant_checks: dict[str, bool]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
