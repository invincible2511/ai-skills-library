import io
import re
import zipfile
from pathlib import Path

import pytest

import build_docs
from library import ROOT, load_curated_sources, load_original_skills, load_roles, split_front_matter

JUNK_PARTS = {"__pycache__", "node_modules", ".venv", ".DS_Store"}


def build(docs: Path) -> None:
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(build_docs, "DOCS", docs)
        mp.setattr(build_docs, "DOWNLOADS", docs / "downloads")
        sources = load_curated_sources()
        build_docs.build_downloads(load_original_skills(), sources)
        build_docs.build_pick(load_roles(), load_original_skills(), sources)


@pytest.fixture(scope="module")
def docs(tmp_path_factory):
    path = tmp_path_factory.mktemp("docs")
    build(path)
    return path


def all_skill_folders() -> list[Path]:
    folders = [s.path for skills in load_original_skills().values() for s in skills]
    return folders + [ROOT / s["path"] for s in load_curated_sources()]


def test_every_skill_zip_has_folder_at_top(docs):
    for folder in all_skill_folders():
        name = folder.name
        with zipfile.ZipFile(docs / "downloads" / f"{name}.zip") as zf:
            entries = zf.namelist()
            assert all(e.startswith(f"{name}/") for e in entries), name
            assert f"{name}/SKILL.md" in entries, name
            assert f"{name}/PROMPT.md" not in entries, name
            assert not any(JUNK_PARTS.intersection(e.split("/")) for e in entries), name
            meta, _ = split_front_matter(zf.read(f"{name}/SKILL.md").decode("utf-8"))
            assert meta["name"] == name


def test_skill_zip_has_every_other_file(docs):
    for folder in all_skill_folders():
        expected = {
            f"{folder.name}/{p.relative_to(folder).as_posix()}"
            for p in folder.rglob("*")
            if p.is_file()
            and p.relative_to(folder).as_posix() != "PROMPT.md"
            and not JUNK_PARTS.intersection(p.relative_to(folder).parts)
        }
        with zipfile.ZipFile(docs / "downloads" / f"{folder.name}.zip") as zf:
            assert set(zf.namelist()) == expected, folder.name


def test_builds_are_byte_identical(docs, tmp_path):
    build(tmp_path)
    first = sorted(p.name for p in (docs / "downloads").iterdir())
    assert first == sorted(p.name for p in (tmp_path / "downloads").iterdir())
    for name in first:
        assert (docs / "downloads" / name).read_bytes() == (tmp_path / "downloads" / name).read_bytes(), name


def test_role_zip_holds_exactly_its_skills(docs):
    for role_id, skills in load_original_skills().items():
        with zipfile.ZipFile(docs / "downloads" / f"{role_id}-skills.zip") as zf:
            assert sorted(zf.namelist()) == sorted(f"{s.folder}.zip" for s in skills)
            for s in skills:
                inner = zf.read(f"{s.folder}.zip")
                assert inner == (docs / "downloads" / f"{s.folder}.zip").read_bytes()
                assert f"{s.folder}/SKILL.md" in zipfile.ZipFile(io.BytesIO(inner)).namelist()


def test_pick_page_lists_every_skill_once(docs):
    text = (docs / "pick.md").read_text(encoding="utf-8")
    pages = re.findall(r"^\| \[[^\]]+\]\(([^)]+/index\.md)\)", text, re.MULTILINE)
    expected = [f"{s.role}/{s.folder}/index.md" for skills in load_original_skills().values() for s in skills]
    expected += [f"curated/{s['name']}/index.md" for s in load_curated_sources()]
    assert sorted(pages) == sorted(expected)
    assert len(pages) == len(set(pages))


def test_pick_page_download_links_exist(docs):
    text = (docs / "pick.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\((downloads/[^)]+)\)", text)
    assert len(links) == len(all_skill_folders()) + len([r for r in load_original_skills().values() if r])
    for link in links:
        assert (docs / link).is_file(), link


def test_skill_files_skips_prompt_and_junk(tmp_path):
    base = tmp_path / "skills"
    folder = base / "demo"
    for rel in [
        "SKILL.md", "LICENSE", "PROMPT.md", "references/guide.md", "scripts/run.py", ".DS_Store",
        "__pycache__/x.pyc", "scripts/__pycache__/run.pyc", "node_modules/pkg/index.js", ".venv/bin/python",
    ]:
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text("x\n", encoding="utf-8")
    assert sorted(build_docs.skill_files(folder, base)) == [
        "demo/LICENSE", "demo/SKILL.md", "demo/references/guide.md", "demo/scripts/run.py",
    ]


def test_skill_files_refuses_folder_outside_base(tmp_path):
    (tmp_path / "outside").mkdir()
    (tmp_path / "skills").mkdir()
    with pytest.raises(SystemExit):
        build_docs.skill_files(tmp_path / "skills" / ".." / "outside", tmp_path / "skills")


def test_skill_files_skips_links_out_of_the_folder(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("private\n", encoding="utf-8")
    folder = tmp_path / "skills" / "demo"
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text("x\n", encoding="utf-8")
    try:
        (folder / "leak.txt").symlink_to(secret)
    except OSError:
        pytest.skip("symlinks are not available")
    assert sorted(build_docs.skill_files(folder, tmp_path / "skills")) == ["demo/SKILL.md"]


def test_zip_entries_are_reproducible():
    data = build_docs.zip_bytes({"b/x.md": b"x", "a/SKILL.md": b"y"})
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        infos = zf.infolist()
    assert [i.filename for i in infos] == ["a/SKILL.md", "b/x.md"]
    assert all(i.date_time == (1980, 1, 1, 0, 0, 0) for i in infos)
    assert all(i.compress_type == zipfile.ZIP_DEFLATED for i in infos)
    assert all(i.external_attr >> 16 == 0o100644 for i in infos)


def test_a_curated_description_never_ends_halfway_through_its_source():
    assert build_docs.curated_description("Short.", "a/b", "MIT") == "Short. Curated from a/b, MIT."
    long = "Plans things. " * 10
    assert build_docs.curated_description(long, "someone/some-repository", "MIT") == long.strip()


def test_the_website_lists_every_skill_with_a_download(docs):
    import json

    roles, grouped, sources = load_roles(), load_original_skills(), load_curated_sources()
    listed = build_docs.skill_list(roles, grouped, sources)
    assert len(listed) == len(all_skill_folders())
    assert all((docs / "downloads" / s["zip"]).is_file() for s in listed)
    pages = json.dumps(build_docs.sidebar(roles, grouped, sources))
    assert [s["page"] for s in listed if f'"slug": "{s["page"].rstrip("/")}"' not in pages] == []
