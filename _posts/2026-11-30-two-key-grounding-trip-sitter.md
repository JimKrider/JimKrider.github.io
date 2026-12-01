---
layout: post
title: "Why Asking an AI to Double-Check Its Own Work Rarely Works"
subtitle: "Notes from building Trip Sitter: starting with Google's Elephant-Goldfish workflow, splitting Python checks from fresh-context reviewers, and turning recurring bugs into skills."
date: 2026-11-30 12:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "11 min read"
description: "Notes from building Trip Sitter: starting with Google's Elephant-Goldfish plugin, pairing a zero-token Python gate with fresh-context reviewers for complex codebases and docs, and using each audit run to build better skills."
primary_sources:
  - "Dave Rensin, 'Elephants, Goldfish, and the New Golden Age of Software Engineering' & google/elephant-goldfish-model (Apache 2.0)"
  - "Trip Sitter v0.2.0 source, skills & benchmark fixtures — github.com/JimKrider/trip-sitter"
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

This post is not a pitch for a master solution to AI reliability. It is a set of working notes on how I built **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`Apache 2.0`, Python 3.9+ standard library), what I borrowed, what broke along the way, and enough detail to either run the tool on your own codebase or build a lighter version yourself.

## Starting with Elephants, Goldfish, and a copyright problem

My starting point was Google's open-source **[Elephant-Goldfish Model (`EGM`)](https://github.com/google/elephant-goldfish-model)**, released in October 2026 around Dave Rensin's essay *"Elephants, Goldfish, and the New Golden Age of Software Engineering."* The core split in `EGM` clicked immediately: one long-memory "Elephant" session holds your project history and drafts a design spec without writing code, and stateless "Goldfish" subagents with zero memory of your chat read that spec cold to spot unstated assumptions.

After running that pattern for a bit, two things pushed me to build my own take from scratch.

The first was pure personality. "Elephants and Goldfish" is a clean mental model, though a little dry for a command I knew I was going to run at eleven at night. I originally wanted to theme my reviewer lineup around a cast of favorite fictional characters — right up until the obvious copyright problem killed the idea if I wanted to open-source the repo and keep using it long-term.

