---
layout: post
title: "Why Same-Context AI Self-Review Fails (And What 35 Two-Key Audits Caught)"
subtitle: "How pairing a zero-token Python static gate with context-isolated, model-tiered blind reviewers caught 121 ship-blocking defects across 24 engineering and quantitative specs."
date: 2026-11-30 12:00:00 -0500
category_label: "03 / Open-Source Tooling"
track: "open-source"
reading_time: "6 min read"
description: "Across 35 real specification and codebase audits, Trip Sitter caught 121 deduplicated blockers that same-window AI self-review missed. Here is the Two-Key architecture and 5-layer token discipline behind it."
primary_sources:
  - "JimKrider/trip-sitter v0.2.0 (Apache 2.0) — scripts/grounding_check.py & scripts/telemetry_ledger.py"
  - "Empirical Audit Ledger — 35 Two-Key /trip-check runs across 24 engineering, governance, and quantitative specifications (194 channel evaluations)"
  - "Planted-Hallucination Benchmark Suite — examples/flawed_system_spec.md & examples/eval_expected_findings.json"
tags:
  - AI Verification
  - Systems Engineering
  - Operations
  - Open Source
---

Everyone calls made-up AI outputs "hallucinations." Nobody hired a Trip Sitter for the model.

Over the past few months, while building primary-source data pipelines and archival verification workflows outside of work, I kept running into the same operational bottleneck with AI coding agents. In the first twenty minutes of a session, a frontier coding model feels like a force multiplier. Ninety minutes into a multi-file build, quiet drift sets in.

An agent will write a clean, authoritative specification while:

- Referencing a CLI flag (`--verify-sync`) that was never registered in `argparse`,
- Adding `500ms` of parse latency to a `30s` timeout and writing `"530s"` in the SLA table,
- Trusting a client-supplied header across an auth boundary, or
- Updating a schema in one file while leaving three downstream manifests, CI workflows, and docs out of sync.

## Why "Double-Check Your Work" Fails in the Same Window

The natural instinct is to ask the same chat session to review its work before opening a pull request. In practice, same-context self-review almost never catches structural drift.

A context-full author carries **anchoring bias** from every trade-off, shortcut, and assumption it made fifty turns earlier. When asked to audit its own draft, it reads what it *intended* to write rather than what is actually on disk.

Conversely, the naive multi-agent fix — spawning five frontier reasoning agents on every draft and feeding each one a 30 KB specification plus the entire repository — creates the opposite problem. You burn `5x` the tokens paying frontier models to review a document that still has broken file paths or unresolved `TBD` stubs that a Python script could have caught in 100 milliseconds.

## The Two-Key Grounding Architecture

I open-sourced **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (Apache 2.0, `Python 3.9+` standard library only, zero third-party packages) to enforce a strict **Two-Key** separation between deterministic checks and isolated semantic review:

| Layer | Role | Context & Cost | What It Catches |
| :--- | :--- | :--- | :--- |
| **Key 1** | Deterministic Gate, Router & Slicer (`grounding_check.py`) | `0` LLM tokens (`< 0.2s`) | Missing repo file paths, broken relative links, `TBD`/`TODO` stubs, skill context caps (`<= 8,192 B`), crammed multi-metric table cells, YAML 1.2 frontmatter hazards, and SHA-256 ledger integrity. |
| **Key 2** | Five Blind Tiered Channels (`trip-sitter`) | Zero prior chat history | Dispatches only required read-only reviewers against scoped Markdown slices so persuasive prose cannot mask missing evidence. |

### Five Token-Discipline Controls Before Spending a Cent on Models

To keep verification fast enough to run on every spec and pull request without runaway API spend, Key 1 enforces five mechanical gates before spawning a single subagent:

