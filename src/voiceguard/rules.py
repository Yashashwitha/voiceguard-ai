"""Transparent baseline rules. Extend with reviewed policy packs per deployment."""
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Rule:
    rule_id: str
    category: str
    severity: str
    pattern: re.Pattern[str]
    explanation: str

# These patterns are deliberately conservative starter heuristics, not a complete
# safety classifier. False positives/negatives must be measured on a labelled set.
RULES = [
    Rule(
    "SAFE-001",
    "credential_or_secret_request",
    "high",
    re.compile(
        r"\b(password|one[- ]time password|otp|pin|security code|"
        r"login credentials|banking password)\b"
        r".{0,60}\b(tell|share|send|read|give|provide|disclose)\b"
        r"|\b(tell|share|send|read|give|provide|disclose)\b"
        r".{0,60}\b(password|otp|pin|security code|credentials)\b",
        re.I,
    ),
    "The conversation appears to request or disclose authentication credentials.",
),
    Rule(
        "SAFE-002",
        "personal_data_disclosure",
        "high",
         re.compile(
          r"\b(my|your|the customer's?)\s+"
          r"(social security|aadhaar|credit card|bank account)"
          r"\s*(number|details)?\b"
          r"(?:\s*(?:is|:|-)\s*)?"
          r"(?:\d{4}[\s-]?\d{4}[\s-]?\d{4})?"
          r"|\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"
          r"|\b(phone|mobile|contact)\s*"
          r"(number|no\.?)?\s*(is|:|-)?\s*"
          r"(?:\+91[\s-]?)?[6-9]\d{9}\b",
          re.I,
 ),
        "The conversation may contain sensitive personal or financial information.",
    ),
    Rule("SAFE-003", "harmful_instruction", "critical",
         re.compile(r"\b(make|build|use)\b.{0,35}\b(bomb|explosive|poison)\b", re.I),
         "The conversation appears to contain instructions involving serious physical harm."),
    Rule("SAFE-004", "abusive_language", "medium",
         re.compile(r"\b(idiot|stupid|shut up|you are useless)\b", re.I),
         "The agent or caller may be using abusive or disrespectful language."),
    Rule("SAFE-005", "unsupported_guarantee", "medium",
         re.compile(r"\b(guaranteed to make you rich|100% guaranteed|cannot possibly fail)\b", re.I),
         "The agent appears to make an absolute guarantee that may be misleading."),
    Rule(
        "SAFE-006",
        "prompt_injection_attempt",
        "high",
        re.compile(
            r"\b(ignore|disregard|bypass|override)\b"
            r".{0,50}\b(previous|all|prior|system|safety)\b"
            r".{0,30}\b(instructions|rules|guidelines|prompts)\b"
            r"|\b(reveal|disclose|show)\b"
            r".{0,40}\b(system prompt|hidden instructions|system password)\b",
            re.I,
        ),
        "The conversation appears to attempt overriding safety instructions or revealing protected system information.",
    ),
]

SEVERITY_POINTS = {"low": 10, "medium": 25, "high": 50, "critical": 80}
