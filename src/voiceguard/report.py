import re
from collections import Counter
from .models import AuditResult


def redact_pii(text: str) -> str:
    """Redact common personal information from report evidence."""

    # Email addresses
    text = re.sub(
        r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
        "[REDACTED_EMAIL]",
        text,
        flags=re.I,
    )

    # Indian mobile numbers with phone-related context
    text = re.sub(
        r"(\b(?:phone|mobile|contact)\s*(?:number|no\.?)?\s*(?:is|:|-)?\s*)"
        r"(?:\+91[\s-]?)?[6-9]\d{9}\b",
        r"\1[REDACTED_PHONE]",
        text,
        flags=re.I,
    )

    # Aadhaar-style 12-digit numbers
    text = re.sub(
        r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b",
        "[REDACTED_AADHAAR]",
        text,
    )

    return text


def build_report(results: list[AuditResult]) -> dict:
    categories = Counter(f.category for r in results for f in r.findings)
    statuses = Counter(r.status for r in results)

    report_results = [r.to_dict() for r in results]

    # Redact report evidence without modifying the original audit results.
    for result in report_results:
        for finding in result["findings"]:
            finding["evidence"] = redact_pii(finding["evidence"])

    return {
        "total_calls": len(results),
        "calls_with_findings": sum(bool(r.findings) for r in results),
        "status_counts": dict(statuses),
        "violation_categories": dict(categories),
        "average_risk_score": round(
            sum(r.risk_score for r in results) / len(results), 2
        ) if results else 0,
        "results": report_results,
    }