1. **Hard Fail-Fast After Key 1 (`--abort-on-key1-fail`)**: Whenever `grounding_check.py` returns `NO-GO` on a missing file path, stub, or broken link, orchestration stops immediately (`0` LLM tokens spent) and marks Key 2 `SKIPPED_KEY1_FAIL`.
2. **Deterministic Channel Router (`--plan-channels`)**: Python inspects the Markdown structure and `git diff` to skip irrelevant lenses (`SKIPPED_ROUTER`). A pure prose draft with no numbers or tables skips `QUANT`; a self-contained single-file note with no sibling manifest edits skips `SYNC`; a calculation spec with no deployment, cron, or auth surface skips `OPS`.
3. **Diff-Scoped & Section-Sliced Context (`--emit-slices`)**: Instead of passing a 30 KB specification to every reviewer, Key 1 slices the document by headings and tables into `slice__<channel>.md` files so `QUANT` reads only numeric tables and formulas while `SYNC` reads only cross-surface interfaces and modified file lists.
4. **Incremental Dirty-Channel Re-Runs (`--recheck`)**: `.tripsitter/runs.jsonl` records per-section `SHA-256` digests alongside per-channel verdicts. When Pass 1 catches a blocker in `PROOF` while `QUANT`, `DOCS`, and `OPS` pass cleanly, Pass 2 re-runs Key 1 for free and re-dispatches *only* `PROOF` plus any channel whose specific section `SHA-256` changed (`SKIPPED_CLEAN_CACHE`).
5. **Task-Matched Model Routing**: Checking acronym definitions, prose clarity, and config-key parity does not require expensive chain-of-thought tokens. Trip Sitter binds `DOCS`, `SYNC`, and `/trip-map` directory scouts to fast, low-cost `haiku` / `flash` models and reserves higher-reasoning `sonnet` / `pro` models strictly for `QUANT` (dimensional math), `PROOF` (codebase ground truth and concurrency), and `OPS` (YAGNI challenge, auth boundaries, and rollback).

## What 35 Real Audits Across 24 Specs Caught

Across our first **35 `/trip-check` runs** on **24 unique engineering, governance, and quantitative specifications** (**194** total Key 1 + Key 2 channel evaluations), Trip Sitter caught:

- **121 deduplicated `BLOCKER` defects**,
- **170 `MAJOR` drift and vintage defects**, and
- **179 `NIT` formatting and precision items** — blocking **26 `HALLUCINATING -- NO-GO`** drafts before clearing **9 `GROUNDED -- TWO-KEY GO`** releases.

Even more telling: when we ran Trip Sitter's blind panel against **Trip Sitter's own pre-launch repository** prior to publishing `v0.2.0`, the isolated reviewers caught **8 real blockers** that the authoring session had missed — including a Google Apps Script webhook loop that skipped 20 of 21 dashboard KPI formulas on bootstrap, a missing `LockService` concurrency guard, an unquoted `'Sheet 1'` range that failed open, and an `or`-condition trust bypass in repo-level `.tripsitter.json` config resolution.

Every time an audit uncovers a defect class that can be checked mechanically — such as strict YAML 1.2 unquoted colons in skill frontmatter — we promote that check into Key 1 (`grounding_check.py`) with a permanent unit test so no model ever has to be paid to catch it twice.

## Try It Locally in 30 Seconds

Trip Sitter runs anywhere `Python 3.9+` and `git` are installed — across Claude Code (`.claude/agents/`), Cursor, Gemini CLI, Google Antigravity, GitHub Actions CI, and a flat zero-MCP sync bundle for Gemini Web and NotebookLM:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Fail-fast Key 1 check on the intentionally sabotaged spec (<0.2s, 0 LLM tokens):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail

# 2. Preview zero-token channel routing & Markdown section slicing:
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --plan-channels --emit-slices .tripsitter/slices

# 3. Score Key 1 (5/5) and Key 2 (6/6 Blockers, 0% FDR) against the benchmark suite:
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

Full source, benchmark fixtures, and documentation are available on GitHub at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**.
