# Tools to install and where to download

**Recommended platform:** Windows 11, macOS, or Linux. **Recommended Python:** 3.12 or 3.13. These are project recommendations, not the only supported versions.

| Tool | Required? | Official download / guide | Why |
|---|---|---|---|
| Python 3.12/3.13 | Yes | https://www.python.org/downloads/ | Runs the application and tests |
| Visual Studio Code | Recommended | https://code.visualstudio.com/download | Edit code and run terminal |
| Git | Optional | https://git-scm.com/downloads | Version control and team collaboration |
| Web browser | Yes | Use a current Chrome, Edge, Firefox, or Safari | Open local Streamlit UI |
| Streamlit | Installed by pip | https://docs.streamlit.io/get-started/installation/command-line | Web UI |
| python-docx | Installed by pip | https://python-docx.readthedocs.io/ | Word export and import |
| PyMuPDF | Installed by pip | https://pymupdf.readthedocs.io/ | Text extraction from PDFs |
| pytest | Installed by pip | https://docs.pytest.org/ | Optional test runner; built-in unittest also works |
| SQLite | Built into Python | https://www.sqlite.org/ | Local document store, no separate installation |
| OpenAI API account/key | Optional | https://platform.openai.com/ | Only for explicitly requested cloud AI rewrite |

## Installation sequence

1. Install Python from python.org. On Windows, ensure the Python launcher or Python command works in a new terminal.
2. Install VS Code and its Microsoft Python extension (optional but helpful).
3. Open the extracted repository in VS Code.
4. Create a virtual environment and activate it (commands in `START_HERE.md`).
5. Run `python -m pip install -r requirements.txt`. This installs the Python packages; do **not** download each separately.
6. Run `python -m unittest discover -s tests -v`.
7. Run `python -m streamlit run app.py`.

**Not needed:** Node.js, React, Docker, PostgreSQL, a paid cloud database, or Ollama.

## Maintenance note for next year

Versions in `requirements.txt` use bounded ranges, not an exact lockfile. After a successful install next year, save the resolved environment using `python -m pip freeze > requirements-lock.txt` and commit that file after review. Test upgrades before using them in class.

## Security note

Do not put API keys in source code, `.env` files committed to Git, or screenshots. Only use synthetic/public non-sensitive content. The application has no user authentication or production-grade authorization.
