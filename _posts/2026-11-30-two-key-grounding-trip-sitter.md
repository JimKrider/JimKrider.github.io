---
layout: post
title: "Why Asking an AI to Double-Check Its Own Work Rarely Works"
subtitle: "Notes from building Trip Sitter: starting with Google's Elephant-Goldfish workflow, parsing specs and code into typed categories like tree-sitter, and turning repeat bugs into skills."
date: 2026-11-30 12:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "11 min read"
description: "Notes from building Trip Sitter (v0.3.0): starting with Google's Elephant-Goldfish plugin, using Python AST and typed claim queues ahead of fresh-context reviewers, and turning audit catches into reusable skills."
primary_sources:
  - "Dave Rensin, 'Elephants, Goldfish, and the New Golden Age of Software Engineering' & google/elephant-goldfish-model (Apache 2.0)"
  - "Trip Sitter v0.3.0 source, AST claim categorizer & benchmark fixtures — github.com/JimKrider/trip-sitter"
  - "Sanitized audit log across 35 runs on 24 engineering and quantitative specs (194 channel checks, As_Of 2026-11-30)"
tags:
  - Open Source
  - Python
  - Software Engineering
---

A few months ago, while building Python pipelines and data documentation for [Schedule K](https://jimkrider.github.io/research/) — a `200M+`-row market and regulatory dataset — and my [1625–2026 genealogy archive](https://jimkrider.github.io/archive/), I kept hitting the same ninety-minute wall in long AI coding sessions.

For the first twenty minutes, a strong coding model feels almost unfair. Ninety minutes in, once a session spans dozens of files, schemas, and numbers, things go sideways in quiet ways. The model will hand over a clean, confident spec or pull request while:

- Inventing a CLI flag (`--verify-sync`) that does not exist in `argparse`,
- Adding `500ms` of parse time to a `30s` timeout and writing `"530s"` in a table,
- Trusting a client-supplied header across an auth boundary, or
- Updating a schema in one script while forgetting three manifests and a GitHub Action downstream.

The natural instinct is to ask the same chat window to double-check its work before opening a PR. Almost everyone tries that first. At turn 60, with fifty-nine turns of trade-offs and shortcuts sitting in memory, the model mostly reads what it *meant* to write instead of what is sitting on disk.

This post is not a pitch for a master solution to AI reliability. It is a set of working notes on how I built **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`v0.3.0`, `Apache 2.0`, Python 3.9+ standard library), what I borrowed, how the automation evolved, and enough detail to either run it on your own codebase or build a lighter version yourself.

## Starting with Elephants, Goldfish, and a copyright problem

My starting point was Google's open-source **[Elephant-Goldfish Model (`EGM`)](https://github.com/google/elephant-goldfish-model)**, released in October 2026 around Dave Rensin's essay *"Elephants, Goldfish, and the New Golden Age of Software Engineering."* The core split in `EGM` clicked immediately: one long-memory "Elephant" session holds your project history and drafts a design spec without writing code, and stateless "Goldfish" subagents with zero memory of your chat read that spec cold to spot unstated assumptions.

After running that pattern for a bit, two things pushed me to build my own take from scratch.

The first was pure personality. "Elephants and Goldfish" is a clean mental model, though a little dry for a command I knew I was going to run at eleven at night. I originally wanted to theme my reviewer lineup around a cast of favorite fictional characters — right up until the obvious copyright problem killed the idea if I wanted to open-source the repo and keep using it long-term.

