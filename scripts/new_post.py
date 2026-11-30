#!/usr/bin/env python3
"""Scaffold a new Jekyll blog post + LinkedIn native takeaway skeleton for jimkrider.github.io."""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "untitled-note"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new Markdown essay in _posts/.")
    parser.add_argument("title", help="Post title")
    parser.add_argument("--category", default="Systems & Operations", help="Category label")
    parser.add_argument("--description", default="", help="150-char SEO meta description")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="YYYY-MM-DD publish date")
    args = parser.parse_args()

    slug = slugify(args.title)
    post_path = REPO_ROOT / "_posts" / f"{args.date}-{slug}.md"
    if post_path.exists():
        raise SystemExit(f"Post already exists: {post_path}")

    desc = args.description or f"{args.title} — field notes by Jim Krider."
    template = f"""---
layout: post
title: "{args.title}"
date: {args.date} 09:00:00 -0500
category_label: "{args.category}"
reading_time: "5 min read"
description: "{desc}"
tags:
  - Operations
  - Systems
---

Write your opening hook here (plain, direct first-person English: why you looked at this problem and what the primary record or telemetry shows).

## 1. The Operational Bottleneck

Detail the failure mode or primary-source question.

## 2. Architecture & Controls

Explain the system, data pipeline, or governance mechanism.

## 3. Verified Results & Takeaways

- **Takeaway 1**: Concrete metric or primary-source finding.
- **Takeaway 2**: Concrete metric or primary-source finding.
"""
    post_path.parent.mkdir(parents=True, exist_ok=True)
    post_path.write_text(template, encoding="utf-8")
    yyyy, mm, dd = args.date.split("-")
    live_url = f"https://jimkrider.github.io/{yyyy}/{mm}/{dd}/{slug}/"
    print(f"[CREATED] {post_path.relative_to(REPO_ROOT)}")
    print(f"[CANONICAL URL] {live_url}")
    print("\nPublishing Checklist:")
    print("  1. Draft & verify numbers with Trip Sitter: python3 <trip-sitter>/scripts/grounding_check.py --audit-doc " + str(post_path.relative_to(REPO_ROOT)))
    print("  2. Commit & push to master -> GitHub Pages deploys automatically in ~30s.")
    print("  3. Post a 180-220 word native takeaway on LinkedIn (paste canonical URL in First Comment).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
