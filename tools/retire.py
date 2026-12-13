#!/usr/bin/env python3
"""Retire review folders once their pages are verified live (Loop v4 station 6).

Usage:
  python3 tools/retire.py --date 2026-12-13 \
      SLUG=ACTION_ID=LIVE_URL [SLUG=ACTION_ID=LIVE_URL ...]

For each entry it:
  1. refuses if the folder is missing, or if any other review still links to it
     (a live page may still need a back-fill link from it: keep the folder);
  2. deletes reviews/<slug>/ and its reviews/index.json entry;
  3. adds one CHANGELOG.md section listing every retired folder, its Actions row and live URL.

It never touches main: run it on a branch, then open a PR. Merging the PR is the
retirement and needs Sean's yes (AGENT_RULES retire rule, NICKY_PR_GUIDE).
Git history keeps every retired folder.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REVIEWS = ROOT / "reviews"
INDEX = REVIEWS / "index.json"
CHANGELOG = ROOT / "CHANGELOG.md"


def parse_entry(raw):
    parts = raw.split("=", 2)
    if len(parts) != 3:
        sys.exit(f"Bad entry {raw!r}: use SLUG=ACTION_ID=LIVE_URL")
    slug, action_id, url = (p.strip() for p in parts)
    if not re.fullmatch(r"A-\d{3,}", action_id):
        sys.exit(f"{slug}: Action ID must look like A-043, got {action_id!r}")
    if not url.startswith("https://"):
        sys.exit(f"{slug}: live URL must be https, got {url!r}")
    return slug, action_id, url


def other_refs(slug):
    """Files outside the folder (and outside index.json) that still point at it."""
    hits = []
    for path in REVIEWS.rglob("*"):
        if not path.is_file() or path == INDEX or path.suffix not in {".html", ".json", ".md"}:
            continue
        if path.parent.name == slug or slug in path.parts:
            continue
        if slug in path.read_text(encoding="utf-8", errors="ignore"):
            hits.append(str(path.relative_to(ROOT)))
    return hits


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", required=True, help="Retire date, YYYY-MM-DD")
    ap.add_argument("--why", default="Live URL verified on the Tracker (Actions VERIFIED LIVE).")
    ap.add_argument("entries", nargs="+")
    args = ap.parse_args()

    entries = [parse_entry(e) for e in args.entries]
    problems = []
    for slug, _, _ in entries:
        if not (REVIEWS / slug).is_dir():
            problems.append(f"{slug}: folder not found")
            continue
        refs = other_refs(slug)
        if refs:
            problems.append(f"{slug}: still linked from {', '.join(refs)} (keep it until the back-fill is done)")
    if problems:
        sys.exit("Nothing retired:\n  " + "\n  ".join(problems))

    index = json.loads(INDEX.read_text(encoding="utf-8"))
    slugs = {s for s, _, _ in entries}
    before = len(index["reviews"])
    index["reviews"] = [r for r in index["reviews"] if r.get("slug") not in slugs]
    index["generated"] = args.date
    INDEX.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for slug, _, _ in entries:
        shutil.rmtree(REVIEWS / slug)

    lines = [f"## {args.date}: Retire {len(entries)} review{'s' if len(entries) > 1 else ''} (live pages verified)", ""]
    for slug, action_id, url in entries:
        lines.append(f"- `reviews/{slug}/`: removed. Actions {action_id}, live at {url}")
    lines += [f"- `reviews/index.json`: {before - len(index['reviews'])} entr{'ies' if before - len(index['reviews']) != 1 else 'y'} removed.",
              f"- Why: {args.why} Git history keeps the folders.", ""]
    text = CHANGELOG.read_text(encoding="utf-8")
    marker = text.find("\n## ")
    new = text[: marker + 1] + "\n".join(lines) + "\n" + text[marker + 1:] if marker >= 0 else text + "\n" + "\n".join(lines)
    CHANGELOG.write_text(new, encoding="utf-8")

    for slug, action_id, url in entries:
        print(f"RETIRED {slug} ({action_id}) -> {url}")


if __name__ == "__main__":
    main()
