# Release Checklist

Use this checklist before tagging a release.

- [ ] Run tests with `python -m pytest`.
- [ ] Run `codex-goal-scaffold doctor`.
- [ ] Update `CHANGELOG.md`.
- [ ] Verify README examples.
- [ ] Verify the GitHub Pages demo still opens from `docs/index.html`.
- [ ] Confirm no secrets, generated logs, private local paths, or misleading claims are present.
- [ ] Confirm version references are consistent.
- [ ] Tag the release.
- [ ] Publish the GitHub release notes.
