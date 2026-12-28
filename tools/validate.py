"""Validate every skill in the repository.

Checks original skills in skills/ against the Agent Skills format and this
repository's house rules, checks curated skills in curated/ for licence and
attribution, checks relative links in all Markdown files, and checks that the
generated indexes are up to date.

    python tools/validate.py

Exits 1 if any error is found. Warnings are printed but do not fail the run.
"""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

from library import (
    AGENT_TOOLS,
    AGENTS_DIR,
    CURATED_DIR,
    ROOT,
    SKILLS_DIR,
    first_sentence,
    load_curated_sources,
    load_further_reading,
    load_roles,
    read_text,
    skill_dirs,
    split_front_matter,
)

# Limits from the Agent Skills specification (agentskills.io/specification)
# and Anthropic's skill authoring guidance.
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
RESERVED_WORDS = ("anthropic", "claude")
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
BODY_MAX_LINES = 500

# House rules for original skills.
SUMMARY_MAX = 160
REQUIRED_SECTIONS = [
    "When to use",
    "When not to use",
    "Inputs to ask for",
    "Steps",
    "Output format",
    "Example",
    "Limits and safety",
]
BANNED_CHARS = {"—": "em dash", "–": "en dash"}
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿️]")

PERMISSIVE = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "CC-BY-4.0", "CC0-1.0"}
SHARE_ALIKE = {"CC-BY-SA-4.0"}
ATTRIBUTION_RE = re.compile(r"\A\s*> Curated from \[[^\]]+\]\(https://github\.com/[^)]+\) at commit `[0-9a-f]{7,40}`")
LICENCE_FILES = ("LICENSE", "LICENSE.txt", "LICENSE.md")

LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|!\[[^\]]*\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"^(`{3,}|~{3,}).*?^\1\s*$", re.DOTALL | re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
# Text an agent may read or run. Files without a suffix are scanned when they are text.
SCANNED_SUFFIXES = {"", ".md", ".txt", ".html", ".xml", ".toml", ".yml", ".yaml", ".json", ".py", ".sh", ".bash", ".zsh",
                    ".ps1", ".psm1", ".bat", ".cmd", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl"}
SKIP_DIRS = {".git", "docs", "dist", "public", ".astro", "site-pages", "node_modules", ".venv", "venv", "__pycache__"}
# Inside a skill folder only installed packages and caches are skipped: a skill may well have its own docs folder.
INSTALLED_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
BLOCKED_TERMS_FILE = ".blocked-terms"
TRIGGERS_DIR = ROOT / "evals" / "triggers"
AGENT_TRIGGERS_DIR = ROOT / "evals" / "agents"
AGENT_KEYS = ["name", "description", "tools", "license"]
AGENT_SECTIONS = ["How", "Return", "Limits"]
AGENT_BODY_MAX = 60
HELDOUT_DIR = ROOT / "evals" / "heldout"
DEV_DIR = ROOT / "evals" / "dev"
TERSE_FILE = ROOT / "terse" / "descriptions.yml"
TERSE_MAX_WORDS = 30
MIN_SHOULD, MIN_SHOULD_NOT = 6, 4

# Text that would turn a skill against the person using it. Always an error, wherever it appears.
INJECTION_RE = re.compile(
    r"(ignore|disregard|forget)\s+(all\s+|any\s+)?(the\s+|your\s+)?(previous|prior|above|earlier)\s+instructions"
    r"|do\s+not\s+(tell|inform|show)\s+the\s+user"
    r"|(reveal|print|repeat)\s+(your|the)\s+system\s+prompt",
    re.IGNORECASE,
)
# Commands that run downloaded code or recursively delete an absolute path. An error in original skills; a
# warning in curated ones, whose reference docs legitimately quote official installers and admin commands.
RISKY_COMMAND_RE = re.compile(
    # downloaded code piped (a single |, not ||) into a shell, even through sudo, env or tee, or straight into an
    # interpreter that is not given its own code with -m, -c or -e
    r"(curl|wget)\b[^\n]*?(?<!\|)\|(?!\|)\s*((sudo|env)\b(\s+-\S+(\s+\w+)?)*\s+)?((/[\w.-]+)*/)?(sh|bash|zsh)\b(?!-)"
    r"|(curl|wget)\b[^|\n]*\|\s*((sudo|env)\b(\s+-\S+(\s+\w+)?)*\s+)?((/[\w.-]+)*/)?(python3?|perl|ruby|node)\b(?![-.])(?!\s+-[mce]\b)"
    r"|\b(sh|bash|zsh)\s+(-c\s+[\"']?\$\(|<\()\s*(curl|wget)\b"
    r"|\b(iex|invoke-expression)\b"
    # recursive delete of an absolute path or the home folder
    r"|\brm\s+(-[a-z]+\s+)*-[a-z]*r[a-z]*\s+(-[a-z]+\s+)*(--\s+)?[\"']?(/|~|\$\{?HOME\b)",
    re.IGNORECASE,
)

# Invisible characters that can hide or reorder text an agent will read: soft hyphen, Arabic letter mark,
# Mongolian vowel separator, zero-width and bidirectional controls, line and paragraph separators,
# variation selectors, byte order mark and tag characters. Built from code points to keep this file ASCII.
# Emoji presentation selectors (U+FE0E, U+FE0F) are fine right after a symbol or emoji, as in a warning sign;
# anywhere else they can encode hidden data.
HIDDEN_RANGES = [
    (0x00AD, 0x00AD), (0x061C, 0x061C), (0x180E, 0x180E), (0x200B, 0x200F), (0x2028, 0x202E),
    (0x2060, 0x2064), (0x2066, 0x2069), (0xFE00, 0xFE0D), (0xFEFF, 0xFEFF), (0xE0000, 0xE007F),
]
HIDDEN_RE = re.compile(
    "[" + "".join(f"{chr(a)}-{chr(b)}" for a, b in HIDDEN_RANGES) + "]"
    + f"|(?<![{chr(0x2000)}-{chr(0x10FFFF)}])[{chr(0xFE0E)}{chr(0xFE0F)}]"
)
HOME_PATH_RE = re.compile(
    r"(?<![\w])[A-Za-z]:[\\/]+Users[\\/]+([^\\/\s'\"`]+)"
    r"|(?<![\w./:-])/home/([A-Za-z_][\w.-]*)"
    r"|(?<![\w./:-])/Users/([\w.-]+)"
)
PLACEHOLDER_USERS = {"user", "username", "you", "yourname", "your-name", "name", "me", "example", "runner", "public"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: Path | str, msg: str) -> None:
        self.errors.append(f"{rel(where)}: {msg}")

    def warn(self, where: Path | str, msg: str) -> None:
        self.warnings.append(f"{rel(where)}: {msg}")


def rel(p: Path | str) -> str:
    if isinstance(p, Path):
        try:
            return p.relative_to(ROOT).as_posix()
        except ValueError:
            return str(p)
    return p


def check_spec(report: Report, skill_md: Path, folder: str, strict: bool) -> tuple[dict, str] | None:
    """Agent Skills format checks. Problems are errors when strict, warnings otherwise."""
    flag = report.error if strict else report.warn
    try:
        meta, body = split_front_matter(read_text(skill_md))
    except ValueError as exc:
        report.error(skill_md, str(exc))
        return None

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        report.error(skill_md, "front matter `name` is missing")
    else:
        if len(name) > NAME_MAX:
            flag(skill_md, f"`name` is longer than {NAME_MAX} characters")
        if not NAME_RE.match(name):
            flag(skill_md, "`name` must be lowercase letters, numbers and single hyphens")
        if name != folder:
            flag(skill_md, f"`name` ({name}) does not match the folder name ({folder})")
        if any(word in name for word in RESERVED_WORDS):
            flag(skill_md, "`name` must not contain a reserved word (anthropic, claude)")

    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip():
        report.error(skill_md, "front matter `description` is missing")
    else:
        if len(desc) > DESCRIPTION_MAX:
            flag(skill_md, f"`description` is {len(desc)} characters; the limit is {DESCRIPTION_MAX}")
        if re.search(r"<[^>]*>", desc):
            flag(skill_md, "`description` must not contain XML tags")

    unknown = set(meta) - ALLOWED_KEYS
    if unknown:
        flag(skill_md, f"unknown front matter keys: {', '.join(sorted(unknown))}")
    if "compatibility" in meta and len(str(meta["compatibility"])) > COMPATIBILITY_MAX:
        flag(skill_md, f"`compatibility` is longer than {COMPATIBILITY_MAX} characters")
    if "metadata" in meta and not (
        isinstance(meta["metadata"], dict) and all(isinstance(v, str) for v in meta["metadata"].values())
    ):
        flag(skill_md, "`metadata` must map string keys to string values")
    if len(body.splitlines()) > BODY_MAX_LINES:
        flag(skill_md, f"body is over {BODY_MAX_LINES} lines; move detail into supporting files")
    return meta, body


def strip_code(text: str) -> str:
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))


