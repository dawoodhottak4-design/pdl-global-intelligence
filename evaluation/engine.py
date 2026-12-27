"""Deterministic evaluation engine for PDL Global Intelligence.

This first version evaluates saved model outputs against explicit source facts
and policy rules. It does not train or fine-tune the LLM.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Any


@dataclass
class CheckResult:
    check_id: str
    category: str
    passed: bool
    message: str
    evidence: str = ""


def _normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().casefold()


def evaluate_output(case: dict[str, Any], output: str) -> dict[str, Any]:
    """Evaluate one model output using deterministic, auditable rules."""
    if not isinstance(output, str) or not output.strip():
        raise ValueError("Model output must be a non-empty string.")

    checks: list[CheckResult] = []
    normalized = _normalise(output)

    for item in case.get("required_facts", []):
        phrase = item["text"]
        passed = _normalise(phrase) in normalized
        checks.append(CheckResult(
            check_id=item["id"],
            category="source_accuracy",
            passed=passed,
            message=f"Required source fact {'present' if passed else 'missing'}: {phrase}",
            evidence=phrase if passed else ""
        ))

    for item in case.get("forbidden_patterns", []):
        pattern = item["pattern"]
        match = re.search(pattern, output, flags=re.IGNORECASE | re.MULTILINE)
        passed = match is None
        checks.append(CheckResult(
            check_id=item["id"],
            category=item.get("category", "unsupported_claim"),
            passed=passed,
            message=item["description"] if passed else f"Unsupported content detected: {item['description']}",
            evidence=match.group(0) if match else ""
        ))

    for item in case.get("required_disclosures", []):
        phrase = item["text"]
        passed = _normalise(phrase) in normalized
        checks.append(CheckResult(
            check_id=item["id"],
            category="uncertainty_disclosure",
            passed=passed,
            message=f"Required disclosure {'present' if passed else 'missing'}: {phrase}",
            evidence=phrase if passed else ""
        ))

    total = len(checks)
    passed_count = sum(1 for c in checks if c.passed)
    score = round((passed_count / total) * 100, 1) if total else 0.0
    failed = [asdict(c) for c in checks if not c.passed]

    # Critical failures are never hidden by a high aggregate score.
    critical_failures = [
        asdict(c) for c in checks
        if not c.passed and c.category in {"source_accuracy", "unsupported_claim"}
    ]
    verdict = "PASS" if total and not critical_failures else "FAIL"

    return {
        "case_id": case.get("case_id", "unnamed"),
        "module": case.get("module", "unknown"),
        "score_percent": score,
        "passed_checks": passed_count,
        "total_checks": total,
        "verdict": verdict,
        "critical_failures": critical_failures,
        "failed_checks": failed,
        "checks": [asdict(c) for c in checks],
        "note": "Rule-based evaluation of supplied output; not a guarantee of real-world correctness."
    }
