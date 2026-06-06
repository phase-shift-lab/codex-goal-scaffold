# codex-goal-scaffold

A local-first CLI that scaffolds maintainable OSS repositories for Codex-driven development.

## Problem Statement

Codex-assisted development is easier to maintain when a repository already has the boring but important files: CI, tests, security policy, contribution guide, issue templates, PR template, release checklist, and practical `/goal` prompts.

`codex-goal-scaffold` creates that baseline locally. It does not require API keys, network access, the OpenAI API, or the GitHub API.

## Live Demo

Live demo:
`https://phase-shift-lab.github.io/codex-goal-scaffold/`

## Installation

From a local checkout:

```bash
python -m pip install -e ".[dev]"
```

## Quick Start

```bash
codex-goal-scaffold init my-oss-tool --type python-cli --license MIT --description "A small CLI tool for maintainers"

cd my-oss-tool
python -m pytest

codex-goal-scaffold doctor
```

## Commands

```bash
codex-goal-scaffold init my-tool --type python-cli --license MIT
codex-goal-scaffold init my-tool --type node-cli --license Apache-2.0
codex-goal-scaffold init my-tool --type generic --license none --dry-run
codex-goal-scaffold doctor
codex-goal-scaffold doctor --json
codex-goal-scaffold templates
```

## Generated Files

Common files:

- `README.md`
- `LICENSE`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `CODE_OF_CONDUCT.md`
- `AGENTS.md`
- `.gitignore`
- `.github/workflows/ci.yml`
- `.github/ISSUE_TEMPLATE/bug_report.md`
- `.github/ISSUE_TEMPLATE/feature_request.md`
- `.github/ISSUE_TEMPLATE/docs_issue.md`
- `.github/pull_request_template.md`
- `docs/release-checklist.md`
- `docs/codex-goals/initial-mvp.md`
- `docs/codex-goals/bugfix.md`
- `docs/codex-goals/refactor.md`
- `docs/codex-goals/release-prep.md`
- `examples/README.md`

For `python-cli`, it also generates `pyproject.toml`, `src/<package_name>/`, and `tests/test_smoke.py`.

For `node-cli`, it also generates `package.json`, `src/index.js`, and `tests/smoke.test.js`.

For `generic`, it generates maintainer docs and GitHub project files only.

## Examples

Preview without writing files:

```bash
codex-goal-scaffold init my-tool --dry-run
```

Check repository readiness:

```bash
codex-goal-scaffold doctor --json
```

List reusable built-in templates:

```bash
codex-goal-scaffold templates
```

## Development Setup

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m codex_goal_scaffold --help
```

## Testing

Run:

```bash
python -m pytest
```

The test suite covers CLI help, scaffold creation, dry-run behavior, doctor checks, templates listing, unsafe overwrite handling, and the static docs site files.

## Release Process

Use [`docs/release-checklist.md`](docs/release-checklist.md) before tagging a release.

Release notes are tracked in [`CHANGELOG.md`](CHANGELOG.md).

## Security

See [`SECURITY.md`](SECURITY.md).

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

MIT. See [`LICENSE`](LICENSE).