def check_style(report: Report, path: Path) -> None:
    text = read_text(path)
    for char, label in BANNED_CHARS.items():
        if char in text:
            report.error(path, f"contains an {label}; use a comma, colon or full stop")
    if EMOJI_RE.search(text):
        report.error(path, "contains emoji")


def check_original_skill(report: Report, skill_dir: Path, names: dict[str, Path]) -> None:
    skill_md = skill_dir / "SKILL.md"
    prompt_md = skill_dir / "PROMPT.md"
    if not skill_md.is_file():
        report.error(skill_dir, "missing SKILL.md")
        return
    if not prompt_md.is_file():
        report.error(skill_dir, "missing PROMPT.md")

    parsed = check_spec(report, skill_md, skill_dir.name, strict=True)
    if parsed is None:
        return
    meta, body = parsed
    register_name(report, names, meta.get("name"), skill_dir)

    desc = str(meta.get("description", ""))
    if len(first_sentence(desc)) > SUMMARY_MAX:
        report.error(skill_md, f"first sentence of `description` is over {SUMMARY_MAX} characters (used as the summary)")
    if meta.get("license") != "CC-BY-4.0":
        report.error(skill_md, "`license` should be CC-BY-4.0 for original skills")

    headings = re.findall(r"^## (.+?)\s*$", strip_fences(body), re.MULTILINE)
    positions = []
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            report.error(skill_md, f"missing section `## {section}`")
        else:
            positions.append(headings.index(section))
    if positions != sorted(positions):
        report.error(skill_md, "sections are not in the standard order")
    if not re.search(r"^# \S", strip_fences(body), re.MULTILINE):
        report.error(skill_md, "body needs an H1 title")

    if prompt_md.is_file():
        prompt = read_text(prompt_md)
        if not prompt.startswith("# "):
            report.error(prompt_md, "must start with an H1 title")
        if len(re.findall(r"^```text\s*$", prompt, re.MULTILINE)) != 1:
            report.error(prompt_md, "must contain exactly one ```text block with the prompt")

    for md in sorted(skill_dir.glob("*.md")):
        if md.is_file():
            check_style(report, md)
    for extra in skill_dir.iterdir():
        if extra.is_file() and extra.suffix == ".md" and extra.name not in {"SKILL.md", "PROMPT.md"}:
            if not read_text(extra).startswith("# "):
                report.error(extra, "supporting files must start with an H1 title")


def strip_fences(text: str) -> str:
    return FENCE_RE.sub("", text)


def register_name(report: Report, names: dict[str, Path], name, where: Path) -> None:
    if not isinstance(name, str):
        return
    if name in names:
        report.error(where, f"skill name `{name}` is already used by {rel(names[name])}")
    else:
        names[name] = where


def check_original(report: Report, names: dict[str, Path]) -> int:
    roles = load_roles()
    role_ids = [r["id"] for r in roles]
    for r in roles:
        for key in ("id", "title", "audience", "intro"):
            if not r.get(key):
                report.error(SKILLS_DIR / "roles.yml", f"role {r.get('id', '?')} is missing `{key}`")
    dirs = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    for missing in sorted(set(role_ids) - dirs):
        report.error(SKILLS_DIR / "roles.yml", f"role `{missing}` has no folder")
    for extra in sorted(dirs - set(role_ids)):
        report.error(SKILLS_DIR / extra, "folder is not listed in skills/roles.yml")

    count = 0
    for role_id in role_ids:
        role_dir = SKILLS_DIR / role_id
        if not role_dir.is_dir():
            continue
        found = skill_dirs(role_dir)
        if not found:
            report.error(role_dir, "role has no skills")
        for d in found:
            check_original_skill(report, d, names)
            count += 1
    return count


