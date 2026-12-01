---
layout: post
title: "Building Trip Sitter: Notes from 42 Runs Grounding AI Specs and Code"
subtitle: "How a riff on Google's Elephant-Goldfish workflow grew into a Python AST claim parser, fresh-context reviewers, and shared guardrails across local and cloud sessions."
date: 2026-11-30 12:00:00 -0500
last_modified_at: 2026-12-01 09:00:00 -0500
category_label: "Open Source"
track: "open-source"
reading_time: "13 min read"
description: "Notes from building Trip Sitter (v0.3.0): Python AST claim parsing, fresh-context reviewers, and what drove convergence across 42 audit runs."
primary_sources:
  - "Dave Rensin, 'Elephants, Goldfish, and the New Golden Age of Software Engineering' & google/elephant-goldfish-model (Apache 2.0)"
  - "Trip Sitter v0.3.0 source, Abstract Syntax Tree (AST) claim categorizer, cross-surface sync & telemetry ledger — github.com/JimKrider/trip-sitter"
  - "Trip Sitter telemetry ledger across 42 pre-revision runs on 17 distinct specs and docs (42 Key 1 + 167 executed Key 2 checks = 209 checks through December 1, 2026; 35-run baseline snapshot in evals/production_telemetry_summary.json)"
tags:
  - Open Source
  - Python
  - Software Engineering
---

