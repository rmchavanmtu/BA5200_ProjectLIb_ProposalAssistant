# Next-year team takeover checklist

## First day

- [ ] Read `README.md` and `START_HERE.md`.
- [ ] Install Python, dependencies, and VS Code.
- [ ] Run six unit tests successfully.
- [ ] Launch app and load synthetic sample library.
- [ ] Search, generate, review, and download a Word proposal.
- [ ] Capture authentic app screenshots on your machine (instructions in `docs/screenshots/README.md`).
- [ ] Verify all examples remain synthetic.

## Current scope and limitations

- [x] Local document library, extraction, keyword search, source IDs
- [x] Evidence-guided proposal draft, reviewer gate, Word export
- [x] Optional API-based AI rewrite (not exercised against a live API in this handover)
- [x] Unit tests for core functions
- [ ] Semantic retrieval / embeddings
- [ ] Per-claim source verification
- [ ] Real user login / role-based authorization
- [ ] Saved draft import and persistent review workflow
- [ ] Automated end-to-end browser tests
- [ ] Production security/privacy review
- [ ] Exact T1-T6 and E1-E10 reconciliation with original course templates

## Recommended backlog (priority order)

1. **P0:** Add import of saved draft JSON, persistence, and tests for editing/review state.
2. **P0:** Implement citation evidence snippets, document offsets, and reviewer source navigation.
3. **P1:** Map all tests to original E1-E10 cases and publish results.
4. **P1:** Improve UI accessibility and create real screenshots.
5. **P2:** Evaluate semantic search, with retrieval quality benchmark and no invented evidence.
6. **P2:** Add a mock AI adapter for repeatable automated tests, then test live API in an approved environment.
7. **P3:** Explore authorization and approved connectors only after security review.

## Definition of done for any future change

Code merged with tests; README and handover updated; no confidential data; clear limitations; reviewer approval preserved; new screenshots when UI changes.

## Project continuity

This is a **starter implementation**, not a production-ready application. Ownership should be transferred by placing the ZIP contents into a team-controlled Git repository. No remote repository was created by this delivery. Keep an issue tracker and record design decisions in `docs/handover/`.
