"""Measure what a skill collection costs an agent in context.

Startup cost is what every session pays before any skill is used: one listing
line per skill, built from its name and description. Load cost is what a
session pays when it opens one SKILL.md. Tokens are estimated at four
characters each, which is close enough to compare collections without a
tokenizer dependency.

    python scripts/measure.py                    # skills/ and curated/
    python scripts/measure.py path/to/skills ... # any folders holding SKILL.md files
    python scripts/measure.py --json
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from library import CURATED_DIR, ROOT, SKILLS_DIR, read_text, split_front_matter

CHARS_PER_TOKEN = 4
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


def tokens(text: str) -> int:
    return -(-len(text) // CHARS_PER_TOKEN)


def find_skill_files(folder: Path) -> list[Path]:
    return sorted(
        p for p in folder.rglob("SKILL.md")
        if not set(p.relative_to(folder).parts) & SKIP_DIRS
    )


def measure(folders: list[Path]) -> dict:
    listing, loads, unreadable = [], [], []
    for folder in folders:
        for path in find_skill_files(folder):
            try:
                text = read_text(path)
                meta, _ = split_front_matter(text)
            except (OSError, UnicodeDecodeError, ValueError):
                unreadable.append(str(path))
                continue
            line = f"- {meta.get('name') or ''}: {str(meta.get('description') or '').strip()}"
            listing.append(tokens(line))
            loads.append(tokens(text))
    count = len(listing)
    return {
        "folders": [str(f) for f in folders],
        "skills": count,
        "unreadable": unreadable,
        "startup_tokens": sum(listing),
        "load_tokens_median": round(statistics.median(loads)) if loads else 0,
        "load_tokens_p90": round(statistics.quantiles(loads, n=10, method="inclusive")[-1]) if count > 1 else sum(loads),
        "load_tokens_max": max(loads, default=0),
        "all_skills_tokens": sum(loads),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folders", nargs="*", type=Path)
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args(argv)

    folders = args.folders or [d for d in (SKILLS_DIR, CURATED_DIR) if d.is_dir()]
    missing = [f for f in folders if not f.is_dir()]
    if missing:
        print(f"error: not a folder: {', '.join(map(str, missing))}", file=sys.stderr)
        return 2
    result = measure(folders)

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    shown = ", ".join(
        f.resolve().relative_to(ROOT).as_posix() if f.resolve().is_relative_to(ROOT) else str(f) for f in folders
    )
    print(f"Skills in {shown}: {result['skills']}")
    print(f"Startup cost (every session):   ~{result['startup_tokens']:,} tokens")
    print(
        f"Load cost per skill:            ~{result['load_tokens_median']:,} median, "
        f"~{result['load_tokens_p90']:,} p90, ~{result['load_tokens_max']:,} max"
    )
    print(f"Every skill loaded at once:     ~{result['all_skills_tokens']:,} tokens")
    if result["unreadable"]:
        print(f"Skipped {len(result['unreadable'])} SKILL.md files without valid front matter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
