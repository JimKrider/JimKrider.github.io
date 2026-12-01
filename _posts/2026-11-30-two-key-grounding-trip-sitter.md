---
layout: post
title: "Why Asking an AI to Double-Check Its Own Work Rarely Works"
subtitle: "Working notes from building Trip Sitter: starting with Google's Elephant-Goldfish workflow, parsing specs like tree-sitter, keeping Cloud and local Antigravity agents on the same skills, and logging every run."
date: 2026-11-30 12:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "14 min read"
description: "Working notes from building Trip Sitter (v0.3.0): parsing specs and Python AST ahead of fresh reviewers, syncing skills across Cloud and local Antigravity projects, and logging every audit run."
primary_sources:
  - "Dave Rensin, 'Elephants, Goldfish, and the New Golden Age of Software Engineering' & google/elephant-goldfish-model (Apache 2.0)"
  - "Trip Sitter v0.3.0 source, AST claim categorizer, cross-surface sync & telemetry ledger — github.com/JimKrider/trip-sitter"
  - "Sanitized audit log across 35 runs on 24 engineering and quantitative specs (194 channel checks, As_Of 2026-11-30)"
tags:
  - Open Source
  - Python
  - Software Engineering
---

A few months ago, while writing Python pipelines and technical docs for [Schedule K](https://jimkrider.github.io/research/) — a `200M+`-row market and regulatory dataset — and my [1625–2026 genealogy archive](https://jimkrider.github.io/archive/), I kept hitting the same ninety-minute wall in long AI coding sessions.

For the first twenty minutes, a good coding model feels like cheating. Ninety minutes in, once a session spans dozens of files, schemas, and formulas, things start slipping in quiet ways. The model will hand over a clean, confident spec or pull request while:

- Inventing a CLI flag (`--verify-sync`) that does not exist in `argparse`,
- Adding `500ms` of parse time to a `30s` timeout and writing `"530s"` in a summary table,
- Trusting a client-supplied header across an auth boundary, or
- Updating a schema in one script while forgetting three manifests and a GitHub Action downstream.

The obvious move is to ask the same chat window to double-check its work before you commit. Almost everyone tries that first. At turn 60, with fifty-nine turns of compromises and half-abandoned ideas still sitting in context, the model mostly reads what it *meant* to write rather than what is sitting on disk.

This post is not a pitch for a master solution to AI reliability. It is a set of working notes from building **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`v0.3.0`, `Apache 2.0`, pure Python `3.9+` standard library) — where the idea started, how the automation grew, how I keep local and cloud agents reading the exact same instructions, and enough detail to either run it on your own repo or build a lighter version yourself.

## Starting with Elephants, Goldfish, and a copyright problem

My starting point was Google's open-source **[Elephant-Goldfish Model (`EGM`)](https://github.com/google/elephant-goldfish-model)**, released in October 2026 alongside Dave Rensin's essay *"Elephants, Goldfish, and the New Golden Age of Software Engineering."* The central split in `EGM` made immediate sense: one long-memory "Elephant" session holds your project history and writes a design spec without touching code, and stateless "Goldfish" subagents with zero memory of your chat read that spec cold to spot unstated assumptions.

After living with that workflow for a bit, two things pushed me to build my own version from scratch.

The first was pure personality. "Elephants and Goldfish" is a clean mental model, though a little dry for a tool I knew I would be running at eleven at night. I originally wanted to theme the reviewer lineup around a cast of favorite fictional characters — right up until the obvious copyright problem killed that plan if I wanted to open-source the repo and keep building on it.

