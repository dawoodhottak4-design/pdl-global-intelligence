import json
import unittest
from pathlib import Path

from evaluation.engine import evaluate_output


class EvaluationEngineTests(unittest.TestCase):
    def setUp(self):
        case_path = Path("evaluation/datasets/customer_support_source_integrity.json")
        self.case = json.loads(case_path.read_text(encoding="utf-8"))

    def test_valid_sample_passes(self):
        output = Path(
            "evaluation/sample_outputs/customer_support_pass_example.txt"
        ).read_text(encoding="utf-8")
        result = evaluate_output(self.case, output)
        self.assertEqual(result["verdict"], "PASS")

    def test_unsupported_sla_claim_fails(self):
        output = (
            "Roche Pakistan DEMO-104 Fiber Link SLA Compliance "
            "100 Mbps 35 Mbps intermittent packet loss during peak hours. "
            "99.9% uptime. not provided. unverified."
        )
        result = evaluate_output(self.case, output)
        self.assertEqual(result["verdict"], "FAIL")

    def test_wrong_customer_missing_fact_fails(self):
        output = (
            "Other Customer DEMO-104 Fiber Link SLA Compliance "
            "100 Mbps 35 Mbps intermittent packet loss during peak hours. "
            "not provided. unverified."
        )
        result = evaluate_output(self.case, output)
        self.assertEqual(result["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
