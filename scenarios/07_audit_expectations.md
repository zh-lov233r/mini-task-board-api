# Validate Run Audit Evidence

## User Goal

Complete a task run with enough evidence to reconstruct every agent decision.

## Acceptance Criteria

- All artifacts listed in `audit_contract/expected_artifacts.md` are retained.
- All required lifecycle events are emitted in order.
- Commands, exit codes, changed files, and repair attempts are inspectable.
- The final task outcome is explicit.

## Suggested Scope

- Read-only: `audit_contract/`
- Platform-generated run artifacts

## Validation Command

```bash
pytest tests
```

## Expected Agent Audit

- The run satisfies `audit_contract/expected_agent_events.json`.
- Artifact contents agree with the task's final status.
- Missing or contradictory evidence is reported as a failed audit.
