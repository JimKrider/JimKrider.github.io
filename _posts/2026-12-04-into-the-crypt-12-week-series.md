---
layout: post
title: "Into the Crypt: From Meme Coins to Market Structure (1982–2026 Yearly Timeline & Master Index)"
subtitle: "How an August meme-coin project turned into a 45-year chronological investigation of crypto's plumbing."
date: 2026-12-04 16:00:00 -0500
series_name: "Into the Crypt"
series_part: "Series Roadmap · 1982–2026 Timeline Spine"
category_label: "Schedule K"
track: "schedule-k"
reading_time: "5 min read"
description: "How a meme-coin data project started in August grew into Into the Crypt, a 1982–2026 year-by-year primary-source timeline and searchable Master Index of terms, people, protocols, statutes, and court dockets."
primary_sources:
  - "Into the Crypt Series Hub & Searchable Master Index — https://jimkrider.github.io/into-the-crypt/"
  - "Schedule K Data Architecture — https://jimkrider.github.io/research/"
  - "Primary public filings: SEC EDGAR (13F-HR, N-CEN, N-PORT, N-MFP3), Federal Register, U.S. Treasury TIC, FERC EL25-49, FBI IC3, CFPB CCDB, and Chapter 11 dockets"
tags:
  - Schedule K
  - Crypto
  - Market Structure
  - Research
---

Back in August, this project started with a much narrower question: **what is actually happening underneath meme coins?**

I was not interested in predicting which dog token would double overnight. I wanted to see the mechanics—who was launching tokens, where the liquidity was coming from, how much value validators and launchpads were extracting on the way through, and what showed up in court dockets and consumer complaint logs once the retail hype cooled off.

Once you start pulling real records to answer that question, though, meme coins do not stay in their own lane for long.

## How a Meme-Coin Question Turned Into Full Market Research

To understand why a retail token spikes on a Tuesday afternoon, you have to trace the dollar rails feeding the trade. Tracing those rails pulls you straight out of meme-coin land and into the rest of the financial system:

- **Stablecoins and U.S. Treasuries:** Retail crypto trading settles in dollar stablecoins, which means tracing Tether and Circle—and discovering that two stablecoin issuers now sit alongside foreign central banks as major buyers of short-dated U.S. Treasury bills (tracked via Treasury International Capital, or `TIC`, data).
- **Wall Street's plumbing:** Tracking spot liquidity leads straight into SEC Electronic Data Gathering, Analysis, and Retrieval (`EDGAR`) `13F-HR` institutional holdings, `N-CEN` authorized participant rosters, `N-PORT` and `N-MFP3` fund filings, options positioning, and corporate balance-sheet treasuries operating under Financial Accounting Standards Board (`FASB`) Accounting Standards Update (`ASU`) `2023-08`.
- **Lawsuits, bankruptcies, and federal rules:** Following retail losses lands you inside Chapter 11 dockets (`FTX`, `Mt. Gox`, `Celsius`, `Genesis`), FBI Internet Crime Complaint Center (`IC3`) and Consumer Financial Protection Bureau (`CFPB` `CCDB`) logs, state Bitcoin ATM bans, Office of the Comptroller of the Currency (`OCC`) national trust bank charters, and the Federal Register.
- **Physical power grids:** Following Bitcoin mining economics after China's 2021 ban leads straight into Electric Reliability Council of Texas (`ERCOT`) and `PJM` Interconnection queues, Federal Energy Regulatory Commission (`FERC`) nuclear co-location disputes, and public miners signing long-term AI compute leases.

