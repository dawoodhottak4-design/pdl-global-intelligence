# Adding AAEF to PDL Global Intelligence

This package is designed to be copied into the root of the existing
`pdl-global-intelligence` repository.

It adds an `evaluation/` package and a unit-test file under `tests/`.
It does not modify `streamlit_app.py`, so the currently deployed demo remains
unchanged during the first evaluation-framework milestone.

After upload, from the repository root run:

```bash
python -m unittest discover -s tests -v
```

Then run the sample evaluation command in `evaluation/README.md`.

Next development milestone: connect the evaluator to the actual Customer Support
generation function, then add datasets for NOC, HR, Finance, Green Energy, and B2G.
