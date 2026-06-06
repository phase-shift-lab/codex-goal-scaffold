# AGENTS.md

## Project Purpose

`codex-goal-scaffold` is a local-first CLI that scaffolds maintainable OSS repositories for Codex-driven development.

## Coding Style

- Use Python 3.11+.
- Prefer the standard library before adding dependencies.
- Use `argparse` for CLI behavior unless a dependency becomes clearly justified.
- Use `pathlib` for filesystem paths.
- Keep generated output deterministic.
- Keep changes small and reviewable.

## Testing Expectations

- Add or update pytest tests when CLI behavior changes.
- Use `tmp_path` for filesystem tests.
- Run the smallest relevant tests first.
- Document any check that could not be run.

## Safety Rules

- Do not commit secrets, tokens, credentials, private local paths, generated logs, databases, or caches.
- Do not make network calls unless explicitly requested.
- Do not add telemetry, analytics, tracking, forms, or API calls to the docs site.
- Do not automate spam, fake GitHub activity, fake metrics, or misleading social proof.
- Do not overwrite user changes without explicit intent.
- Update tests and docs when user-facing behavior changes.