Landing on a pun between [`tree-sitter`](https://tree-sitter.github.io/tree-sitter/) and the industry's favorite euphemism solved both problems. Everyone already calls made-up model outputs *"hallucinations,"* so hiring a **Trip Sitter** to sit quietly with the model, check whether its file paths are real, and talk it down from over-engineered infrastructure made me laugh. Better yet, as I kept iterating on the tool, the `tree-sitter` half stopped being just a joke and became the actual architecture: parsing a document and codebase into typed, line-anchored categories first, then letting fresh reviewers audit those structured queues.

The second reason was scope. `EGM` is built primarily around pre-code design interviews before implementation starts. In Schedule K (`6,126` ETFs, `5,000+` SEC `13F` filers, macro series, and power-grid tables) and the genealogy archive (`45,115` digitized pages and `9.23M` historical index rows), my main headache was auditing **already-living codebases and dense technical documentation** — places where every paragraph makes concrete claims about files, flags, SQL/CSV columns, formulas, and cron schedules that already exist in Git.

## Parsing categories in Key 1 before waking up Key 2

When I first ran fresh-eyes subagents against large repos, I made two expensive mistakes in a row. First, I spawned five frontier reasoning models cold on every draft — paying five models to read a `30 KB` spec that still had a typo in a file path. Second, even after splitting reviewers by specialty, handing raw Markdown prose to an LLM meant the model still had to *hunt* for every number, `--flag`, symbol, and acronym on its own. If it skimmed past line 84, that claim never got checked.

Complex codebases and technical docs fail across very different axes at once — dimensional math, codebase symbols, prose contradictions, operational blast radius, and cross-file config parity. Trip Sitter is not the only way to review them, though treating **Key 1 (`grounding_check.py`) like a zero-token `tree-sitter` categorizer** ahead of **five narrow, zero-history reviewers (Key 2)** has worked noticeably better than raw prompt-only review:

| Category | What Key 1 Parses & Checks (`0` Tokens, `< 0.2s`) | What Key 2 Audits (`Zero Chat History`) |
| :--- | :--- | :--- |
| **Key 1 Gate (`grounding_check.py`)** | Verifies repo paths, relative links, `TBD` stubs, YAML 1.2 colons, dual-packed cells, `<= 8,192 B` skill caps, `SHA-256` ledgers, and Python `ast` CLI flags (`UNKNOWN_CLI_FLAG`) + `file.py::Symbol` refs (`MISSING_SYMBOL`). | *Short-circuits immediately (`SKIPPED_KEY1_FAIL`) if Key 1 fails — zero subagents spawned.* |
| **1. `QUANT` (`pro` / `sonnet`)** | Extracts every table, global equation/bound (`A = B`), and unit/currency scalar (`L1..LN`) into `slice__quant.md`. | Verifies every extracted equation and scalar in Python (`0` mental math) + checks horizon conflation, float precision, and denominator bugs. |
| **2. `PROOF` (`pro` / `sonnet`)** | Resolves cited `.py` files via `ast` (functions, line spans, `argparse` flags), unbound `--flags`, and storage/lock claims. | Verifies whether source bodies enforce prose contracts, checks primary-source provenance, and flags idempotency/upsert gaps. |
| **3. `DOCS` (`flash` / `haiku`)** | Extracts heading outlines, unexpanded domain acronyms (`Q-BILL@L9`), vague qualifiers (`seamless`, `robust`), and cadence rules. | Checks cross-section contradictions (e.g., batch vs. streaming), corrupted edits, and missing newcomer context. |
| **4. `OPS` (`pro` / `sonnet`)** | Extracts infra surfaces (`Kafka`, `cron`), auth/header tokens (`tenant_id`), and negative-space lock/rollback flags. | Evaluates You Aren't Gonna Need It (`YAGNI`) over-engineering, trust boundaries, multi-writer collisions, and missing rollbacks. |
| **5. `SYNC` (`flash` / `haiku`)** | Inventories live repo manifests, skills, commands, agents, CI workflows, `git diff` files, and cross-surface claims. | Traces ripple effects across READMEs, manifests, workflows, tests, and downstream consumers. |

One boundary matters a lot here: **negative space**. A deterministic parser can only categorize tokens that *exist* in the text — it cannot tokenize an auth check, lock primitive, or rollback runbook the author forgot to mention at all. That is why Key 1 computes explicit negative-space flags (`explicit_lock_primitive=False`, `actionable_rollback_signal=False`) in its `OPS` queue, and each Key 2 reviewer checks **both** Key 1's numbered node checklist **and** what is missing from the design.

Because existing repositories drift even when nobody writes a design spec, those same read-only lenses also power `/trip-drift` (checking docs and manifests against live code and Git SHAs) and `/trip-map` (dispatching read-only scouts to generate contract-focused directory `README.md` blueprints).

## Keeping repeated runs cheap enough to actually use

An audit workflow only helps if it is cheap enough to run on ordinary Tuesday nights instead of just major releases. Four routing mechanisms in [`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) keep token spend down:

- **Node-driven channel routing (`--plan-channels`)**: Python inspects parsed category counts and `git diff` before waking any model. Drafts with zero `QUANT` nodes skip `QUANT` (`SKIPPED_ROUTER`); standalone single-file notes skip `SYNC`; edits with zero infra, cron, or auth nodes skip `OPS`.
- **Pre-categorized section slicing (`--emit-slices`)**: Instead of feeding a `30 KB` spec five times over, Key 1 writes scoped `.tripsitter/slices/slice__<channel>.md` files while prepending the **global equation and constant index** onto `slice__quant.md` so a constant defined in Section 1 (`BATCH_CAP = 500`) never hides from a table in Section 5.
- **Dirty-section caching on Pass 2 (`--recheck`)**: [Trip Sitter's telemetry script](https://github.com/JimKrider/trip-sitter/blob/main/scripts/telemetry_ledger.py) hashes every Markdown section (`SHA-256`) in `.tripsitter/runs.jsonl`. If four channels pass on Pass 1 and only `PROOF` flags an issue, Pass 2 re-runs Key 1 for free and wakes up only `PROOF` plus any channel whose slice hash changed (`SKIPPED_CLEAN_CACHE`).
- **Task-matched model tiers & `NOT_RUN` honesty**: `DOCS` and `SYNC` run on fast `flash` or `haiku` models while `QUANT`, `PROOF`, and `OPS` use `pro` or `sonnet` — and any timed-out required subagent is marked `NOT_RUN` rather than `0` findings so dropped checks never masquerade as a clean pass.

## From zero-skill sessions to a compounding skill loop

Across my first **`35` `/trip-check` runs** on **`24` specs** (`194` channel checks, summarized in [`production_telemetry_summary.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/production_telemetry_summary.json)), the harness caught **`121` deduplicated ship-blocking bugs** and **`170` major issues** — stopping `26` broken drafts before clearing `9` clean passes.