Landing on a pun between [`tree-sitter`](https://tree-sitter.github.io/tree-sitter/) and the industry's favorite euphemism solved both problems. Everyone already calls made-up model outputs *"hallucinations,"* so hiring a **Trip Sitter** to sit quietly with the model, check whether its file paths are real, and talk it down from over-engineered infrastructure made me laugh and fit the job.

The second reason was scope. `EGM` is built primarily around pre-code design interviews before implementation starts. In Schedule K (`6,126` ETFs, `5,000+` SEC `13F` filers, macro series, and power-grid tables) and the genealogy archive (`45,115` digitized pages and `9.23M` historical index rows), my main headache was auditing **already-living codebases and dense technical documentation** — places where every paragraph makes concrete claims about files, flags, SQL/CSV columns, formulas, and cron schedules that already exist in Git.

## Why complex codebases and docs need two different gates

When I first tried running fresh-eyes subagents against large repos and specs, I overcorrected in the expensive direction. Spawning five frontier reasoning models cold on every draft caught way more bugs than same-window review — right up until I realized I was paying five models to read a `30 KB` document that still had a typo in a file path.

Complex codebases and technical docs also trip up generic "review this document cold" prompts because they fail across completely different axes at once. If you ask a single generalist reviewer to check prose clarity, dimensional math, codebase symbol existence, auth boundaries, and cross-file config sync in one pass, it routinely polices wording nits while gliding right past a `1,000x` unit break or a missing lock.

Trip Sitter is not the only way to structure that review, though splitting the job into **one deterministic Python gate (Key 1)** and **five narrow, zero-history lenses (Key 2)** has worked noticeably better on complex repos than anything else I have tried so far:

| Gate / Lens | Model Tier | Context Fed | Failure Class Targeted |
| :--- | :--- | :--- | :--- |
| **Key 1 (`grounding_check.py`)** | Pure Python (`0` tokens) | Full target doc + repo tree | Missing file paths, broken relative links, `TBD` stubs, YAML 1.2 colon hazards, crammed multi-metric cells, `<= 8,192 B` skill caps, and `SHA-256` ledgers. |
| **1. `QUANT` (`trip-quant`)** | Reasoning (`pro` / `sonnet`) | Numeric & table slices | Unit/scale breaks (`ms` vs. `s`, `$1,000` vs. `$1`), window conflation, denominator errors, float traps, and stale constants (verified via Python, never mental math). |
| **2. `PROOF` (`trip-proof`)** | Reasoning (`pro` / `sonnet`) | Code & contract slices | Invented CLI flags or functions, prompt-side arithmetic, schema/type drift against live code, missing primary sources, and idempotency gaps. |
| **3. `DOCS` (`trip-docs`)** | Fast (`flash` / `haiku`) | Full or prose slices | Cross-section contradictions, corrupted mid-cell edits, undefined domain acronyms, and dense prose walls. |
| **4. `OPS` (`trip-ops`)** | Reasoning (`pro` / `sonnet`) | Infra, auth & schedule slices | You Aren't Gonna Need It (`YAGNI`) over-engineering, auth/trust boundary leaks, overlapping cron/cloud writers, quota ceilings, and missing rollback commands. |
| **5. `SYNC` (`trip-sync`)** | Fast (`flash` / `haiku`) | Interfaces + `git diff` list | Cross-surface drift across READMEs, manifests, CI workflows, unit tests, and downstream consumers. |

Two rules keep those two keys honest:

1. **Key 1 runs first in under `0.2s` and fails fast (`--abort-on-key1-fail`).** Anything a deterministic script can check has no business burning model tokens. If a cited path or relative link is missing on disk, Key 1 exits non-zero (`SKIPPED_KEY1_FAIL`) before a single subagent spawns.
2. **Failed reviewers never count as clean.** In multi-agent harnesses, a subagent timeout can look dangerously close to "zero issues found." Trip Sitter marks any dropped required channel `NOT_RUN` and blocks a `GROUNDED -- TWO-KEY GO` verdict until every scheduled check reports back.

Because existing codebases drift even when nobody writes a formal design doc, the same read-only lenses also power `/trip-drift` (auditing checked-in docs and manifests against live code and Git SHAs) and `/trip-map` (dispatching read-only scouts to build contract-focused directory `README.md` maps for unfamiliar modules).

## Keeping repeated runs cheap enough to actually use

An audit workflow only helps if it is cheap enough to run on ordinary Tuesday nights instead of just major releases. Four small routing changes in [`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) ended up cutting most of the wasted token spend:

- **Deterministic channel routing (`--plan-channels`)**: Python inspects the Markdown and `git diff` before dispatching agents. Docs with no numbers skip `QUANT` (`SKIPPED_ROUTER`); standalone docs with no sibling config changes skip `SYNC`; pure prose or math edits with no auth, cron, or deployment surface skip `OPS`.
- **Heading and table slicing (`--emit-slices`)**: Instead of feeding a `30 KB` spec five times over, Key 1 slices the document into `.tripsitter/slices/slice__<channel>.md` so each reviewer reads only the sections tied to its job.
- **Dirty-section caching on Pass 2 (`--recheck`)**: [Trip Sitter's telemetry script](https://github.com/JimKrider/trip-sitter/blob/main/scripts/telemetry_ledger.py) hashes every Markdown section (`SHA-256`) in `.tripsitter/runs.jsonl`. If four channels pass on Pass 1 and only `PROOF` flags a missing flag, Pass 2 re-runs Key 1 for free and wakes up only `PROOF` plus any channel whose slice hash changed (`SKIPPED_CLEAN_CACHE`).
- **Task-matched model tiers**: Checking acronym definitions (`DOCS`) or config-key parity (`SYNC`) runs on fast `flash` or `haiku` models, saving `pro` or `sonnet` reasoning budgets for `QUANT`, `PROOF`, and `OPS`.

## From zero-skill sessions to a compounding skill loop

Across my first **`35` `/trip-check` runs** on **`24` specs** (`194` channel checks, summarized in [`production_telemetry_summary.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/production_telemetry_summary.json)), the harness caught **`121` deduplicated ship-blocking bugs** and **`170` major issues** — stopping `26` broken drafts before clearing `9` clean passes.

My favorite sanity check happened right before tagging `v0.2.0`, when I pointed Trip Sitter at **Trip Sitter's own repository**. The authoring session had already written unit tests and declared everything ready to ship. The fresh reviewers came back with **`8` real blockers**:

> - A loop bug in the optional Google Sheets Apps Script webhook that wrote cell `B5` and skipped the other 20 dashboard KPI formulas on first setup;
> - A missing `LockService` lock when two CI jobs appended telemetry rows at the same time;
> - An unquoted `'Sheet 1'` tab range that failed silently; and
> - An `or`-condition bug in `.tripsitter.json` lookup that trusted a repo-local config file even when `--audit-doc` pointed outside the repo.

The more interesting lesson, though, came from comparing **bare environments with zero custom skills applied** against sessions where I turned Trip Sitter's audit findings back into reusable skills.

When I spun up clean cloud containers or CLI sessions with zero project skills attached, the coding agent worked fast and stepped on the exact same rakes run after run: hardcoding local directory paths, writing spreadsheet `INDEX`/`FILTER` formulas that errored on empty tabs, using local `/tmp` locks across separate cloud jobs, or updating a Python script while forgetting its sibling GitHub Action.

