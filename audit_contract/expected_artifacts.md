# Expected Run Artifacts

Each Coding Agent platform task run should retain these artifacts:

| Artifact | Purpose |
| --- | --- |
| `task_contract.json` | Captures the user's goal and acceptance criteria. |
| `project_scope.json` or `effective_scope.json` | Records writable, read-only, and forbidden paths. |
| `planner_output.json` | Stores the structured implementation plan. |
| `coder_input.json` or `coder_prompt.txt` | Preserves the exact coding instructions. |
| `coder_result.json` | Records the coding agent result and execution metadata. |
| `changed_files.json` | Lists repository changes and scope classification. |
| `verifier_report.json` | Records commands, exit codes, output, and verdicts. |
| `repair_attempts.json` | Preserves every repair iteration, including zero attempts. |
| `final_summary.md` | Summarizes the final state for a human reviewer. |

Artifacts should include timestamps or sequence information, task and project
identifiers, and enough detail to correlate them with lifecycle events.

Secrets, user API keys, and unredacted environment values must not appear in
the audit output.