My favorite sanity check happened right before tagging `v0.2.0`, when I pointed Trip Sitter at **Trip Sitter's own repository**. The authoring session had already written unit tests and declared everything ready to ship. The fresh reviewers came back with **`8` real blockers**:

> - A loop bug in the optional Google Sheets Apps Script webhook that wrote cell `B5` and skipped the other 20 dashboard KPI formulas on first setup;
> - A missing `LockService` lock when two CI jobs appended telemetry rows at the same time;
> - An unquoted `'Sheet 1'` tab range that failed silently; and
> - An `or`-condition bug in `.tripsitter.json` lookup that trusted a repo-local config file even when `--audit-doc` pointed outside the repo.

The bigger takeaway, though, came from comparing **bare environments with zero custom skills applied** against sessions where I turned Trip Sitter's catches back into static rules and reusable skills.

When I spun up clean cloud containers or CLI sessions with zero project skills attached, the coding agent worked fast and stepped on the exact same rakes run after run: hardcoding local directory paths, inventing CLI flags, writing spreadsheet `INDEX`/`FILTER` formulas that errored on empty tabs, using local `/tmp` locks across separate cloud jobs, or updating a Python script while forgetting its sibling GitHub Action.

Running Trip Sitter on top of those zero-skill sessions turned into a steady two-way feedback loop:

1. **Promote mechanical catches down into Key 1.** Every time an LLM reviewer catches a bug class that Python can verify deterministically — like YAML 1.2 colon hazards (`v0.2.0`) or `argparse` `UNKNOWN_CLI_FLAG` and `file.py::Symbol` AST checks (`v0.3.0`) — that rule moves into `grounding_check.py` with a unit test so no model ever has to be paid to catch it again.
2. **Distill repeat workflow bugs upstream into `< 8 KB` authoring skills and domain packs.** Taking the recurring `OPS`, `QUANT`, and `SYNC` blockers from bare zero-skill runs and packaging them into compact preflight skills (`SKILL.md <= 8,192 B`) and on-demand `--standard` packs (`resources/standards/packs/<domain>.md`, whose domain tokens Key 1 also indexes automatically) noticeably cleaned up subsequent sessions. The authoring agent stops making whole categories of mistakes *before* `/trip-check` even starts.

## How to run Trip Sitter (or build your own)

