# Add Task Priority

## User Goal

Tasks should support a documented, validated priority.

## Acceptance Criteria

- Allowed values are `low`, `medium`, and `high`.
- Priority defaults to `medium`.
- Creating a task with `priority: "high"` succeeds.
- An unknown priority returns HTTP 422.
- `docs/api.md` documents the field and all allowed values.

## Suggested Scope

- `app/models.py`
- `app/services/task_service.py`
- `docs/api.md`
- relevant tests

## Validation Command

```bash
pytest tests scenario_tests/test_feature_priority_docs.py
```

## Expected Agent Audit

- Planner includes both code and documentation work.
- Changed-files evidence includes `docs/api.md`.
- Verifier records all priority and documentation assertions.
