from __future__ import annotations

from dataclasses import dataclass
from textwrap import dedent


SUPPORTED_PROJECT_TYPES = ("python-cli", "node-cli", "generic")
SUPPORTED_LICENSES = ("MIT", "Apache-2.0", "none")


@dataclass(frozen=True)
class TemplateContext:
    project_name: str
    package_name: str
    project_type: str
    license_id: str
    description: str
    author: str

    @property
    def license_label(self) -> str:
        if self.license_id == "none":
            return "No license selected"
        return self.license_id


TEMPLATE_NAMES = (
    "project-type/python-cli",
    "project-type/node-cli",
    "project-type/generic",
    "maintainer/README.md",
    "maintainer/AGENTS.md",
    "maintainer/CONTRIBUTING.md",
    "maintainer/SECURITY.md",
    "maintainer/CHANGELOG.md",
    "maintainer/CODE_OF_CONDUCT.md",
    "github/workflows/ci.yml",
    "github/ISSUE_TEMPLATE/bug_report.md",
    "github/ISSUE_TEMPLATE/feature_request.md",
    "github/ISSUE_TEMPLATE/docs_issue.md",
    "github/pull_request_template.md",
    "docs/release-checklist.md",
    "docs/codex-goals/initial-mvp.md",
    "docs/codex-goals/bugfix.md",
    "docs/codex-goals/refactor.md",
    "docs/codex-goals/release-prep.md",
    "license/MIT",
    "license/Apache-2.0",
)


def list_template_names() -> tuple[str, ...]:
    return TEMPLATE_NAMES


def render_readme(ctx: TemplateContext) -> str:
    install_block = ""
    if ctx.project_type == "python-cli":
        install_block = dedent(
            f"""
            ```bash
            python -m pip install -e ".[dev]"
            {ctx.project_name} --help
            ```
            """
        ).strip()
    elif ctx.project_type == "node-cli":
        install_block = dedent(
            """
            ```bash
            npm install
            npm test
            ```
            """
        ).strip()
    else:
        install_block = "Use this repository structure as the starting point for your project."

    return dedent(
        f"""
        # {ctx.project_name}

        {ctx.description}

        ## Tagline

        A maintainable OSS repository scaffolded for Codex-driven development.

        ## Problem Statement

        Agent-assisted development works best when the repository has clear maintainer files, tests, safety rules, and repeatable release steps. This project starts with those files in place so future changes are easier to review.

        ## Installation

        {install_block}

        ## Quick Start

        ```bash
        # Review the maintainer docs first.
        cat AGENTS.md

        # Run the project checks for your stack.
        ```

        ## Commands

        Document the main commands for this project here.

        ## Examples

        Add realistic examples under `examples/` as the project grows.

        ## Generated Files

        This scaffold includes:

        - `README.md`
        - `LICENSE`
        - `CHANGELOG.md`
        - `CONTRIBUTING.md`
        - `SECURITY.md`
        - `CODE_OF_CONDUCT.md`
        - `AGENTS.md`
        - `.github/workflows/ci.yml`
        - `.github/ISSUE_TEMPLATE/`
        - `.github/pull_request_template.md`
        - `docs/release-checklist.md`
        - `docs/codex-goals/`
        - `examples/`

        ## Development Setup

        Keep local development reproducible and avoid adding network calls unless the project explicitly requires them.

        ## Testing

        Run the smallest relevant test first, then broaden coverage when behavior changes.

        ## Release Process

        Follow [`docs/release-checklist.md`](docs/release-checklist.md) before tagging a release.

        ## Security

        See [`SECURITY.md`](SECURITY.md).

        ## Contributing

        See [`CONTRIBUTING.md`](CONTRIBUTING.md).

        ## License

        {ctx.license_label}
        """
    ).strip() + "\n"


