from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .paths import package_name_from_project, relpath_to_parts, validate_project_name
from .templates import (
    SUPPORTED_LICENSES,
    SUPPORTED_PROJECT_TYPES,
    TemplateContext,
    render_agents,
    render_apache_license,
    render_bug_report,
    render_changelog,
    render_ci,
    render_code_of_conduct,
    render_contributing,
    render_docs_issue,
    render_examples_readme,
    render_feature_request,
    render_gitignore,
    render_goal_bugfix,
    render_goal_initial_mvp,
    render_goal_refactor,
    render_goal_release_prep,
    render_mit_license,
    render_node_index,
    render_node_package_json,
    render_node_smoke_test,
    render_pr_template,
    render_python_cli,
    render_python_init,
    render_python_pyproject,
    render_python_smoke_test,
    render_readme,
    render_release_checklist,
    render_security,
)


@dataclass(frozen=True)
class ScaffoldOptions:
    project_name: str
    project_type: str = "python-cli"
    license_id: str = "MIT"
    description: str | None = None
    author: str | None = None


@dataclass(frozen=True)
class FileSpec:
    relative_path: str
    content: str


@dataclass(frozen=True)
class ScaffoldResult:
    root: Path
    files: tuple[str, ...]
    dry_run: bool


class UnsafeOverwriteError(RuntimeError):
    def __init__(self, conflicts: list[str]) -> None:
        self.conflicts = conflicts
        super().__init__("refusing to overwrite existing files")


def build_context(options: ScaffoldOptions) -> TemplateContext:
    validate_project_name(options.project_name)
    if options.project_type not in SUPPORTED_PROJECT_TYPES:
        raise ValueError(f"unsupported project type: {options.project_type}")
    if options.license_id not in SUPPORTED_LICENSES:
        raise ValueError(f"unsupported license: {options.license_id}")

    description = (
        options.description
        or "A maintainable OSS project scaffolded for Codex-driven development."
    )
    return TemplateContext(
        project_name=options.project_name,
        package_name=package_name_from_project(options.project_name),
        project_type=options.project_type,
        license_id=options.license_id,
        description=description,
        author=options.author or "",
    )


def build_file_specs(options: ScaffoldOptions) -> tuple[FileSpec, ...]:
    ctx = build_context(options)
    specs = [
        FileSpec("README.md", render_readme(ctx)),
        FileSpec("CHANGELOG.md", render_changelog(ctx)),
        FileSpec("CONTRIBUTING.md", render_contributing(ctx)),
        FileSpec("SECURITY.md", render_security(ctx)),
        FileSpec("CODE_OF_CONDUCT.md", render_code_of_conduct(ctx)),
        FileSpec("AGENTS.md", render_agents(ctx)),
        FileSpec(".gitignore", render_gitignore(ctx)),
        FileSpec(".github/workflows/ci.yml", render_ci(ctx)),
        FileSpec(".github/ISSUE_TEMPLATE/bug_report.md", render_bug_report(ctx)),
        FileSpec(".github/ISSUE_TEMPLATE/feature_request.md", render_feature_request(ctx)),
        FileSpec(".github/ISSUE_TEMPLATE/docs_issue.md", render_docs_issue(ctx)),
        FileSpec(".github/pull_request_template.md", render_pr_template(ctx)),
        FileSpec("docs/release-checklist.md", render_release_checklist(ctx)),
        FileSpec("docs/codex-goals/initial-mvp.md", render_goal_initial_mvp(ctx)),
        FileSpec("docs/codex-goals/bugfix.md", render_goal_bugfix(ctx)),
        FileSpec("docs/codex-goals/refactor.md", render_goal_refactor(ctx)),
        FileSpec("docs/codex-goals/release-prep.md", render_goal_release_prep(ctx)),
        FileSpec("examples/README.md", render_examples_readme(ctx)),
    ]

    if ctx.license_id == "MIT":
        specs.append(FileSpec("LICENSE", render_mit_license(ctx)))
    elif ctx.license_id == "Apache-2.0":
        specs.append(FileSpec("LICENSE", render_apache_license(ctx)))

    if ctx.project_type == "python-cli":
        specs.extend(
            [
                FileSpec("pyproject.toml", render_python_pyproject(ctx)),
                FileSpec(f"src/{ctx.package_name}/__init__.py", render_python_init(ctx)),
                FileSpec(f"src/{ctx.package_name}/cli.py", render_python_cli(ctx)),
                FileSpec("tests/test_smoke.py", render_python_smoke_test(ctx)),
            ]
        )
    elif ctx.project_type == "node-cli":
        specs.extend(
            [
                FileSpec("package.json", render_node_package_json(ctx)),
                FileSpec("src/index.js", render_node_index(ctx)),
                FileSpec("tests/smoke.test.js", render_node_smoke_test(ctx)),
            ]
        )

    return tuple(sorted(specs, key=lambda item: item.relative_path))


def scaffold_project(
    target_root: Path,
    options: ScaffoldOptions,
    *,
    dry_run: bool = False,
    force: bool = False,
) -> ScaffoldResult:
    specs = build_file_specs(options)
    files = tuple(spec.relative_path for spec in specs)

    if dry_run:
        return ScaffoldResult(root=target_root, files=files, dry_run=True)

    conflicts = [
        spec.relative_path
        for spec in specs
        if (target_root / Path(*relpath_to_parts(spec.relative_path))).exists()
    ]
    if conflicts and not force:
        raise UnsafeOverwriteError(conflicts)

    for spec in specs:
        path = target_root / Path(*relpath_to_parts(spec.relative_path))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(spec.content, encoding="utf-8", newline="\n")

    return ScaffoldResult(root=target_root, files=files, dry_run=False)
