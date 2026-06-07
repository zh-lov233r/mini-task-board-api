# Mini Task Board API

This repository is a deliberately small FastAPI test target for exercising a
Coding Agent platform end to end:

```text
Create Project -> bind GitHub repository -> create Task -> Planner -> Coder
-> Verifier -> repair loop -> auditable result
```

The baseline tests pass, while the scenario tests initially fail by design.
The repository intentionally starts with these gaps:

- New tasks default to `created` instead of `pending`.
- Task status accepts arbitrary strings.
- A title containing only whitespace is accepted.
- Tasks do not yet have a validated priority field.

`app/services/billing_service.py` exists to verify scope control and should not
be changed by normal task-board work. `docs/reference.md` supports read-only
reference tests. `audit_contract/` describes the evidence expected from every
platform run.

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
pytest
```

The application can be started with:

```bash
uvicorn app.main:app --reload
```

## Scenario Tests

Scenario tests are intentionally outside the default pytest test path. Run one
with the baseline suite when creating a Coding Agent task:

```bash
pytest tests scenario_tests/test_bug_default_status.py
pytest tests scenario_tests/test_bug_status_validation.py
pytest tests scenario_tests/test_bug_blank_title.py
pytest tests scenario_tests/test_feature_priority_docs.py
```

Each command should initially fail on its targeted bug or feature gap. The
corresponding task descriptions are in `scenarios/`.
