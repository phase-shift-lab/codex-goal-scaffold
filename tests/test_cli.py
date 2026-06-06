import pytest

from codex_goal_scaffold.cli import main


def test_cli_help_runs(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])

    assert exc.value.code == 0
    assert "codex-goal-scaffold" in capsys.readouterr().out


def test_invalid_project_type_fails_gracefully(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["init", "bad-tool", "--type", "invalid"])

    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err
