"""Shared loading and rendering helpers for the validator, index and docs builders."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CURATED_DIR = ROOT / "curated"
AGENTS_DIR = ROOT / "agents"
AGENT_TOOLS = ("read", "search", "edit", "shell", "web", "mcp")
REPO_URL = "https://github.com/invincible2511/ai-skills-library"
SITE_URL = "https://invincible2511.github.io/ai-skills-library/"

FRONT_MATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.DOTALL)


@dataclass
class Skill:
    path: Path
    folder: str
    meta: dict
    body: str
    role: str = ""
    extra_files: list[Path] = field(default_factory=list)

    @property
    def name(self) -> str:
        return str(self.meta.get("name", ""))

    @property
    def description(self) -> str:
        return str(self.meta.get("description", "")).strip()

    @property
    def title(self) -> str:
        match = re.search(r"^# (.+)$", self.body, re.MULTILINE)
        return match.group(1).strip() if match else self.name.replace("-", " ").capitalize()

    @property
    def summary(self) -> str:
        return first_sentence(self.description)

    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def split_front_matter(text: str) -> tuple[dict, str]:
    """Return (front matter, body). Raises ValueError when the front matter is missing or invalid."""
    match = FRONT_MATTER.match(text.lstrip("\ufeff"))
    if not match:
        raise ValueError("missing YAML front matter delimited by --- lines")
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ValueError(f"front matter is not valid YAML: {exc}") from exc
    if not isinstance(meta, dict):
        raise ValueError("front matter must be a YAML mapping")
    return meta, match.group(2)


def first_sentence(text: str) -> str:
    match = re.match(r"(.+?[.!?])(\s|$)", text.strip(), re.DOTALL)
    return (match.group(1) if match else text).strip()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_roles() -> list[dict]:
    return yaml.safe_load(read_text(SKILLS_DIR / "roles.yml")) or []


def load_skill(path: Path, role: str = "") -> Skill:
    meta, body = split_front_matter(read_text(path / "SKILL.md"))
    extras = sorted(
        p for p in path.iterdir()
        if p.is_file() and p.suffix == ".md" and p.name not in {"SKILL.md", "PROMPT.md"}
    )
    return Skill(path=path, folder=path.name, meta=meta, body=body, role=role, extra_files=extras)


def load_agents() -> list[Skill]:
    """Every agent in agents/, by name. An agent is one Markdown file with front matter, so it reuses Skill."""
    agents = []
    for path in sorted(AGENTS_DIR.glob("*.md")) if AGENTS_DIR.is_dir() else []:
        if path.name != "README.md":
            meta, body = split_front_matter(read_text(path))
            agents.append(Skill(path=path, folder=path.stem, meta=meta, body=body))
    return agents


def skill_dirs(role_dir: Path) -> list[Path]:
    return sorted(p for p in role_dir.iterdir() if p.is_dir())


def load_original_skills() -> dict[str, list[Skill]]:
    """Skills grouped by role id, in roles.yml order. Folders without a readable SKILL.md are skipped."""
    grouped: dict[str, list[Skill]] = {}
    for role in load_roles():
        role_dir = SKILLS_DIR / role["id"]
        skills = []
        if role_dir.is_dir():
            for d in skill_dirs(role_dir):
                try:
                    skills.append(load_skill(d, role["id"]))
                except (OSError, ValueError):
                    continue
        grouped[role["id"]] = skills
    return grouped


def load_curated_sources() -> list[dict]:
    path = CURATED_DIR / "sources.yml"
    return (yaml.safe_load(read_text(path)) or []) if path.exists() else []


def load_further_reading() -> list[dict]:
    path = CURATED_DIR / "further-reading.yml"
    return (yaml.safe_load(read_text(path)) or []) if path.exists() else []


def md_escape_cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def repo_blob(rel_path: str) -> str:
    return f"{REPO_URL}/blob/main/{rel_path}"


def repo_tree(rel_path: str) -> str:
    return f"{REPO_URL}/tree/main/{rel_path}"