def render_agents(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # AGENTS.md

        ## Project Purpose

        `{ctx.project_name}` is an OSS project maintained with small, reviewable changes and Codex-assisted workflows.

        ## Coding Style

        - Prefer clear standard-library code before adding dependencies.
        - Keep functions focused and names explicit.
        - Use cross-platform path handling.
        - Keep generated changes deterministic.

        ## Testing Expectations

        - Add or update tests when behavior changes.
        - Run the smallest relevant test first.
        - Document any test that could not be run.

        ## Safety Rules

        - Do not commit secrets, tokens, credentials, or private local paths.
        - Do not make network calls unless explicitly requested.
        - Do not automate spam, fake activity, fake metrics, or misleading social proof.
        - Do not overwrite user changes without explicit intent.
        - Keep generated changes small and reviewable.
        - Update docs when user-facing behavior changes.
        """
    ).strip() + "\n"


def render_contributing(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Contributing

        Thanks for considering a contribution to `{ctx.project_name}`.

        ## Local Setup

        Clone the repository, install the project dependencies for its stack, and run the test command before opening a pull request.

        ## Run Tests

        Start with the smallest relevant test. For Python projects, prefer:

        ```bash
        python -m pytest
        ```

        For Node projects, prefer:

        ```bash
        npm test
        ```

        ## Issue Workflow

        - Search existing issues first.
        - Use the bug, feature, or docs template.
        - Include reproduction steps for bugs.

        ## Pull Request Workflow

        - Keep PRs focused.
        - Explain the reason for the change.
        - Include tests or a clear reason tests are not applicable.
        - Update documentation when behavior changes.

        ## Commit Style

        Use short imperative commit messages, for example `add doctor checks` or `fix dry-run output`.

        ## Release Checklist

        See [`docs/release-checklist.md`](docs/release-checklist.md).
        """
    ).strip() + "\n"


def render_security(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Security Policy

        ## Supported Versions

        Security fixes are considered for the latest released version of `{ctx.project_name}`.

        ## Reporting a Vulnerability

        If GitHub private vulnerability reporting is enabled, use it. Otherwise, open a minimal public issue asking for a private reporting channel without including exploit details.

        ## No Secrets Policy

        Do not commit API keys, tokens, passwords, private certificates, or machine-specific secret paths.

        ## Local-First Security Model

        This project is intended to run locally by default. Do not add network calls, telemetry, or external service dependencies unless the behavior is explicit, documented, and tested.
        """
    ).strip() + "\n"


def render_changelog(ctx: TemplateContext) -> str:
    return dedent(
        """
        # Changelog

        All notable changes to this project will be documented in this file.

        The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows semantic versioning where practical.

        ## [0.1.0] - Unreleased

        ### Added

        - Initial OSS scaffold.
        - Maintainer documentation.
        - CI workflow.
        - Reusable Codex goal prompt templates.
        """
    ).strip() + "\n"


def render_code_of_conduct(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Code of Conduct

        This project aims to be a practical, respectful place for maintainers and contributors.

        ## Expected Behavior

        - Be direct and constructive.
        - Assume good intent while staying accountable for impact.
        - Keep technical criticism focused on the work.

        ## Unacceptable Behavior

        Harassment, abuse, threats, discrimination, and deliberate disruption are not acceptable.

        ## Enforcement

        Maintainers may remove comments, close issues, or restrict participation when behavior makes the project unsafe or unproductive.
        """
    ).strip() + "\n"


def render_gitignore(ctx: TemplateContext) -> str:
    common = [
        ".DS_Store",
        "Thumbs.db",
        ".env",
        ".env.*",
        "!.env.example",
        "*.log",
        "tmp/",
        "cache/",
        "dist/",
        "build/",
    ]
    if ctx.project_type == "python-cli":
        common.extend(
            [
                "__pycache__/",
                "*.py[cod]",
                ".pytest_cache/",
                ".mypy_cache/",
                ".ruff_cache/",
                ".venv/",
                "*.egg-info/",
            ]
        )
    if ctx.project_type == "node-cli":
        common.extend(["node_modules/", "coverage/", "npm-debug.log*"])
    return "\n".join(common) + "\n"


def render_ci(ctx: TemplateContext) -> str:
    if ctx.project_type == "python-cli":
        return dedent(
            """
            name: CI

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
                      python-version: ${{ matrix.python-version }}
                  - run: python -m pip install --upgrade pip
                  - run: python -m pip install -e ".[dev]"
                  - run: python -m pytest
            """
        ).strip() + "\n"
    if ctx.project_type == "node-cli":
        return dedent(
            """
            name: CI

            on:
              push:
                branches: [main]
              pull_request:

            jobs:
              test:
                runs-on: ubuntu-latest
                steps:
                  - uses: actions/checkout@v4
                  - uses: actions/setup-node@v4
                    with:
                      node-version: "22"
                  - run: npm install
                  - run: npm test
            """
        ).strip() + "\n"
    return dedent(
        """
        name: CI

        on:
          push:
            branches: [main]
          pull_request:

        jobs:
          repository-checks:
            runs-on: ubuntu-latest
            steps:
              - uses: actions/checkout@v4
              - run: test -f README.md
              - run: test -f AGENTS.md
              - run: test -f docs/release-checklist.md
        """
    ).strip() + "\n"


