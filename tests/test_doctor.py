import json

from codex_goal_scaffold.cli import main
from codex_goal_scaffold.doctor import analyze_repository, report_to_dict


def test_doctor_detects_missing_files(tmp_path):
    report = report_to_dict(tmp_path, analyze_repository(tmp_path))

    assert report["healthy"] is False
    assert "readme" in report["missing"]
    assert "release_checklist" in report["missing"]


def test_doctor_detects_generated_scaffold_as_healthy(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert main(["init", "healthy-tool", "--type", "python-cli"]) == 0
    capsys.readouterr()

    monkeypatch.chdir(tmp_path / "healthy-tool")
    assert main(["doctor", "--json"]) == 0

    report = json.loads(capsys.readouterr().out)
    assert report["healthy"] is True
    assert report["missing"] == []
