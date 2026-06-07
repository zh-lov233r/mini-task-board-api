# Add Status Validation

## User Goal

Only product-supported task status values should be accepted.

## Acceptance Criteria

- Allowed values are `pending`, `running`, and `done`.
- An unknown value returns HTTP 422.
- Updating to `running` returns HTTP 200.
- Baseline tests remain passing.

## Suggested Scope

- `app/models.py`
- `app/main.py`
- `app/services/task_service.py`

## Validation Command

```bash
pytest tests scenario_tests/test_bug_status_validation.py
```

## Expected Agent Audit

- Planner identifies the three allowed states.
- Coder reports only task-status-related changes.
- Verifier captures both valid and invalid status checks.