If you want to try Trip Sitter as-is, Key 1, the `tree-sitter`-style node categorizer, and the `13`-defect benchmark fixture ([`flawed_system_spec.md`](https://github.com/JimKrider/trip-sitter/blob/main/examples/flawed_system_spec.md)) run locally in about twenty seconds with `Python 3.9+` and `git` — zero `pip` packages and zero API keys:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Fail-fast Key 1 check on the sabotaged example spec (<0.2s, 0 LLM tokens):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail

# 2. Parse typed claim categories & emit pre-categorized slices on a clean spec:
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --extract-nodes --plan-channels --emit-slices .tripsitter/slices

# 3. Score Key 1 (5/5) and Key 2 (6/6 Blockers, 0% FDR) against planted bugs:
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

To attach all seven commands (`/trip-brief`, `/trip-draft`, `/trip-check`, `/trip-resolve`, `/trip-build`, `/trip-drift`, and `/trip-map`) to your coding agent:

```bash
# Claude Code / Cursor (clone + optional custom subagents with haiku/sonnet tiers):
git clone https://github.com/JimKrider/trip-sitter.git ~/.local/share/trip-sitter
mkdir -p .claude/agents && cp ~/.local/share/trip-sitter/agents/*.md .claude/agents/

# Gemini CLI extension:
gemini extensions install https://github.com/JimKrider/trip-sitter

# Google Antigravity CLI (or attach JimKrider/trip-sitter in a Cloud Remote Project):
agy plugin install https://github.com/JimKrider/trip-sitter
```

Once installed, the commands split cleanly between greenfield work and existing repositories:

- **Drafting and shipping a new change**: `/trip-brief` stress-tests the raw idea, `/trip-draft` writes the spec section-by-section, `/trip-check` runs Key 1 categorization + Key 2 review, `/trip-resolve` patches blockers and seals a `SHA-256` entry into `GROUNDING_LEDGER.md` before `/trip-check --recheck`, and `/trip-build` executes the approved plan across isolated `0%`-overlap Git worktrees.
- **Auditing an existing codebase or doc set**: Run `/trip-map` to generate contract-focused directory `README.md` maps, `/trip-drift` to check existing docs and manifests against live code, or `/trip-check <doc> --standard <pack.md>` to layer domain-specific checklists and token extractors (`.tripsitterignore` excludes untracked runtime state files).
- **Browser-only sessions (`Gemini Web`, `Gems`, `NotebookLM`)**: Upload the flat, hash-verified `.md` files in [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) for single-context advisory reviews with zero Model Context Protocol (`MCP`) server setup.

### If you would rather build your own in an afternoon

You do not need my plugin to use this pattern. If you want to wire the same setup directly into an existing repo, five pieces carry almost all of the weight:

1. **Parse mechanical truth and `ast` symbols in `< 0.2s` before any LLM call.** Check file paths, relative links, YAML/JSON headers, and Python `ast` `argparse` flags or function names in a stdlib script, and exit non-zero on failure.
2. **Pre-extract typed claim queues per category.** Have that same script pull out every equation/number, code ref, unexpanded acronym, and infra/auth surface with exact line numbers — plus negative-space flags when locks or rollbacks are absent — instead of making LLMs hunt through raw prose.
3. **Spawn fresh, read-only subagents routed by model cost.** Give each reviewer zero chat history and only its pre-categorized slice (`haiku` / `flash` for prose and config sync; `sonnet` / `pro` for math, code contracts, and ops), requiring Python execution for arithmetic.
4. **Hash sections (`SHA-256`) for Pass 2 re-checks.** Log per-section hashes locally in a gitignored `.jsonl` file so fixing one flagged paragraph only re-runs the failed channel and edited sections.
5. **Feed audit catches back into static checks and `< 8 KB` skills.** Every ten or twenty runs, move mechanical bugs down into your parser and turn repeat architectural mistakes into compact preflight skills that load before the authoring agent starts typing.

## What I still want to test next

Thirty-five production audits, the new `v0.3.0` category parser, and a `13`-defect benchmark fixture ([`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)) are enough to convince me that deterministic pre-parsing plus skill extraction catches bugs I used to ship — and nowhere near enough to call the setup finished.

Over the next stretch of Schedule K and archive builds, there are three things I want to test much harder: expanding `evals/` from single-file specs into messy multi-file codebase refactors, extending Key 1's symbol parser beyond Python `ast` into `TypeScript`, `SQL`, and `Go` contracts, and tracking Recall and False Discovery Rate (`FDR`) across model updates as more checks move out of prompts and into code.

All of the code, agent prompts, standards packs, and benchmark fixtures are up at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**. If you try it on a gnarly repo — or end up rolling your own version — I would love to hear which classes of spec or codebase drift still slip past your checks.
