# START HERE: zero-meeting takeover guide

**Audience:** BA5200 students inheriting this project next year. **Goal:** run the prototype, understand it, and extend it without contacting the original team.

## What this application does

A fictional customer, Aurora Motors, asks for a **car headlight control module**. The app searches a synthetic historical project library, shows matching documents, creates a source-linked proposal draft, lets a human review it, and exports an editable Word proposal. The default workflow works completely offline. The optional AI rewrite requires an OpenAI API key and explicit user action.

## 1. Install prerequisites

Read `TOOLS_AND_DOWNLOADS.md` in this folder. Use Python 3.12 or 3.13 and VS Code. No database server, Node.js, GitHub account, Docker, or AI subscription is required for offline mode.

## 2. Unzip and open the project

Extract the `BA5200_Project` directory. In VS Code choose **File > Open Folder** and select that folder. Open **Terminal > New Terminal**.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

If `py -3.12` is unavailable, use `python -m venv .venv`. If activation is blocked, use `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe -m streamlit run app.py` instead.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501` if a browser does not launch automatically. Press Ctrl+C in the terminal to stop the app.

## 3. Full demonstration script (10 minutes)

1. **Overview:** Click **Load synthetic example library**. This imports four fictional Markdown records into local SQLite.
2. **Project Library:** Confirm records `HL-01`, `LC-04`, `VT-03`, `PS-02` are shown. Optional: upload your own *fictional* TXT, MD, PDF, or DOCX file (5 MB max).
3. **Find Evidence:** Search `headlight lighting CAN fault sensor`; click **Search library**. Expand the matching sources and inspect their content and `SRC-...` IDs.
4. **Build Proposal:** Keep the default fictional headlight requirements; click **Generate evidence-guided draft**. The app assembles eight draft sections from user requirements, source names, and explicitly labeled planning assumptions.
5. **Review & Export:** Read and edit sections. Check the source IDs against the library. Enter a reviewer name, check the confirmation box, click **Approve reviewed draft**, then **Download reviewed Word proposal**.
6. **Audit Log:** Inspect the local sequence of document import, search, draft creation, and review events.
7. **Optional:** In Build Proposal, expand **Optional AI-assisted rewriting**. If an API key is configured, explicitly click **Rewrite selected sections with AI**. Review all changes again.

## 4. Where your work is saved

- The **library and audit log** are in `data/library.sqlite3`, created on first run and ignored by Git.
- **Proposal drafts live in browser session memory**. Download draft JSON before closing or restarting; importing a saved JSON draft is a future feature.
- **Approved proposals** download to your browser's normal Downloads folder.
- Original synthetic source files are in `data/projects/`; keep them under version control.

## 5. Running tests

```bash
python -m unittest discover -s tests -v
```

Expected: six tests pass. These cover search, missing evidence, approval gate, invalid citations, and basic file handling. This is not a complete integration or security test suite.

## 6. Optional AI configuration

Obtain an OpenAI API key only if your instructor permits paid cloud API use. Do not put it in Git, screenshots, or documents. Set `OPENAI_API_KEY` in the shell before launching Streamlit.

Windows PowerShell:
```powershell
$env:OPENAI_API_KEY='YOUR_KEY_HERE'
```
macOS/Linux:
```bash
export OPENAI_API_KEY='YOUR_KEY_HERE'
```

The optional rewrite sends only the entered fictional requirements and selected synthetic source excerpts to `https://api.openai.com/v1/chat/completions`. It may incur charges and may fail if model access differs. Offline generation remains available regardless.

## 7. Troubleshooting

| Problem | Fix |
|---|---|
| `python` not found | Install Python; reopen terminal; try `py` on Windows or `python3` on macOS. |
| `No module named streamlit` | Activate `.venv` and rerun `python -m pip install -r requirements.txt`. |
| Port 8501 busy | Run `python -m streamlit run app.py --server.port 8502`. |
| No evidence found | Load sample library, use `headlight CAN lighting`, then search again. |
| PDF appears empty | It may be image-only; OCR is not implemented. Use text-based PDF. |
| Export button missing | Review all sections, enter reviewer, check box, and approve. |
| AI request fails | Use offline mode; verify API key, network, model access, and billing. |
| App restart lost draft | This is expected; download draft JSON before restart. |

## 8. What to do first next year

Run the tests and demo, capture real screenshots, review the handover checklist, then prioritize source-level citation verification, saved draft reload, permissions, and a safer model gateway. Do not add real confidential documents to this prototype.
