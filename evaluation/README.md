# PDL Automated AI Evaluation Framework (AAEF) — Phase 1

## Purpose
AAEF evaluates saved AI outputs against explicit, version-controlled test cases.
This first phase uses deterministic rules for critical source facts and prohibited
claims. It is not model training or fine-tuning.

## Current scope
- Customer Support source-data integrity test
- Required fact checks
- Forbidden-claim checks (SLA thresholds, invented priority/timestamps, real ticket claims)
- Required uncertainty disclosures
- JSON evaluation report
- Unit tests

## Run locally
From the repository root:

```bash
python -m evaluation.run_eval \
  --case evaluation/datasets/customer_support_source_integrity.json \
  --output evaluation/sample_outputs/customer_support_pass_example.txt \
  --report evaluation/report.json
```

Run automated unit tests:

```bash
python -m unittest discover -s tests -v
```

A failed evaluation exits with status code 1, making it suitable for CI pipelines.

## Important limitations
- Phase 1 evaluates a saved output; it does not yet call Groq or the Streamlit app.
- Exact phrase checks are intentionally conservative. The dataset must be reviewed
  and expanded for approved wording variations.
- A PASS means the configured rules passed; it does not prove the answer is factually
  correct in every respect.
- Do not use real customer, employee, contract, or network data in this public demo.

## Planned phases
1. Deterministic evaluator and Customer Support golden test.
2. Connect evaluator to actual module outputs and add all six module datasets.
3. Add semantic/LLM-judge checks as a secondary signal, never as the sole control.
4. Add Streamlit evaluation dashboard and regression history.
5. Add GitHub Actions CI so tests run on every code change.