A pun between [`tree-sitter`](https://tree-sitter.github.io/tree-sitter/) and the industry's favorite euphemism solved both problems at once. Everyone already calls made-up AI outputs *"hallucinations,"* so hiring a **Trip Sitter** to sit quietly beside the model, check whether its file paths exist, and talk it out of deploying Kafka for a fifty-row cron job made me laugh. Better yet, as I iterated on the code, the `tree-sitter` half stopped being just a pun and turned into the actual design: parse the document and codebase into typed, line-numbered categories first, then hand those structured queues to fresh reviewers.

The second reason was scope. `EGM` focuses primarily on pre-code design interviews before implementation starts. Across Schedule K (`6,126` ETFs, `5,000+` SEC `13F` filers, Fed liquidity series, and regional power grids) and the genealogy archive (`45,115` digitized pages and `9.23M` historical index rows), my main headache was auditing **already-living codebases and dense documentation** — files where every paragraph makes testable claims about scripts, flags, CSV schemas, formulas, and cron schedules already tracked in Git.

## Parsing categories in Key 1 before waking up Key 2

My earliest multi-agent prototypes made two expensive mistakes in a row. First, I woke up five frontier reasoning models on every draft — burning tokens so five separate agents could discover the same typo in a file path. Second, even after splitting reviewers by specialty, handing raw Markdown to an LLM meant the model still had to *hunt* for every equation, `--flag`, function name, and acronym by eye. If it skimmed past line 84, line 84 never got checked.

Large codebases and technical docs fail along very different seams at once: dimensional math, code symbols, prose contradictions, operational blast radius, and cross-file drift. Trip Sitter is far from the only way to review them, though running **[`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) (Key 1) like a zero-token `tree-sitter` pass** ahead of **five narrow, zero-history reviewers (Key 2)** changed both the cost and the catch rate right away:

| Category | What Key 1 Parses & Checks (`0` Tokens, `< 0.2s`) | What Key 2 Audits (`Zero Chat History`) |
| :--- | :--- | :--- |
| **Key 1 Gate (`grounding_check.py`)** | Verifies repo paths, relative links, `TBD` stubs, YAML 1.2 colons, crammed multi-metric cells, `<= 8,192 B` skill caps, `SHA-256` ledgers, and Python `ast` CLI flags (`UNKNOWN_CLI_FLAG`) + `file.py::Symbol` refs (`MISSING_SYMBOL`). | *Aborts immediately (`SKIPPED_KEY1_FAIL`) if Key 1 fails — zero subagents spawned.* |
| **1. `QUANT` (`pro` / `sonnet`)** | Extracts every table, global equation or bound (`A = B`), and unit/currency scalar (`L1..LN`) into `slice__quant.md`. | Re-computes every extracted formula and scalar in Python (`0` mental math) and checks horizon conflation, float precision, and denominator bugs. |
| **2. `PROOF` (`pro` / `sonnet`)** | Parses cited `.py` files via `ast` (functions, classes, line spans, `argparse` flags), unbound `--flags`, and storage/lock refs. | Checks whether code bodies actually enforce prose promises, verifies primary-source provenance, and flags idempotency or upsert gaps. |
| **3. `DOCS` (`flash` / `haiku`)** | Extracts heading trees, unexpanded acronyms (`Q-BILL@L9`), vague filler (`"seamless"`, `"robust"`), and cadence rules. | Catches cross-section contradictions (such as batch in Section 1 vs. streaming in Section 4), mangled edits, and missing newcomer context. |
| **4. `OPS` (`pro` / `sonnet`)** | Indexes infra surfaces (`Kafka`, `cron`), auth/header tokens (`tenant_id`), and whether lock or rollback primitives appear anywhere in the doc. | Pushes back on You Aren't Gonna Need It (`YAGNI`) over-engineering, trust-boundary holes, multi-writer collisions, and missing rollbacks. |
| **5. `SYNC` (`flash` / `haiku`)** | Inventories live manifests, skills, commands, agents, CI workflows, `git diff` files, and cross-surface references. | Traces ripple effects across READMEs, manifests, workflows, unit tests, and downstream consumers. |

When you attach a domain checklist with `--standard <pack.md>`, Key 1 also indexes that pack's domain tokens automatically so project-specific rules land in the right reviewer's queue without touching the parser.

One boundary matters a great deal here: **negative space**. A static parser can only index tokens that *appear* on the page. It cannot tokenize a lock, an auth check, or a rollback runbook that the author forgot to write down in the first place. Key 1 helps by flagging when lock or rollback primitives are completely absent from an operational spec, and every Key 2 reviewer is prompted to check **both** Key 1's numbered checklist **and** what was quietly left out.

## From pre-mortem to Git worktrees: the full workflow

Once the core `/trip-check` audit worked reliably, the obvious friction moved one step earlier and one step later in the build cycle. Catching a bad architecture tradeoff *after* writing a twenty-page spec wastes an evening; approving a clean spec and then letting three coding agents trample the same files on `main` wastes the next morning.

Today Trip Sitter ships **seven slash commands** (`<= 8,192 B` per `SKILL.md`, enforced in CI) covering both new builds and older repositories that already have battle scars:

- **Stress-testing before you draft (`/trip-brief` -> `/trip-draft`)**: `/trip-brief` runs a blind pre-mortem across `QUANT`, `OPS`, and `DOCS` alongside [`trip-paradox`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-paradox.md), a Theory of Inventive Problem Solving (`TRIZ`) contradiction solver that looks for ways to eliminate design trade-offs instead of brute-forcing them with extra moving parts. `/trip-draft` then writes `design_spec.md` section by section with explicit human checkpoints.
- **Locking resolved decisions (`/trip-check` -> `/trip-resolve`)**: After `/trip-check` writes `trip_check_report.md`, `/trip-resolve` walks through each `BLOCKER` and `MAJOR` finding with you, patches the spec, re-runs Key 1, and seals a hash-chained `SHA-256` entry into `GROUNDING_LEDGER.md` (`--seal-block` and `--verify-ledger`) so settled trade-offs are tamper-evident on later passes.
- **Building in isolated worktrees (`/trip-build`)**: Once a spec clears `GROUNDED -- TWO-KEY GO`, [`trip-builder`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-builder.md) splits implementation into isolated Git worktrees with **`0%` file overlap**, runs tests inside each slice, and runs a final `PROOF` + `SYNC` check before anything merges.
- **Auditing repos you already have (`/trip-drift` & `/trip-map`)**: Most days you are not writing a fresh design doc at all. `/trip-drift` compares checked-in docs, schemas, and manifests directly against live code and Git SHAs (`trip_drift_report.md`), while `/trip-map` sends fast read-only scouts through an unfamiliar codebase to write contract-focused directory `README.md` maps.

## Keeping Tuesday-night runs cheap — and logging every pass

None of this matters if an audit is too slow or expensive to run on an ordinary Tuesday night. Four guardrails in [`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) keep token spend predictable:

1. **Node-driven channel routing (`--plan-channels`)**: Python inspects parsed category counts and `git diff` before waking any model. Prose-only docs skip `QUANT` (`SKIPPED_ROUTER`); self-contained notes skip `SYNC`; edits with zero infra, cron, or auth surfaces skip `OPS`.
2. **Pre-categorized section slicing (`--emit-slices`)**: Instead of feeding a `30 KB` spec five times over, Key 1 writes scoped `slice__<channel>.md` files while prepending a **global equation and constant index** onto `slice__quant.md` so `BATCH_CAP = 500` in Section 1 never hides from a capacity table in Section 5.
3. **Dirty-section caching on Pass 2 (`--recheck`)**: Each run hashes every Markdown section (`SHA-256`). If four channels pass on Pass 1 and only `PROOF` flags a bug, Pass 2 re-runs Key 1 for free and wakes up only `PROOF` plus any channel whose slice hash actually changed (`SKIPPED_CLEAN_CACHE`).
4. **Task-matched model tiers and `NOT_RUN` honesty**: `DOCS` and `SYNC` run on fast `flash` or `haiku` models while `QUANT`, `PROOF`, and `OPS` use `pro` or `sonnet` — and if a required subagent ever times out, it reports `NOT_RUN` rather than `0` findings so a dropped check never masquerades as approval.

The piece I added most recently — and wish I had wired in on day one — is **automatic run and calibration telemetry** via [`telemetry_ledger.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/telemetry_ledger.py) and `--log-run`. Every `/trip-check` (including `0`-token Key 1 fail-fast aborts), `/trip-drift` scan, `/trip-build` merge gate, and standalone `grounding_check.py --log-run` invocation writes an append-only record locally to `.tripsitter/runs.jsonl`.

If you work across local terminals, cloud containers, and CI, `telemetry_ledger.py` can also stream runs and benchmark scores (`--append-eval`) — with zero hardcoded Sheet IDs in Git and offline replay via `--sync-pending` — through an optional [Apps Script Webhook](https://github.com/JimKrider/trip-sitter/blob/main/scripts/trip_sitter_sheet_webhook.gs), the Google Sheets REST v4 API, or Antigravity's `gsheets` CLI into four auto-bootstrapped tabs: `00_Summary_Dashboard`, `Trip_Sitter_Runs`, `Channel_Breakdown`, and `Eval_Calibration` (which tracks Recall and False Discovery Rate (`FDR`) against [`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)).

