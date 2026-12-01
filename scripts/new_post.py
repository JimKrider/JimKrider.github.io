#!/usr/bin/env python3
"""Scaffold a clean Markdown blog post in _posts/ for jimkrider.github.io."""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

TRACK_LABELS = {
    "schedule-k": "Schedule K",
    "genealogy": "Genealogy",
    "open-source": "Open Source",
    "operations": "Operations",
}


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "untitled-note"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new Markdown post in _posts/.")
    parser.add_argument("title", help="Post title")
    parser.add_argument(
        "--track",
        choices=sorted(TRACK_LABELS.keys()),
        default="schedule-k",
        help="Topic filter (schedule-k, genealogy, open-source, operations)",
    )
    parser.add_argument("--series-name", default="", help="Optional series title (e.g., 'Into the Crypt')")
    parser.add_argument("--series-part", default="", help="Optional series part label (e.g., 'Part 1 of 5')")
    parser.add_argument("--description", default="", help="Short summary for RSS, Google, and post list")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="YYYY-MM-DD publish date")
    args = parser.parse_args()

    slug = slugify(args.title)
    post_path = REPO_ROOT / "_posts" / f"{args.date}-{slug}.md"
    if post_path.exists():
        raise SystemExit(f"Post already exists: {post_path}")

    category_label = TRACK_LABELS[args.track]
    desc = args.description or f"{args.title} — by Jim Krider."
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
  - "Primary filing, archival record, or repo link"
---

Start right in the story or the specific document you opened — what you were looking for, the weird detail you noticed on page 14, or the bug you kept hitting.
"""
    post_path.parent.mkdir(parents=True, exist_ok=True)
    post_path.write_text(template, encoding="utf-8")
    yyyy, mm, dd = args.date.split("-")
    live_url = f"https://jimkrider.github.io/{yyyy}/{mm}/{dd}/{slug}/"
    print(f"[CREATED] {post_path.relative_to(REPO_ROOT)}")
    print(f"[URL]     {live_url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