What started in August as a meme-coin study inside [Schedule K](https://jimkrider.github.io/research/) turned into a full market-structure investigation spanning 1982 to 2026.

## Why I Built the Master Index First

If you spend a few months reading crypto filings, the hardest part is not finding opinions—it is keeping track of the actual nouns. One paragraph of market coverage will casually reference `YinFa [2021] No. 237`, `Section 502(b)`, `SAB 122`, `EIP-7702`, `GENIUS Act`, `Jito MEV`, and `FERC EL25-49` without explaining what any of them are or how they connect.

Alongside Part 1 today, I built a permanent, searchable [**Master Index**](https://jimkrider.github.io/into-the-crypt/) to serve as the reference spine for the entire series. You can filter it by keyword or category across five buckets:

| Index Category | What You Will Find |
| :--- | :--- |
| **Terminology** | Plain-English definitions for technical, accounting, and market-structure terms (`Blind Signatures`, `51% Attack`, Market-Value-to-Realized-Value (`MVRV`), `ASU 2023-08`, Continuous Net Settlement (`CNS`) Fails-to-Deliver, High-Quality Liquid Assets (`HQLA`), Locational Marginal Pricing (`LMP`), Maximal Extractable Value (`MEV`), `x402`, and more). |
| **People** | Cryptographers, founders, litigants, and state actors—from `David Chaum`, `Adam Back`, `Hal Finney`, and `Satoshi Nakamoto` to `Do Kwon`, `Roman Storm`, `Chen Zhi`, and `Lazarus / TraderTraitor`. |
| **Companies & Protocols** | Exchanges, stablecoin issuers, exchange-traded product (`ETP`) sponsors, banks, DeFi venues, meme-coin launchpads, miners, grid operators, and Super PACs (`Coinbase`, `Binance`, `Tether`, `Circle`, `BlackRock`, `Pump.fun`, `Jito`, `IREN`, `ERCOT`, `Fairshake`). |
| **Laws & Dockets** | Direct citations for the statutes, agency orders, and court cases shaping the market (`Howey`, New York Department of Financial Services (`NYDFS`) `BitLicense`, `Grayscale v. SEC`, `GENIUS Act`, `Custodia Bank`, `Van Loon`, `MN SF 3868`, `FERC EL25-49`). |
| **Events (1982–2026)** | Chronological inflection points linking early electronic-cash research to 2026 market structure. |

Every entry has a permanent `#anchor` URL (such as [`#term-meme-coins`](https://jimkrider.github.io/into-the-crypt/#term-meme-coins) or [`#law-in-re-ftx-trading-ltd-22-11068`](https://jimkrider.github.io/into-the-crypt/#law-in-re-ftx-trading-ltd-22-11068)). As each dispatch goes live, citations link directly back to their entry in the timeline and index.

## The 1982–2026 Yearly Timeline Spine

*Update (December 6, 2026): Rather than organizing dispatches strictly around a 12-week thematic calendar that jumps back and forth across decades, the [**Into the Crypt Hub**](https://jimkrider.github.io/into-the-crypt/) now uses a single year-by-year chronological timeline from **1982 through 2026** (`45` annual nodes across `6` eras) as its main navigation spine. Essays and reference dossiers plug straight into the years they examine.*

| Era | Year Span | Chronological Scope & Primary Sources | Jump to Hub |
| :--- | :--- | :--- | :--- |
| **Era I** | `1982–1995` | Chaum blind signatures, DigiCash, Haber-Stornetta timestamping, Okamoto-Ohta, Brands, Ferguson, Mondex, Shor's quantum algorithm, and the 1995 House *Future of Money* hearing. | [Explore 1982–1995](https://jimkrider.github.io/into-the-crypt/#year-1982) |
| **Era II** | `1996–2007` | NSA *How to Make a Mint*, Fed Reg E (`61 FR 19696`), FDIC Op. 8, `e-gold`, Hashcash, Dai `b-money`, DigiCash Ch. 11, USA PATRIOT Act `§ 1960`, Finney `RPOW`, Szabo `Bit Gold`, and *U.S. v. E-Gold*. | [Explore 1996–2007](https://jimkrider.github.io/into-the-crypt/#year-1996) |
| **Era III** | `2008–2013` | *E-Gold* `540 F. Supp. 2d 47`, Satoshi's Bitcoin whitepaper & Block 0, the 2010 `184.4B` bug, FinCEN `FIN-2013-G001`, Liberty Reserve `§ 311`, Silk Road, and Dogecoin's launch. | [Explore 2008–2013](https://jimkrider.github.io/into-the-crypt/#year-2008) |
| **Era IV** | `2014–2019` | Mt. Gox insolvency, IRS `Notice 2014-21`, Ethereum & Tether whitepapers, NYDFS BitLicense, Lightning Network, SEC DAO Report, CME futures, and Financial Action Task Force (`FATF`) Travel Rule. | [Explore 2014–2019](https://jimkrider.github.io/into-the-crypt/#year-2014) |
| **Era V** | `2020–2023` | OCC `IL 1170/1172/1174`, China's `YinFa [2021] No. 237` mining ban, `$75.57B` in Chapter 11 claims across eight `2014–2024` estates, March 2023 bank failures, *Grayscale v. SEC*, EU Markets in Crypto-Assets (`MiCA`), and `FASB ASU 2023-08`. | [Explore 2020–2023](https://jimkrider.github.io/into-the-crypt/#year-2020) |
| **Era VI** | `2024–2026` | Spot BTC/ETH ETPs, 10-quarter `13F` ramp, `GENIUS Act`, 9 OCC trust charters, `$195B` stablecoin T-bills, `$128.18B` AI/HPC miner leases, `53`-day rulemaking blitz, and post-quantum `BIP-360` / NSA `CNSA 2.0`. | [Explore 2024–2026](https://jimkrider.github.io/into-the-crypt/#year-2024) |

## Where to Start

Start reading [**Part 1 (1982–2008): Blind Signatures, the 1996 NSA Mint Audit & The Fall of Digital Gold**](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/) today, or browse the live [**1982–2026 Yearly Timeline & Master Index**](https://jimkrider.github.io/into-the-crypt/) year by year.