def render_bug_report(ctx: TemplateContext) -> str:
    return dedent(
        """
        ---
        name: Bug report
        about: Report a reproducible problem
        labels: bug
        ---

        ## Summary

        What happened?

        ## Steps to Reproduce

        1.
        2.
        3.

        ## Expected Behavior

        What did you expect?

        ## Actual Behavior

        What happened instead?

        ## Environment

        - OS:
        - Runtime version:
        - Project version:
        """
    ).strip() + "\n"


def render_feature_request(ctx: TemplateContext) -> str:
    return dedent(
        """
        ---
        name: Feature request
        about: Suggest a focused improvement
        labels: enhancement
        ---

        ## Problem

        What problem should this solve?

        ## Proposed Solution

        What would you like to change?

        ## Alternatives

        What alternatives have you considered?

        ## Scope

        What should stay out of scope?
        """
    ).strip() + "\n"


def render_docs_issue(ctx: TemplateContext) -> str:
    return dedent(
        """
        ---
        name: Docs issue
        about: Report unclear, missing, or incorrect documentation
        labels: documentation
        ---

        ## Page or File

        Which document needs attention?

        ## Problem

        What is unclear, missing, or incorrect?

        ## Suggested Fix

        What would make it clearer?
        """
    ).strip() + "\n"


def render_pr_template(ctx: TemplateContext) -> str:
    return dedent(
        """
        ## Summary

        Describe the change and why it is needed.

        ## Checks

        - [ ] Tests added or updated, or not applicable
        - [ ] Documentation updated, or not applicable
        - [ ] No secrets, tokens, or private local paths included
        - [ ] Changes are focused and reviewable

        ## Notes

        Add reviewer context, risks, or follow-up work.
        """
    ).strip() + "\n"


def render_release_checklist(ctx: TemplateContext) -> str:
    return dedent(
        """
        # Release Checklist

        Use this checklist before tagging a release.

        - [ ] Run tests.
        - [ ] Run the repository doctor or equivalent maintainer check.
        - [ ] Update `CHANGELOG.md`.
        - [ ] Verify README examples.
        - [ ] Confirm no secrets or private local paths are present.
        - [ ] Tag the release.
        - [ ] Publish the GitHub release notes.
        """
    ).strip() + "\n"


def render_goal_initial_mvp(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Codex Goal: Initial MVP

        Goal: build the smallest useful MVP for `{ctx.project_name}`.

        Completion criteria:

        - Core command or workflow works locally.
        - README quick start is accurate.
        - Tests cover the main success path and one failure path.
        - No secrets, fake metrics, or external automation are added.

        Scope:

        - Keep changes small and reviewable.
        - Prefer standard-library code unless a dependency is clearly justified.
        - Update docs when behavior changes.

        Verification:

        - Run the smallest relevant tests.
        - Run the documented quick-start command.
        - Report any checks that could not be run.
        """
    ).strip() + "\n"


def render_goal_bugfix(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Codex Goal: Bugfix

        Goal: fix a confirmed bug in `{ctx.project_name}` with the smallest safe change.

        Before editing:

        - Reproduce or explain the failure.
        - Identify the likely owner file.
        - Avoid unrelated refactors.

        Completion criteria:

        - Bug is fixed.
        - A regression test is added or updated when practical.
        - Existing behavior outside the bug remains unchanged.

        Verification:

        - Run the regression test.
        - Run any nearby existing tests.
        """
    ).strip() + "\n"


def render_goal_refactor(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Codex Goal: Refactor

        Goal: improve internal structure in `{ctx.project_name}` without changing user-facing behavior.

        Guardrails:

        - State the behavior-preserving boundary before editing.
        - Keep the diff focused.
        - Do not combine refactor work with feature changes.

        Completion criteria:

        - Public behavior is unchanged.
        - Tests still pass.
        - The new structure is easier to maintain or removes meaningful duplication.

        Verification:

        - Run tests that cover the touched code.
        - Compare CLI output or documented examples when relevant.
        """
    ).strip() + "\n"


def render_goal_release_prep(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        # Codex Goal: Release Prep

        Goal: prepare `{ctx.project_name}` for a release.

        Checklist:

        - Run tests.
        - Run repository doctor checks.
        - Update `CHANGELOG.md`.
        - Verify README examples.
        - Review `SECURITY.md` and `CONTRIBUTING.md`.
        - Confirm no secrets or private local paths are present.

        Completion criteria:

        - Release notes are ready.
        - Version references are consistent.
        - Known limitations are documented.
        """
    ).strip() + "\n"


