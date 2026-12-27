"""Run PDL evaluation against a saved AI output.

Example:
python -m evaluation.run_eval \
  --case evaluation/datasets/customer_support_source_integrity.json \
  --output evaluation/sample_outputs/customer_support_v5.txt \
  --report evaluation/report.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from evaluation.engine import evaluate_output


def main() -> int:
    parser = argparse.ArgumentParser(description="PDL Automated AI Evaluation")
    parser.add_argument("--case", required=True, help="Path to evaluation case JSON")
    parser.add_argument("--output", required=True, help="Path to saved AI output text")
    parser.add_argument("--report", default="evaluation/report.json", help="JSON report path")
    args = parser.parse_args()

    case = json.loads(Path(args.case).read_text(encoding="utf-8"))
    output = Path(args.output).read_text(encoding="utf-8")
    result = evaluate_output(case, output)

    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Module: {result['module']}")
    print(f"Case: {result['case_id']}")
    print(f"Score: {result['score_percent']}% ({result['passed_checks']}/{result['total_checks']})")
    print(f"Verdict: {result['verdict']}")
    print(f"Report: {report_path}")

    if result["failed_checks"]:
        print("\nFailed checks:")
        for check in result["failed_checks"]:
            print(f"- [{check['category']}] {check['message']}")
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
