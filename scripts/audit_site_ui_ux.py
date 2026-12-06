#!/usr/bin/env python3
"""Deterministic UI/UX & hygiene gatekeeper for JimKrider.github.io (0 LLM tokens)."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]

NUM_PILL_RE = re.compile(
    r"^("
    r"(?:[~+-]?\$?\d[\d.,]*(?:&ndash;|–|-)[~+-]?\$?\d[\d.,]*[BMK%]?)"
    r"|(?:[~+-]?\$\d[\d.,]*[BMK]?\+?)"
    r"|(?:[+-]?\d[\d.,]*%)"
    r"|(?:\d[\d.,]*x)"
    r"|(?:\d[\d.,]*[BMK]\+?)"
    r"|(?:\d[\d.,]*\s+(?:BTC|ETH|LTC|GW|MW|EH/s|ZH/s|TH/s|tps|days?|years?|rows?))"
    r"|(?:1[6-9]\d{2}|20\d{2})"
    r"|(?:\d{1,3}(?:,\d{3})+)"
    r"|(?:[0-9]{1,3})"
    r")$"
)

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
BANNED_LEAKS = [
    "Master Index",
    "started in August",
    "Update (December",
    "stooq",
    "sraf",
    "yfinance",
    "megas4.com",
    "sk-cold-archive-pub",
    "sk-pub-commercial-lake",
]


def check_repo(repo_root: pathlib.Path) -> list[str]:
    violations: list[str] = []

    css_path = repo_root / "assets/css/site.css"
    css_txt = css_path.read_text(encoding="utf-8")
    layout_txt = (repo_root / "_layouts/layout.html").read_text(encoding="utf-8")
    writing_txt = (repo_root / "writing.html").read_text(encoding="utf-8")
    research_txt = (repo_root / "research.html").read_text(encoding="utf-8")
    archive_txt = (repo_root / "archive.html").read_text(encoding="utf-8")
    post_layout_txt = (repo_root / "_layouts/post.html").read_text(encoding="utf-8")
    ref_layout_txt = (repo_root / "_layouts/reference.html").read_text(encoding="utf-8")

    # UI-01: No double horizontal dividers between post-header and site-section
    if ".post-header + .site-section" not in css_txt:
        violations.append("UI-01: Missing '.post-header + .site-section' anti-double-border guard in site.css")
    for p in sorted(repo_root.glob("*.html")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"</header>\s*<section\s+class=\"[^\"]*\bsite-section\b", txt):
            violations.append(f"UI-01: {p.name} places <section class='site-section'> directly after </header> (causes double horizontal rule)")

    # UI-02: Zero unnecessary number/date/currency/percentage <code> or backtick pills
    pill_targets = (
        [repo_root / "research.html", repo_root / "writing.html", repo_root / "projects.html", repo_root / "archive.html", repo_root / "index.html", repo_root / "about.html"]
        + sorted((repo_root / "_posts").glob("*.md"))
        + sorted((repo_root / "_reference").glob("*.md"))
    )
    for p in pill_targets:
        if not p.exists():
            continue
        rel = str(p.relative_to(repo_root))
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if p.suffix == ".html":
            for m in re.finditer(r"<code>([^<]+)</code>", txt):
                if NUM_PILL_RE.match(m.group(1)):
                    violations.append(f"UI-02: Unnecessary HTML numeric pill <code>{m.group(1)}</code> in {rel}")
        else:
            parts = txt.split("---", 2)
            body = parts[2] if len(parts) == 3 else txt
            for m in re.finditer(r"`([^`\n]+)`", body):
                if NUM_PILL_RE.match(m.group(1)):
                    violations.append(f"UI-02: Unnecessary Markdown numeric pill `{m.group(1)}` in {rel}")

    # UI-03: Zero inline style="..." attributes in layouts, includes, and top-level HTML pages (excluding SVG in index.html)
    for p in (
        sorted(repo_root.glob("*.html"))
        + sorted((repo_root / "_layouts").glob("*.html"))
        + sorted((repo_root / "_includes").glob("*.html"))
    ):
        rel = str(p.relative_to(repo_root))
        if rel == "index.html":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"\bstyle\s*=\s*\"", txt):
            violations.append(f"UI-03: Inline style=\"...\" found in {rel}; move styling to assets/css/site.css")

    # UI-04: Zero .substack-callout nested inside .projects-band
    for p in sorted(repo_root.glob("*.html")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r"<section\b[^>]*class=\"[^\"]*projects-band[^\"]*\"[^>]*>([\s\S]*?)</section>", txt):
            if "substack-callout" in m.group(1):
                violations.append(f"UI-04: substack-callout.html is nested inside .projects-band in {p.name}")

    # UI-05: Strict ascending chronological row order in chronological tables
    chrono_files = [
        repo_root / "_posts/2026-12-04-into-the-crypt-12-week-series.md",
        repo_root / "_posts/2026-12-04-into-the-crypt-part-1a-origins-and-china-hash-rate-exodus.md",
        repo_root / "_reference/chaum-blind-signatures-and-digicash-1982-1998.md",
        repo_root / "_reference/federal-emoney-rulebook-1995-1999.md",
        repo_root / "_reference/mintless-toolkit-timestamps-pow-bit-gold-1980-2005.md",
        repo_root / "_reference/china-yinfa-2021-237.md",
    ]
    for p in chrono_files:
        if not p.exists():
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        tables, cur = [], []
        for ln in lines:
            if ln.strip().startswith("|"):
                cur.append(ln)
            elif cur:
                tables.append(cur)
                cur = []
        if cur:
            tables.append(cur)
        for idx, tbl in enumerate(tables, 1):
            if len(tbl) < 3 or not any(k in tbl[0] for k in ["Year", "Date", "Primary Source", "Span"]):
                continue
            years = []
            for row in tbl[2:]:
                cols = [re.sub(r"https?://\S+", "", c) for c in row.split("|")[1:3]]
                ym = re.search(r"\b(19\d\d|20\d\d)\b", "|".join(cols))
                if ym:
                    years.append(int(ym.group(1)))
            if years != sorted(years):
                violations.append(f"UI-05: Non-chronological table rows in {p.relative_to(repo_root)} table {idx}: {years}")

    # UI-06: Zero circular /into-the-crypt/ hub links and zero mid-essay reference jumps in Part 1
    for p in sorted(repo_root.rglob("*")):
        if not p.is_file() or p.suffix not in {".html", ".md"} or "_site" in p.parts or ".git" in p.parts:
            continue
        rel = str(p.relative_to(repo_root))
        if rel in {"into-the-crypt.html", "AGENTS.md"} or ".agents" in p.parts:
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"https?://[^)\"\s]*/into-the-crypt/(?!reference/)|/into-the-crypt/(?!reference/)", txt):
            violations.append(f"UI-06: Circular /into-the-crypt/ hub link found in {rel}")
    part1 = (repo_root / "_posts/2026-12-04-into-the-crypt-part-1a-origins-and-china-hash-rate-exodus.md").read_text(encoding="utf-8")
    if "/into-the-crypt/reference/" in part1.split("## Further Reading")[0]:
        violations.append("UI-06: Mid-essay /into-the-crypt/reference/ link found before ## Further Reading in Part 1")

    # UI-07: Consistent 4-item masthead nav & clean breadcrumbs
    for nav_item in ["'/'", "'/writing/'", "'/projects/'", "'/about/'"]:
        if nav_item not in layout_txt:
            violations.append(f"UI-07: Missing nav item {nav_item} in _layouts/layout.html")
    if "Projects &amp; Research" in archive_txt or "Projects &amp; Research" in research_txt or "Projects &amp; Research" in post_layout_txt or "Projects &amp; Research" in ref_layout_txt:
        violations.append("UI-07: Stale 'Projects & Research' breadcrumb found; use 'Projects' or 'Writing'")

    # UI-08: Cache-busted site.css?v=<N>
    if not re.search(r"assets/css/site\.css\?v=\d+", layout_txt):
        violations.append("UI-08: Missing cache-busted site.css?v=<N> in _layouts/layout.html")

    # UI-09: Hygiene, emojis, banned tokens
    for p in sorted(repo_root.rglob("*")):
        if not p.is_file() or p.suffix not in {".html", ".md"} or "_site" in p.parts or ".git" in p.parts:
            continue
        rel = str(p.relative_to(repo_root))
        if rel in {"AGENTS.md", "README.md"} or ".agents" in p.parts:
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if EMOJI_RE.search(txt):
            violations.append(f"UI-09: Unicode emoji found in {rel}")
        low = txt.lower()
        for tok in BANNED_LEAKS:
            if tok.lower() in low:
                violations.append(f"UI-09: Banned token '{tok}' found in {rel}")

    # UI-10: Editorial layout invariants
    if "min(92vw, 1360px)" not in css_txt:
        violations.append("UI-10: .page-shell width modified away from min(92vw, 1360px)")
    if "section-split" not in writing_txt:
        violations.append("UI-10: writing.html must use .section-split two-column editorial layout")
    if "overflow-x: auto" not in css_txt:
        violations.append("UI-10: .table-card must preserve overflow-x: auto")

    return violations


def main() -> int:
    repo_root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    violations = check_repo(repo_root)
    if violations:
        print(f"UI/UX AUDIT: FAIL ({len(violations)} violation(s))")
        for v in violations:
            print(" -", v)
        return 1
    print("UI/UX AUDIT: PASS (0 violations across UI-01..UI-10)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