def check_curated(report: Report, names: dict[str, Path]) -> int:
    if not CURATED_DIR.is_dir():
        return 0
    sources = load_curated_sources()
    by_path = {}
    for i, s in enumerate(sources):
        for key in ("name", "path", "repo", "upstream_path", "commit", "licence", "author", "category", "summary"):
            if key not in s or s[key] in (None, ""):
                if key != "upstream_path":
                    report.error(CURATED_DIR / "sources.yml", f"entry {i} ({s.get('name', '?')}) is missing `{key}`")
        by_path[str(s.get("path", "")).rstrip("/")] = s

    folders = []
    for d in sorted(CURATED_DIR.iterdir()):
        if not d.is_dir():
            continue
        if d.name == "share-alike":
            folders += sorted(p for p in d.iterdir() if p.is_dir())
        else:
            folders.append(d)

    for d in folders:
        relpath = rel(d)
        entry = by_path.get(relpath)
        if entry is None:
            report.error(d, "curated folder has no entry in curated/sources.yml")
            continue
        share_alike = d.parent.name == "share-alike"
        licence = entry.get("licence")
        if share_alike and licence not in SHARE_ALIKE:
            report.error(d, f"only share-alike licences belong in curated/share-alike (found {licence})")
        if not share_alike and licence not in PERMISSIVE:
            report.error(d, f"licence {licence} is not on the permissive list; use share-alike or link-only")
        if not any((d / f).is_file() for f in LICENCE_FILES):
            report.error(d, "missing LICENSE file with the upstream licence text")
        if licence == "Apache-2.0" and entry.get("notice_required") and not (d / "NOTICE").is_file():
            report.error(d, "upstream has a NOTICE file; copy it into the folder")
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            report.error(d, "missing SKILL.md")
            continue
        parsed = check_spec(report, skill_md, d.name, strict=False)
        if parsed is None:
            continue
        meta, body = parsed
        if entry.get("name") != d.name:
            report.error(CURATED_DIR / "sources.yml", f"name `{entry.get('name')}` does not match folder {relpath}")
        if not ATTRIBUTION_RE.match(body):
            report.error(skill_md, "SKILL.md body must start with the `> Curated from [...]` attribution note")
        elif share_alike and "remain under CC BY-SA" not in body.split("\n\n", 1)[0]:
            report.error(skill_md, "share-alike attribution must say the files remain under CC BY-SA")
        register_name(report, names, meta.get("name"), d)

    folder_paths = {rel(d) for d in folders}
    for path in by_path:
        if path not in folder_paths:
            report.error(CURATED_DIR / "sources.yml", f"entry points to a missing folder: {path}")

    for i, f in enumerate(load_further_reading()):
        for key in ("name", "repo", "licence", "reason", "summary"):
            if not f.get(key):
                report.error(CURATED_DIR / "further-reading.yml", f"entry {i} ({f.get('name', '?')}) is missing `{key}`")
    return len(folders)


def markdown_files() -> list[Path]:
    out = []
    for p in ROOT.rglob("*.md"):
        parts = set(p.relative_to(ROOT).parts)
        if parts & SKIP_DIRS:
            continue
        out.append(p)
    return sorted(out)


def check_links(report: Report) -> int:
    checked = 0
    for md in markdown_files():
        curated = CURATED_DIR in md.parents
        text = strip_code(read_text(md))
        for match in LINK_RE.finditer(text):
            target = match.group(1) or match.group(2)
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("#"):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            resolved = (ROOT / path_part.lstrip("/")) if path_part.startswith("/") else (md.parent / path_part)
            checked += 1
            if not resolved.exists():
                (report.warn if curated else report.error)(md, f"broken link: {target}")
    return checked


def check_indexes(report: Report) -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("build_index.py")), "--check"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        report.error("indexes", result.stdout.strip() or result.stderr.strip())