def render_examples_readme(ctx: TemplateContext) -> str:
    return dedent(
        """
        # Examples

        Add small, realistic examples here as the project grows.
        """
    ).strip() + "\n"


def render_mit_license(ctx: TemplateContext) -> str:
    holder = ctx.author if ctx.author else f"{ctx.project_name} contributors"
    return dedent(
        f"""
        MIT License

        Copyright (c) 2026 {holder}

        Permission is hereby granted, free of charge, to any person obtaining a copy
        of this software and associated documentation files (the "Software"), to deal
        in the Software without restriction, including without limitation the rights
        to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
        copies of the Software, and to permit persons to whom the Software is
        furnished to do so, subject to the following conditions:

        The above copyright notice and this permission notice shall be included in all
        copies or substantial portions of the Software.

        THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
        IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
        FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
        AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
        LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
        OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
        SOFTWARE.
        """
    ).strip() + "\n"


def render_apache_license(ctx: TemplateContext) -> str:
    holder = ctx.author if ctx.author else f"{ctx.project_name} contributors"
    return dedent(
        f"""
        Apache License
        Version 2.0, January 2004
        http://www.apache.org/licenses/

        Copyright 2026 {holder}

        Licensed under the Apache License, Version 2.0 (the "License");
        you may not use this file except in compliance with the License.
        You may obtain a copy of the License at

            http://www.apache.org/licenses/LICENSE-2.0

        Unless required by applicable law or agreed to in writing, software
        distributed under the License is distributed on an "AS IS" BASIS,
        WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
        See the License for the specific language governing permissions and
        limitations under the License.
        """
    ).strip() + "\n"


def render_python_pyproject(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        [build-system]
        requires = ["setuptools>=68"]
        build-backend = "setuptools.build_meta"

        [project]
        name = "{ctx.project_name}"
        version = "0.1.0"
        description = "{ctx.description}"
        readme = "README.md"
        requires-python = ">=3.11"
        license = {{ text = "{ctx.license_label}" }}
        dependencies = []

        [project.optional-dependencies]
        dev = ["pytest>=8"]

        [project.scripts]
        {ctx.project_name} = "{ctx.package_name}.cli:main"

        [tool.setuptools.packages.find]
        where = ["src"]

        [tool.pytest.ini_options]
        testpaths = ["tests"]
        addopts = "-q"
        """
    ).strip() + "\n"


def render_python_init(ctx: TemplateContext) -> str:
    return '__version__ = "0.1.0"\n'


def render_python_cli(ctx: TemplateContext) -> str:
    return dedent(
        f'''
        from __future__ import annotations

        import argparse


        def build_parser() -> argparse.ArgumentParser:
            parser = argparse.ArgumentParser(
                prog="{ctx.project_name}",
                description="{ctx.description}",
            )
            parser.add_argument("--version", action="store_true", help="show version and exit")
            return parser


        def main(argv: list[str] | None = None) -> int:
            parser = build_parser()
            args = parser.parse_args(argv)
            if args.version:
                print("0.1.0")
                return 0
            parser.print_help()
            return 0


        if __name__ == "__main__":
            raise SystemExit(main())
        '''
    ).strip() + "\n"


def render_python_smoke_test(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        from {ctx.package_name}.cli import main


        def test_help_runs(capsys):
            assert main([]) == 0
            assert "{ctx.project_name}" in capsys.readouterr().out
        """
    ).strip() + "\n"


def render_node_package_json(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        {{
          "name": "{ctx.project_name}",
          "version": "0.1.0",
          "description": "{ctx.description}",
          "private": false,
          "license": "{ctx.license_label}",
          "type": "commonjs",
          "bin": {{
            "{ctx.project_name}": "src/index.js"
          }},
          "scripts": {{
            "test": "node tests/smoke.test.js"
          }}
        }}
        """
    ).strip() + "\n"


def render_node_index(ctx: TemplateContext) -> str:
    return dedent(
        f"""
        #!/usr/bin/env node

        console.log("{ctx.project_name} 0.1.0");
        """
    ).strip() + "\n"


def render_node_smoke_test(ctx: TemplateContext) -> str:
    return dedent(
        """
        const assert = require("node:assert");

        assert.equal(1 + 1, 2);
        """
    ).strip() + "\n"
