const previews = {
  readme: `# my-oss-tool

A small CLI tool for maintainers.

## Tagline

A maintainable OSS repository scaffolded for Codex-driven development.

## Quick Start

\`\`\`bash
python -m pip install -e ".[dev]"
my-oss-tool --help
\`\`\`

## Generated Files

- README.md
- LICENSE
- CHANGELOG.md
- CONTRIBUTING.md
- SECURITY.md
- AGENTS.md
- .github/workflows/ci.yml
- docs/release-checklist.md
- docs/codex-goals/

## License

MIT
`,
  agents: `# AGENTS.md

## Project Purpose

\`my-oss-tool\` is an OSS project maintained with small, reviewable changes and Codex-assisted workflows.

## Coding Style

- Prefer clear standard-library code before adding dependencies.
- Keep functions focused and names explicit.
- Use cross-platform path handling.
- Keep generated changes deterministic.

## Safety Rules

- Do not commit secrets, tokens, credentials, or private local paths.
- Do not make network calls unless explicitly requested.
- Do not automate spam, fake activity, fake metrics, or misleading social proof.
- Keep generated changes small and reviewable.
`,
  security: `# Security Policy

## Supported Versions

Security fixes are considered for the latest released version of \`my-oss-tool\`.

## Reporting a Vulnerability

If GitHub private vulnerability reporting is enabled, use it. Otherwise, open a minimal public issue asking for a private reporting channel without including exploit details.

## No Secrets Policy

Do not commit API keys, tokens, passwords, private certificates, or machine-specific secret paths.

## Local-First Security Model

This project is intended to run locally by default. Do not add network calls, telemetry, or external service dependencies unless the behavior is explicit, documented, and tested.
`,
  ci: `name: CI

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.11", "3.12", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: \${{ matrix.python-version }}
      - run: python -m pip install --upgrade pip
      - run: python -m pip install -e ".[dev]"
      - run: python -m pytest
`
};

const previewContent = document.querySelector("#preview-content");
const tabs = document.querySelectorAll("[data-preview]");

function setPreview(name) {
  previewContent.textContent = previews[name];
  tabs.forEach((tab) => {
    const isActive = tab.dataset.preview === name;
    tab.classList.toggle("is-active", isActive);
    tab.setAttribute("aria-selected", String(isActive));
  });
}

tabs.forEach((tab) => {
  tab.addEventListener("click", () => setPreview(tab.dataset.preview));
});

setPreview("readme");
