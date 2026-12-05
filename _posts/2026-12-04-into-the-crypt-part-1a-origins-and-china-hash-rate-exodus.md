---
layout: post
title: "Into the Crypt — Part 1A: Cryptographic Origins, Bitcoin & The 2021 China Hash-Rate Exodus"
subtitle: "From the NSA's 1996 electronic-cash audit and Satoshi's 2008 Genesis Block to Mt. Gox, Tether's 27.6% CFTC reserve order, and the 44-day mining migration that moved Bitcoin onto U.S. power grids."
date: 2026-12-04 17:30:00 -0500
series_name: "Into the Crypt"
series_part: "Week 1 · Part 1A (1982–2021)"
category_label: "Schedule K"
track: "schedule-k"
reading_time: "11 min read"
description: "Part 1A of Into the Crypt: tracing digital assets from David Chaum's 1982 blind signatures and the NSA's 1996 'How to Make a Mint' paper through Bitcoin, Mt. Gox, Tether's CFTC order, Ethereum, and China's 2021 mining ban."
primary_sources:
  - "David Chaum, 'Blind Signatures for Untraceable Payments' (CRYPTO '82) & 'Security Without Identification' (CACM, Oct. 1985)"
  - "Laurie Law, Susan Sabett & Jerry Solinas (NSA), 'How to Make a Mint: The Cryptography of Anonymous Electronic Cash' (June 18, 1996; 46 Am. U. L. Rev. 1131)"
  - "Satoshi Nakamoto, 'Bitcoin: A Peer-to-Peer Electronic Cash System' (Oct. 31, 2008) & Joseph Poon / Thaddeus Dryja, 'The Bitcoin Lightning Network' (Jan. 14, 2016)"
  - "CFTC Order, In re Tether Holdings Limited (Docket No. 22-04, Oct. 15, 2021) & Tokyo District Court Mt. Gox filings (2014 (Fu) No. 3830)"
  - "People's Bank of China 10-Agency Circular YinFa [2021] No. 237 & NDRC FaGaiYunXing [2021] No. 1283 (Sept. 24, 2021)"
  - "Into the Crypt Master Index — https://jimkrider.github.io/into-the-crypt/"
tags:
  - Schedule K
  - Crypto
  - Market Structure
  - Bitcoin
  - History
---

Buried near the end of a June 18, 1996 National Security Agency paper titled *How to Make a Mint: The Cryptography of Anonymous Electronic Cash* (`46 Am. U. L. Rev. 1131`) is the warning that explains almost every major crisis in crypto over the next thirty years: **if a central bank, company, or custodian holds the private signing key, a single compromise lets an attacker forge coins invisibly—and no amount of clever front-end cryptography saves you once the key leaks.**

