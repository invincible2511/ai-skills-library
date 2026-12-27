"""Write the website's pages, skill zips and lists from skills/ and curated/.

    python tools/build_docs.py
    cd web && npm ci && npm run build

docs/, web/sidebar.json and web/src/home/skills.json are generated; do not edit them by hand.
Hand-written site pages live in site-pages/, the look of the site in web/.
"""

from __future__ import annotations

import io
import json
import re
import shutil
import zipfile
from pathlib import Path

import yaml

from library import (
    CURATED_DIR,
    ROOT,
    SKILLS_DIR,
    load_curated_sources,
    load_further_reading,
    load_original_skills,
    load_roles,
    md_escape_cell,
    read_text,
    repo_blob,
    repo_tree,
    split_front_matter,
)

DOCS = ROOT / "docs"
PAGES = ROOT / "site-pages"
DOWNLOADS = DOCS / "downloads"
WEB = ROOT / "web"
SKILLS_HELP = "https://support.claude.com/en/articles/12512198-how-to-create-custom-skills"
ZIP_JUNK = {"__pycache__", "node_modules", ".venv", ".git", ".DS_Store", "Thumbs.db"}
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)((?:\s+\"[^\"]*\")?)\)")
FENCE_RE = re.compile(r"^(`{3,}|~{3,}).*?^\1\s*$", re.DOTALL | re.MULTILINE)
CATEGORY_TITLES = {
    "software-development": "Software development",
    "testing-and-quality": "Testing and quality",
    "security": "Security",
    "data-and-databases": "Data and databases",
    "devops-and-infrastructure": "DevOps and infrastructure",
    "architecture-and-design": "Architecture and design",
    "frontend-and-ui": "Frontend and UI",
    "documents-and-writing": "Documents and writing",
    "ai-and-agents": "AI and agents",
    "operations-and-supply-chain": "Operations and supply chain",
    "general": "General",
}


def meta_description(text: str, limit: int = 160) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "."


def curated_description(summary: str, repo: str, licence: str) -> str:
    """The summary with its source when both fit; the page itself always names the source."""
    full = " ".join(f"{summary} Curated from {repo}, {licence}.".split())
    return full if len(full) <= 160 else meta_description(summary)


def page(front: dict, body: str) -> str:
    return "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True, width=1000) + "---\n\n" + body.strip() + "\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def outside_fences(text: str, fn) -> str:
    """Apply fn to the parts of text that are not fenced code blocks."""
    out, last = [], 0
    for m in FENCE_RE.finditer(text):
        out.append(fn(text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(fn(text[last:]))
    return "".join(out)


def strip_h1(body: str) -> tuple[str, str]:
    match = re.search(r"^# (.+)\n", body, re.MULTILINE)
    if not match:
        return "", body
    return match.group(1).strip(), body[: match.start()] + body[match.end():]


def rewrite_repo_links(text: str, source_dir: Path) -> str:
    """Point relative links at the file on GitHub, for pages whose neighbours are not part of the site."""

    def fix(m: re.Match) -> str:
        bang, label, target, title = m.groups()
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("#"):
            return m.group(0)
        path_part, _, anchor = target.partition("#")
        resolved = (source_dir / path_part).resolve()
        try:
            rel = resolved.relative_to(ROOT).as_posix()
        except ValueError:
            return label
        if bang:
            url = f"https://raw.githubusercontent.com/invincible2511/ai-skills-library/main/{rel}"
        else:
            url = repo_tree(rel) if resolved.is_dir() else repo_blob(rel)
        return f"{bang}[{label}]({url}{'#' + anchor if anchor else ''}{title})"

    def fix_part(part: str) -> str:
        # Leave inline code alone; it often shows link syntax as an example.
        pieces = re.split(r"(`[^`\n]+`)", part)
        return "".join(p if p.startswith("`") else LINK_RE.sub(fix, p) for p in pieces)

    return outside_fences(text, fix_part)


def claude_line(name: str) -> str:
    return (
        f"**Use it in Claude.ai:** download [{name}.zip](../../downloads/{name}.zip), then in Claude open Customize, "
        "then Skills, then Add, then Upload skill. See the [step-by-step upload instructions](../../pick.md#claude-ai)."
    )


def prompt_section(prompt_path: Path) -> str:
    _, body = strip_h1(read_text(prompt_path))
    return "## Copy-paste prompt\n\n" + body.strip()


def build_original(roles: list[dict], grouped: dict) -> None:
    for role in roles:
        skills = grouped.get(role["id"], [])
        role_dir = DOCS / role["id"]
        lines = [f"# AI skills for {role['audience']}", "", role["intro"], ""]
        lines += ["| Skill | What it does |", "|-------|--------------|"]
        for s in skills:
            lines.append(f"| [{md_escape_cell(s.title)}]({s.folder}/index.md) | {md_escape_cell(s.summary)} |")
        lines += ["", "Every skill works as an Agent Skill for Claude and as a copy-paste prompt for any assistant. "
                  "See [how to use these skills](../how-to-use.md)."]
        write(role_dir / "index.md", page(
            {
                "title": f"AI skills and prompts for {role['audience']}",
                "description": meta_description(
                    f"Ready-to-use AI skills and copy-paste prompts for {role['audience']}. {role['intro']}"
                ),
            },
            "\n".join(lines),
        ))

        for s in skills:
            target = role_dir / s.folder
            title, rest = strip_h1(s.body)
            info = (
                f'!!! info "How to use this skill"\n'
                f"    **As an Agent Skill:** copy the [`{s.folder}`]({repo_tree(s.rel())}) folder into your skills "
                f"directory (for Claude Code, `~/.claude/skills/`). The assistant loads it when a request matches.\n\n"
                f"    **In any chat assistant:** use the [copy-paste prompt](#copy-paste-prompt) at the end of this page.\n\n"
                f"    Role: [{role['title']}](../index.md). Licence: CC BY 4.0."
            )
            body = (
                f"# {title}\n\n{claude_line(s.folder)}\n\n{info}\n\n{rest.strip()}\n\n"
                f"{prompt_section(s.path / 'PROMPT.md')}"
            )
            write(target / "index.md", page(
                {
                    "title": f"{title}: AI skill and prompt for {role['audience']}",
                    "description": meta_description(s.summary),
                },
                body,
            ))
            for extra in s.extra_files:
                extra_title, extra_rest = strip_h1(read_text(extra))
                write(target / extra.name, page(
                    {
                        "title": f"{extra_title} ({title})",
                        "description": meta_description(f"{extra_title}: supporting material for the {title.lower()} skill."),
                    },
                    f"# {extra_title}\n\n{extra_rest.strip()}\n\nPart of the [{title.lower()}](index.md) skill.",
                ))


def build_curated() -> None:
    sources = load_curated_sources()
    further = load_further_reading()
    lines = [
        "# Curated skills",
        "",
        "Skills written by other people and redistributed here under their original licences, with credit. "
        "Each skill page shows its source repository, author and licence, and the folder in this repository "
        "contains the upstream licence text. See also the "
        f"[third-party notices]({repo_blob('THIRD_PARTY_NOTICES.md')}).",
        "",
    ]
    by_cat: dict[str, list[dict]] = {}
    for s in sorted(sources, key=lambda x: x["name"]):
        by_cat.setdefault(s.get("category", "general"), []).append(s)

    for cat in sorted(by_cat, key=lambda c: list(CATEGORY_TITLES).index(c) if c in CATEGORY_TITLES else 99):
        lines += [f"## {category_title(cat)}", "", "| Skill | What it does | Licence |", "|-------|--------------|---------|"]
        for s in by_cat[cat]:
            lines.append(f"| [{s['name']}]({s['name']}/index.md) | {md_escape_cell(s['summary'])} | {s['licence']} |")
            folder = ROOT / s["path"]
            meta, body = split_front_matter(read_text(folder / "SKILL.md"))
            quote = re.match(r"\A\s*>(.*?)(\n\s*\n|\Z)", body, flags=re.DOTALL)
            fixed = quote and re.search(r"Changes: this note, and (corrections to .*?)\.\s*\Z", quote.group(1), re.DOTALL)
            # The attribution note is shown as an admonition instead of the raw quote.
            body = re.sub(r"\A\s*>.*?(\n\s*\n|\Z)", "", body, count=1, flags=re.DOTALL)
            body = rewrite_repo_links(body, folder)
            # The page title is the skill name, so demote the upstream headings one level.
            if re.search(r"^# ", FENCE_RE.sub("", body), re.MULTILINE):
                body = outside_fences(body, lambda t: re.sub(r"^(#{1,5}) ", r"#\1 ", t, flags=re.MULTILINE))
            repo_name = s["repo"].rstrip("/").split("github.com/")[-1]
            source = f"{s['repo'].rstrip('/')}/tree/{s['commit']}/{s.get('upstream_path', '')}".rstrip("/")
            share_alike = folder.parent.name == "share-alike"
            note = (
                f'!!! note "Source and licence"\n'
                f"    Written by {s['author']}. Source: [{repo_name}]({source}) at commit `{str(s['commit'])[:7]}`. "
                f"Licence: {s['licence']}"
                + (", and these files remain under CC BY-SA 4.0" if share_alike else "")
                + (f". Redistributed under that licence with {fixed.group(1)}" if fixed
                   else ". Redistributed unmodified under that licence")
                + f"; see the [folder in this repository]({repo_tree(s['path'])}) "
                f"for the full files and licence text.\n\n"
                f"    Install it by copying that folder into your skills directory, as with any Agent Skill."
            )
            desc = str(meta.get("description", s["summary"]))
            out = f"# {s['name']}\n\n{claude_line(folder.name)}\n\n{note}\n\n**Description:** {desc}\n\n{body.strip()}"
            write(DOCS / "curated" / s["name"] / "index.md", page(
                {
                    "title": f"{s['name']} (curated Agent Skill)",
                    "description": curated_description(s["summary"], repo_name, s["licence"]),
                },
                out,
            ))
        lines.append("")

    if further:
        lines += [
            "## Further reading",
            "",
            "Good skills whose licences do not allow redistribution here. Follow the link to read them at the source.",
            "",
            "| Skill | What it does | Licence |",
            "|-------|--------------|---------|",
        ]
        for f in sorted(further, key=lambda x: x["name"]):
            lines.append(f"| [{f['name']}]({f['repo']}) | {md_escape_cell(f['summary'])} | {md_escape_cell(f['licence'])} |")
    if not sources and not further:
        lines.append("No curated skills yet.")
    write(DOCS / "curated" / "index.md", page(
        {
            "title": "Curated third-party Agent Skills with credit",
            "description": "Open-licence Agent Skills from other authors, redistributed with attribution and their original licences.",
        },
        "\n".join(lines),
    ))


def skill_files(folder: Path, base: Path) -> dict[str, bytes]:
    """Zip entries for one skill: its folder name at the top, so Claude.ai recognises the upload."""
    root = folder.resolve()
    if not root.is_relative_to(base.resolve()):
        raise SystemExit(f"Skill folder {folder} is outside {base}.")
    files = {}
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder)
        if rel.as_posix() == "PROMPT.md" or ZIP_JUNK.intersection(rel.parts) or not p.is_file():
            continue
        # Resolving catches symlinks, at any depth, that point outside the skill folder.
        if not p.resolve().is_relative_to(root):
            continue
        files[f"{folder.name}/{rel.as_posix()}"] = p.read_bytes()
    return files


def zip_bytes(entries: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name in sorted(entries):
            # Fixed date, system and permissions so builds with the same Python and zlib give identical zips.
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            zf.writestr(info, entries[name])
    return buf.getvalue()


def write_download(name: str, entries: dict[str, bytes]) -> bytes:
    path = DOWNLOADS / name
    if path.exists():
        raise SystemExit(f"Two downloads would be named {name}.")
    data = zip_bytes(entries)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return data


def build_downloads(grouped: dict, sources: list[dict]) -> None:
    for role_id, skills in grouped.items():
        role_zip = {
            f"{s.folder}.zip": write_download(f"{s.folder}.zip", skill_files(s.path, SKILLS_DIR / role_id))
            for s in skills
        }
        write_download(f"{role_id}-skills.zip", role_zip)
    for s in sources:
        folder = ROOT / s["path"]
        write_download(f"{folder.name}.zip", skill_files(folder, CURATED_DIR))


def build_pick(roles: list[dict], grouped: dict, sources: list[dict]) -> None:
    header = ["| Skill | What it does | Download |", "|-------|--------------|----------|"]
    lines = [
        "# Pick your skills",
        "",
        "Choose the skills that fit your work, download them and add them to your AI assistant. "
        "All you need is a web browser.",
        "",
        "## In Claude.ai or Claude Desktop {#claude-ai}",
        "",
        f"1. Check that code execution is turned on in Claude's settings; skills need it. "
        f"See [Anthropic's guide to custom skills]({SKILLS_HELP}).",
        "2. Download a skill's zip file from the tables below and keep it zipped. "
        "To get all the skills for a role at once, use its \"Download all\" link, then unzip that file: "
        "inside is one zip per skill.",
        "",
        "    If your browser unzipped the download (Safari does this), use the zip from the Bin, "
        "or zip the folder again: right-click it and choose Compress.",
        "",
        "3. In Claude.ai, open Customize, then Skills. In Claude Desktop, select Customize in the sidebar, "
        "then Skills (or Plugins, if the sidebar shows that).",
        "4. Select Add, then Upload skill (if the menu shows Upload plugin instead, use that), and choose one "
        "skill zip. Repeat for each skill.",
        "5. Switch the skill on in your skills list.",
        "6. Start a new chat and ask for the task in your own words. Claude uses the skill when your request matches.",
        "",
        "Uploading skills works on Claude plans where Skills are available. On Team and Enterprise plans, "
        "skills must be turned on for the organisation and user-created skills allowed; "
        "if you do not see Upload skill, ask an Owner.",
        "",
        "## In ChatGPT, Gemini or another assistant {#other-assistants}",
        "",
        "1. Open the skill's page from the tables below.",
        "2. Go to \"Copy-paste prompt\" at the end of the page, select the prompt and copy it "
        "(or use the copy button).",
        "3. Replace each `[BRACKETED]` part with your own details, delete lines that do not apply, "
        "and paste it into a new chat.",
        "",
    ]
    for role in roles:
        skills = grouped.get(role["id"], [])
        if not skills:
            continue
        first = role["title"].split()[0]
        label = role["title"] if first.isupper() else role["title"][0].lower() + role["title"][1:]
        lines += [
            f"## {role['title']}",
            "",
            role["intro"],
            "",
            f"[Download all {len(skills)} {label} skills](downloads/{role['id']}-skills.zip)",
            "",
            *header,
        ]
        for s in skills:
            lines.append(
                f"| [{md_escape_cell(s.title)}]({role['id']}/{s.folder}/index.md) | {md_escape_cell(s.summary)} "
                f"| [Download {s.folder}.zip](downloads/{s.folder}.zip) |"
            )
        lines.append("")
    if sources:
        lines += [
            "## Curated skills",
            "",
            "Skills by other authors, redistributed under their original licences. "
            "Each skill page shows its author and licence.",
            "",
            *header,
        ]
        for s in sorted(sources, key=lambda x: x["name"]):
            name = Path(s["path"]).name
            lines.append(
                f"| [{s['name']}](curated/{s['name']}/index.md) | {md_escape_cell(s['summary'])} "
                f"| [Download {name}.zip](downloads/{name}.zip) |"
            )
    write(DOCS / "pick.md", page(
        {
            "title": "Pick your AI skills and add them to Claude, ChatGPT or Gemini",
            "description": "Download skills for Claude.ai, or copy the prompt for ChatGPT, Gemini "
            "or any other assistant. No terminal needed.",
        },
        "\n".join(lines),
    ))


def copy_site_pages(roles: list[dict], grouped: dict) -> None:
    shutil.copytree(PAGES / "assets", DOCS / "assets")
    for proof in PAGES.glob("google*.html"):   # proves to Google Search Console who owns the site
        shutil.copy(proof, DOCS)
    role_list = "\n".join(
        f"- [{r['title']}]({r['id']}/index.md): {len(grouped.get(r['id'], []))} skills. {r['intro']}" for r in roles
    )
    for src in sorted(PAGES.glob("*.md")):
        text = read_text(src).replace("{{ role_list }}", role_list)
        text = text.replace("{{ skill_count }}", str(sum(len(v) for v in grouped.values())))
        text = text.replace("{{ role_count }}", str(len(roles)))
        write(DOCS / src.name, text)
    contributing_front = {
        "title": "Contributing a skill",
        "description": "How to propose a new AI skill: the folder layout, the SKILL.md template, the quality bar and the checks to run.",
    }
    body = rewrite_repo_links(read_text(ROOT / "CONTRIBUTING.md"), ROOT)
    write(DOCS / "contributing.md", page(contributing_front, body))


def category_title(category: str) -> str:
    return CATEGORY_TITLES.get(category, category.replace("-", " ").capitalize())


def sidebar(roles: list[dict], grouped: dict, sources: list[dict]) -> list:
    """The page list. Supporting files are reached from their skill page, so they are left out."""
    by_role = [
        {"label": role["title"], "collapsed": True, "items": [
            {"label": "Overview", "slug": role["id"]},
            *({"label": s.title, "slug": f"{role['id']}/{s.folder}"} for s in grouped.get(role["id"], [])),
        ]}
        for role in roles
    ]
    by_category: dict[str, list] = {}
    for s in sorted(sources, key=lambda x: x["name"]):
        by_category.setdefault(s.get("category", "general"), []).append({"label": s["name"], "slug": f"curated/{s['name']}"})
    order = [c for c in CATEGORY_TITLES if c in by_category] + sorted(set(by_category) - set(CATEGORY_TITLES))
    return [
        {"label": "Pick your skills", "slug": "pick"},
        {"label": "How to use", "slug": "how-to-use"},
        {"label": "Skills by role", "items": by_role},
        {"label": "Curated skills", "items": [
            {"label": "Overview", "slug": "curated"},
            *({"label": category_title(c), "collapsed": True, "items": by_category[c]} for c in order),
        ]},
        {"label": "Contributing", "slug": "contributing"},
        {"label": "Licence", "slug": "licence"},
    ]


def skill_list(roles: list[dict], grouped: dict, sources: list[dict]) -> list[dict]:
    """What the search on the home page looks through."""
    own = [
        {"title": s.title, "about": s.summary, "role": role["title"], "page": f"{role['id']}/{s.folder}/",
         "zip": f"{s.folder}.zip", "curated": False}
        for role in roles for s in grouped.get(role["id"], [])
    ]
    return own + [
        {"title": s["name"], "about": s["summary"], "role": "Curated", "page": f"curated/{s['name']}/",
         "zip": f"{Path(s['path']).name}.zip", "curated": True}
        for s in sorted(sources, key=lambda x: x["name"])
    ]


def main() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    roles = load_roles()
    grouped = load_original_skills()
    copy_site_pages(roles, grouped)
    build_original(roles, grouped)
    build_curated()
    sources = load_curated_sources()
    build_downloads(grouped, sources)
    build_pick(roles, grouped, sources)

    write(WEB / "sidebar.json", json.dumps(sidebar(roles, grouped, sources), ensure_ascii=False, indent=1) + "\n")
    write(WEB / "src" / "home" / "skills.json", json.dumps(skill_list(roles, grouped, sources), ensure_ascii=False, indent=1) + "\n")
    count = sum(len(v) for v in grouped.values())
    print(f"Built docs/ with {len(roles)} roles, {count} skills and {len(sources)} curated skills, with downloads.")


if __name__ == "__main__":
    main()
