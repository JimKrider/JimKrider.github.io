---
layout: post
title: "Building Trip Sitter: Notes from 42 Runs Grounding AI Specs and Code"
subtitle: "How a riff on Google's Elephant-Goldfish workflow grew into a Python claim parser, fresh-context reviewers, and a shared skill loop across local and Cloud sessions."
date: 2026-11-30 12:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "11 min read"
description: "A build write-up on Trip Sitter (v0.3.0): evolving from Google's Elephant-Goldfish plugin into a Python AST claim parser, fresh reviewers, and a compounding skill loop across 42 runs."
primary_sources:
  - "Dave Rensin, 'Elephants, Goldfish, and the New Golden Age of Software Engineering' & google/elephant-goldfish-model (Apache 2.0)"
  - "Trip Sitter v0.3.0 source, AST claim categorizer, cross-surface sync & telemetry ledger — github.com/JimKrider/trip-sitter"
  - "Live Trip Sitter telemetry ledger across 42 runs on 26 specs and docs (210 channel checks, As_Of 2026-12-01; 35-run repo snapshot in evals/production_telemetry_summary.json)"
tags:
  - Open Source
  - Python
  - Software Engineering
---

Over the past few weeks, while writing Python pipelines and documentation for [Schedule K](https://jimkrider.github.io/research/) — a `200M+`-row market and regulatory dataset — and my [1625–2026 genealogy archive](https://jimkrider.github.io/archive/), I built **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`v0.3.0`, `Apache 2.0`, pure Python `3.9+` standard library).

The whole build grew out of one recurring annoyance about ninety minutes into long AI coding sessions. For the first twenty minutes, a strong coding model feels like cheating. Ninety minutes in, once a session touches dozens of scripts, schemas, and numbers, quiet mistakes start slipping into specs and pull requests: an invented CLI flag (`--verify-sync`) missing from `argparse`, `500ms` added to `30s` and written down as `"530s"`, a client header trusted across an auth boundary, or a schema change that forgets three downstream manifests.

Asking the same chat window to double-check its work at turn 60 rarely catches those bugs. With fifty-nine turns of shortcuts sitting in memory, the model mostly reads what it *meant* to write rather than what is sitting on disk.

Trip Sitter is not a master solution to AI reliability. It is a practical review loop I have been building in public and testing across **`42` logged runs** so far — where every bug caught in a run gets turned back into either a deterministic Python check or a small, reusable skill so the next run starts cleaner than the last. Here is how the build evolved, what has worked, and everything you need to either use it as-is or build your own version.

## Step 1: Starting with Elephants, Goldfish, and a copyright detour

My starting point was Google's open-source **[Elephant-Goldfish Model (`EGM`)](https://github.com/google/elephant-goldfish-model)**, released in October 2026 alongside Dave Rensin's essay *"Elephants, Goldfish, and the New Golden Age of Software Engineering."* The core split in `EGM` clicked right away: one stateful "Elephant" session holds your project context and drafts a design spec without writing code, and stateless "Goldfish" subagents with zero memory of your chat read that spec cold to spot unstated assumptions.

After using that pattern for a while, two things nudged me to build my own take from scratch.

First, I wanted a name with a little more humor that I would actually enjoy typing late at night. I originally wanted to build the reviewer cast around favorite fictional characters — right up until the obvious copyright problem killed that idea if I wanted to open-source the tool and keep iterating on it long-term. Landing on a pun between [`tree-sitter`](https://tree-sitter.github.io/tree-sitter/) and *"hallucinations"* solved both problems: if everyone already calls made-up model outputs hallucinations, hiring a **Trip Sitter** to check whether the model's file paths are real and talk it out of deploying Kafka for a fifty-row cron job felt right at home.

Second, my problem was bigger than blank-slate design specs. `EGM` shines during pre-code design interviews before implementation exists. Across Schedule K (`6,126` ETFs, `5,000+` SEC `13F` filers, Fed liquidity series, and regional power grids) and the genealogy archive (`45,115` digitized pages and `9.23M` index rows), I needed a way to review **complex, already-living codebases and dense technical docs** where every paragraph makes concrete claims about files, flags, formulas, and cron jobs already tracked in Git.

## Step 2: Turning the `tree-sitter` pun into the actual parser

My earliest multi-agent runs exposed two flaws immediately. First, waking up five frontier models on every draft meant paying five reasoning models to discover the same typo in a file path. Second, handing raw Markdown to an LLM meant hoping the model would hunt down every equation, `--flag`, symbol, and acronym on its own without skimming past line 84.

That is where the `tree-sitter` half of the name stopped being a joke and became the architecture. Complex codebases and technical docs break across several axes at once — math, code contracts, prose contradictions, operational risk, and config drift. Instead of asking prompts to do everything, **[`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) (Key 1)** runs in `< 0.2s` at `0` LLM tokens to check mechanical truth and parse surviving claims into typed, line-numbered queues before **[`trip-sitter`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-sitter.md) (Key 2)** wakes up only the fresh, zero-history reviewers that draft actually needs:

| Category | What Key 1 Parses & Checks (`0` Tokens, `< 0.2s`) | What Key 2 Audits (`Zero Chat History`) |
| :--- | :--- | :--- |
| **Key 1 Gate (`grounding_check.py`)** | Verifies repo paths, relative links, `TBD` stubs, YAML 1.2 colons, crammed multi-metric cells, `<= 8,192 B` skill caps, `SHA-256` ledgers, and Python `ast` CLI flags (`UNKNOWN_CLI_FLAG`) + `file.py::Symbol` refs (`MISSING_SYMBOL`). | *Aborts immediately (`SKIPPED_KEY1_FAIL`) if Key 1 fails — zero subagents spawned.* |
| **1. `QUANT` (`pro` / `sonnet`)** | Extracts every table, global equation or bound (`A = B`), and unit/currency scalar (`L1..LN`) into `slice__quant.md`. | Re-computes every extracted formula and scalar in Python (`0` mental math) and checks horizon conflation, float precision, and denominator bugs. |
| **2. `PROOF` (`pro` / `sonnet`)** | Parses cited `.py` files via `ast` (functions, classes, line spans, `argparse` flags), unbound `--flags`, and storage/lock refs. | Checks whether code bodies actually enforce prose promises, verifies primary-source provenance, and flags idempotency or upsert gaps. |
| **3. `DOCS` (`flash` / `haiku`)** | Extracts heading trees, unexpanded acronyms (`Q-BILL@L9`), vague filler (`"seamless"`, `"robust"`), and cadence rules. | Catches cross-section contradictions (such as batch in Section 1 vs. streaming in Section 4), mangled edits, and missing newcomer context. |
| **4. `OPS` (`pro` / `sonnet`)** | Indexes infra surfaces (`Kafka`, `cron`), auth/header tokens (`tenant_id`), and whether lock or rollback primitives appear anywhere in the doc. | Pushes back on You Aren't Gonna Need It (`YAGNI`) over-engineering, trust-boundary holes, multi-writer collisions, and missing rollbacks. |
| **5. `SYNC` (`flash` / `haiku`)** | Inventories live manifests, skills, commands, agents, CI workflows, `git diff` files, and cross-surface references. | Traces ripple effects across READMEs, manifests, workflows, unit tests, and downstream consumers. |

Two practical details keep that handoff honest. First is **negative space**: a parser can only index tokens written on the page, not an auth check, lock, or rollback plan the author forgot to mention, so Key 2 checks both Key 1's numbered checklist and what was left out (and any timed-out reviewer reports `NOT_RUN` rather than `0` findings). Second is **scoping**: `--plan-channels` skips channels with empty queues, `--emit-slices` feeds each reviewer only its relevant sections (with a global constant index kept on `slice__quant.md`), `--standard <pack.md>` indexes custom domain rules automatically, and `--recheck` hashes sections (`SHA-256`) so Pass 2 only re-runs failed channels and edited headings.

As I used `/trip-check` day to day, a small set of companion commands grew naturally around the same engine: `/trip-brief` (paired with [`trip-paradox`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-paradox.md)'s Theory of Inventive Problem Solving (`TRIZ`) contradiction checks) and `/trip-draft` stress-test ideas before a long spec gets written; `/trip-resolve` patches blockers and seals settled decisions into a `SHA-256` `GROUNDING_LEDGER.md` before `/trip-build` executes approved changes across `0%`-overlap Git worktrees; and `/trip-drift` and `/trip-map` point those same read-only lenses at existing repos when there is no new spec at all.

## Step 3: What `42` logged runs changed — from zero-skill sessions to reusable skills

To stop guessing whether any of these changes were actually helping, I wired [`telemetry_ledger.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/telemetry_ledger.py) (`--log-run`) into every audit, drift scan, and build gate. Every run appends a local record to `.tripsitter/runs.jsonl` and optionally streams verdicts and benchmark Recall / False Discovery Rate (`FDR`) scores into a personal Google Sheet ([webhook script](https://github.com/JimKrider/trip-sitter/blob/main/scripts/trip_sitter_sheet_webhook.gs), REST v4, or CLI, with zero hardcoded IDs in Git).

Across **`42` logged runs** on **`26` specs and docs** (`210` total channel checks as of December 1, building on the `35`-run repo snapshot in [`production_telemetry_summary.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/production_telemetry_summary.json)), Trip Sitter has caught **`149` ship-blocking bugs** and **`193` major issues** — stopping `28` `NO-GO` drafts and `3` `REVISE` passes while clearing `11` clean `GO` releases. Right before tagging `v0.2.0`, pointing Trip Sitter at **its own repository** after unit tests were already green caught **`8` real blockers**, including a dashboard loop bug that stopped at cell `B5`, a missing `LockService` lock on concurrent CI writes, an unquoted `'Sheet 1'` range, and a `.tripsitter.json` path-trust bug.

The real story in that `42`-run log, though, is the improvement curve:

- **Runs `1–21`**: averaged **`4.95` blockers per run** (`104` blockers total, with only `3` clean `GO` passes).
- **Runs `22–42`**: dropped by more than half to **`2.14` blockers per run** (`45` blockers total, with `8` clean `GO` passes).

That drop came directly from comparing **bare sessions with zero custom skills applied** against sessions backed by skills built from earlier Trip Sitter runs. Whenever I opened a clean environment with zero skills loaded, the coding agent worked fast and stepped on the exact same rakes every time: hardcoded `/Users/` paths, invented CLI flags, spreadsheet `INDEX`/`FILTER` formulas that crashed on empty tabs, host-local `/tmp` locks across separate cloud jobs, and Python edits that forgot their sibling GitHub Action.

Logging every run turned Trip Sitter from a gate at the end into a two-way flywheel:

1. **Move mechanical catches down into Key 1.** Whenever an LLM reviewer caught something Python could verify deterministically — like YAML 1.2 colon hazards (`v0.2.0`) or `argparse` `UNKNOWN_CLI_FLAG` and `file.py::Symbol` AST checks (`v0.3.0`) — that rule graduated into `grounding_check.py` with a unit test so no model ever had to be paid to catch it again.
2. **Distill repeat design mistakes upstream into `< 8 KB` skills.** Packaging recurring `OPS`, `QUANT`, and `SYNC` blockers from zero-skill runs into compact preflight skills (`SKILL.md <= 8,192 B`) and `--standard` domain packs meant the authoring agent stopped introducing whole classes of bugs *before* `/trip-check` even started.

## Step 4: Making the same skills follow the agent across Cloud and local Antigravity

Once that skill loop started paying off on my laptop, I ran straight into the next problem: environment drift. Much of this build happened inside **[Google Antigravity](https://antigravity.google.com)**, switching back and forth between local workstation sessions (`agy` CLI and desktop app) and **Antigravity Cloud Remote Projects** — fresh Linux containers spun up directly against GitHub repositories so multi-repo work can run in parallel or away from my desk.

On a laptop, an agent quietly benefits from months of local plugin checkouts, shell scripts, and dotfiles. Spin up a brand-new Cloud container, and the agent wakes up back in a "zero-skill" blank room unless every skill, subagent prompt, model-tier rule, and verification script travels in Git and loads identically in both places.

Closing that gap meant treating cross-environment parity as part of the build itself. Every Trip Sitter skill, agent prompt, and `flash`/`haiku` vs. `pro`/`sonnet` tier lives once in the repository, and [`sync_gemini_bundle.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/sync_gemini_bundle.py) (`--build --verify` in CI) mirrors that single source of truth across local CLI manifests, Antigravity Cloud's `.agents/` discovery directory, and the flat [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) bundle for browser tools (`Gemini Web`, `Gems`, and `NotebookLM`).

In practice, I attach public `JimKrider/trip-sitter` alongside a small private companion skills repo (holding Schedule K's project-specific preflight rules and `--standard` packs) as GitHub resources inside an Antigravity Cloud project. A fresh cloud container boots with the exact same directions as my local terminal, and `--environment` tags in `telemetry_ledger.py` stream both cloud and local runs into the same Sheet so I can tell immediately if one environment starts slipping.

## Using Trip Sitter — or building your own version

If you want to run Key 1, the `tree-sitter`-style claim categorizer, and the `13`-defect benchmark fixture ([`flawed_system_spec.md`](https://github.com/JimKrider/trip-sitter/blob/main/examples/flawed_system_spec.md)) locally, the whole check runs in about twenty seconds with `Python 3.9+` and `git` — zero `pip` packages and zero API keys:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Fail-fast Key 1 check on the sabotaged example spec (<0.2s, 0 LLM tokens):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail

# 2. Parse typed claim categories, route channels & emit slices on a clean doc:
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --extract-nodes --plan-channels --emit-slices .tripsitter/slices --log-run

# 3. Score Key 1 (5/5) and Key 2 (6/6 Blockers, 0% FDR) against planted bugs:
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

To wire all seven commands into your coding agent — or to have your agent set up `.gitignore` rules and optional Google Sheet telemetry automatically via the **[One-Prompt Agent Setup](https://github.com/JimKrider/trip-sitter#one-prompt-agent-setup)** and **[Wiki](https://github.com/JimKrider/trip-sitter/wiki)**:

```bash
# Google Antigravity locally (or attach JimKrider/trip-sitter in a Cloud Remote Project):
agy plugin install https://github.com/JimKrider/trip-sitter

# Gemini CLI extension:
gemini extensions install https://github.com/JimKrider/trip-sitter

# Claude Code / Cursor (clone + custom subagents with haiku/sonnet model tiers):
git clone https://github.com/JimKrider/trip-sitter.git ~/.local/share/trip-sitter
mkdir -p .claude/agents && cp ~/.local/share/trip-sitter/agents/*.md .claude/agents/
```

And if you would rather build a lighter version inside your own repo instead of adopting a plugin, the same five steps carry almost all of the weight:

1. **Check mechanical truth and `ast` symbols in `< 0.2s` before any LLM call** (repo paths, links, YAML/JSON headers, `argparse` flags, and function names), exiting non-zero on failure.
2. **Pre-parse typed claim queues with line numbers** (equations, code refs, acronyms, and infra/auth surfaces, plus a flag when locks or rollbacks are missing) so reviewers never skim raw prose blind.
3. **Spawn fresh, zero-history reviewers matched to model cost** (`haiku` / `flash` for prose and config sync; `sonnet` / `pro` for math, code contracts, and ops), requiring Python for arithmetic.
4. **Log every run to `.jsonl` with `SHA-256` section hashes and `--environment` tags** so Pass 2 only re-runs dirty slices and you can see pass rates move over time.
5. **Check learned `< 8 KB` skills into Git** so every repeat bug either becomes a static parser check or a shared guardrail loaded identically across local terminals and cloud containers.

## Where the build goes next

Forty-two runs in, there is still plenty of testing left to do before I trust all the edges of this setup — especially on sprawling multi-file refactors where prose specs and code move at the same time. What has held up consistently so far is the loop itself: start from a bare session, let deterministic parsing and fresh reviewers catch what the authoring chat missed, log the run, and turn the repeat offenders into static Python checks and portable skills.

Next on my list as Schedule K and the archive keep growing: expanding `evals/` beyond single-file specs into multi-file codebase changes, extending Key 1's symbol parser past Python `ast` into `TypeScript`, `SQL`, and `Go` contracts, and tracking Recall and `FDR` ([`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)) across local and cloud runs as new models ship.

All of the code, agent prompts, domain packs, and benchmark fixtures live at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**, alongside setup guides in the **[Wiki](https://github.com/JimKrider/trip-sitter/wiki)** and open threads in **[GitHub Discussions](https://github.com/JimKrider/trip-sitter/discussions)**. If you run it on a complex repo — or end up building your own spin on the loop — I would love to hear what it catches and what still slips through.
