#!/usr/bin/env python3
"""Scaffold a new Jekyll essay across Schedule K, Genealogy, Open-Source Tooling, or Operations."""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

TRACK_LABELS = {
    "schedule-k": "01 / Schedule K",
    "genealogy": "02 / Genealogy & Archives",
    "open-source": "03 / Open-Source Tooling",
    "operations": "Systems & Operations",
}


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "untitled-note"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new Markdown essay in _posts/.")
    parser.add_argument("title", help="Post title")
    parser.add_argument(
        "--track",
        choices=sorted(TRACK_LABELS.keys()),
        default="schedule-k",
        help="Primary content track (schedule-k, genealogy, open-source, operations)",
    )
    parser.add_argument("--series-name", default="", help="Optional series title (e.g., 'In the Crypt')")
    parser.add_argument("--series-part", default="", help="Optional series part label (e.g., 'Part 1 of 5')")
    parser.add_argument("--description", default="", help="150-char SEO meta description")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="YYYY-MM-DD publish date")
    args = parser.parse_args()

    slug = slugify(args.title)
    post_path = REPO_ROOT / "_posts" / f"{args.date}-{slug}.md"
    if post_path.exists():
        raise SystemExit(f"Post already exists: {post_path}")

    category_label = TRACK_LABELS[args.track]
    desc = args.description or f"{args.title} — primary-source notes by Jim Krider."
    series_block = ""
    if args.series_name:
        series_block = f'series_name: "{args.series_name}"\n'
        if args.series_part:
            series_block += f'series_part: "{args.series_part}"\n'

    template = f"""---
layout: post
title: "{args.title}"
subtitle: ""
date: {args.date} 09:00:00 -0500
track: "{args.track}"
category_label: "{category_label}"
{series_block}reading_time: "6 min read"
description: "{desc}"
primary_sources:
  - "Cite primary filing, court docket, archival record, or open-source release here"
tags:
  - Primary Sources
---

Write your opening hook here in direct first-person English: why you pulled the primary record and what it shows compared to conventional headlines.

## 1. What the Primary Record Shows

Ground the central question in specific filings, dates, dockets, or archival ledgers.

## 2. Structural Mechanics & Failure Modes

Walk through how the custody rail, regulatory rule, historical timeline, or software verification gate actually operates.

## 3. Verified Takeaways

- **Primary Finding**: Concrete takeaway backed by exact citations.
- **Operational Lesson**: What builders or researchers can take from the record.
"""
    post_path.parent.mkdir(parents=True, exist_ok=True)
    post_path.write_text(template, encoding="utf-8")
    yyyy, mm, dd = args.date.split("-")
    live_url = f"https://jimkrider.github.io/{yyyy}/{mm}/{dd}/{slug}/"
    print(f"[CREATED] {post_path.relative_to(REPO_ROOT)}")
    print(f"[CANONICAL URL] {live_url}")
    print("\nPublishing Checklist:")
    print(
        "  1. Audit with Trip Sitter Key 1: python3 ../trip-sitter/scripts/grounding_check.py --audit-doc "
        + str(post_path.relative_to(REPO_ROOT))
    )
    print("  2. Commit & push to master -> GitHub Pages deploys automatically in ~30s.")
    print("  3. Post a 180-220 word native takeaway on LinkedIn (paste canonical URL in First Comment).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
