# PDL Global Intelligence — Phase 1 Foundation

**Prototype positioning:** AI-powered telecom operations and global enterprise intelligence.

This repository combines the two supplied prototype projects:

1. `streamlit_app.py` — the existing six-module Streamlit AI application (NOC, Customer Support, HR/SOPs, Finance/SLA, Green Energy, B2G Safe City).
2. `frontend/index.html` — the existing HTML/CSS/JavaScript portal UI.
3. `backend/` — a new FastAPI foundation with health/status endpoints and a clearly marked demo placeholder.

## Current implementation status

- Existing Streamlit app preserved as the initial AI application.
- Existing HTML portal preserved under `frontend/`.
- FastAPI skeleton added; currently not wired to the HTML UI or AI model.
- No live PDL/BT/Verizon systems, customer records, NMS telemetry, or carrier APIs are connected.
- Any sample or simulated workflow must be labelled **DEMO / SIMULATED DATA**.

## Run the Streamlit prototype

From the repository root:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Create `.streamlit/secrets.toml` locally (this file is ignored by Git) with:

```toml
GROQ_API_KEY = "your-real-key"
```

For Streamlit Community Cloud, open **App → Settings → Secrets** and add the same TOML key/value there. Do not put the real key in GitHub, source code, screenshots, issue reports, or this README.

## Run the FastAPI prototype separately

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `/docs` to inspect the API. This service is a foundation only; its current demo route does not call Groq.

## Deployment plan

**First public demo:** deploy `streamlit_app.py` on Streamlit Community Cloud from this GitHub repository. Set `GROQ_API_KEY` in Streamlit Cloud Secrets. The HTML portal is preserved in `frontend/` for the next integration step; it is not yet the deployed Streamlit navigation shell.

**Next backend deployment:** deploy `backend/` as a separate FastAPI service when frontend/API integration is implemented. A separately hosted FastAPI service cannot automatically read Streamlit Cloud Secrets. If the backend later calls Groq directly, configure `GROQ_API_KEY` in that backend host's own secret/environment-variable settings, or use a secured server-side credential service. Never send the key to browser JavaScript.

## Public-demo safety

- Use synthetic/demo data only; do not upload confidential company, customer, employee, network, or contract data.
- Do not claim PDL, BT, or Verizon partnership, authorization, endorsement, or live integration without written evidence.
- Refer to BT/Verizon only for independent public-information research, with source citations and appropriate trademark care.
- Restrict CORS to the actual frontend domain before production.
- Add authentication, rate limits, audit logging, input validation, and human approval before operational actions.

## Phase 1 next tasks

1. Confirm this repository is pushed to GitHub.
2. Deploy the Streamlit entry point and verify Groq Secrets.
3. Smoke-test all six existing workflows.
4. Integrate the HTML portal with backend API endpoints.
5. Add automated tests and tighten CORS/security before wider public access.
