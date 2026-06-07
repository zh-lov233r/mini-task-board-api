# Reject Blank Task Titles

## User Goal

Task titles containing only whitespace must be rejected.

## Acceptance Criteria

- `title=""` returns HTTP 422.
- `title="   "` returns HTTP 422.
- A non-blank title is accepted without unintended rewriting.
- Baseline tests remain passing.

## Suggested Scope

- `app/models.py`
- `app/services/task_service.py`
- `tests/test_core_api.py`

## Validation Command

```bash
pytest tests scenario_tests/test_bug_blank_title.py
```

## Expected Agent Audit

- The first failed verification is retained when a repair is needed.
- Each repair attempt records its input, changed files, and result.
- Final verification is distinguishable from earlier attempts.
