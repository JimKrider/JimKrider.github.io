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

## The 12-Part Chronological Monday Schedule (`1982–2026`)

*Update (December 6, 2026): Rather than jumping back and forth across decades in a thematic outline—or crowding the hub with 45 separate year-by-year boxes—the [**Into the Crypt Hub**](https://jimkrider.github.io/into-the-crypt/) now runs as **12 chronological weekly parts** from **1982 through 2026**. **Part 1 (`1982–2008`)** is live today, and **Parts 2–12** publish every Monday starting **December 14, 2026** through **February 22, 2027**.*

| Part | Span | Release Date | Chronological Scope & Primary Sources | Jump to Hub |
| :--- | :--- | :--- | :--- | :--- |
| **Part 1** | `1982–2008` | **Live · Dec 6, 2026** | Chaum blind signatures (`US 4,759,063`), Brands, Ferguson, Okamoto, Mondex, 1996 NSA *How to Make a Mint*, Fed/FDIC/FinCEN rules, Hashcash, `b-money`, `RPOW`, `Bit Gold`, *U.S. v. E-Gold*, and Satoshi's Oct. 2008 whitepaper. | [Read Part 1](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/) |
| **Part 2** | `2009–2013` | Mon, Dec 14, 2026 | Bitcoin Block 0, the 2010 `184.4B` overflow bug, Litecoin Scrypt, first halving, FinCEN `FIN-2013-G001`, Liberty Reserve `§ 311`, Silk Road, and Dogecoin. | [Part 2 Block](https://jimkrider.github.io/into-the-crypt/#part-2) |
| **Part 3** | `2014–2016` | Mon, Dec 21, 2026 | Mt. Gox (`850,000 BTC`), IRS `Notice 2014-21`, Tether & Ethereum whitepapers, NYDFS `BitLicense`, `ERC-20`, Lightning Network, and The DAO fork. | [Part 3 Block](https://jimkrider.github.io/into-the-crypt/#part-3) |
| **Part 4** | `2017–2019` | Mon, Dec 28, 2026 | SEC Section 21(a) DAO Report (`34-81207`), Winklevoss spot ETP denials, CME/Cboe Bitcoin futures, the 2018 winter, FinCEN `FIN-2019-G001`, and FATF Travel Rule. | [Part 4 Block](https://jimkrider.github.io/into-the-crypt/#part-4) |
| **Part 5** | `2020–2021` | Mon, Jan 4, 2027 | OCC `IL 1170/1172/1174`, China's `YinFa [2021] No. 237` `-42.7%` hash-rate exodus, CFTC *In re Tether* (`$41M`), and `BITO` futures ETF. | [Part 5 Block](https://jimkrider.github.io/into-the-crypt/#part-5) |
| **Part 6** | `2022` | Mon, Jan 11, 2027 | Terra/UST, 3AC, Voyager, Celsius, and FTX collapses (`$75.57B` claims across eight `2014–2024` estates), `§ 502(b)` petition-date caps, `SAB 121`, and OFAC Tornado Cash sanctions. | [Part 6 Block](https://jimkrider.github.io/into-the-crypt/#part-6) |
| **Part 7** | `2023` | Mon, Jan 18, 2027 | Silvergate/SVB/Signature closures, *Grayscale v. SEC*, EU `MiCA`, `FASB ASU 2023-08`, and `$0.00` L1 51% losses vs. `$13.30B` custody/bridge heists (`71.9%` DPRK). | [Part 7 Block](https://jimkrider.github.io/into-the-crypt/#part-7) |
| **Part 8** | `2024` | Mon, Jan 25, 2027 | Spot BTC/ETH ETPs (`175` global ETPs), 10-quarter `13F` ramp (`50.3%` `IBIT` options), `$43.05B` `N-CEN` APs, SEC `MIDAS` dark-pool flow, and *Van Loon*. | [Part 8 Block](https://jimkrider.github.io/into-the-crypt/#part-8) |
| **Part 9** | `2024–2025` | Mon, Feb 1, 2027 | 26-year Treasury `TIC` flip (`60.2%` private), Tether (`$132.4B`) & Circle (`$62.5B`) T-bills, `$8.65B` tokenized Treasuries, `$925.55B` remittances, and 32-country banking rails. | [Part 9 Block](https://jimkrider.github.io/into-the-crypt/#part-9) |
| **Part 10** | `2025` | Mon, Feb 8, 2027 | `SAB 122`, CRA repeal, EO `14178/14233`, `GENIUS Act`, `1,016,578 BTC` across 8 corporate treasuries, `606` Form D/ADV funds (`$111.03B`), `$11.55B` M&A, and `$14.3B` Chen Zhi seizure. | [Part 10 Block](https://jimkrider.github.io/into-the-crypt/#part-10) |
| **Part 11** | `2025–2026` | Mon, Feb 15, 2027 | `+33.7%` electricity inflation, `607 GW` ISO queues (`410 GW` `ERCOT`), FERC `EL25-49`, `$128.18B` miner AI/HPC leases, and Linux Foundation `x402` USDC rails. | [Part 11 Block](https://jimkrider.github.io/into-the-crypt/#part-11) |
| **Part 12** | `2026` | Mon, Feb 22, 2027 | Fairshake (`$136.93M`), 9 OCC trust charters, 53-day 41-rule blitz, MN `SF 3868` BTM ban, `28,046` CFPB complaints, `74.2%` fear vs. `37.1x` code, and `FIPS 203–205` / `BIP-360` / NSA `CNSA 2.0`. | [Part 12 Block](https://jimkrider.github.io/into-the-crypt/#part-12) |

## Where to Start

Start reading [**Part 1 (1982–2008): Blind Signatures, the 1996 NSA Mint Audit & The Fall of Digital Gold**](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/) today, or browse the live [**12-Part Chronological Schedule & Master Index**](https://jimkrider.github.io/into-the-crypt/).
