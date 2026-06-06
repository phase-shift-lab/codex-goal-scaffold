# Codex Goal: Initial MVP

Goal: build the smallest useful MVP for `codex-goal-scaffold`.

Completion criteria:

- `init`, `doctor`, and `templates` work locally.
- README quick start is accurate.
- Tests cover the main success paths and failure paths.
- Generated files are deterministic.
- No secrets, fake metrics, or external automation are added.

Scope:

- Prefer standard-library Python.
- Keep the CLI simple.
- Update docs when behavior changes.

Verification:

- Run `python -m pytest`.
- Run `python -m codex_goal_scaffold --help`.
- Run a temporary scaffold and `doctor`.