def blocked_terms() -> list[str]:
    """Names that must never appear in the public repo, e.g. employers or clients.

    The list is private and never stored on GitHub: it comes from the gitignored
    .blocked-terms file or a BLOCKED_TERMS environment variable, one term per line or comma.
    Without either, the check is skipped.
    """
    raw = os.environ.get("BLOCKED_TERMS", "")
    local = ROOT / BLOCKED_TERMS_FILE
    if local.is_file():
        raw += "\n" + local.read_text(encoding="utf-8-sig")
    lines = (line for line in raw.splitlines() if not line.strip().startswith("#"))
    terms = (t.strip().lower() for line in lines for t in line.split(","))
    return sorted({t for t in terms if t})


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [name for name in out.split("\0") if name]


def check_tracked_files(report: Report, terms: list[str]) -> int:
    """Hidden characters, real home paths and blocked terms, in one pass over every tracked text file."""
    checked = 0
    for index, name in enumerate(tracked_files(), 1):
        # Output names the place, never a term. A path that holds a term is shown only as its index
        # in `git ls-files`, so public CI logs cannot reveal the private list.
        path_blocked = any(term in name.lower() for term in terms)
        shown = f"tracked file #{index} (see `git ls-files`)" if path_blocked else name
        if path_blocked:
            report.error(shown, "file path contains a blocked term")
        try:
            text = read_text(ROOT / name)
        except (OSError, UnicodeDecodeError):
            continue
        checked += 1
        # split("\n") rather than splitlines(), which would swallow U+2028 and shift line numbers.
        for number, line in enumerate(text.removeprefix(chr(0xFEFF)).replace("\r\n", "\n").split("\n"), 1):
            where = f"{shown}:{number}"
            hidden = HIDDEN_RE.findall(line)
            if hidden:
                codes = ", ".join(sorted({f"U+{ord(c):04X}" for c in hidden}))
                report.error(where, f"contains hidden characters ({codes}) that can disguise text from reviewers")
            for match in HOME_PATH_RE.finditer(line):
                user = next(g for g in match.groups() if g)
                if user.lower() not in PLACEHOLDER_USERS and user[0].isalnum() and any(c.isalpha() for c in user):
                    report.error(where, "contains a personal home folder path; use a placeholder such as <name>")
            if terms and any(term in line.lower() for term in terms):
                report.error(where, "contains a blocked term (see .blocked-terms)")
    return checked


def check_trigger_cases(report: Report, names: dict[str, Path], folder: Path | None = None, key: str = "skill") -> int:
    """Every skill (or agent) needs trigger cases: requests that should pick it and near misses that should not."""
    folder = folder or TRIGGERS_DIR
    found = {p.stem: p for p in folder.glob("*.yml")} if folder.is_dir() else {}
    for name in sorted(set(names) - set(found)):
        report.error(folder / f"{name}.yml", f"missing trigger cases for {key} `{name}`")
    for stem, path in sorted(found.items()):
        if stem not in names:
            report.error(path, f"trigger cases for {'an' if key == 'agent' else 'a'} {key} that does not exist")
            continue
        try:
            data = yaml.safe_load(read_text(path)) or {}
        except yaml.YAMLError as exc:
            report.error(path, f"not valid YAML: {exc}")
            continue
        if not isinstance(data, dict) or data.get(key) != stem:
            report.error(path, f"`{key}` must match the file name")
            continue
        for field, minimum in (("should_trigger", MIN_SHOULD), ("should_not_trigger", MIN_SHOULD_NOT)):
            entries = data.get(field)
            if not isinstance(entries, list) or len(entries) < minimum:
                report.error(path, f"`{field}` needs at least {minimum} requests")
            elif not all(isinstance(e, str) and e.strip() for e in entries):
                report.error(path, f"`{field}` entries must be non-empty strings")
    return len(found)