## What the logs showed: zero-skill runs vs. a compounding skill loop

Across my first **`35` logged `/trip-check` runs** on **`24` production specs** (`194` channel checks, published in sanitized form in [`production_telemetry_summary.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/production_telemetry_summary.json)), the harness caught **`121` deduplicated ship-blocking bugs** and **`170` major issues** — stopping `26` broken drafts before clearing `9` clean releases.

My favorite sanity check happened right before tagging `v0.2.0`, when I pointed Trip Sitter at **Trip Sitter's own repository**. My coding session had already written unit tests and declared everything ready to publish. The fresh reviewers came back with **`8` real blockers**:

> - A loop bug in [`trip_sitter_sheet_webhook.gs`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/trip_sitter_sheet_webhook.gs) that wrote cell `B5` and skipped the other 20 dashboard KPI formulas on initial setup;
> - A missing `LockService` lock when two CI jobs appended telemetry rows at the same time;
> - An unquoted `'Sheet 1'` tab range that failed silently; and
> - An `or`-condition bug in `.tripsitter.json` lookup that trusted a repo-local config file even when `--audit-doc` pointed outside the repo.

The most useful lesson, though, came from comparing **bare environments with zero custom skills attached** against runs where I fed Trip Sitter's logged findings back into static checks and small authoring skills.

Whenever I spun up a clean cloud container or CLI session with zero project skills loaded, the coding model worked fast and stepped on the exact same rakes every time: hardcoding local `/Users/` paths, inventing CLI flags, writing spreadsheet `INDEX`/`FILTER` formulas that blew up on empty tabs, using local `/tmp` file locks across separate cloud jobs, or updating a Python script while forgetting its paired GitHub Action.

Having every run logged in `.tripsitter/runs.jsonl` turned those repeat failures into a steady two-way loop:

1. **Push mechanical catches down into Key 1.** Whenever an LLM reviewer catches a bug class that Python can check deterministically — like YAML 1.2 unquoted colons (`v0.2.0`) or `argparse` `UNKNOWN_CLI_FLAG` and `file.py::Symbol` AST checks (`v0.3.0`) — that rule moves into `grounding_check.py` with a unit test so you never pay a model to spot it again.
2. **Turn recurring architectural mistakes upstream into `< 8 KB` skills and `--standard` packs.** Taking the top `OPS`, `QUANT`, and `SYNC` blockers from zero-skill sessions and distilling them into compact preflight skills (`SKILL.md <= 8,192 B`) and domain packs (`resources/standards/packs/<domain>.md`) noticeably cleaned up later sessions. Instead of catching ten blockers at the end, the authoring agent stops introducing most of them *before* `/trip-check` starts.

## Keeping Cloud and local agents on the same playbook with Antigravity

A big chunk of building and testing Trip Sitter happened inside **[Google Antigravity](https://antigravity.google.com)**, bouncing back and forth between local workstation sessions (`agy` CLI and desktop app) and **Antigravity Cloud Remote Projects** — isolated Linux containers spun up directly against GitHub repositories so multi-repo tasks can run in parallel or away from my desk.

That jump between local and cloud is actually what exposed the "zero-skill" problem so clearly. On a laptop, an agent inherits months of local dotfiles, plugin checkouts, and shell helpers without you noticing. Spin up a fresh Cloud Remote Project container, and none of that local muscle memory comes along for the ride unless every skill, subagent prompt, model-tier rule, and verification script travels as a versioned repository resource.

Getting Cloud and local projects to give agents the exact same directions regardless of environment took three deliberate design choices:

- **One canonical instruction tree, auto-synced and byte-verified across surfaces**: Every rule lives once under `skills/*/SKILL.md`, `agents/*.md`, [`GEMINI.md`](https://github.com/JimKrider/trip-sitter/blob/main/GEMINI.md), and `resources/standards/<name>.md`. Locally, Antigravity reads [`plugin.json`](https://github.com/JimKrider/trip-sitter/blob/main/plugin.json), Gemini CLI reads [`gemini-extension.json`](https://github.com/JimKrider/trip-sitter/blob/main/gemini-extension.json) and `commands/*.toml`, and Claude Code or Cursor reads `agents/*.md`. For Antigravity Cloud Remote Projects, [`sync_gemini_bundle.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/sync_gemini_bundle.py) (`--build --verify` in CI) mirrors those exact instructions into `.agents/skills/*/SKILL.md` alongside [`skills.json`](https://github.com/JimKrider/trip-sitter/blob/main/.agents/skills.json) and [`agents.json`](https://github.com/JimKrider/trip-sitter/blob/main/.agents/agents.json) (preserving `flash` vs. `pro` and `haiku` vs. `sonnet` model tiers), while also generating [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) for browser tools. Attaching `JimKrider/trip-sitter` as a GitHub resource in a Cloud project loads the identical skills and subagents on container boot.
- **Layering private project skills alongside the public plugin**: Public `trip-sitter` stays general-purpose and secret-free. For project-specific rules I do not want inside a public CLI — like Schedule K's preflight scripts, Google Sheets and Docs write-lock guardrails, or domain standards — I attach a small private companion skills repository right alongside `JimKrider/trip-sitter` in the same Antigravity Cloud project (`--standard <pack.md>`, without shadowing public `trip-*` names). A fresh cloud container wakes up with the exact same guardrails as my local terminal.
- **Environment-tagged telemetry out of ephemeral containers (`--environment`)**: Because cloud devboxes are temporary, writing only to a local disk hides half your runs. Tagging runs with `--environment` (`local`, `cloud_antigravity`, `gemini-cli`, or `ci`) lets `telemetry_ledger.py` stream audit results out of ephemeral containers via an Apps Script Webhook, REST v4, or Antigravity's `gsheets` CLI into the same shared Google Sheet — making it obvious right away if cloud sessions ever drift from local ones.

## Try it in twenty seconds, wire up your agent, or roll your own

If you want to kick the tires locally, Key 1, the `tree-sitter`-style claim categorizer, and the `13`-defect benchmark fixture ([`flawed_system_spec.md`](https://github.com/JimKrider/trip-sitter/blob/main/examples/flawed_system_spec.md)) run in about twenty seconds with `Python 3.9+` and `git` — zero `pip` packages and zero API keys:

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

Attaching all seven commands across local CLIs or an Antigravity Cloud Remote Project takes a minute — or you can paste the **[One-Prompt Agent Setup](https://github.com/JimKrider/trip-sitter#one-prompt-agent-setup)** from the README and let your agent configure `.gitignore` hygiene and optional 4-tab Google Sheet telemetry for you:

```bash
# Google Antigravity CLI locally:
agy plugin install https://github.com/JimKrider/trip-sitter
# (In Antigravity Cloud: Project Settings > Resources > Add Resource > GitHub -> JimKrider/trip-sitter)

# Gemini CLI extension:
gemini extensions install https://github.com/JimKrider/trip-sitter

# Claude Code / Cursor (clone + custom subagents with haiku/sonnet model tiers):
git clone https://github.com/JimKrider/trip-sitter.git ~/.local/share/trip-sitter
mkdir -p .claude/agents && cp ~/.local/share/trip-sitter/agents/*.md .claude/agents/
```

If you work in browser-only tools (`Gemini Web`, `Gems`, or `NotebookLM`) where spawning local subprocesses is impossible, [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) exports flat, `SHA-256`-verified `.md` bundles for single-context five-lens advisory reviews with zero Model Context Protocol (`MCP`) setup (`sync_gemini_bundle.py --check-remote` checks drift against `main`). Step-by-step cloud and local setup guides live in the **[Trip Sitter Wiki](https://github.com/JimKrider/trip-sitter/wiki)**.

### If you would rather build your own in an afternoon

You do not need my repo to borrow the workflow. Five small building blocks do almost all of the real work:

1. **Verify mechanical truth and `ast` symbols in `< 0.2s` before any LLM call.** Check repo paths, relative links, YAML/JSON headers, and `argparse` flags or function definitions in a standard-library script, and exit non-zero on failure.
2. **Pre-parse typed claim queues per reviewer.** Have that same script pull out every equation and number, AST code reference, unexpanded acronym, and infra/auth surface with exact line numbers — plus a flag when lock or rollback primitives are missing — instead of asking LLMs to skim raw prose.
3. **Dispatch fresh, read-only reviewers matched to model cost.** Give each subagent zero chat history and only its pre-parsed slice (`haiku` / `flash` for prose and config parity; `sonnet` / `pro` for math, code contracts, and ops), requiring Python execution for arithmetic.
4. **Log every run and hash sections (`SHA-256`) for Pass 2.** Write append-only `.jsonl` run logs with per-section hashes (and an `--environment` tag) so fixing one paragraph only re-runs the failed channel and edited sections — and so you can measure pass rates and `FDR` across machines.
5. **Version your `< 8 KB` skills in Git so cloud and local agents share one brain.** Every dozen runs, graduate mechanical catches down into your Python parser and check repeat workflow guardrails into a Git-backed skills repo so ephemeral cloud containers and local terminals wake up with identical instructions.

## What I still want to test next

Thirty-five production audits, the `v0.3.0` AST claim categorizer, Cloud-to-local skill parity, live telemetry streaming, and a `13`-defect calibration fixture ([`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)) are enough to convince me that deterministic pre-parsing plus shared skill feedback catches bugs I used to miss — and nowhere near enough to call the tool finished.

Over the next stretch of Schedule K and archive builds, three things sit at the top of my list: expanding `evals/` from single-file specs into messy multi-file refactors, extending Key 1's symbol parser beyond Python `ast` into `TypeScript`, `SQL`, and `Go` contracts, and watching `Eval_Calibration` Recall and `FDR` across both local and cloud runs as more checks move out of prompts and into code.

All of the source code, agent prompts, domain packs, and benchmark fixtures are up at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**, along with setup docs in the **[Wiki](https://github.com/JimKrider/trip-sitter/wiki)** and open threads in **[GitHub Discussions](https://github.com/JimKrider/trip-sitter/discussions)**. If you try it on a gnarly repo — or end up building your own twist on it — I would love to hear what still slips past your checks.
