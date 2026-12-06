#!/usr/bin/env python3
"""
Deterministic generator for jimkrider.github.io/into-the-crypt.html.

Reads timeline_1982_2026.json (45 years, 224+ events), preserves 100% of existing
Master Index anchors (#term-*, #person-*, #org-*, #law-*, #event-*), adds 11
pre-2009 digital-currency markers, renders the 1982-2026 Chronological Timeline
Spine (#year-1982..#year-2026) as the primary navigation band, and retains #schedule
as a backwards-compatible anchor alias.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parent.parent
HUB_HTML = SITE_ROOT / "into-the-crypt.html"
SITE_CSS = SITE_ROOT / "assets" / "css" / "site.css"

NEW_MARKERS = [
    ("org-digicash", "Companies & Protocols", "DigiCash B.V.", "Chaum Blind-Signature E-Cash Issuer (1989–1998)", "Amsterdam firm founded by David Chaum to commercialize blind-signed ecash; piloted with Mark Twain Bank in 1995 before filing Chapter 11 in Nov. 1998.", "Netherlands / Missouri", "Timeline 1989–1998", "cat-org"),
    ("org-e-gold", "Companies & Protocols", "e-gold", "Bullion-Backed Digital Gold Currency (1996–2008)", "Digital currency launched by Douglas Jackson backed 100% by allocated gold bullion; indicted under 18 U.S.C. 1960 in April 2007.", "Nevis / Florida", "Timeline 1996–2008", "cat-org"),
    ("org-liberty-reserve", "Companies & Protocols", "Liberty Reserve", "Costa Rica Centralized Digital Currency (2006–2013)", "Centralized digital currency founded by Arthur Budovsky in 2006; shut down by DOJ and designated under FinCEN Section 311 (78 FR 34169) in May 2013.", "Costa Rica / SDNY", "Timeline 2006, 2013", "cat-org"),
    ("org-mondex", "Companies & Protocols", "Mondex", "Smart-Card Stored-Value Purse (1994–1998)", "National Westminster Bank / MasterCard electronic purse piloted in Swindon, UK (1994) and audited in the 1996 NSA paper.", "United Kingdom / US", "Timeline 1994–1998", "cat-org"),
    ("person-stefan-brands", "People", "Stefan Brands", "Cryptographer & Offline E-Cash Author (1993)", "Authored the single-term offline electronic cash protocol audited as Protocol 2 in the NSA's 1996 How to Make a Mint paper.", "Netherlands / Canada", "Timeline 1993, 1996", "cat-person"),
    ("person-tatsuaki-okamoto", "People", "Tatsuaki Okamoto", "Cryptographer & Divisible E-Cash Co-Author (1991–1995)", "Co-authored Okamoto-Ohta (1991) and Eng-Okamoto (1994) divisible electronic cash protocols audited by the NSA in 1996.", "Japan (NTT)", "Timeline 1991–1996", "cat-person"),
    ("term-rpow", "Terminology", "RPOW", "Reusable Proofs of Work (Hal Finney, 2004)", "Hardware-attested system converting Hashcash proof-of-work tokens into transferable signed units via an IBM 4758 HSM.", "Pre-Bitcoin PoW", "Timeline 2004", "cat-terminology"),
    ("term-bit-gold", "Terminology", "Bit Gold", "Nick Szabo Proof-of-Work Title Architecture (2005)", "Decentralized proposal chaining proof-of-work strings into an unforgeable title registry without a central mint.", "Pre-Bitcoin Architecture", "Timeline 2005", "cat-terminology"),
    ("term-hashcash", "Terminology", "Hashcash", "Adam Back SHA-1 Proof-of-Work Counter-Measure (1997 / 2002)", "Partial hash-inversion proof-of-work postage scheme cited as Reference [6] in the 2008 Bitcoin whitepaper.", "Bitcoin Ref [6]", "Timeline 1997, 2002", "cat-terminology"),
    ("law-18-usc-1960-unlicensed-money-transmitting", "Laws, Agencies & Dockets", "18 U.S.C. § 1960", "Federal Prohibition of Unlicensed Money Transmitting Businesses", "Amended by USA PATRIOT Act Sec. 373 (2001) to remove state-law scienter requirements; central statute in e-gold, Liberty Reserve, and mixer cases.", "U.S. Congress (2001)", "Timeline 2001–2026", "cat-law"),
    ("law-docket-e-gold-540-fsupp2d-47", "Laws, Agencies & Dockets", "U.S. v. E-Gold (540 F. Supp. 2d 47)", "D.D.C. Ruling Classifying Digital Currency Under 18 U.S.C. § 1960", "May 8, 2008 opinion holding that digital currency transmission falls within federal money-transmitter law five months before Satoshi's Bitcoin whitepaper.", "D.D.C. 07-cr-109 (2008)", "Timeline 2007–2008", "cat-law"),
]

ESSAY_LINKS_BY_YEAR = {
    1982: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    1985: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    1994: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    1996: [
        ("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/"),
        ("Dossier: NSA 1996 Mint Audit", "/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/"),
    ],
    2004: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    2005: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    2008: [("Part 1 (1982–2008): Pre-Bitcoin Digital Cash", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/")],
    2021: [
        ("Dossier: CFTC Tether Docket 22-04", "/into-the-crypt/reference/cftc-tether-docket-22-04/"),
        ("Dossier: China YinFa [2021] No. 237", "/into-the-crypt/reference/china-yinfa-2021-237/"),
    ],
}

ERAS = [
    ("ERA_1", "Era I: Blind Signatures & Offline E-Cash", "1982–1995", 1982),
    ("ERA_2", "Era II: NSA Audit, Digital Gold & PoW", "1996–2007", 1996),
    ("ERA_3", "Era III: Genesis Ledger & First Rulebook", "2008–2013", 2008),
    ("ERA_4", "Era IV: Mt. Gox, EVM & Stablecoin Rails", "2014–2019", 2014),
    ("ERA_5", "Era V: YinFa 237, Ch. 11 & APA Pivot", "2020–2023", 2020),
    ("ERA_6", "Era VI: Spot ETPs, GENIUS Act & Quantum", "2024–2026", 2024),
]

CSS_BLOCK = """
/* === Into the Crypt 1982-2026 Timeline Spine === */
.era-jump-bar { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 1rem 0 1.25rem; }
.era-pill { display: inline-flex; flex-direction: column; padding: 0.45rem 0.75rem; border: 1px solid var(--border, #dce4ee); border-radius: 6px; background: var(--surface, #fff); text-decoration: none; color: inherit; font-size: 0.85rem; }
.era-pill:hover { border-color: var(--accent, #1b365d); background: #f3f6fa; }
.era-pill strong { font-size: 0.78rem; color: var(--accent, #1b365d); }
.timeline-toolbar { display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center; justify-content: space-between; margin-bottom: 1rem; }
.timeline-actions { display: flex; gap: 0.5rem; }
.year-card { border: 1px solid var(--border, #dce4ee); border-radius: 8px; background: var(--surface, #fff); margin-bottom: 0.85rem; padding: 0.85rem 1rem; }
.year-card summary { cursor: pointer; list-style: none; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.75rem; }
.year-card summary::-webkit-details-marker { display: none; }
.year-heading { display: flex; align-items: baseline; gap: 0.65rem; }
.year-num { font-size: 1.2rem; font-weight: 700; color: #1b365d; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.year-era-tag { font-size: 0.78rem; padding: 0.15rem 0.5rem; border-radius: 999px; background: #eef3f8; color: #1b365d; }
.year-metrics-strip { display: flex; flex-wrap: wrap; gap: 0.45rem; }
.year-metric-pill { font-size: 0.78rem; padding: 0.18rem 0.5rem; border-radius: 4px; background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; }
.year-card-body { margin-top: 0.85rem; padding-top: 0.85rem; border-top: 1px solid #e2e8f0; }
.year-links-row { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.75rem; }
.year-dispatch-pill { font-size: 0.8rem; padding: 0.25rem 0.6rem; border-radius: 4px; background: #1b365d; color: #fff; text-decoration: none; }
.year-dispatch-pill:hover { opacity: 0.9; }
"""


def inject_css() -> None:
    css = SITE_CSS.read_text(encoding="utf-8")
    if "Into the Crypt 1982-2026 Timeline Spine" not in css:
        SITE_CSS.write_text(css.rstrip() + "\n" + CSS_BLOCK, encoding="utf-8")


def fmt_metric(val: object, prefix: str = "", suffix: str = "") -> str:
    s = str(val or "").strip()
    if not s:
        return ""
    try:
        n = float(s)
        if n == 0 and prefix == "$" and suffix == "B":
            return ""
        if n.is_integer() and not prefix and not suffix:
            return f"{int(n):,}"
        return f"{prefix}{n:,.2f}{suffix}" if abs(n) >= 10 else f"{prefix}{n:.2f}{suffix}"
    except ValueError:
        return s


def build_new_marker_html(slug: str, cat: str, title: str, sub: str, summary: str, org_ctx: str, vol: str, badge_cls: str) -> tuple[str, str, dict]:
    search_str = html.escape(f"{title} {sub} {org_ctx} {summary} {vol} {cat}".lower())
    card = (
        f'      <article class="index-card" id="{slug}" data-cat="{html.escape(cat)}" data-has-dossier="false" data-search="{search_str}">\n'
        f'        <div class="index-card-top">\n'
        f'          <h3 class="index-card-title">{html.escape(title)}</h3>\n'
        f'          <div class="index-card-badges">\n'
        f'            <span class="index-cat-badge {badge_cls}">{html.escape(cat)}</span>\n'
        f'          </div>\n'
        f'        </div>\n'
        f'        <div class="index-card-subtitle">{html.escape(sub)}</div>\n'
        f'        <p class="index-card-summary">{html.escape(summary)}</p>\n'
        f'        <div class="index-card-meta">\n'
        f'          <span>{html.escape(org_ctx)}</span>\n'
        f'          <span class="index-card-meta-right">\n'
        f'            <span>{html.escape(vol)}</span>\n'
        f'            <a class="card-anchor-link" href="#{slug}" title="Copy permanent anchor link" aria-label="Copy permanent anchor link for {html.escape(title)}">#</a>\n'
        f'          </span>\n'
        f'        </div>\n'
        f'      </article>'
    )
    row = (
        f'          <tr class="index-table-row" data-target-id="{slug}" data-cat="{html.escape(cat)}" data-has-dossier="false" data-search="{search_str}">\n'
        f'            <td>\n'
        f'              <span class="table-entry-title">{html.escape(title)}</span><a class="table-anchor-link" href="#{slug}" title="Copy permanent anchor link" aria-label="Copy permanent anchor link for {html.escape(title)}">#</a>\n'
        f'              <span class="table-entry-sub">{html.escape(sub)}</span>\n'
        f'            </td>\n'
        f'            <td><span class="index-cat-badge {badge_cls}">{html.escape(cat)}</span></td>\n'
        f'            <td>{html.escape(summary)}</td>\n'
        f'            <td class="mono">{html.escape(org_ctx)}<br>{html.escape(vol)}</td>\n'
        f'          </tr>'
    )
    ld = {
        "@type": "DefinedTerm",
        "name": title,
        "description": f"{sub}: {summary}",
        "url": f"https://jimkrider.github.io/into-the-crypt/#{slug}",
    }
    return card, row, ld


def build_timeline_section(timeline: dict) -> str:
    years = timeline["years"]
    open_default = {1982, 1996, 2008, 2021, 2025, 2026}

    era_pills = "\n".join(
        f'      <a class="era-pill" href="#year-{start_y}"><strong>{html.escape(span)}</strong><span>{html.escape(label)}</span></a>'
        for _code, label, span, start_y in ERAS
    )

    year_cards: list[str] = []
    for yobj in years:
        y = int(yobj["year"])
        m = yobj["metrics"]
        evs = yobj["events"]
        era_label = yobj["era_label"]
        pills = []
        ps_cnt = fmt_metric(m.get("primary_sources_count"))
        if ps_cnt and ps_cnt != "0":
            pills.append(f"Sources: {ps_cnt}")
        fr_cnt = fmt_metric(m.get("fr_core_rules_count"))
        if fr_cnt and fr_cnt != "0":
            pills.append(f"FR Rules: {fr_cnt}")
        btc = fmt_metric(m.get("btc_year_end_close_usd"), prefix="$")
        if btc:
            pills.append(f"BTC Close: {btc}")
        stbl = fmt_metric(m.get("stablecoin_supply_usd_b"), prefix="$", suffix="B")
        if stbl:
            pills.append(f"Stablecoins: {stbl}")
        debt = fmt_metric(m.get("us_public_debt_pct_gdp"), suffix="%")
        if debt:
            pills.append(f"US Debt/GDP: {debt}")

        pills_html = "".join(f'<span class="year-metric-pill">{html.escape(p)}</span>' for p in pills)
        dispatch_links = ESSAY_LINKS_BY_YEAR.get(y, [])
        links_html = ""
        if dispatch_links:
            links_html = '<div class="year-links-row">' + "".join(
                f'<a class="year-dispatch-pill" href="{{{{ \'{url}\' | relative_url }}}}">{html.escape(lbl)} &rarr;</a>'
                for lbl, url in dispatch_links
            ) + "</div>"

        rows_html = []
        search_tokens = [str(y), era_label.lower()]
        tracks_set = set()
        for ev in evs:
            tracks_set.add(ev["domain_track"])
            search_tokens.extend([ev["title"].lower(), ev["actors_or_entities"].lower(), ev["plain_english_significance"].lower()])
            anchor = ev.get("hub_anchor_id") or "master-index"
            rows_html.append(
                f'          <tr class="timeline-ev-row" data-track="{html.escape(ev["domain_track"])}">\n'
                f'            <td class="mono">{html.escape(ev["event_date"])}</td>\n'
                f'            <td><span class="index-cat-badge">{html.escape(ev["domain_track"])}</span></td>\n'
                f'            <td><a href="#{html.escape(anchor)}"><strong>{html.escape(ev["title"])}</strong></a><br><span class="table-entry-sub">{html.escape(ev["actors_or_entities"])}</span></td>\n'
                f'            <td class="mono">{html.escape(ev["primary_metric_value"])}</td>\n'
                f'            <td>{html.escape(ev["plain_english_significance"])}</td>\n'
                f'          </tr>'
            )

        open_attr = " open" if y in open_default else ""
        tracks_attr = " ".join(sorted(tracks_set))
        search_attr = html.escape(" ".join(search_tokens))
        card = (
            f'    <details class="year-card" id="year-{y}" data-year="{y}" data-tracks="{html.escape(tracks_attr)}" data-search="{search_attr}"{open_attr}>\n'
            f'      <summary>\n'
            f'        <div class="year-heading">\n'
            f'          <span class="year-num">{y}</span>\n'
            f'          <span class="year-era-tag">{html.escape(era_label)}</span>\n'
            f'          <span class="mono">{len(evs)} event{"s" if len(evs) != 1 else ""}</span>\n'
            f'        </div>\n'
            f'        <div class="year-metrics-strip">{pills_html}</div>\n'
            f'      </summary>\n'
            f'      <div class="year-card-body">\n'
            f'        {links_html}\n'
            f'        <div class="table-card">\n'
            f'          <table class="ledger-table">\n'
            f'            <thead><tr><th>Date</th><th>Track</th><th>Milestone &amp; Actors</th><th>Key Metric</th><th>Significance</th></tr></thead>\n'
            f'            <tbody>\n' + "\n".join(rows_html) + '\n            </tbody>\n'
            f'          </table>\n'
            f'        </div>\n'
            f'      </div>\n'
            f'    </details>'
        )
        year_cards.append(card)

    return f"""  <section class="projects-band" id="timeline" aria-labelledby="timeline-heading">
    <span id="schedule"></span>
    <div class="band-header">
      <div>
        <span class="section-kicker">Chronological Spine &middot; 45 Years</span>
        <h2 class="band-title" id="timeline-heading">1982&ndash;2026 Yearly Timeline Spine</h2>
        <p class="band-lead">Jump to any era or expand any year from David Chaum&rsquo;s 1982 blind-signature paper through pre-Bitcoin digital gold, Bitcoin&rsquo;s genesis block, Wall Street ETPs, the GENIUS Act, and 2026 post-quantum standards. Published essays and reference dossiers link straight into the years they examine.</p>
      </div>
    </div>

    <div class="era-jump-bar" aria-label="Jump to historical era">
{era_pills}
    </div>

    <div class="timeline-toolbar">
      <div class="filter-bar" role="group" aria-label="Filter timeline by domain track">
        <button type="button" class="filter-btn timeline-track-btn active" data-track="all" aria-pressed="true">All Tracks</button>
        <button type="button" class="filter-btn timeline-track-btn" data-track="CRYPTOGRAPHY" aria-pressed="false">Cryptography</button>
        <button type="button" class="filter-btn timeline-track-btn" data-track="CURRENCY_LAUNCH" aria-pressed="false">Currencies</button>
        <button type="button" class="filter-btn timeline-track-btn" data-track="REGULATION_ENFORCEMENT" aria-pressed="false">Regulation &amp; Courts</button>
        <button type="button" class="filter-btn timeline-track-btn" data-track="MARKET_CUSTODY" aria-pressed="false">Markets &amp; Custody</button>
        <button type="button" class="filter-btn timeline-track-btn" data-track="INFRASTRUCTURE_GRID" aria-pressed="false">Power &amp; Grids</button>
      </div>
      <div class="timeline-actions">
        <input id="timeline-search" class="index-search-input" type="search" placeholder="Filter 1982–2026 years or events..." aria-label="Filter yearly timeline">
        <button type="button" class="view-toggle-btn" id="timeline-expand-all">Expand All</button>
        <button type="button" class="view-toggle-btn" id="timeline-collapse-all">Collapse All</button>
      </div>
    </div>

    <div id="timeline-years-list">
{chr(10).join(year_cards)}
    </div>
  </section>"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Rebuild JimKrider.github.io/into-the-crypt.html with 1982-2026 timeline spine.")
    ap.add_argument("--timeline-json", required=True, help="Path to timeline_1982_2026.json")
    args = ap.parse_args()

    inject_css()
    timeline = json.loads(Path(args.timeline_json).read_text(encoding="utf-8"))
    orig_html = HUB_HTML.read_text(encoding="utf-8")

    # Extract existing JSON-LD DefinedTermSet + Master Index section
    ld_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', orig_html, re.S)
    ld_obj = json.loads(ld_match.group(1))
    terms_list = ld_obj["@graph"][1]["hasDefinedTerm"]

    existing_ids = {t["url"].split("#")[-1] for t in terms_list}
    cards_add, rows_add = [], []
    for slug, cat, title, sub, summary, org_ctx, vol, badge_cls in NEW_MARKERS:
        if slug not in existing_ids:
            c, r, ld = build_new_marker_html(slug, cat, title, sub, summary, org_ctx, vol, badge_cls)
            cards_add.append(c)
            rows_add.append(r)
            terms_list.append(ld)

    total_markers = len(terms_list)
    ld_obj["@graph"][0]["name"] = "Into the Crypt — 1982–2026 Chronological Timeline & Master Index"
    ld_obj["@graph"][0]["description"] = f"45-year primary-source chronological spine (1982-2026) and {total_markers}-marker Master Index covering cryptographic origins, digital gold, regulation, ETPs, stablecoins, and power grids."
    ld_obj["@graph"][0]["numberOfItems"] = len(ld_obj["@graph"][0].get("itemListElement", []))

    # Extract original Master Index section
    mi_start = orig_html.index('  <section class="site-section" id="master-index"')
    mi_script_start = orig_html.index('<script>', mi_start)
    mi_section = orig_html[mi_start:mi_script_start]
    # Ensure zero duplicate id="..." on <tr> rows in the compact table
    tbl_idx = mi_section.find('<div id="index-table-view"')
    if tbl_idx != -1:
        head_mi = mi_section[:tbl_idx]
        tail_mi = re.sub(r'\s+id="([^"]+)"', r' data-row-id="\1"', mi_section[tbl_idx:])
        tail_mi = tail_mi.replace('data-row-id="index-table-view"', 'id="index-table-view"', 1)
        mi_section = head_mi + tail_mi

    # Inject new cards & rows and update marker count text
    if cards_add:
        mi_section = mi_section.replace(
            '    </div>\n\n    <div id="index-table-view"',
            "\n".join(cards_add) + '\n    </div>\n\n    <div id="index-table-view"',
            1,
        )
        mi_section = mi_section.replace(
            '        </tbody>\n      </table>',
            "\n".join(rows_add) + '\n        </tbody>\n      </table>',
            1,
        )
    mi_section = mi_section.replace("Showing 201 of 201 markers", f"Showing {total_markers} of {total_markers} markers")
    mi_section = mi_section.replace("All (201)", f"All ({total_markers})")

    # Preserve original Master Index JS (strip any previously appended timeline_js) and add Timeline JS once
    orig_script = orig_html[mi_script_start:]
    tl_marker = "\n<script>\n(function() {\n  var yearCards = Array.prototype.slice.call"
    if tl_marker in orig_script:
        orig_script = orig_script[: orig_script.index(tl_marker)].rstrip()
    elif "var yearCards = Array.prototype.slice.call" in orig_script:
        idx_yc = orig_script.index("var yearCards = Array.prototype.slice.call")
        idx_sc = orig_script.rfind("<script>", 0, idx_yc)
        if idx_sc != -1:
            orig_script = orig_script[:idx_sc].rstrip()
    timeline_js = """
<script>
(function() {
  var yearCards = Array.prototype.slice.call(document.querySelectorAll('.year-card'));
  var trackBtns = Array.prototype.slice.call(document.querySelectorAll('.timeline-track-btn'));
  var tSearch = document.getElementById('timeline-search');
  var expandBtn = document.getElementById('timeline-expand-all');
  var collapseBtn = document.getElementById('timeline-collapse-all');
  var activeTrack = 'all';

  function filterTimeline() {
    var q = (tSearch && tSearch.value || '').trim().toLowerCase();
    yearCards.forEach(function(card) {
      var tracks = (card.getAttribute('data-tracks') || '').split(' ');
      var text = card.getAttribute('data-search') || '';
      var okTrack = activeTrack === 'all' || tracks.indexOf(activeTrack) !== -1;
      var okSearch = !q || text.indexOf(q) !== -1;
      card.hidden = !(okTrack && okSearch);
      if ((q || activeTrack !== 'all') && !card.hidden) {
        card.open = true;
      }
      var rows = Array.prototype.slice.call(card.querySelectorAll('.timeline-ev-row'));
      rows.forEach(function(r) {
        var rTrackOk = activeTrack === 'all' || r.getAttribute('data-track') === activeTrack;
        r.hidden = !rTrackOk;
      });
    });
  }

  trackBtns.forEach(function(btn) {
    btn.addEventListener('click', function() {
      trackBtns.forEach(function(b) { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      activeTrack = btn.getAttribute('data-track');
      filterTimeline();
    });
  });

  if (tSearch) tSearch.addEventListener('input', filterTimeline);
  if (expandBtn) expandBtn.addEventListener('click', function() { yearCards.forEach(function(c) { if (!c.hidden) c.open = true; }); });
  if (collapseBtn) collapseBtn.addEventListener('click', function() { yearCards.forEach(function(c) { c.open = false; }); });

  function openYearFromHash() {
    var h = (window.location.hash || '').replace(/^#/, '');
    if (h.indexOf('year-') === 0) {
      var el = document.getElementById(h);
      if (el && el.tagName === 'DETAILS') { el.open = true; }
    }
  }
  window.addEventListener('hashchange', openYearFromHash);
  openYearFromHash();
})();
</script>
"""

    timeline_html = build_timeline_section(timeline)

    new_html = f"""---
layout: layout
title: "Into the Crypt: 1982–2026 Yearly Timeline & Master Index"
permalink: /into-the-crypt/
description: "Year-by-year primary-source chronological spine (1982–2026) and searchable Master Index of {total_markers} terms, people, companies, protocols, statutes, court dockets, and market markers by Jim Krider."
---

<script type="application/ld+json">
{json.dumps(ld_obj, indent=2)}
</script>

<div class="subpage-shell hub-shell">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="{{{{ '/projects/' | relative_url }}}}">&larr; Projects &amp; Research</a>
    <span class="breadcrumb-sep">/</span>
    <a href="{{{{ '/research/' | relative_url }}}}">Schedule K</a>
    <span class="breadcrumb-sep">/</span>
    <span>Into the Crypt</span>
  </nav>

  <header class="hub-hero-grid">
    <div class="hub-hero-copy">
      <span class="section-kicker">Schedule K &middot; 1982&ndash;2026 Chronological Spine</span>
      <h1 class="post-title">Into the Crypt: Yearly Timeline &amp; Master Index</h1>
      <p class="post-subtitle">
        A year-by-year primary-source history of digital currency and market structure&mdash;scanning every year from David Chaum&rsquo;s 1982 blind-signature paper, DigiCash, e-gold, and Bitcoin&rsquo;s 2008 genesis through Wall Street ETPs, the GENIUS Act, AI power grids, and 2026 post-quantum standards.
      </p>
      <div class="post-byline">
        Updated <time datetime="2026-12-06">December 6, 2026</time> &middot; {timeline['total_years']} Years (1982&ndash;2026) &middot; {timeline['total_events']} Verified Milestones &middot; {total_markers} Master Index Markers
      </div>
      <div class="hub-hero-links">
        <a class="btn-primary" href="#timeline">1982&ndash;2026 Timeline</a>
        <a class="btn-secondary" href="#master-index">Master Index ({total_markers})</a>
        <a class="btn-secondary" href="{{{{ '/2026/12/04/into-the-crypt-12-week-series/' | relative_url }}}}">Origin &amp; Timeline Post</a>
      </div>
    </div>

    <div class="series-stats-grid" aria-label="Series scale">
      <div class="series-stat-card">
        <div class="series-stat-num">45 Years</div>
        <div class="series-stat-label">1982&ndash;2026 Annual Spine</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">{timeline['total_events']}</div>
        <div class="series-stat-label">Chronological Milestones</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">{total_markers}</div>
        <div class="series-stat-label">Anchored Index Markers</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">6 Eras</div>
        <div class="series-stat-label">Chaum to Post-Quantum</div>
      </div>
    </div>
  </header>

  <div class="hub-intro-strip">
    <strong>How this hub works:</strong> Browse chronologically from <a href="#year-1982">1982</a> to <a href="#year-2026">2026</a> below, filter by domain track, or jump to <a href="#master-index">Master Index</a> anchors. Read the <a href="{{{{ '/2026/12/04/into-the-crypt-12-week-series/' | relative_url }}}}">series origin &amp; timeline guide</a> or start with <a href="{{{{ '/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/' | relative_url }}}}">Part 1 (1982&ndash;2008)</a>.
  </div>

{timeline_html}

{mi_section}
{orig_script}
{timeline_js}
"""
    HUB_HTML.write_text(new_html, encoding="utf-8")

    # Verify 0 duplicate HTML id attributes
    ids = re.findall(r'(?<![A-Za-z0-9_-])id="([^"]+)"', new_html)
    dups = [k for k in set(ids) if ids.count(k) > 1]
    if dups:
        print(f"[hub-build] ERROR duplicate DOM IDs: {dups[:10]}", file=sys.stderr)
        return 1
    print(f"[hub-build] Wrote {HUB_HTML.name} ({len(new_html):,} bytes, {len(ids)} unique DOM IDs, {timeline['total_years']} years, {timeline['total_events']} events, {total_markers} markers)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
