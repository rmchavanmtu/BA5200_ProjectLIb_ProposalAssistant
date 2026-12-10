# BA5200 | AI-Powered Project Library and Proposal Assistant

## For the next team: read this first

1. **[START HERE](docs/handover/START_HERE.md)**: setup, first run, demo walkthrough, and troubleshooting.
2. **[TOOLS AND DOWNLOADS](docs/handover/TOOLS_AND_DOWNLOADS.md)**: exact installations and official download locations.
3. **[ARCHITECTURE](docs/handover/ARCHITECTURE.md)**: code map and relation to H1-H9, T1-T6.
4. **[TAKEOVER CHECKLIST](docs/handover/TAKEOVER_CHECKLIST.md)**: what works, what does not, and priorities for next year.
5. **[SCREENSHOTS](docs/screenshots/README.md)**: instructions for capturing authentic screenshots once running locally.

## Five-minute start

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

In the browser, click **Load synthetic example library**, then **Find Evidence**, **Build Proposal**, and **Review & Export**.

## Implemented

- Local SQLite document library, Markdown/TXT/PDF/DOCX extraction
- Keyword-ranked search with displayed source IDs
- Evidence-guided deterministic draft generation (offline, no API key)
- Optional OpenAI-assisted rewrite when explicitly enabled and configured
- Editable proposal sections, citation-ID checks, mandatory named reviewer
- Word export after approval, JSON draft export, local audit log
- Six automated unit tests, synthetic example dataset

## Important limitations

- Offline mode is **not generative AI**; it assembles a structured evidence-guided draft. Optional OpenAI mode supplies AI rewriting.
- Search is keyword based, not semantic/vector search. Evidence excerpts are not claim-level verified.
- No sign-in, role permissions, durable draft persistence, production-grade audit, or security controls.
- All time estimates are explicitly illustrative placeholders, not evidence-derived.
- Reviewer must independently check factual claims. Never use this for real vehicle safety decisions.
- Session drafts disappear on app restart; export JSON to retain them.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Folder guide

- `app.py`: Streamlit UI
- `src/core.py`: database, search, generation, validation, optional AI, export
- `data/projects/`: fictional historical records
- `docs/handover/`: documentation intended for independent takeover
- `docs/screenshots/`: screenshot capture guide
- `tests/`: unit tests
- `requirements.txt`: Python dependencies
