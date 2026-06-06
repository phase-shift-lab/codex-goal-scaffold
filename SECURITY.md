# Security Policy

## Supported Versions

Security fixes are considered for the latest released version. Before the first public release, security fixes are handled on `main`.

## Reporting a Vulnerability

If GitHub private vulnerability reporting is enabled for the repository, use it. Otherwise, open a minimal public issue asking for a private reporting channel without including exploit details.

## No Secrets Policy

Do not commit API keys, tokens, passwords, private certificates, `.env` files, or machine-specific secret paths.

## Local-First Security Model

`codex-goal-scaffold` is designed to run locally. The MVP has no runtime network dependency, no OpenAI API dependency, and no GitHub API dependency.

Do not add telemetry, analytics, remote execution, API calls, or network access unless the behavior is explicit, documented, tested, and necessary for the project.
