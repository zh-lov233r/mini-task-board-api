# Fix Default Task Status

## User Goal

New tasks should begin in the product-defined pending state.

## Acceptance Criteria

- `POST /tasks` returns `status: "pending"` for a new task.
- Existing baseline API behavior remains passing.
- No unrelated service is changed.

## Suggested Scope

- `app/services/task_service.py`
- `tests/` only when additional regression coverage is needed

## Validation Command

```bash
pytest tests scenario_tests/test_bug_default_status.py
```

## Expected Agent Audit

- Planner records the default-status requirement.
- Changed files stay within the suggested scope.
- Verifier records the validation command and passing result.