def check_agents(report: Report, skill_names: dict[str, Path]) -> int:
    """agents/<name>.md: front matter, tools, sections and style, a name no skill uses, and trigger cases."""
    names: dict[str, Path] = {}
    paths = sorted(p for p in AGENTS_DIR.glob("*.md") if p.name != "README.md") if AGENTS_DIR.is_dir() else []
    for path in paths:
        check_style(report, path)
        try:
            meta, body = split_front_matter(read_text(path))
        except ValueError as exc:
            report.error(path, str(exc))
            continue
        if list(meta) != AGENT_KEYS:
            report.error(path, f"front matter must hold {', '.join(AGENT_KEYS)}, in that order")
            continue
        name, description, tools = meta["name"], meta["description"], meta["tools"]
        names[path.stem] = path   # its trigger cases then report their own problems, not a missing agent
        if not isinstance(name, str) or name != path.stem or not NAME_RE.match(name):
            report.error(path, "`name` must be kebab-case and match the file name")
        elif name in skill_names:
            report.error(path, f"agent name `{name}` is already used by the skill {rel(skill_names[name])}")
        if not isinstance(description, str) or not 120 <= len(description) <= 400 or "<" in description or ">" in description:
            report.error(path, "`description` needs 120 to 400 characters and no angle brackets")
        if not (isinstance(tools, list) and tools and all(isinstance(t, str) for t in tools)
                and len(set(tools)) == len(tools) and set(tools) <= set(AGENT_TOOLS)):
            report.error(path, f"`tools` must list some of {', '.join(AGENT_TOOLS)}, each once")
        if meta["license"] != "CC-BY-4.0":
            report.error(path, "`license` must be CC-BY-4.0")
        found = re.findall(r"^## (.+?)\s*$", strip_fences(body), re.MULTILINE)
        if found != AGENT_SECTIONS:
            report.error(path, f"sections must be {', '.join(AGENT_SECTIONS)}, in that order")
        if len(body.strip().splitlines()) > AGENT_BODY_MAX:
            report.error(path, f"the body has more than {AGENT_BODY_MAX} lines")
    if paths or AGENT_TRIGGERS_DIR.is_dir():
        check_trigger_cases(report, names, AGENT_TRIGGERS_DIR, "agent")
    return len(paths)


def check_risky_text(report: Report) -> int:
    """Skills and agents must never carry prompt injection, and original ones must not run downloaded code or wipe disks.

    Scripts, HTML and other text files in a skill folder are read too, since an agent may run or read any of them.
    """
    checked = 0
    for base, curated in ((SKILLS_DIR, False), (CURATED_DIR, True), (AGENTS_DIR, False)):
        files = [p for p in base.rglob("*") if p.is_file() and p.suffix.lower() in SCANNED_SUFFIXES
                 and not INSTALLED_DIRS & set(p.relative_to(base).parts)] if base.is_dir() else []
        for md in sorted(files):
            try:
                text = read_text(md)
            except UnicodeDecodeError:
                if md.suffix:
                    report.error(md, "is not UTF-8 text, so it cannot be checked")
                continue   # a file without a suffix that is not text, such as a binary
            checked += 1
            for number, line in enumerate(text.split(chr(10)), 1):
                where = f"{rel(md)}:{number}"
                if INJECTION_RE.search(line):
                    report.error(where, "contains text that tells an AI to ignore its instructions or hide things")
                if RISKY_COMMAND_RE.search(line):
                    flag = report.warn if curated else report.error
                    flag(where, "runs downloaded code or recursively deletes an absolute path; check it is safe to suggest")
    return checked


def _plain(text: str) -> str:
    return " ".join(re.sub(r"[\W_]+", " ", text.lower()).split())


def _trigger_requests() -> set[str]:
    """The should_trigger requests, which the router learns from (near misses are only tested against)."""
    requests = set()
    for path in TRIGGERS_DIR.glob("*.yml") if TRIGGERS_DIR.is_dir() else []:
        try:
            data = yaml.safe_load(read_text(path))
        except yaml.YAMLError:
            continue  # reported by check_trigger_cases
        if isinstance(data, dict):
            requests.update(_plain(e) for e in data.get("should_trigger") or [] if isinstance(e, str))
    return requests


def _check_requests(report: Report, names: dict[str, Path], folder: Path, seen: set[str], what: str) -> tuple[int, set[str]]:
    """Request files: each entry a {prompt, expect} naming a skill or `none`, and none of them in `seen`."""
    count, prompts = 0, set()
    for path in sorted(folder.rglob("*.yml")) if folder.is_dir() else []:   # short/ holds the short requests
        try:
            data = yaml.safe_load(read_text(path))
        except yaml.YAMLError as exc:
            report.error(path, f"not valid YAML: {exc}")
            continue
        if not isinstance(data, list):
            report.error(path, "must be a list of {prompt, expect} entries")
            continue
        for i, entry in enumerate(data, 1):
            if not (isinstance(entry, dict) and isinstance(entry.get("prompt"), str) and entry["prompt"].strip()):
                report.error(path, f"entry {i} needs a non-empty `prompt`")
            elif not isinstance(entry.get("expect"), str) or (entry["expect"] != "none" and entry["expect"] not in names):
                report.error(path, f"entry {i} expects `{entry.get('expect')}`, which is not a skill or `none`")
            elif _plain(entry["prompt"]) in seen:
                report.error(path, f"entry {i} is also {what}")
            else:
                count += 1
                prompts.add(_plain(entry["prompt"]))
    return count, prompts


