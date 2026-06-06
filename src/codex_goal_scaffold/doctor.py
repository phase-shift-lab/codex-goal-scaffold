from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CheckResult:
    id: str
    label: str
    path: str
    ok: bool


def analyze_repository(root: Path) -> list[CheckResult]:
    root = root.resolve()

    def exists(relative_path: str) -> bool:
        return (root / relative_path).exists()

    workflows = root / ".github" / "workflows"
    issue_templates = root / ".github" / "ISSUE_TEMPLATE"
    pr_templates = [
        root / ".github" / "pull_request_template.md",
        root / ".github" / "PULL_REQUEST_TEMPLATE.md",
        root / "PULL_REQUEST_TEMPLATE.md",
    ]

    return [
        CheckResult("readme", "README", "README.md", exists("README.md")),
        CheckResult("license", "License", "LICENSE", exists("LICENSE")),
        CheckResult("changelog", "Changelog", "CHANGELOG.md", exists("CHANGELOG.md")),
        CheckResult("contributing", "Contributing guide", "CONTRIBUTING.md", exists("CONTRIBUTING.md")),
        CheckResult("security", "Security policy", "SECURITY.md", exists("SECURITY.md")),
        CheckResult("agents", "Agent instructions", "AGENTS.md", exists("AGENTS.md")),
        CheckResult(
            "github_workflows",
            "GitHub Actions workflows",
            ".github/workflows",
            workflows.is_dir() and any(path.suffix in {".yml", ".yaml"} for path in workflows.iterdir()),
        ),
        CheckResult(
            "issue_templates",
            "Issue templates",
            ".github/ISSUE_TEMPLATE",
            issue_templates.is_dir() and any(path.suffix == ".md" for path in issue_templates.iterdir()),
        ),
        CheckResult(
            "pr_template",
            "Pull request template",
            ".github/pull_request_template.md",
            any(path.exists() for path in pr_templates),
        ),
        CheckResult("tests", "Tests directory", "tests", (root / "tests").is_dir()),
        CheckResult(
            "release_checklist",
            "Release checklist",
            "docs/release-checklist.md",
            exists("docs/release-checklist.md"),
        ),
    ]


def report_to_dict(root: Path, checks: list[CheckResult]) -> dict[str, object]:
    missing = [check.id for check in checks if not check.ok]
    return {
        "root": str(root.resolve()),
        "healthy": not missing,
        "missing": missing,
        "checks": [
            {
                "id": check.id,
                "label": check.label,
                "path": check.path,
                "ok": check.ok,
            }
            for check in checks
        ],
    }


def format_json_report(root: Path, checks: list[CheckResult]) -> str:
    return json.dumps(report_to_dict(root, checks), indent=2, sort_keys=True)


def format_human_report(root: Path, checks: list[CheckResult]) -> str:
    lines = [
        "codex-goal-scaffold doctor",
        f"Root: {root.resolve()}",
        "",
    ]
    for check in checks:
        marker = "OK" if check.ok else "MISSING"
        lines.append(f"[{marker}] {check.label}: {check.path}")
    missing = [check for check in checks if not check.ok]
    lines.append("")
    if missing:
        lines.append(f"Repository health: incomplete ({len(missing)} missing)")
    else:
        lines.append("Repository health: healthy")
    return "\n".join(lines)