Three NSA cryptographers—[Laurie Law, Susan Sabett, and Jerry Solinas](https://jimkrider.github.io/into-the-crypt/#person-laurie-law-susan-sabett-jerry-solinas)—wrote that twelve years before Satoshi Nakamoto posted the Bitcoin whitepaper. They had audited six academic electronic-cash protocols going back to 1982, worked through the math of offline double-spending and hardware observer chips, and put their finger directly on the weak link.

Before we get to Wall Street ETFs, `$195B` in stablecoin Treasury reserves, or Texas power grids later in this series, it helps to start where the plumbing actually began: why centralized digital cash kept breaking between 1982 and 2014, how Bitcoin sidestepped that specific failure mode, and how a 2021 crackdown in Beijing physically moved Bitcoin's compute infrastructure onto North American power grids.

---

## 1. Before Bitcoin: Blind Signatures, Bankruptcies & Central Points of Failure (1982–2013)

The math behind digital cash is much older than crypto Twitter. In 1982, computer scientist [David Chaum](https://jimkrider.github.io/into-the-crypt/#person-david-chaum) published [*Blind Signatures for Untraceable Payments*](https://chaum.com/wp-content/uploads/2022/01/Chaum-blind-signatures.PDF) (`CRYPTO '82`), followed by [*Security Without Identification*](https://chaum.com/wp-content/uploads/2022/01/Chaum-1985-Security-without-Identification.pdf) in 1985. Chaum showed how a bank could cryptographically sign a digital coin without seeing its serial number, so the bank could verify the coin was legitimate when a merchant deposited it without knowing which customer had withdrawn it.

Chaum did not leave the idea on a chalkboard. He founded [DigiCash](https://jimkrider.github.io/into-the-crypt/#org-digicash-e-gold-liberty-reserve) and ran a live U.S. dollar `eCash` pilot at Mark Twain Bank in St. Louis from 1995 to 1998. Over the same decade, other researchers built the exact pieces that would later be stitched together into modern blockchains:

| Year | Milestone | Architects | What It Solved |
| :--- | :--- | :--- | :--- |
| `1982–1988` | [Blind Signatures](https://jimkrider.github.io/into-the-crypt/#term-blind-signatures) & Off-Line e-Cash | David Chaum, Amos Fiat & Moni Naor | Proved cryptographic privacy and offline double-spend detection, though DigiCash later filed Chapter 11 in Sept. 1998. |
| `1991` | Hash-Chained Time-Stamping | [Stuart Haber & W. Scott Stornetta](https://jimkrider.github.io/into-the-crypt/#person-stuart-haber-w-scott-stornetta) | Linked blocks with cryptographic hashes and Merkle trees (cited directly in footnotes 2–4 of the Bitcoin whitepaper). |
| `1992` | CPU [Proof-of-Work](https://jimkrider.github.io/into-the-crypt/#term-proof-of-work-pow) | [Cynthia Dwork & Moni Naor](https://jimkrider.github.io/into-the-crypt/#person-cynthia-dwork-moni-naor) | Introduced asymmetric CPU puzzles (*Pricing via Processing*) to make spam and Sybil abuse expensive. |
| `1996–1997` | *How to Make a Mint* Audit | Law, Sabett & Solinas (`NSA`) | Warned that central key compromise breaks blind-signature banks and separated transaction privacy from untraceable anonymity. |
| `1997–1998` | Hashcash & `b-money` | [Adam Back](https://jimkrider.github.io/into-the-crypt/#person-adam-back) & [Wei Dai](https://jimkrider.github.io/into-the-crypt/#person-wei-dai) | SHA-1 hash puzzles and a broadcast ledger proposal (cited in footnotes 1 and 6 of the Bitcoin whitepaper). |
| `1998–2005` | Smart Contracts, Bit Gold & `RPOW` | [Nick Szabo](https://jimkrider.github.io/into-the-crypt/#person-nick-szabo) & [Hal Finney](https://jimkrider.github.io/into-the-crypt/#person-hal-finney) | Connected Proof-of-Work puzzles to scarce digital units and formalized code-enforced contracts. |

What killed the pre-Bitcoin digital currencies was not the cryptography—it was having a central operator with a server, a bank account, and a legal throat to choke. `DigiCash` ran out of money and filed Chapter 11 bankruptcy in September 1998. `e-gold` and its directors pleaded guilty to unlicensed money transmission in July 2008 (`D.D.C. No. 1:07-cr-00109`). And `Liberty Reserve` was shut down in May 2013 under an S.D.N.Y. indictment (`No. 1:13-cr-00368`, `$6B+` in alleged volume) and a FinCEN USA PATRIOT Act Section 311 finding (`31 CFR 1010.659`).

Every centralized digital-cash system either went bankrupt, got hacked, or got shut down by a single enforcement order. That was the exact wall sitting in front of [Satoshi Nakamoto](https://jimkrider.github.io/into-the-crypt/#person-satoshi-nakamoto) in the autumn of 2008.

---

## 2. Forty-Six Days After Lehman: Bitcoin, the 184-Billion-Coin Bug & The Open-Source Stack (2008–2016)

Lehman Brothers filed for Chapter 11 bankruptcy (`Bankr. S.D.N.Y. No. 08-13555`) on September 15, 2008. Forty-six days later, on October 31, 2008, Satoshi Nakamoto posted [*Bitcoin: A Peer-to-Peer Electronic Cash System*](https://bitcoin.org/bitcoin.pdf) to the Cryptography Mailing List.

Five of the whitepaper's eight citations point straight back to the 1990s research above—Wei Dai's `b-money`, Haber and Stornetta's linked timestamps, and Adam Back's `Hashcash`. Satoshi's contribution was combining them into a single public ledger of unspent transaction outputs ([UTXOs](https://jimkrider.github.io/into-the-crypt/#term-utxo-unspent-transaction-output)) with `10`-minute target blocks, automatic difficulty adjustments, a hard `21,000,000 BTC` cap, and **no central mint**.

On January 3, 2009, Nakamoto mined `Block 0`—embedding that morning's London *Times* headline (*"The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"*) inside the coinbase field. Five days later, `Bitcoin v0.1` went public. Four days after that, on January 12, 2009 (`Block 170`), Nakamoto sent `10 BTC` to Hal Finney in the network's first peer-to-peer transfer.

Two early technical episodes still shape how Bitcoin works today:

1. **The `184.467 Billion BTC` Overflow Bug (`Aug. 15, 2010`):** In `Block 74,638`, an integer-overflow exploit (`CVE-2010-5139`) briefly minted `184,467,440,737.09551616 BTC` out of thin air. Full-node operators and miners adopted patched release `Bitcoin 0.3.10` within hours and reorganized `53` blocks to wipe the invalid transaction and restore the `21,000,000 BTC` supply cap.
2. **The Layer-1 Scaling Ceiling (`Jan. 14, 2016`):** In their [Lightning Network](https://jimkrider.github.io/into-the-crypt/#term-lightning-network) whitepaper, [Joseph Poon and Thaddeus Dryja](https://jimkrider.github.io/into-the-crypt/#person-joseph-poon-thaddeus-dryja) did the simple math on retail payments: matching Visa's 2013 holiday peak (`47,000` transactions per second versus Bitcoin's `< 7` tps under `1 MB` blocks) directly on Layer 1 would require `~8 GB` blocks and more than `400 TB` of ledger growth per year. Their answer was moving high-frequency payments off-chain into 2-of-2 multisig payment channels (`RSMCs` and `HTLCs`) that settle net balances back to Bitcoin Layer 1.

There is also a useful reality check buried in public GitHub data—especially given how this whole Schedule K project started with meme coins back in August. Across `14` annual repository cohorts from `2013` through `2026`, open-source developers created **`191,688` crypto infrastructure repositories** (core clients like `bitcoin/bitcoin` with `90,724` stars and `ethereum/go-ethereum` with `51,479` stars, wallets like `MetaMask`, Lightning daemons like `lnd`, and audited libraries like `OpenZeppelin`) compared to **`5,167` meme-coin repositories**—an empirical ratio of **`37.1x`**. Even during the peak meme-coin wave of `2025` (`1,653` meme-coin repos) and `2026` (`2,652` meme-coin repos), new infrastructure builds hit `25,671` (`15.53x`) and a record `30,208` (`11.39x`). Meme coins dominate social media feeds; software infrastructure dominates the actual codebase.

---

## 3. The Plumbing Splits: Mt. Gox, Tether's `27.6%` Reserve Order & Ethereum (2013–2017)

Between December 2013 and July 2016, four developments turned a single-chain electronic-cash experiment into the multi-layered market we have today—and immediately brought back the exact custodial risks the NSA had warned about in 1996.

- **Dogecoin (`Dec. 6, 2013`):** Launched as a lighthearted Scrypt proof-of-work network (`5.2B+` annual issuance) that later merge-mined alongside Litecoin (`84.0M LTC` cap) and became the template for every retail meme coin that followed.
- **Mt. Gox (`Feb. 28, 2014`):** Tokyo exchange [Mt. Gox](https://jimkrider.github.io/into-the-crypt/#org-mt-gox) halted withdrawals and filed for insolvency (`Tokyo District Court 2014 (Fu) No. 3830`) after losing `850,000 BTC` (`~$460M` at the time; `200,000 BTC` were later recovered for its civil rehabilitation proceeding `2018 (Sa) No. 20`). Bitcoin's base ledger never missed a block. The exchange's uninsured hot wallets were the single point of failure.
- **Tether (`Oct. 2014` -> `Oct. 2021` CFTC Order):** [Tether](https://jimkrider.github.io/into-the-crypt/#org-tether-usdt) published its original *Realcoin* whitepaper on the Bitcoin Omni Layer promising 1-to-1 audited dollar backing. Seven years later, on October 15, 2021, the CFTC issued its settlement order in *In re Tether Holdings Limited* (`CFTC Docket No. 22-04`), imposing a **`$41.0M` civil penalty**. Reviewing a `26`-month sample (`Sept. 2, 2016 – Nov. 1, 2018`), the CFTC found that Tether held enough fiat in its own bank accounts to back circulating `USDt` on only **`27.6%` of days (`218` of `791` days)**—while moving `$382.06M` (Sept. 2017) and `$625.0M` (Nov. 2018) in inter-company transfers with affiliated exchange Bitfinex without a completed financial-statement audit.
- **Ethereum & *The DAO* (`2014–2016`):** [Vitalik Buterin](https://jimkrider.github.io/into-the-crypt/#person-vitalik-buterin)'s 2014 whitepaper, Dr. Gavin Wood's 2015 Yellow Paper, and the November 19, 2015 `ERC-20` token standard turned blockchains into general-purpose smart-contract platforms (later extended by `ERC-3643` for permissioned assets, `ERC-4626` for yield vaults, and `EIP-4844` for rollup data blobs). Almost immediately, on June 17, 2016, a reentrancy bug in *The DAO* drained `3.6M ETH` (`~$60M`), triggering the Block `1,920,000` hard fork that split [Ethereum (`ETH`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-eth) from Ethereum Classic (`ETC`).

By 2017, the core tension of the next decade was already visible: decentralized base layers were remarkably resilient, while the exchanges, stablecoin issuers, and smart-contract wrappers built on top of them behaved like unregulated shadow banks.

---

## 4. China Pulls the Plug: `YinFa [2021] No. 237` and the `-42.7%` Hash-Rate Exodus (2013–2021)

For most of Bitcoin's first decade, the physical machines securing the network sat overwhelmingly in mainland China, running on cheap hydroelectric and coal power across Sichuan, Xinjiang, Inner Mongolia, and Yunnan.

Beijing dismantled that footprint in three deliberate stages:
1. **December 5, 2013 (`YinFa [2013] No. 289`):** Barred commercial banks and payment institutions from handling Bitcoin.
2. **September 4, 2017 (7-Ministry Notice):** Banned Initial Coin Offerings (`ICOs`) and shut down domestic RMB crypto exchanges.
3. **May–September 2021 (Total Ban):** Following a May 21, 2021 State Council Financial Stability and Development Committee (`FSDC`) directive, the People's Bank of China and nine ministries and judicial bodies issued [**Circular `YinFa [2021] No. 237`**](https://jimkrider.github.io/into-the-crypt/#law-china-pboc-notice-yinfa-2021-no-237) on September 24, 2021 alongside the NDRC industrial mining elimination order (`FaGaiYunXing [2021] No. 1283`). Every domestic crypto transaction, offshore exchange service targeting mainland residents, and provincial mining power allocation became illegal overnight.

The on-chain telemetry captured the physical shock in real time:

![Bitcoin Network Hash Rate Across China's 2021 Ban and U.S. Grid Migration](https://jimkrider.github.io/assets/img/into-the-crypt-1a-china-hashrate.svg)

| Policy Milestone Date | Authority & Event | BTC Spot Close | Network Hash Rate | Market & Relocation Effect |
| :--- | :--- | ---: | ---: | :--- |
| `2021-04-14` | Pre-Crackdown Bull High | `$62,869.50` | `155.27 EH/s` | `$1,174.6B` market cap; `3.38x` [MVRV](https://jimkrider.github.io/into-the-crypt/#term-mvrv). |
| `2021-05-19` | State Council FSDC Order Window | `$37,642.52` | `155.63 EH/s` | `-40.1%` price shock triggered provincial miner shutoffs. |
| `2021-07-02` | Provincial Power Cutoff Trough | `$33,782.95` | `89.18 EH/s` | **`-42.7%` hash-rate drop in 44 days** while ASICs shipped overseas. |
| `2021-09-24` | PBoC 10-Agency Total Ban (`YinFa 237`) | `$42,803.31` | `139.77 EH/s` | **`+56.7%` off July trough** as fleets plugged into `ERCOT` and `PJM`. |
| `2026-11-18` | Post-Migration U.S. Grid Benchmark | `$62,896.93` | `1,052.23 EH/s` | **`+1,080%` above July 2021 trough** (`1.05 ZH/s` global scale). |

The network did not break. Bitcoin's difficulty adjustment stepped down automatically, blocks kept clearing, and hundreds of thousands of mining rigs were boxed up and shipped to [ERCOT](https://jimkrider.github.io/into-the-crypt/#org-ercot-pjm-miso-caiso-nyiso) in Texas, `PJM` in Pennsylvania and Ohio, Canada, and Central Asia.

At the same time, Beijing drew a sharp strategic line rather than abandoning digital rails altogether: mainland retail trading and mining were outlawed, while Chinese state institutions participated in the Bank for International Settlements' wholesale central-bank settlement pilot ([Project mBridge](https://jimkrider.github.io/into-the-crypt/#org-bis-mbridge-project-agora)) alongside Hong Kong's licensed stablecoin framework (`Cap. 656`, effective August 1, 2025).

---

## What Comes Next in Part 1B

China's 2021 exit moved Bitcoin's physical compute onto U.S. power grids—setting up the Texas and Pennsylvania energy-market battles we will unpack later in Volume 5.

First, though, the industry had to survive its own balance-sheet blowup. Next Friday (**December 11, 2026**) in **Part 1B**, we walk through the 2022 lending contagion (`$75.57B` across eight Chapter 11 estates), why `$0.00` in Bitcoin and Ethereum base-layer 51% losses sits right next to `$13.30B` in custody and bridge heists (`71.9%` tied to North Korea), and how `$389M` in 2025 Bitcoin ATM elder fraud pushed states like Minnesota to ban crypto kiosks outright.

Browse any term, person, or docket referenced above in the live [**Into the Crypt Master Index**](https://jimkrider.github.io/into-the-crypt/).