Running Trip Sitter on top of those zero-skill sessions gave me a concrete list of repeat offenders, which turned into a two-part feedback loop:

1. **Move mechanical catches down into Key 1.** Every time an LLM reviewer catches a bug class that can be expressed as a deterministic Python rule — like unquoted colons inside YAML 1.2 frontmatter — that check moves into `grounding_check.py` with a unit test so no model ever has to be paid to catch it again.
2. **Distill repeat workflow bugs upstream into `< 8 KB` authoring skills and domain packs.** Taking the recurring `OPS`, `QUANT`, and `SYNC` blockers from those bare runs and packaging them into compact preflight skills (`SKILL.md <= 8,192 B`) and on-demand `--standard` packs (`resources/standards/packs/<domain>.md`) noticeably cleaned up subsequent sessions. The authoring agent stops making whole categories of mistakes *before* `/trip-check` even starts.

## How to run Trip Sitter (or build your own)

If you want to try Trip Sitter as-is, Key 1 and the `13`-defect benchmark fixture ([`flawed_system_spec.md`](https://github.com/JimKrider/trip-sitter/blob/main/examples/flawed_system_spec.md)) run locally in about twenty seconds with `Python 3.9+` and `git` — zero `pip` packages and zero API keys:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Fail-fast Key 1 check on the sabotaged example spec (<0.2s, 0 LLM tokens):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail

# 2. Preview deterministic channel routing & section slices on a clean spec:
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --plan-channels --emit-slices .tripsitter/slices

# 3. Score Key 1 (5/5) and Key 2 (6/6 Blockers, 0% FDR) against planted bugs:
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

To wire all seven commands (`/trip-brief`, `/trip-draft`, `/trip-check`, `/trip-resolve`, `/trip-build`, `/trip-drift`, and `/trip-map`) into your daily coding agent:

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

- **Drafting and shipping a new change**: `/trip-brief` stress-tests the raw idea, `/trip-draft` writes the spec section-by-section, `/trip-check` runs the Two-Key audit, `/trip-resolve` patches blockers and seals a `SHA-256` entry into `GROUNDING_LEDGER.md` before `/trip-check --recheck`, and `/trip-build` executes the approved plan across isolated `0%`-overlap Git worktrees.
- **Auditing an existing codebase or doc set**: Run `/trip-map` to generate contract-focused directory `README.md` maps, `/trip-drift` to check existing docs and manifests against live code, or `/trip-check <doc> --standard <pack.md>` to layer domain-specific rules (`.tripsitterignore` excludes untracked runtime state files).
- **Browser-only sessions (`Gemini Web`, `Gems`, `NotebookLM`)**: Upload the flat, hash-verified `.md` files in [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) for single-context advisory reviews with zero Model Context Protocol (`MCP`) server setup.

### If you would rather build your own in an afternoon

You do not need my plugin to use this workflow. If you want to wire the same pattern directly into an existing repo, five pieces carry almost all of the weight:

1. **Put a `< 0.2s` stdlib script in front of every review.** Check that cited file paths, relative links, CLI flags, and YAML/JSON headers are valid on disk, and exit non-zero before spawning any LLM reviewer.
2. **Spawn fresh, read-only subagents split by failure mode.** Give each reviewer zero chat history, read-only tool permissions, and one narrow job (dimensional math, code-vs-prose symbols, ops/security blast radius, or cross-file sync), and require Python execution for arithmetic.
3. **Route and slice in code, not prompts.** Parse Markdown headings in your gate script so cheap models (`haiku` / `flash`) handle prose and config parity while reasoning models (`sonnet` / `pro`) read only the sections containing numbers, code contracts, or infrastructure changes.
4. **Hash sections (`SHA-256`) for Pass 2 re-checks.** Log per-section hashes locally in a gitignored `.jsonl` file so fixing one flagged paragraph only re-runs the failed channel and edited sections.
5. **Feed audit catches back into static rules and small skills.** After every ten or twenty runs, promote mechanical bugs into your Python gate and turn recurring architectural mistakes into short (`<= 8 KB`) skills that load before the authoring agent starts typing.

## What I still want to test next

Thirty-five production audits and a `13`-defect benchmark fixture ([`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)) are enough to convince me that two-key review plus skill extraction catches bugs I used to ship, and nowhere near enough to call the setup finished.

Over the next stretch of Schedule K and archive builds, there are three things I want to test much harder: expanding the `evals/` suite from single-file specs into messy multi-file codebase refactors, tracking Recall and False Discovery Rate (`FDR`) across model updates, and stress-testing `--emit-slices` to make sure section slicing does not hide subtle contradictions split across two distant headings.

All of the code, agent prompts, standards packs, and benchmark fixtures are up at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**. If you try it on a gnarly repo — or end up rolling your own version — I would love to hear which classes of spec or codebase drift still slip past your checks.
