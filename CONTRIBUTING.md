# Contributing

Thanks for considering a contribution to `codex-goal-scaffold`.

## Local Setup

```bash
python -m pip install -e ".[dev]"
```

## Run Tests

```bash
python -m pytest
```

## Issue Workflow

- Search existing issues first.
- Use the bug, feature, or docs template.
- Include reproduction steps for bugs.
- Keep feature requests focused on maintainable OSS scaffolding.

## Pull Request Workflow

- Keep PRs focused and reviewable.
- Explain the problem and the chosen solution.
- Add or update tests for behavior changes.
- Update README or docs when CLI behavior changes.
- Do not include secrets, tokens, private paths, generated logs, or misleading metrics.

## Commit Style

Use short imperative commit messages, for example:

```text
add doctor json report
fix dry run output
update release checklist template
```

## Release Checklist

Before release work, review [`docs/release-checklist.md`](docs/release-checklist.md).
