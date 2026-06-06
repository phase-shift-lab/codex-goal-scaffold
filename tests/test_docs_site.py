from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_docs_site_files_exist():
    expected = [
        "docs/index.html",
        "docs/style.css",
        "docs/app.js",
        "docs/README.md",
        "docs/examples/terminal-demo.txt",
        "docs/examples/generated-tree.txt",
        "docs/examples/doctor-report.txt",
        "docs/examples/sample-readme.md",
        "docs/examples/sample-agents.md",
        "docs/examples/sample-security.md",
        "docs/examples/sample-ci.yml",
    ]

    for relative_path in expected:
        assert (ROOT / relative_path).exists(), relative_path


def test_docs_site_has_no_external_assets():
    index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    app = (ROOT / "docs/app.js").read_text(encoding="utf-8")

    assert '<script src="http' not in index
    assert '<link rel="stylesheet" href="http' not in index
    assert "<form" not in index.lower()
    assert "fetch(" not in app
