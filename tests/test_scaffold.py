from codex_goal_scaffold.cli import main


def test_init_creates_expected_python_cli_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert (
        main(
            [
                "init",
                "my-oss-tool",
                "--type",
                "python-cli",
                "--license",
                "MIT",
                "--description",
                "A small CLI tool for maintainers",
            ]
        )
        == 0
    )

    project = tmp_path / "my-oss-tool"
    expected = [
        "README.md",
        "LICENSE",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        "AGENTS.md",
        ".github/workflows/ci.yml",
        ".github/ISSUE_TEMPLATE/bug_report.md",
        ".github/ISSUE_TEMPLATE/feature_request.md",
        ".github/ISSUE_TEMPLATE/docs_issue.md",
        ".github/pull_request_template.md",
        "docs/release-checklist.md",
        "docs/codex-goals/initial-mvp.md",
        "docs/codex-goals/bugfix.md",
        "docs/codex-goals/refactor.md",
        "docs/codex-goals/release-prep.md",
        "examples/README.md",
        "pyproject.toml",
        "src/my_oss_tool/__init__.py",
        "src/my_oss_tool/cli.py",
        "tests/test_smoke.py",
    ]

    for relative_path in expected:
        assert (project / relative_path).exists(), relative_path


def test_init_dry_run_writes_no_files(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    assert main(["init", "dry-tool", "--dry-run"]) == 0

    output = capsys.readouterr().out
    assert "Would create" in output
    assert "README.md" in output
    assert not (tmp_path / "dry-tool").exists()


def test_init_refuses_overwrite_without_force(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    project = tmp_path / "existing-tool"
    project.mkdir()
    (project / "README.md").write_text("user content\n", encoding="utf-8")

    assert main(["init", "existing-tool"]) == 1

    assert "refusing to overwrite" in capsys.readouterr().err
    assert (project / "README.md").read_text(encoding="utf-8") == "user content\n"


def test_init_force_allows_overwrite(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    project = tmp_path / "existing-tool"
    project.mkdir()
    (project / "README.md").write_text("old\n", encoding="utf-8")

    assert main(["init", "existing-tool", "--force"]) == 0

    assert (project / "README.md").read_text(encoding="utf-8") != "old\n"
