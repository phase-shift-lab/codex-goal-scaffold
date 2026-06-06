# Codex Goal: Release Prep

Goal: prepare `codex-goal-scaffold` for a release.

Checklist:

- Run `python -m pytest`.
- Run `codex-goal-scaffold doctor`.
- Update `CHANGELOG.md`.
- Verify README examples.
- Verify the static docs site.
- Review `SECURITY.md` and `CONTRIBUTING.md`.
- Confirm no secrets or private local paths are present.

Completion criteria:

- Release notes are ready.
- Version references are consistent.
- Known limitations are documented.
