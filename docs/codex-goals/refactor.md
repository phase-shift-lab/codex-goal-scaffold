# Codex Goal: Refactor

Goal: improve internal structure in `codex-goal-scaffold` without changing user-facing behavior.

Guardrails:

- State the behavior-preserving boundary before editing.
- Keep the diff focused.
- Do not combine refactor work with feature changes.

Completion criteria:

- Public CLI behavior is unchanged.
- Tests still pass.
- The new structure is easier to maintain or removes meaningful duplication.

Verification:

- Run tests that cover touched code.
- Compare CLI output when relevant.
