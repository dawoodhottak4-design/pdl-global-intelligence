# Phase 1 smoke-test checklist

- [ ] `GET /health` returns `status: ok`.
- [ ] `GET /api/v1/status` returns `status: ready` and `mode: prototype`.
- [ ] `POST /api/v1/demo/analyze` accepts a valid demo request.
- [ ] Invalid short input is rejected by Pydantic validation.
- [ ] Streamlit app loads with `GROQ_API_KEY` configured in Streamlit Secrets.
- [ ] All six legacy Streamlit tabs render and their workflows are tested with non-sensitive sample inputs.
- [ ] No API key or confidential information appears in Git history or browser source.
