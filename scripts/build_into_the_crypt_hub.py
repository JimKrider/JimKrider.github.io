#!/usr/bin/env python3
"""
Deterministic generator for jimkrider.github.io/into-the-crypt.html.

Reads timeline_1982_2026.json, preserves 100% of existing Master Index anchors
(#term-*, #person-*, #org-*, #law-*, #event-*), condenses the 45-year archive
into 12 chronological weekly publishing blocks (#part-1..#part-12, Dec 6, 2026
through Feb 22, 2027), preserves backwards-compatible #year-YYYY and #schedule
anchors with 0 duplicate DOM IDs, and deduplicates appended <script> blocks.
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
    ("org-digicash", "Companies & Protocols", "DigiCash B.V.", "Chaum Blind-Signature E-Cash Issuer (1989–1998)", "Amsterdam firm founded by David Chaum to commercialize blind-signed ecash; piloted with Mark Twain Bank in 1995 before filing Chapter 11 in Nov. 1998.", "Netherlands / Missouri", "Part 1 (1982–2008)", "cat-org"),
    ("org-e-gold", "Companies & Protocols", "e-gold", "Bullion-Backed Digital Gold Currency (1996–2008)", "Digital currency launched by Douglas Jackson backed 100% by allocated gold bullion; indicted under 18 U.S.C. 1960 in April 2007.", "Nevis / Florida", "Part 1 (1982–2008)", "cat-org"),
    ("org-liberty-reserve", "Companies & Protocols", "Liberty Reserve", "Costa Rica Centralized Digital Currency (2006–2013)", "Centralized digital currency founded by Arthur Budovsky in 2006; shut down by DOJ and designated under FinCEN Section 311 (78 FR 34169) in May 2013.", "Costa Rica / SDNY", "Part 2 (2009–2013)", "cat-org"),
    ("org-mondex", "Companies & Protocols", "Mondex", "Smart-Card Stored-Value Purse (1994–1998)", "National Westminster Bank / MasterCard electronic purse piloted in Swindon, UK (1994) and audited in the 1996 NSA paper.", "United Kingdom / US", "Part 1 (1982–2008)", "cat-org"),
    ("person-stefan-brands", "People", "Stefan Brands", "Cryptographer & Offline E-Cash Author (1993)", "Authored the single-term offline electronic cash protocol audited as Protocol 2 in the NSA's 1996 How to Make a Mint paper.", "Netherlands / Canada", "Part 1 (1982–2008)", "cat-person"),
    ("person-tatsuaki-okamoto", "People", "Tatsuaki Okamoto", "Cryptographer & Divisible E-Cash Co-Author (1991–1995)", "Co-authored Okamoto-Ohta (1991), Eng-Okamoto (1994), and Okamoto (1995) divisible electronic cash protocols audited by the NSA in 1996.", "Japan (NTT)", "Part 1 (1982–2008)", "cat-person"),
    ("term-rpow", "Terminology", "RPOW", "Reusable Proofs of Work (Hal Finney, 2004)", "Hardware-attested system converting Hashcash proof-of-work tokens into transferable signed units via an IBM 4758 HSM.", "Pre-Bitcoin PoW", "Part 1 (1982–2008)", "cat-terminology"),
    ("term-bit-gold", "Terminology", "Bit Gold", "Nick Szabo Proof-of-Work Title Architecture (2005)", "Decentralized proposal chaining proof-of-work strings into an unforgeable title registry without a central mint.", "Pre-Bitcoin Architecture", "Part 1 (1982–2008)", "cat-terminology"),
    ("term-hashcash", "Terminology", "Hashcash", "Adam Back SHA-1 Proof-of-Work Counter-Measure (1997 / 2002)", "Partial hash-inversion proof-of-work postage scheme cited as Reference [6] in the 2008 Bitcoin whitepaper.", "Bitcoin Ref [6]", "Part 1 (1982–2008)", "cat-terminology"),
    ("law-18-usc-1960-unlicensed-money-transmitting", "Laws, Agencies & Dockets", "18 U.S.C. § 1960", "Federal Prohibition of Unlicensed Money Transmitting Businesses", "Amended by USA PATRIOT Act Sec. 373 (2001) to remove state-law scienter requirements; central statute in e-gold, Liberty Reserve, and mixer cases.", "U.S. Congress (2001)", "Part 1 (1982–2008)", "cat-law"),
    ("law-docket-e-gold-540-fsupp2d-47", "Laws, Agencies & Dockets", "U.S. v. E-Gold (540 F. Supp. 2d 47)", "D.D.C. Ruling Classifying Digital Currency Under 18 U.S.C. § 1960", "May 8, 2008 opinion holding that digital currency transmission falls within federal money-transmitter law five months before Satoshi's Bitcoin whitepaper.", "D.D.C. 07-cr-109 (2008)", "Part 1 (1982–2008)", "cat-law"),
]

# Canonical 12-Part / 12-Block Chronological Schedule (Dec 6, 2026 -> Feb 22, 2027)
# Each part owns a disjoint set of primary_years for #year-YYYY anchor placement (0 duplicate IDs),
# while display_years controls which years' curated landmark milestones render in the block.
PARTS = [
    {
        "num": 1,
        "slug": "part-1",
        "span": "1982–2008",
        "release": "Live · Dec 6, 2026",
        "title": "Blind Signatures, the 1996 NSA Mint Audit & The Fall of Digital Gold",
        "summary": "Twenty-six years of electronic cash before Bitcoin—Chaum's blind signatures, Brands, Ferguson, Okamoto, Mondex, the 1996 NSA key-compromise warning, Hashcash, RPOW, Bit Gold, U.S. v. E-Gold (18 U.S.C. § 1960), and Satoshi's Oct. 31, 2008 whitepaper.",
        "primary_years": list(range(1982, 2009)),
        "display_years": list(range(1982, 2009)),
        "links": [
            ("Read Part 1", "/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/"),
            ("Dossier: NSA 1996 Mint Audit", "/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/"),
        ],
    },
    {
        "num": 2,
        "slug": "part-2",
        "span": "2009–2013",
        "release": "Mon, Dec 14, 2026",
        "title": "Block 0, the 184.4B Overflow Bug, Silk Road & FinCEN's First Rulebook",
        "summary": "Bitcoin's Genesis Block (Jan. 3, 2009), the 2010 integer-overflow soft fork, Litecoin Scrypt, the first halving, FinCEN FIN-2013-G001, Liberty Reserve Section 311, Silk Road, Winklevoss S-1, and Dogecoin.",
        "primary_years": list(range(2009, 2014)),
        "display_years": list(range(2009, 2014)),
        "links": [],
    },
    {
        "num": 3,
        "slug": "part-3",
        "span": "2014–2016",
        "release": "Mon, Dec 21, 2026",
        "title": "Mt. Gox, Tether's First Dollar Rails, Ethereum's EVM & The DAO Fork",
        "summary": "Mt. Gox's 850,000 BTC insolvency, IRS Notice 2014-21, Tether and Ethereum whitepapers, NYDFS BitLicense, ERC-20, Lightning Network, and The DAO fork.",
        "primary_years": list(range(2014, 2017)),
        "display_years": list(range(2014, 2017)),
        "links": [],
    },
    {
        "num": 4,
        "slug": "part-4",
        "span": "2017–2019",
        "release": "Mon, Dec 28, 2026",
        "title": "The DAO Report, CME Futures, Spot ETP Denials & The First Crypto Winter",
        "summary": "SEC Section 21(a) DAO Report, Winklevoss spot ETP rejections, CME/Cboe Bitcoin futures, the 2018 drawdown vs. developer growth, FinCEN FIN-2019-G001, and the FATF Travel Rule.",
        "primary_years": list(range(2017, 2020)),
        "display_years": list(range(2017, 2020)),
        "links": [],
    },
    {
        "num": 5,
        "slug": "part-5",
        "span": "2020–2021",
        "release": "Mon, Jan 4, 2027",
        "title": "OCC Custody Letters, CFTC's Tether Audit & China's -42.7% Hash-Rate Exodus",
        "summary": "OCC Interpretive Letters 1170/1172/1174, China's YinFa [2021] No. 237 mining ban driving North American hash-rate migration, CFTC In re Tether ($41M), and BITO futures ETF.",
        "primary_years": [2020, 2021],
        "display_years": [2020, 2021],
        "links": [
            ("Dossier: CFTC Tether Docket 22-04", "/into-the-crypt/reference/cftc-tether-docket-22-04/"),
            ("Dossier: China YinFa [2021] No. 237", "/into-the-crypt/reference/china-yinfa-2021-237/"),
        ],
    },
    {
        "num": 6,
        "slug": "part-6",
        "span": "2022",
        "release": "Mon, Jan 11, 2027",
        "title": "The $75.57B Contagion Wave, Chapter 11 Petition-Date Caps & OFAC's Mixer Ban",
        "summary": "Terra/UST, 3AC, Voyager, Celsius, BlockFi, and FTX collapses, 11 U.S.C. 502(b) petition-date dollarization (119.0% FTX nominal vs. 33.7% in-kind BTC), SEC SAB 121, and OFAC Tornado Cash sanctions.",
        "primary_years": [2022],
        "display_years": [2022],
        "links": [],
    },
    {
        "num": 7,
        "slug": "part-7",
        "span": "2023",
        "release": "Mon, Jan 18, 2027",
        "title": "March 2023 Bank Failures, Grayscale v. SEC, EU MiCA & The $13.30B Custody Divide",
        "summary": "Silvergate, SVB, and Signature closures, FinCEN Bitzlato Sec. 9714, Ripple and Grayscale v. SEC (82 F.4th 1239), EU MiCA, FASB ASU 2023-08, and $0.00 L1 51% losses vs. $13.30B custody/bridge heists.",
        "primary_years": [2023],
        "display_years": [2023],
        "links": [],
    },
    {
        "num": 8,
        "slug": "part-8",
        "span": "2024",
        "release": "Mon, Jan 25, 2027",
        "title": "Wall Street's Plumbing: Spot BTC/ETH ETPs, 3,878 13F Filers & 50.3% Options Flow",
        "summary": "Spot Bitcoin and Ether ETP approvals (175 global ETPs), 10-quarter Form 13F-HR ramp (50.3% IBIT options notional), $43.05B N-CEN APs, SEC MIDAS dark-pool telemetry, and Van Loon v. Treasury.",
        "primary_years": [2024],
        "display_years": [2024],
        "links": [],
    },
    {
        "num": 9,
        "slug": "part-9",
        "span": "2024–2025",
        "release": "Mon, Feb 1, 2027",
        "title": "$195B in T-Bills: Stablecoin Reserves, Sovereign Debt Flip & Global FX Corridors",
        "summary": "26-year U.S. Treasury TIC foreign-holder flip (60.2% private share), Tether ($132.4B) and Circle ($62.5B) vs. foreign central banks, $8.65B tokenized Treasuries, $925.55B remittances, and 32-country banking rails.",
        "primary_years": [],
        "display_years": [2024, 2025],
        "links": [],
    },
    {
        "num": 10,
        "slug": "part-10",
        "span": "2025",
        "release": "Mon, Feb 8, 2027",
        "title": "SAB 122, the GENIUS Act, $11.55B Strategic M&A & Corporate Balance-Sheet Engineering",
        "summary": "SAB 122, CRA DeFi repeal (Pub. L. 119-5), EO 14178/14233, GENIUS Act (Pub. L. 119-27), 1,016,578 BTC across 8 corporate treasuries, 606 Form D/ADV funds ($111.03B), $11.55B M&A, and $14.3B Chen Zhi seizure.",
        "primary_years": [2025],
        "display_years": [2025],
        "links": [],
    },
    {
        "num": 11,
        "slug": "part-11",
        "span": "2025–2026",
        "release": "Mon, Feb 15, 2027",
        "title": "607 GW Power Queues, FERC EL25-49, $128.18B Miner AI Leases & x402 Machine Rails",
        "summary": "+33.7% U.S. residential electricity inflation, 607.0 GW ISO queues (410.0 GW ERCOT), FERC EL25-49 co-location orders, 11 miners signing $128.18B in AI/HPC leases, and Linux Foundation x402 USDC rails.",
        "primary_years": [],
        "display_years": [2025, 2026],
        "links": [],
    },
    {
        "num": 12,
        "slug": "part-12",
        "span": "2026",
        "release": "Mon, Feb 22, 2027",
        "title": "$136.9M Super PACs, 9 OCC Bank Charters, the 53-Day Blitz & The Post-Quantum Horizon",
        "summary": "Fairshake's $136.93M midterm spend (89.91% top-3 donors), Senate CLARITY cloture, 9 OCC trust bank charters, 53-day 41-rule blitz, MN SF 3868 BTM ban, 28,046 CFPB complaints, 74.2% fear vs. 37.1x code, and post-quantum FIPS 203–205 / BIP-360.",
        "primary_years": [2026],
        "display_years": [2026],
        "links": [],
    },
]

CSS_BLOCK = """
/* === Into the Crypt 12-Part Chronological Schedule === */
.era-jump-bar { display: flex; flex-wrap: wrap; gap: 0.45rem; margin: 1rem 0 1.25rem; }
.era-pill { display: inline-flex; flex-direction: column; padding: 0.4rem 0.65rem; border: 1px solid var(--border, #dce4ee); border-radius: 6px; background: var(--surface, #fff); text-decoration: none; color: inherit; font-size: 0.82rem; }
.era-pill:hover { border-color: var(--accent, #1b365d); background: #f3f6fa; }
.era-pill strong { font-size: 0.75rem; color: var(--accent, #1b365d); }
.timeline-toolbar { display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center; justify-content: space-between; margin-bottom: 1rem; }
.timeline-actions { display: flex; gap: 0.5rem; }
.year-card { border: 1px solid var(--border, #dce4ee); border-radius: 8px; background: var(--surface, #fff); margin-bottom: 0.85rem; padding: 0.9rem 1.05rem; }
.year-card summary { cursor: pointer; list-style: none; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.75rem; }
.year-card summary::-webkit-details-marker { display: none; }
.year-heading { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.6rem; }
.year-num { font-size: 1.05rem; font-weight: 700; color: #1b365d; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.year-era-tag { font-size: 0.78rem; padding: 0.15rem 0.5rem; border-radius: 999px; background: #eef3f8; color: #1b365d; font-weight: 600; }
.year-metrics-strip { display: flex; flex-wrap: wrap; gap: 0.45rem; }
.year-metric-pill { font-size: 0.78rem; padding: 0.18rem 0.55rem; border-radius: 4px; background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; }
.year-metric-pill.is-live { background: #e8f5e9; border-color: #bbf7d0; color: #14532d; font-weight: 600; }
.year-card-body { margin-top: 0.85rem; padding-top: 0.85rem; border-top: 1px solid #e2e8f0; }
.part-summary-copy { margin: 0 0 0.75rem; color: #334155; font-size: 0.94rem; line-height: 1.5; }
.year-links-row { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.75rem; }
.year-dispatch-pill { font-size: 0.82rem; padding: 0.28rem 0.65rem; border-radius: 4px; background: #1b365d; color: #fff; text-decoration: none; font-weight: 600; }
.year-dispatch-pill:hover { opacity: 0.9; }
.sr-only-anchor { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; }
"""


def inject_css() -> None:
    css = SITE_CSS.read_text(encoding="utf-8")
    marker_old = "/* === Into the Crypt 1982-2026 Timeline Spine === */"
    marker_new = "/* === Into the Crypt 12-Part Chronological Schedule === */"
    if marker_old in css:
        css = css[: css.index(marker_old)].rstrip()
    elif marker_new in css:
        css = css[: css.index(marker_new)].rstrip()
    SITE_CSS.write_text(css + "\n" + CSS_BLOCK, encoding="utf-8")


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
    years_map = {int(yobj["year"]): yobj for yobj in timeline["years"]}

    jump_pills = "\n".join(
        f'      <a class="era-pill" href="#{p["slug"]}"><strong>Part {p["num"]} &middot; {html.escape(p["span"])}</strong><span>{html.escape(p["release"])}</span></a>'
        for p in PARTS
    )

    part_cards: list[str] = []
    for p in PARTS:
        curated_evs = []
        for y in p["display_years"]:
            yobj = years_map.get(y, {})
            for ev in yobj.get("events", []):
                if not str(ev.get("event_id", "")).startswith("EV-PS-"):
                    curated_evs.append(ev)

        rows_html = []
        search_tokens = [f"part {p['num']}", p["span"], p["title"].lower(), p["summary"].lower()]
        tracks_set = set()
        for ev in curated_evs:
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

        links_html = ""
        if p["links"]:
            links_html = '<div class="year-links-row">' + "".join(
                f'<a class="year-dispatch-pill" href="{{{{ \'{url}\' | relative_url }}}}">{html.escape(lbl)} &rarr;</a>'
                for lbl, url in p["links"]
            ) + "</div>"

        # Backwards-compatible hidden year anchors (1982..2026), each emitted exactly once
        yr_anchors = "".join(
            f'<span id="year-{y}" class="sr-only-anchor" aria-hidden="true"></span>'
            for y in p["primary_years"]
        )

        is_live = p["num"] == 1
        rel_cls = "year-metric-pill is-live" if is_live else "year-metric-pill"
        open_attr = " open" if is_live else ""
        tracks_attr = " ".join(sorted(tracks_set))
        search_attr = html.escape(" ".join(search_tokens))

        card = (
            f'    <details class="year-card" id="{p["slug"]}" data-tracks="{html.escape(tracks_attr)}" data-search="{search_attr}"{open_attr}>\n'
            f'      <summary>\n'
            f'        <div class="year-heading">\n'
            f'          <span class="year-num">Part {p["num"]} &middot; {html.escape(p["span"])}</span>\n'
            f'          <span class="year-era-tag">{html.escape(p["title"])}</span>\n'
            f'        </div>\n'
            f'        <div class="year-metrics-strip">\n'
            f'          <span class="{rel_cls}">{html.escape(p["release"])}</span>\n'
            f'          <span class="year-metric-pill">{len(curated_evs)} landmark milestone{"s" if len(curated_evs) != 1 else ""}</span>\n'
            f'        </div>\n'
            f'      </summary>\n'
            f'      <div class="year-card-body">\n'
            f'        {yr_anchors}\n'
            f'        <p class="part-summary-copy">{html.escape(p["summary"])}</p>\n'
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
        part_cards.append(card)

    return f"""  <section class="projects-band" id="timeline" aria-labelledby="timeline-heading">
    <span id="schedule"></span>
    <div class="band-header">
      <div>
        <span class="section-kicker">12-Week Chronological Schedule &middot; Dec 6, 2026 &ndash; Feb 22, 2027</span>
        <h2 class="band-title" id="timeline-heading">1982&ndash;2026 Chronological Publishing Schedule (12 Parts)</h2>
        <p class="band-lead">Part 1 (1982&ndash;2008) is live today. Parts 2&ndash;12 publish every Monday starting December 14, 2026 through February 22, 2027&mdash;moving cleanly in chronological order from David Chaum&rsquo;s 1982 blind signatures and the 1996 NSA audit through Wall Street ETPs, stablecoin Treasury reserves, AI power grids, and 2026 post-quantum standards.</p>
      </div>
    </div>

    <div class="era-jump-bar" aria-label="Jump to chronological part">
{jump_pills}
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
        <input id="timeline-search" class="index-search-input" type="search" placeholder="Filter 12 parts or milestones..." aria-label="Filter chronological schedule">
        <button type="button" class="view-toggle-btn" id="timeline-expand-all">Expand All</button>
        <button type="button" class="view-toggle-btn" id="timeline-collapse-all">Collapse All</button>
      </div>
    </div>

    <div id="timeline-years-list">
{chr(10).join(part_cards)}
    </div>
  </section>"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Rebuild JimKrider.github.io/into-the-crypt.html with 12 chronological blocks.")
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
    ld_obj["@graph"][0]["name"] = "Into the Crypt — 12-Part Chronological Schedule & Master Index (1982–2026)"
    ld_obj["@graph"][0]["description"] = f"12-part chronological publishing schedule (1982-2026) and {total_markers}-marker Master Index covering cryptographic origins, digital gold, regulation, ETPs, stablecoins, and power grids."
    ld_items = []
    for p in PARTS:
        item = {
            "@type": "ListItem",
            "position": p["num"],
            "name": f"Part {p['num']} ({p['span']}): {p['title']}",
            "description": p["summary"],
        }
        if p["num"] == 1:
            item["url"] = "https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/"
        ld_items.append(item)
    ld_obj["@graph"][0]["itemListElement"] = ld_items
    ld_obj["@graph"][0]["numberOfItems"] = len(ld_items)

    # Extract original Master Index section
    mi_start = orig_html.index('  <section class="site-section" id="master-index"')
    mi_script_start = orig_html.index('<script>', mi_start)
    mi_section = orig_html[mi_start:mi_script_start]
    # Clean residual Mondex / OCC CA #267 & duplicated phrase defects if present
    mi_section = mi_section.replace("audited in the 1996 nsa paper and occ ca #267 (1998).", "audited in the 1996 nsa paper.")
    mi_section = mi_section.replace("audited in the 1996 NSA paper and audited in the 1996 NSA paper.", "audited in the 1996 NSA paper.")
    mi_section = mi_section.replace("audited in the 1996 NSA paper and OCC CA #267 (1998).", "audited in the 1996 NSA paper.")

    # Ensure zero duplicate id="..." on <tr> rows in the compact table
    tbl_idx = mi_section.find('<div id="index-table-view"')
    if tbl_idx != -1:
        head_mi = mi_section[:tbl_idx]
        tail_mi = re.sub(r'\s+id="([^"]+)"', r' data-row-id="\1"', mi_section[tbl_idx:])
        tail_mi = tail_mi.replace('data-row-id="index-table-view"', 'id="index-table-view"', 1)
        mi_section = head_mi + tail_mi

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
    if "var yearCards = Array.prototype.slice.call" in orig_script:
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
      var rows = card.querySelectorAll('.timeline-ev-row');
      rows.forEach(function(r) {
        var rTrack = r.getAttribute('data-track') || '';
        var rText = r.textContent.toLowerCase();
        var okR = (activeTrack === 'all' || rTrack === activeTrack) && (!q || rText.indexOf(q) !== -1);
        r.hidden = !okR;
      });
    });
  }

  trackBtns.forEach(function(btn) {
    btn.addEventListener('click', function() {
      activeTrack = btn.getAttribute('data-track') || 'all';
      trackBtns.forEach(function(b) {
        var isA = b === btn;
        b.classList.toggle('active', isA);
        b.setAttribute('aria-pressed', isA ? 'true' : 'false');
      });
      filterTimeline();
    });
  });

  if (tSearch) tSearch.addEventListener('input', filterTimeline);
  if (expandBtn) expandBtn.addEventListener('click', function() {
    yearCards.forEach(function(c) { if (!c.hidden) c.open = true; });
  });
  if (collapseBtn) collapseBtn.addEventListener('click', function() {
    yearCards.forEach(function(c) { c.open = false; });
  });

  function openTargetPart() {
    var h = window.location.hash;
    if (!h || h.length < 2) return;
    var el = document.getElementById(h.slice(1));
    if (!el) return;
    var card = el.classList && el.classList.contains('year-card') ? el : el.closest('.year-card');
    if (card) card.open = true;
  }
  window.addEventListener('hashchange', openTargetPart);
  openTargetPart();
})();
</script>"""

    timeline_html = build_timeline_section(timeline)
    ld_json_str = json.dumps(ld_obj, indent=2)

    new_html = f"""---
layout: layout
title: "Into the Crypt: 12-Part Chronological Schedule & Master Index"
permalink: /into-the-crypt/
description: "12-part chronological publishing schedule (1982–2026, Dec 6 through Feb 22, 2027) and searchable Master Index of {total_markers} terms, people, companies, protocols, statutes, court dockets, and market markers by Jim Krider."
---

<script type="application/ld+json">
{ld_json_str}
</script>

<div class="subpage-shell">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="{{{{ '/projects/' | relative_url }}}}">&larr; Projects &amp; Research</a>
    <span class="breadcrumb-sep">/</span>
    <a href="{{{{ '/research/' | relative_url }}}}">Schedule K</a>
    <span class="breadcrumb-sep">/</span>
    <span>Into the Crypt</span>
  </nav>

  <header class="hub-hero-grid">
    <div class="hub-hero-copy">
      <span class="section-kicker">Schedule K &middot; 12-Week Chronological Series</span>
      <h1 class="post-title">Into the Crypt: Publishing Schedule &amp; Master Index</h1>
      <p class="post-subtitle">
        A 12-part chronological primary-source history of digital currency and market structure&mdash;moving week by week from David Chaum&rsquo;s 1982 blind-signature paper, DigiCash, e-gold, and Bitcoin&rsquo;s 2008 genesis through Wall Street ETPs, the GENIUS Act, AI power grids, and 2026 post-quantum standards.
      </p>
      <div class="post-byline">
        Updated <time datetime="2026-12-06">December 6, 2026</time> &middot; 12 Chronological Parts (1982&ndash;2026) &middot; Mondays Dec 14 &ndash; Feb 22 &middot; {total_markers} Master Index Markers
      </div>
      <div class="hub-hero-links">
        <a class="btn-primary" href="#timeline">12-Part Schedule</a>
        <a class="btn-secondary" href="#master-index">Master Index ({total_markers})</a>
        <a class="btn-secondary" href="{{{{ '/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/' | relative_url }}}}">Read Part 1 (Live)</a>
      </div>
    </div>

    <div class="series-stats-grid" aria-label="Series scale">
      <div class="series-stat-card">
        <div class="series-stat-num">12 Parts</div>
        <div class="series-stat-label">1982&ndash;2026 Chronological</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">Mondays</div>
        <div class="series-stat-label">Dec 14 &ndash; Feb 22 Cadence</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">{total_markers}</div>
        <div class="series-stat-label">Anchored Index Markers</div>
      </div>
      <div class="series-stat-card">
        <div class="series-stat-num">311</div>
        <div class="series-stat-label">Primary-Source Filings</div>
      </div>
    </div>
  </header>

  <div class="hub-intro-strip">
    <strong>How this hub works:</strong> Part 1 (<a href="{{{{ '/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/' | relative_url }}}}">1982&ndash;2008</a>) is live today, with Parts 2&ndash;12 publishing every Monday starting December 14, 2026. Browse the 12 schedule blocks below or jump straight to <a href="#master-index">Master Index</a> anchors.
  </div>

{timeline_html}

{mi_section}
{orig_script}
{timeline_js}
"""
    HUB_HTML.write_text(new_html, encoding="utf-8")

    ids = re.findall(r'(?<![A-Za-z0-9_-])id="([^"]+)"', new_html)
    dups = [k for k in set(ids) if ids.count(k) > 1]
    if dups:
        print(f"[hub-build] ERROR duplicate DOM IDs: {dups[:10]}", file=sys.stderr)
        return 1
    print(f"[hub-build] Wrote {HUB_HTML.name} ({len(new_html):,} bytes, {len(ids)} unique DOM IDs, 12 parts, {total_markers} markers)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
