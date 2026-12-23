import json

import pytest

import measure

ALPHA_TEXT = "---\nname: alpha\ndescription: First skill does alpha.\n---\n# Alpha\n\nBody.\n"
BETA_TEXT = "---\nname: beta\ndescription: Second skill does beta.\n---\n# Beta\n\nMore body here.\n"


def write_skill(folder, text):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "SKILL.md"
    path.write_text(text, encoding="utf-8")
    return path


@pytest.mark.parametrize(("text", "expected"), [("", 0), ("a", 1), ("abcd", 1), ("abcde", 2)])
def test_tokens_rounds_up(text, expected):
    assert measure.tokens(text) == expected


def test_find_skill_files_skips_ignored_directories(tmp_path):
    root = tmp_path / "skills"
    keep = [root / "SKILL.md", root / "sub" / "SKILL.md"]
    skip = [
        root / ".git" / "SKILL.md",
        root / "node_modules" / "pkg" / "SKILL.md",
        root / "sub" / ".git" / "SKILL.md",
    ]
    for path in keep + skip:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("placeholder\n", encoding="utf-8")
    assert measure.find_skill_files(root) == sorted(keep)


def test_measure_exact_numbers(tmp_path):
    root = tmp_path / "skills"
    write_skill(root / "alpha", ALPHA_TEXT)
    write_skill(root / "beta", BETA_TEXT)
    assert measure.measure([root]) == {
        "folders": [str(root)],
        "skills": 2,
        "unreadable": [],
        "startup_tokens": 16,
        "load_tokens_median": 19,
        "load_tokens_p90": 20,
        "load_tokens_max": 20,
        "all_skills_tokens": 38,
    }


def test_measure_counts_unreadable_front_matter(tmp_path):
    root = tmp_path / "skills"
    write_skill(root / "alpha", ALPHA_TEXT)
    bad = write_skill(root / "bad", "no front matter here\n")
    result = measure.measure([root])
    assert result["skills"] == 1
    assert result["unreadable"] == [str(bad)]
    assert result["startup_tokens"] == 8
    assert result["load_tokens_median"] == 18
    assert result["load_tokens_p90"] == 18
    assert result["load_tokens_max"] == 18
    assert result["all_skills_tokens"] == 18


def test_main_missing_folder_returns_2(tmp_path, capsys):
    missing = tmp_path / "missing"
    assert measure.main([str(missing)]) == 2
    captured = capsys.readouterr()
    assert "not a folder" in captured.err
    assert str(missing) in captured.err
    assert captured.out == ""


def test_main_json_prints_valid_json(tmp_path, capsys):
    root = tmp_path / "skills"
    write_skill(root / "alpha", ALPHA_TEXT)
    assert measure.main(["--json", str(root)]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data == {
        "folders": [str(root)],
        "skills": 1,
        "unreadable": [],
        "startup_tokens": 8,
        "load_tokens_median": 18,
        "load_tokens_p90": 18,
        "load_tokens_max": 18,
        "all_skills_tokens": 18,
    }


def test_main_text_output_lists_unreadable(tmp_path, capsys):
    root = tmp_path / "skills"
    write_skill(root / "alpha", ALPHA_TEXT)
    write_skill(root / "bad", "no front matter here\n")
    assert measure.main([str(root)]) == 0
    out = capsys.readouterr().out
    first_line = out.splitlines()[0]
    assert first_line.startswith("Skills in ") and first_line.endswith(": 1")
    assert "Skipped 1 SKILL.md files without valid front matter" in out


def test_main_defaults_to_module_folders(tmp_path, monkeypatch, capsys):
    skills = tmp_path / "skills"
    curated = tmp_path / "curated"
    write_skill(skills / "alpha", ALPHA_TEXT)
    write_skill(curated / "beta", BETA_TEXT)
    monkeypatch.setattr(measure, "SKILLS_DIR", skills)
    monkeypatch.setattr(measure, "CURATED_DIR", curated)
    monkeypatch.setattr(measure, "ROOT", tmp_path)
    assert measure.main(["--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["folders"] == [str(skills), str(curated)]
    assert data["skills"] == 2
    assert data["all_skills_tokens"] == 38