Over the past few weeks, while writing Python pipelines and documentation for [Schedule K](https://jimkrider.github.io/research/) — a `200M+`-row market and regulatory dataset — and my [1625–2026 genealogy archive](https://jimkrider.github.io/archive/), I built **[Trip Sitter](https://github.com/JimKrider/trip-sitter)** (`v0.3.0`, `Apache 2.0`, pure Python `3.9+` standard library).

The build grew out of one recurring annoyance about ninety minutes into long AI coding sessions. For the first twenty minutes, a strong coding model feels like cheating. Ninety minutes in, once a session touches dozens of scripts, schemas, and formulas, quiet mistakes start slipping into specs and pull requests: an invented command-line interface (`CLI`) flag (`--verify-sync`) missing from Python's `argparse`, `500ms` added to `30s` and written down as `"530s"`, a client header trusted across an auth boundary, or a schema edit that forgets three downstream manifests.

Asking the same chat window to double-check its work at turn 60 rarely catches those bugs. With fifty-nine turns of shortcuts sitting in memory, the model mostly reads what it *meant* to write rather than what is sitting on disk.

Trip Sitter is not a master solution to AI reliability. It is an ongoing build I have now run **`42` times** across real specs and codebases (plus a `43rd` pass on an earlier draft of this post), where each batch of caught bugs gets turned back into deterministic Python checks, unit tests, and portable skills. Here is how the build evolved, what actually moved the numbers, and everything you need to either run it as-is or build your own version.

## Step 1: Starting with Elephants, Goldfish, and a copyright detour

My starting point was Google's open-source **[Elephant-Goldfish Model (`EGM`)](https://github.com/google/elephant-goldfish-model)**, released in October 2026 alongside Dave Rensin's essay *"Elephants, Goldfish, and the New Golden Age of Software Engineering."* The core split in `EGM` clicked right away: one stateful "Elephant" session holds your project context and drafts a design spec without writing code, and stateless "Goldfish" subagents with zero memory of your chat read that spec cold to spot unstated assumptions.

After using that pattern for a while, two things nudged me to build my own take from scratch.

First, I wanted a name with a little more humor that I would actually enjoy typing late at night. I originally wanted to build the reviewer cast around favorite fictional characters — right up until the obvious copyright problem killed that idea if I wanted to open-source the tool and keep iterating on it long-term. Landing on a pun between the incremental code parser [`tree-sitter`](https://tree-sitter.github.io/tree-sitter/) and *"hallucinations"* solved both problems: if everyone already calls made-up outputs hallucinations, hiring a **Trip Sitter** to check whether file paths exist and talk the model out of deploying Kafka for a fifty-row cron job felt right at home.

Second, my problem was bigger than blank-slate design specs. `EGM` shines during pre-code design interviews before implementation exists. Across Schedule K (`6,126` exchange-traded funds (`ETFs`), `5,000+` U.S. Securities and Exchange Commission (`SEC`) Form `13F` institutional filers, Federal Reserve liquidity series, and regional power grids) and the genealogy archive (`45,115` digitized pages and `9.23M` index rows), I needed a way to review **complex, already-living codebases and dense technical docs** where every paragraph makes concrete claims about files, flags, formulas, and cron jobs already tracked in Git.

## Step 2: Turning the `tree-sitter` pun into the actual parser

My earliest multi-agent runs exposed two flaws immediately. First, waking up five frontier models on every draft meant paying five reasoning models to discover the same typo in a file path. Second, handing raw Markdown to a large language model (`LLM`) meant hoping it would hunt down every equation, `--flag`, symbol, and acronym on its own without skimming past line 84.

That is where the `tree-sitter` half of the name stopped being a joke and became the architecture. Complex codebases and technical docs break across several axes at once — math, code contracts, prose contradictions, operational risk, and config drift. **[`grounding_check.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/grounding_check.py) (Key 1)** runs at `0` LLM tokens — in `< 0.2s` (`~0.14s`) for fail-fast static gating and `< 0.5s` (`~0.42s`) for full Python Abstract Syntax Tree (`AST`) symbol and slice extraction — before **[`trip-sitter`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-sitter.md) (Key 2)** dispatches only the fresh, zero-history reviewers that draft actually needs across Gemini (`pro` / `flash`) or Claude (`sonnet` / `haiku`) model tiers:

| Category | What Key 1 Parses & Checks (`0` Tokens, `< 0.5s`) | What Key 2 Audits (`Zero Chat History`) |
| :--- | :--- | :--- |
| **Key 1 Gate (`grounding_check.py`)** | Verifies repo paths, relative links, unresolved `TBD` placeholder stubs, unquoted colons in YAML values, crammed multi-metric cells, `<= 8,192`-byte (`8 KiB`) `SKILL.md` caps, `SHA-256` hash-chained decision ledgers, and Python `ast` CLI flags (`UNKNOWN_CLI_FLAG`) + `file.py::Symbol` refs (`MISSING_SYMBOL`). | *Aborts immediately (`SKIPPED_KEY1_FAIL` in `< 0.2s`) if Key 1 fails — zero subagents spawned.* |
| **1. `QUANT` (`pro` / `sonnet`)** | Extracts every table, global equation or bound (`A = B`), and unit/currency scalar with line numbers into `slice__quant.md`. | Re-computes every extracted formula and scalar in Python (`0` mental math) and checks horizon conflation, float precision, and denominator bugs. |
| **2. `PROOF` (`pro` / `sonnet`)** | Parses cited `.py` files via `ast` (functions, classes, line spans, `argparse` flags), unbound `--flags`, and storage/lock refs. | Checks whether code bodies actually enforce prose promises, verifies primary-source provenance, and flags idempotency or upsert gaps. |
| **3. `DOCS` (`flash` / `haiku`)** | Extracts heading trees, unexpanded acronyms (with exact line numbers), vague filler (`"seamless"`, `"robust"`), and cadence rules. | Catches cross-section contradictions (such as batch in Section 1 vs. streaming in Section 4), mangled edits, and missing newcomer context. |
| **4. `OPS` (`pro` / `sonnet`)** | Indexes infra surfaces (`Kafka`, `cron`), auth/header tokens (`tenant_id`), and whether lock or rollback primitives appear anywhere in the doc. | Pushes back on You Aren't Gonna Need It (`YAGNI`) over-engineering, trust-boundary holes, multi-writer collisions, and missing rollbacks. |
| **5. `SYNC` (`flash` / `haiku`)** | Inventories live manifests, skills, commands, agents, continuous integration (`CI`) workflows, `git diff` files, and cross-surface references. | Traces ripple effects across READMEs, manifests, workflows, unit tests, and downstream consumers. |

Two mechanics keep that handoff honest and cheap on iterative edits:

- **Negative space and `NOT_RUN` honesty**: A static parser can only index tokens written on the page — not an auth check, lock, or rollback runbook the author forgot to mention. Key 2 checks both Key 1's numbered checklist and what was left out, and any timed-out reviewer is marked `NOT_RUN` rather than `0` findings so dropped checks never masquerade as approval.
- **Scoping and follow-up re-checks (`Pass 2+`)**: `--plan-channels` skips channels with empty queues, `--emit-slices` feeds each reviewer only its relevant sections (keeping a global constant index at the top of `slice__quant.md`), `--standard <pack.md>` indexes custom domain tokens automatically, and `--recheck` hashes each section (`SHA-256`) so follow-up passes after edits (`Pass 2+`) only re-run failed channels and changed headings.

Every finding is ranked `BLOCKER`, `MAJOR`, or `NIT`, rolling up into one of three verdicts: `HALLUCINATING -- NO-GO` (any Key 1 failure, `BLOCKER`, or `NOT_RUN` required channel), `DRIFTING -- REVISE` (Key 1 `GO` with `0` `BLOCKER`s alongside `>= 1` `MAJOR` issue, standalone Key-1 pre-checks where Key 2 has not run yet, or browser advisory reviews), or `GROUNDED -- TWO-KEY GO` (Key 1 and all required Key 2 channels `GO` with `0` `BLOCKER`s and `0` `MAJOR`s).

Around `/trip-check`, six companion slash commands (`7` `/trip-*` commands total, each kept in an on-demand `SKILL.md <= 8,192` bytes) grew naturally out of daily use: `/trip-brief` (paired with [`trip-paradox`](https://github.com/JimKrider/trip-sitter/blob/main/agents/trip-paradox.md)'s Theory of Inventive Problem Solving (`TRIZ`) contradiction checks) and `/trip-draft` stress-test designs before code exists; `/trip-resolve` patches blockers and seals settled trade-offs into a hash-chained `SHA-256` `GROUNDING_LEDGER.md` before `/trip-build` executes changes across `0%`-overlap Git worktrees; and `/trip-drift` and `/trip-map` audit existing repositories when there is no new spec at all.

## Step 3: What `42` logged runs actually showed — code hardening vs. skills

To stop guessing whether any of these changes were helping, I wired [`telemetry_ledger.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/telemetry_ledger.py) (`--append-run`, paired with `grounding_check.py --log-run` for standalone or fail-fast Key 1 runs) into every audit, drift scan, and build gate. Every run appends a local record to `.tripsitter/runs.jsonl` and can stream verdicts plus benchmark Recall and False Discovery Rate (`FDR`) scores into a personal Google Sheet — via an optional [Apps Script Webhook](https://github.com/JimKrider/trip-sitter/blob/main/scripts/trip_sitter_sheet_webhook.gs) (guarded by `TRIP_SITTER_WEBHOOK_SECRET`, Google Apps Script's `LockService` + `Run_ID` deduplication, and `[=+-@]` spreadsheet formula-injection escaping), the Google Sheets REST application programming interface (`API`) v4, or Antigravity's `gsheets` CLI, with zero hardcoded IDs in Git.

Through December 1, 2026 (`42` runs across `17` distinct `(Repo, base_path)` specs and docs in `4` repositories — `26` unique `file_path` labels / `27` versioned `(Repo, file_path)` pairs, totaling `42` Key 1 checks and `167` executed Key 2 channel evaluations = `209` executed checks out of `210` dispatched, building on the `35`-run snapshot in [`production_telemetry_summary.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/production_telemetry_summary.json)), the ledger recorded **`149` cumulative within-run `BLOCKER` detections and `193` `MAJOR` detections** (**`97` Pass-1 blockers and `105` Pass-1 majors** on first contact). Those `42` runs span `28` `HALLUCINATING -- NO-GO` drafts, `3` zero-defect Key-1-only `DRIFTING -- REVISE` pre-checks on this post, and `11` `GO` passes (`7` Two-Key `GO` runs — `6` full `5/5` panels plus `1` `/trip-build` `PROOF+SYNC` gate — and `4` Key-1/`pytest` gates).

Right before tagging `v0.2.0`, pointing Trip Sitter at **its own repository** after unit tests were already green caught **`8` real blockers** (`Run #31`) — including a bootstrap loop in `trip_sitter_sheet_webhook.gs` that re-checked cell `A1` mid-loop and skipped every dashboard formula block after `A1:I2` (plus an unguarded `B6/B5` zero-division formula), a missing `LockService` lock on concurrent CI writes, an unquoted `'Sheet 1'` range, and an `or`-condition path-trust bug in `.tripsitter.json`.

Even better: when I ran a full Two-Key `/trip-check` on an earlier draft of **this article** (`Run #43`), `QUANT` and `PROOF` caught me misreading my own ledger. I had split the `42` runs in half (`104` blockers in runs `1–21` vs. `45` in runs `22–42`) and credited reusable skills for cutting blockers in half. Decomposing the `42` rows by cohort told a much sharper story:

- **Stratified by pass type (`97 + 28 + 24 + 0 = 149` blockers)**: The `13` Pass-1 multi-channel baselines on untouched targets averaged **`7.46` blockers per run** (`97` blockers, max `14` on `Run #19`); the `22` subsequent Pass-2..11 runs averaged **`2.36` blockers per run** (`52` blockers total: **`1.33` per run** across `21` active remediation passes summing `28` blockers, plus **`24` blockers** on `Run #40` when `v0.3.0` re-audited an unpatched legacy status log under stricter checks); and `7` second-half runs were standalone Key-1/`pytest` gates (`0` Key 2 blockers).
- **Deterministic code and unit tests drove the real convergence jump (`7–11` passes down to `1–2` passes)**: Early specs took **`7` passes** (`phase3`) and **`11` passes** (`wave1`) to reach `GO` because thin static checks left LLM reviewers catching broken CLI flags, locks, and YAML bugs round after round. Adding **`+6,114` net lines (`+6,218` insertions across `scripts/` and `tests/`, including `+1,762` net lines in `grounding_check.py`)** across `v0.1.0 -> v0.3.0` — fail-fast routing/slicing (`62acf8c`), unquoted YAML colon checks (`00885ba`), Python `ast` `UNKNOWN_CLI_FLAG` and `MISSING_SYMBOL` checks (`4b42aed`), and `29/29` unit tests (`45599f0`), alongside repo `pytest` suites — collapsed convergence to **`2` passes** (`8 -> 0` blockers on Trip Sitter's [`README.md`](https://github.com/JimKrider/trip-sitter/blob/main/README.md); `4 -> 0` on `KG_SPEC_01`) and **`1` pass** (`0/0/0` across all `5/5` blind channels on [`ARCHITECTURE.md`](https://github.com/JimKrider/trip-sitter/blob/main/docs/ARCHITECTURE.md) in `Run #38`).
- **Compact `SKILL.md` files (`<= 8,192` bytes / `8 KiB`) cleaned up avoidable Pass-1 noise**: Whenever I ran bare sessions with zero custom skills attached, the coding agent kept re-introducing the same habits — hardcoded `/Users/` paths, unguarded Google Sheets `INDEX()` and `FILTER()` formulas on empty tabs, host-local `/tmp` locks across cloud jobs, and forgotten GitHub Actions. Distilling those repeat mistakes into small preflight `SKILL.md` files and `--standard` domain packs reduced silly first-draft mistakes (`3 -> 1 -> 0` blockers in `3` passes on `GCP_CLOUD_RUN_GUIDE.md`), while deterministic Python code enforced the hard invariants underneath.

## Step 4: Making those checks and skills match across Cloud and local Antigravity

Once those code gates and `SKILL.md` files worked on my laptop, I hit the next snag: environment drift. Much of this build happened inside **[Google Antigravity](https://antigravity.google.com)**, switching between local workstation sessions (`agy` CLI and desktop app) and **Antigravity Cloud Remote Projects** — fresh Linux containers spun up directly against GitHub repositories so multi-repo work can run in parallel or away from my desk.

On a laptop, an agent quietly benefits from months of local plugin checkouts, shell helpers, and dotfiles. Spin up a brand-new cloud container, and the agent wakes up back in a "zero-skill" blank room unless every skill, subagent prompt, model-tier rule, and verification script travels in Git.

Closing that gap meant enforcing cross-surface parity in CI. Every Trip Sitter skill, agent prompt, and `flash`/`haiku` vs. `pro`/`sonnet` tier lives once in the repository: `grounding_check.py --strict` validates the CLI and Cloud JSON/TOML manifests, while [`sync_gemini_bundle.py`](https://github.com/JimKrider/trip-sitter/blob/main/scripts/sync_gemini_bundle.py) (`--build --verify` locally on edit, read-only `--verify` in GitHub Actions) mirrors `skills/*/SKILL.md` into Antigravity Cloud's `.agents/skills/` directory and exports the flat [`gemini-sync/`](https://github.com/JimKrider/trip-sitter/tree/main/gemini-sync) Markdown bundle for upload into browser tools (`Gemini Web`, custom `Gems`, and `NotebookLM` — which run in single-context five-lens advisory mode with `Key 1` and isolated `Key 2` marked `NOT_RUN`, capped at `DRIFTING -- REVISE` until `grounding_check.py` passes in CLI or CI).

In practice, I attach public `JimKrider/trip-sitter` alongside a small private companion skills repo (holding project-specific preflight scripts and `--standard` packs) as GitHub resources inside an Antigravity Cloud project. Ephemeral cloud containers and CI jobs resolve the shared Google Sheet via `TRIP_SITTER_WEBHOOK_URL` or `TRIP_SITTER_SHEET_ID` environment secrets (`--scope global` in `~/.config/trip-sitter/config.json` locally) while `--environment` tags the source plane (`local`, `cloud_antigravity`, `gemini-cli`, or `ci`), streaming cloud and local runs into the same ledger.

## Using Trip Sitter — or building your own version

If you want to run Key 1, the `tree-sitter`-style claim categorizer, and the `13`-defect benchmark fixture ([`flawed_system_spec.md`](https://github.com/JimKrider/trip-sitter/blob/main/examples/flawed_system_spec.md)) locally, the whole check runs in about twenty seconds with `Python 3.9+` and `git` — zero `pip` packages and zero `API` keys:

```bash
git clone https://github.com/JimKrider/trip-sitter.git
cd trip-sitter

# 1. Fail-fast Key 1 check on the sabotaged spec (<0.2s, 0 LLM tokens, logs SKIPPED_KEY1_FAIL):
python3 scripts/grounding_check.py \
  --audit-doc examples/flawed_system_spec.md --abort-on-key1-fail --log-run

# 2. Parse typed claim categories, route channels & emit slices on a clean doc (<0.5s):
python3 scripts/grounding_check.py --audit-doc docs/ARCHITECTURE.md \
  --extract-nodes --plan-channels --emit-slices .tripsitter/slices

# 3. Score full-panel benchmark report (run without fail-fast) across all 13 planted bugs
#    — Key 1 (5/5) + Key 2 (6/6 Blockers, 2/2 Majors, 0% FDR):
python3 scripts/telemetry_ledger.py --score-eval \
  --report-file examples/sample_trip_check_report.md --json
```

Run one of the install commands below to register all seven `/trip-*` slash commands in your coding agent — or paste the **[One-Prompt Agent Setup](https://github.com/JimKrider/trip-sitter#one-prompt-agent-setup)** from the README and **[Wiki](https://github.com/JimKrider/trip-sitter/wiki)** so your agent configures `.gitignore` exclusions and optional Google Sheet telemetry automatically:

```bash
# Google Antigravity locally (or attach JimKrider/trip-sitter in a Cloud Remote Project):
agy plugin install https://github.com/JimKrider/trip-sitter

# Gemini CLI extension:
gemini extensions install https://github.com/JimKrider/trip-sitter

# Claude Code (clone + custom .claude/agents subagents; for Cursor, see Wiki setup):
git clone https://github.com/JimKrider/trip-sitter.git ~/.local/share/trip-sitter
mkdir -p .claude/agents && cp ~/.local/share/trip-sitter/agents/*.md .claude/agents/
```

If you install manually, add `.tripsitter/`, `.tripsitter.json`, `trip_check_report.md`, `trip_drift_report.md`, `concepts_brief.md`, `design_spec.md`, `.env`, and `.env.*` to your working repo's `.gitignore` (and link Sheets with `--scope global` or environment secrets) so local run logs, audit reports, and webhook URLs never get committed.

And if you would rather build a lighter version inside your own repo instead of adopting a plugin, five pieces carry almost all of the weight:

1. **Check mechanical truth and `ast` symbols in `< 0.2s`–`0.5s` before any LLM call** (repo paths, links, YAML/JSON headers, `argparse` flags, and function names), exiting non-zero on failure.
2. **Pre-parse typed claim queues with line numbers** (equations, code refs, acronyms, and infra/auth surfaces, plus a flag when locks or rollbacks are missing) so reviewers never skim raw prose blind.
3. **Spawn fresh, zero-history reviewers matched to model cost** (`haiku` / `flash` for prose and config sync; `sonnet` / `pro` for math, code contracts, and ops), requiring Python for arithmetic.
4. **Log every run to a gitignored `.jsonl` ledger with `SHA-256` section hashes and `--environment` tags** (plus shared-secret auth, `LockService` + `Run_ID` deduplication, and `[=+-@]` formula-injection escaping if streaming to Google Sheets) so `Pass 2+` only re-runs dirty slices.
5. **Turn repeat catches into Python checks first and `<= 8,192`-byte (`8 KiB`) Git-tracked skills second** so mechanical bugs become hard code failures and authoring guardrails load identically across local terminals and cloud containers.

## Where the build goes next

Forty-two runs (plus the pass that caught the cohort bug in this article) are enough to show that deterministic code checks, fresh-context reviewers, and portable skills compound quickly — and nowhere near enough to call the build finished, especially on sprawling multi-file refactors where prose specs and code move at the same time.

Next on my list as Schedule K and the archive keep growing: expanding `evals/` beyond single-file specs into multi-file codebase changes, extending Key 1's symbol parser past Python `ast` into `TypeScript`, `SQL`, and `Go` contracts, and tracking Recall and `FDR` ([`planted_hallucinations.json`](https://github.com/JimKrider/trip-sitter/blob/main/evals/planted_hallucinations.json)) across local and cloud runs as new models ship.

All of the code, agent prompts, domain packs, and benchmark fixtures live at **[github.com/JimKrider/trip-sitter](https://github.com/JimKrider/trip-sitter)**, alongside setup guides in the **[Wiki](https://github.com/JimKrider/trip-sitter/wiki)** and open threads in **[GitHub Discussions](https://github.com/JimKrider/trip-sitter/discussions)**. If you run it on a complex repo — or end up building your own spin on the loop — I would love to hear what it catches and what still slips through.
