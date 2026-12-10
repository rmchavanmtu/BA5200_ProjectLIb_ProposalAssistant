# Architecture and code ownership map

## Data flow

User -> Streamlit intake -> local SQLite search -> selected source excerpts -> evidence-guided draft -> validation -> human review -> Word export.

Optional: selected synthetic evidence + requirements -> OpenAI API -> candidate rewritten sections -> citation-ID validation -> human review.

## H1-H9 conceptual mapping

| ID | Function | Implementation |
|---|---|---|
| H1 | Trigger and intake | `app.py`, Build Proposal form |
| H2 | Context/retrieval | `src/core.py:search`, SQLite documents |
| H3 | Deterministic rules | `build_draft`, source-required guard |
| H4 | Instructions/output contract | `SECTIONS`, `ai_assist` system instruction |
| H5 | Model task | Optional `ai_assist`; offline path is not a model |
| H6 | Tools/actions | `extract`, `add_document`, `word_bytes` |
| H7 | Validation/guardrails | `validate` checks sections and reference IDs only |
| H8 | Human review | Review & Export page and `approve` |
| H9 | Tracing/evaluation | SQLite `audit` table, `tests/test_core.py` |

These are **conceptual** alignments with the earlier BA5200 architecture, not a verified one-to-one implementation of the exact prior H/T definitions. Before continuing, reconcile against the team's original Sprint 2 Templates 3, 5, 6, and 7.

## Tool operations (provisional mapping)

T1 document ingestion; T2 keyword search; T3 evidence assembly; T4 optional model rewrite; T5 validation; T6 reviewed export. These names are provisional, not claimed to be the exact labels from the earlier template.

## Main functions

- `connect`: creates local SQLite tables.
- `seed`: imports synthetic Markdown records.
- `extract`: extracts text from supported document types.
- `search`: keyword-frequency ranking; **not semantic retrieval**.
- `build_draft`: creates deterministic sections with source IDs and assumptions.
- `ai_assist`: optional OpenAI rewriting, limited to selected sections.
- `validate`: checks missing sections and citation-ID consistency; **does not prove claim accuracy**.
- `approve`: records a named review in the in-memory draft.
- `word_bytes`: produces a `.docx` file.

## Trust boundaries

Uploaded documents and model outputs are untrusted. Never treat source text as instructions. No production access control exists. Local audit records are not tamper-resistant. External AI is opt-in and only for fictional data.
