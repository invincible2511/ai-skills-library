import subprocess
import sys
from pathlib import Path

import pytest

import build_index

REPO = Path(__file__).resolve().parent.parent


def test_check_on_real_repo_exits_zero():
    result = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "build_index.py"), "--check"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_replace_block_replaces_marked_content():
    text = "before\n<!-- skills-index:start -->\nold\n<!-- skills-index:end -->\nafter\n"
    expected = "before\n<!-- skills-index:start -->\nnew\n<!-- skills-index:end -->\nafter\n"
    assert build_index.replace_block(text, "skills-index", "new") == expected


def test_replace_block_missing_markers_raises():
    with pytest.raises(SystemExit):
        build_index.replace_block("no markers here\n", "skills-index", "new")


def test_main_check_detects_stale_file(tmp_path, monkeypatch, capsys):
    target = tmp_path / "README.md"
    target.write_text("old\n", encoding="utf-8")
    monkeypatch.setattr(build_index, "ROOT", tmp_path)
    monkeypatch.setattr(build_index, "expected_files", lambda: {target: "new\n"})
    monkeypatch.setattr(sys, "argv", ["build_index.py", "--check"])

    assert build_index.main() == 1
    out = capsys.readouterr().out
    assert "Out of date" in out
    assert "README.md" in out
    assert target.read_text(encoding="utf-8") == "old\n"


def test_main_without_check_writes_stale_file(tmp_path, monkeypatch, capsys):
    target = tmp_path / "README.md"
    target.write_text("old\n", encoding="utf-8")
    monkeypatch.setattr(build_index, "ROOT", tmp_path)
    monkeypatch.setattr(build_index, "expected_files", lambda: {target: "new\n"})
    monkeypatch.setattr(sys, "argv", ["build_index.py"])

    assert build_index.main() == 0
    assert target.read_text(encoding="utf-8") == "new\n"
    assert "updated README.md" in capsys.readouterr().out
