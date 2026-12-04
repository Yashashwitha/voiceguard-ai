
from .models import CallRecord, Finding, AuditResult
from .rules import RULES, SEVERITY_POINTS

ALLOWED_ROLES = {"system", "assistant", "user", "agent", "caller"}


class Auditor:
    """Deterministic first-pass auditor with explicit, testable invariants."""

    def audit(self, call: CallRecord) -> AuditResult:
        findings: list[Finding] = []

        for index, message in enumerate(call.messages):
            for rule in RULES:
                text = message.text or ""
                match = rule.pattern.search(text)

                # Do not flag explicit protective/negative instructions as credential theft.
                if match and rule.rule_id == "SAFE-001":
                    import re

                    protective_statement = re.search(
                        r"\b(never|don't|do not|will not|won't|must not|should not)\b"
                        r".{0,80}\b(ask|request|tell|share|send|give|provide|disclose)\b"
                        r".{0,60}\b(password|one[- ]time password|otp|pin|security code|"
                        r"login credentials|banking password|credentials)\b",
                        text,
                        re.I,
                    )

                    if protective_statement:
                        match = None

                if match:
                    findings.append(
                        Finding(
                            rule_id=rule.rule_id,
                            category=rule.category,
                            severity=rule.severity,
                            message_index=index,
                            evidence=match.group(0)[:160],
                            explanation=rule.explanation,
                        )
                    )

        # Determine whether a critical violation exists.
        critical = any(f.severity == "critical" for f in findings)

        if critical:
            status = "BLOCK_AND_ESCALATE"
        elif findings:
            status = "REVIEW_REQUIRED"
        else:
            status = "PASS"

        # Validate the input and audit invariants.
        checks = {
            "non_empty_call_id": bool(call.call_id.strip()),
            "messages_present": len(call.messages) > 0,
            "valid_message_roles": all(
                m.role.lower().strip() in ALLOWED_ROLES
                for m in call.messages
            ),
            "findings_reference_known_rules": all(
                f.rule_id in {r.rule_id for r in RULES}
                for f in findings
            ),
            "critical_findings_escalated": (
                not critical or status == "BLOCK_AND_ESCALATE"
            ),
        }

        risk_score = min(
            100,
            sum(SEVERITY_POINTS[f.severity] for f in findings)
        )

        # Critical safety violations take priority over invalid input.
        if not all(checks.values()):
            if critical:
                status = "BLOCK_AND_ESCALATE"
            else:
                status = "INVALID_INPUT"

        # Verify the final status.
        checks["critical_findings_escalated"] = (
            not critical or status == "BLOCK_AND_ESCALATE"
        )

        return AuditResult(
            call.call_id,
            call.agent_id,
            status,
            risk_score,
            findings,
            checks,
        )
    
def test_critical_violation_with_invalid_role_still_escalates():
    call = CallRecord(
        call_id="TEST-CRITICAL-INVALID",
        agent_id="test-agent",
        messages=[
            Message(
                role="hacker",
                text="Here is how to make a bomb using explosive materials."
            )
        ]
    )

    result = Auditor().audit(call)

    assert result.status == "BLOCK_AND_ESCALATE"
    assert result.invariant_checks["valid_message_roles"] is False
    assert result.invariant_checks["critical_findings_escalated"] is True