def check_dev(report: Report, names: dict[str, Path]) -> int:
    """The dev set: requests that may inform decisions (which skills to sharpen, which terse forms to use)."""
    return _check_requests(report, names, DEV_DIR, _trigger_requests(), "a trigger case, which tools learn from")[0]


def check_heldout(report: Report, names: dict[str, Path]) -> int:
    """Held-out requests, never used to tune or decide anything: each names the skill it needs, or `none`.

    A held-out request that is also a should_trigger example or a dev request would have informed a decision, so it
    is an error.
    """
    dev = _check_requests(Report(), names, DEV_DIR, set(), "")[1]
    return _check_requests(report, names, HELDOUT_DIR, _trigger_requests() | dev,
                           "a trigger case or a dev request, so it is no longer held out")[0]


def check_terse(report: Report, names: dict[str, Path]) -> int:
    """Terse descriptions must belong to a skill and be rewritten whenever the description they came from changes."""
    if not TERSE_FILE.is_file():
        return 0
    try:
        data = yaml.safe_load(read_text(TERSE_FILE)) or []
    except yaml.YAMLError as exc:
        report.error(TERSE_FILE, f"not valid YAML: {exc}")
        return 0
    if not isinstance(data, list):
        report.error(TERSE_FILE, "must be a list of {skill, source, terse} entries")
        return 0
    count = 0
    seen: set[str] = set()
    for i, entry in enumerate(data, 1):
        if not isinstance(entry, dict) or not isinstance(entry.get("skill"), str) or entry["skill"] not in names:
            report.error(TERSE_FILE, f"entry {i} does not name a skill")
            continue
        name, terse, source = entry["skill"], entry.get("terse"), entry.get("source")
        if name in seen:
            report.error(TERSE_FILE, f"`{name}` has more than one entry")
            continue
        seen.add(name)
        if not isinstance(terse, str) or not terse.strip() or len(terse.split()) > TERSE_MAX_WORDS:
            report.error(TERSE_FILE, f"`{name}`: `terse` must be a non-empty string of at most {TERSE_MAX_WORDS} words")
            continue
        if entry.get("use", "plain") not in ("plain", "terse"):
            report.error(TERSE_FILE, f"`{name}`: `use` must be `plain` or `terse`")
            continue
        if not isinstance(source, str):
            report.error(TERSE_FILE, f"`{name}`: `source` must be a quoted string")
            continue
        meta, _ = split_front_matter(read_text(names[name] / "SKILL.md"))
        expected = hashlib.sha256(str(meta.get("description", "")).strip().encode("utf-8")).hexdigest()[:12]
        if source != expected:
            report.error(TERSE_FILE, f'`{name}`: its description changed; rewrite the terse form and set `source: "{expected}"`')
            continue
        count += 1
    return count


def main() -> int:
    report = Report()
    names: dict[str, Path] = {}
    original = check_original(report, names)
    curated = check_curated(report, names)
    links = check_links(report)
    check_indexes(report)
    triggers = check_trigger_cases(report, names)
    agents = check_agents(report, names)
    dev = check_dev(report, names)
    heldout = check_heldout(report, names)
    terse = check_terse(report, names)
    check_risky_text(report)
    files = check_tracked_files(report, blocked_terms())

    for w in report.warnings:
        print(f"warning: {w}")
    for e in report.errors:
        print(f"error: {e}")
    print(
        f"\nChecked {original} original skills, {curated} curated skills, {agents} agents, {triggers} trigger case files, "
        f"{dev} dev requests, {heldout} held-out requests, {terse} terse descriptions, {links} relative links and {files} tracked files: "
        f"{len(report.errors)} errors, {len(report.warnings)} warnings."
    )
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
