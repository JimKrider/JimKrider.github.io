---
layout: post
title: "Why Asking an AI to Double-Check Its Own Work Rarely Works"
subtitle: "What happened across 35 spec and codebase audits after I stopped reviewing drafts in the same chat window — and built Trip Sitter instead."
date: 2026-11-30 12:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "6 min read"
description: "About ninety minutes into long coding sessions, AI agents quietly invent flags, mangle unit math, and leave configs out of sync. Here is how I built Trip Sitter to catch 121 ship-blocking bugs across 35 real audits."
primary_sources:
  - "Trip Sitter v0.2.0 source & benchmark fixtures — github.com/JimKrider/trip-sitter"
  - "Audit log across 35 runs on 24 engineering and quantitative specs (194 channel checks)"
tags:
  - Open Source
  - Python
  - Software Engineering
---

A few months ago, while building data pipelines for [Schedule K](https://jimkrider.github.io/research/) and my [genealogy archive](https://jimkrider.github.io/archive/), I hit a wall with long AI coding sessions.

For the first twenty minutes of a session, a good coding model feels almost unfair. Ninety minutes in, things start going sideways in quiet, annoying ways. The model will hand you a clean, confident engineering spec while:

- Inventing a CLI flag (`--verify-sync`) that doesn't actually exist in `argparse`,
- Adding `500ms` of parse time to a `30s` timeout and writing `"530s"` in the table,
- Trusting a client-supplied header across an auth boundary, or
- Updating a schema in one file while forgetting three manifests and a GitHub Action downstream.

The obvious move is to ask the same chat window to review its work before you open a PR. Almost everyone tries this first. It barely works.

## Why the same chat window misses its own bugs

A model sitting at turn 60 of a conversation has all fifty-nine previous turns in its context window — every trade-off, half-finished idea, and shortcut it talked itself into along the way. When you ask it to audit its own draft, it reads what it *meant* to write instead of what is actually sitting on disk.

The other extreme is just as bad. Early on, I tried spawning five separate frontier reasoning agents to review every draft from scratch. That caught more bugs, right up until I realized I was paying five expensive models to read a 30 KB spec that still had a typo in a file path — something a ten-line Python script could have flagged for free in under a fifth of a second.

## Splitting static checks from fresh-eyes review

I pulled the verification harness out of my research repos and open-sourced it as **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`Apache 2.0`, Python 3.9+ standard library only, zero pip packages).

The whole tool is built around a simple two-step gate:

1. **Key 1 (`grounding_check.py`) runs in pure Python first (`0` tokens, `< 0.2s`).** Anything a deterministic script can verify has no business burning model tokens. Key 1 checks that every referenced file path and relative link actually exists on disk, catches `TBD`/`TODO` placeholders, validates YAML frontmatter, flags crammed table cells, and verifies SHA-256 hashes on prior audit ledgers. If Key 1 fails, `--abort-on-key1-fail` stops the run immediately before a single LLM call happens.
2. **Key 2 (`trip-sitter`) hands slices of the doc to fresh, read-only reviewers with zero chat history.** Because the reviewers never saw the authoring conversation, persuasive prose doesn't buy the draft any benefit of the doubt. Every claim has to match the actual code or math on disk.

## Keeping token costs sane

Once I started running this on nearly every spec change, five small changes ended up cutting most of the wasted token spend:

First, **Python decides which reviewers are even needed** (`--plan-channels`). If a Markdown draft has no numbers or formulas, there is no reason to wake up the math reviewer (`QUANT`). If a change touches a single standalone doc with no sibling configs, `SYNC` stays asleep. If there are no deployment, cron, or auth changes, `OPS` is skipped.

Second, **each reviewer only gets the sections relevant to its job** (`--emit-slices`). Instead of feeding a 30 KB document five times over, Python slices the Markdown by headings and tables so `QUANT` reads the numbers and formulas while `SYNC` reads the file manifests and interfaces.

Third, **Pass 2 remembers what already passed** (`--recheck`). Trip Sitter hashes each section (`SHA-256`) in `.tripsitter/runs.jsonl`. If `QUANT`, `DOCS`, and `OPS` all came back clean on Pass 1 and only `PROOF` flagged a missing function, Pass 2 re-runs Key 1 for free and only wakes up `PROOF` (plus any channel whose Markdown slice actually changed).

Finally, **cheap checks run on cheap models**. Checking whether acronyms are defined (`DOCS`) or whether config keys match across two files (`SYNC`) doesn't need slow chain-of-thought reasoning — `haiku` or `flash` handles those quickly, leaving `sonnet` or `pro` for dimensional math (`QUANT`), codebase verification (`PROOF`), and operational failure modes (`OPS`).

## What showed up across 35 real audits

Over my first **35 `/trip-check` runs** across **24 specs** (194 individual channel checks), the setup caught **121 deduplicated ship-blocking bugs** and **170 major drift issues** — stopping 26 broken drafts before clearing 9 clean releases.

My favorite test happened right before publishing `v0.2.0`, when I pointed Trip Sitter at **Trip Sitter's own repository**.

The authoring session had already written unit tests and declared everything ready to ship. The fresh, zero-history reviewers immediately came back with **8 real blockers**, including:

> - A loop bug in the optional Google Sheets Apps Script webhook that wrote cell `B5` and skipped the other 20 dashboard KPI formulas on first setup;
> - A missing `LockService` lock when two CI jobs appended telemetry rows at the same time;
> - An unquoted `'Sheet 1'` tab range that failed silently; and
> - An `or`-condition bug in `.tripsitter.json` lookup that trusted a repo-local config file even when `--audit-doc` pointed outside the repo.

Every time a reviewer catches a bug class that can be expressed as a plain Python rule — like unquoted colons in YAML frontmatter — I move that check down into Key 1 with a unit test so an LLM never has to be paid to catch it again.

## Running it locally

If you have `Python 3.9+` and `git`, you can run Key 1 and the planted-bug benchmark locally in about twenty seconds without installing any packages or setting up API keys:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Run Key 1 against the intentionally broken example spec (<0.2s, 0 tokens):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail

# 2. See which channels Key 1 schedules and inspect the Markdown slices:
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --plan-channels --emit-slices .tripsitter/slices

# 3. Score the benchmark fixture against expected planted bugs:
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

The code, agent definitions (for Claude Code, Cursor, Gemini CLI, and Antigravity), and benchmark files are all up at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**.
