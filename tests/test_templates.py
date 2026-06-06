from codex_goal_scaffold.cli import main
from codex_goal_scaffold.templates import list_template_names


def test_templates_command_lists_templates(capsys):
    assert main(["templates"]) == 0

    output = capsys.readouterr().out
    assert "Built-in templates" in output
    assert "docs/codex-goals/initial-mvp.md" in output
    assert "project-type/python-cli" in output


def test_template_registry_contains_required_goal_templates():
    names = set(list_template_names())

    assert "docs/codex-goals/initial-mvp.md" in names
    assert "docs/codex-goals/bugfix.md" in names
    assert "docs/codex-goals/refactor.md" in names
    assert "docs/codex-goals/release-prep.md" in names
