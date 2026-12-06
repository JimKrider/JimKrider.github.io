---
layout: post
title: "Into the Crypt — Part 1A: Cryptographic Origins, Bitcoin & The 2021 China Hash-Rate Exodus"
subtitle: "From the 1996 NSA cash audit and Bitcoin's 2010 bug to Tether's CFTC order and China's hash-rate exodus."
date: 2026-12-04 17:30:00 -0500
series_name: "Into the Crypt"
series_part: "Week 1 · Part 1A (1982–2021)"
category_label: "Schedule K"
track: "schedule-k"
reading_time: "20 min read"
description: "Part 1A of Into the Crypt: primary-source history from Chaum's 1982 blind signatures and the 1996 NSA audit through Bitcoin, GitHub's 37.1x builder ratio, Mt. Gox, Tether's CFTC order, and China's 2021 mining ban."
primary_sources:
  - "Chaum (CRYPTO '82, CACM 1985) & NSA Law, Sabett & Solinas, 'How to Make a Mint' (1996; 46 Am. U. L. Rev. 1131)"
  - "Nakamoto, 'Bitcoin' (2008); Poon & Dryja, 'Lightning Network' (2016); Schedule K GitHub Census (2013–2026)"
  - "CFTC In re Tether Holdings (Docket No. 22-04, Oct. 15, 2021) & Tokyo Dist. Ct. Mt. Gox (2014 (Fu) No. 3830)"
  - "PBoC 10-Agency Circular YinFa [2021] No. 237 & NDRC FaGaiYunXing [2021] No. 1283 (Sept. 24, 2021)"
tags:
  - Schedule K
  - Crypto
  - Market Structure
  - Bitcoin
  - History
---

Buried near the end of a June 18, 1996 National Security Agency paper titled *How to Make a Mint: The Cryptography of Anonymous Electronic Cash* (`46 Am. U. L. Rev. 1131–1162`) is the warning that explains almost every major crisis in crypto over the next thirty years: **if a central bank, company, or custodian holds the private signing key, a single compromise lets an attacker forge coins invisibly—and no amount of clever front-end cryptography saves you once the key leaks.**

Three NSA cryptographers—[Laurie Law, Susan Sabett, and Jerry Solinas](https://jimkrider.github.io/into-the-crypt/#person-laurie-law-susan-sabett-jerry-solinas)—wrote that twelve years before Satoshi Nakamoto posted the Bitcoin whitepaper. They were not speculating about science-fiction money. They were auditing six working academic electronic-cash architectures (`Chaum-Fiat-Naor`, `Brands`, `Ferguson`, `Okamoto-Ohta`, `Eng-Okamoto`, and `Stadler-Piveteau-Camenisch`) that researchers had been building since 1982, and they laid out the exact mathematical, hardware, and legal failure modes of digital bearer cash.

When you skim past those early papers and court orders, crypto looks like a random series of speculative bubbles. When you actually read the primary records, a much clearer story emerges. Across four decades—from 1982 cryptography to 2021 mining bans, Wall Street ETFs, and $195B in stablecoin Treasury reserves—the industry has been wrestling with one stubborn engineering problem: **how to settle value digitally without creating a central choke point that gets hacked, runs out of reserves, or gets shut down by a single order.**

## 1. Before Bitcoin: Blind Signatures, Bankruptcies & The 1996 NSA Audit (1982–2013)

Most histories of crypto start in 2008. That skips twenty-six years of foundational work—including six of the eight papers Satoshi Nakamoto explicitly cited in the references of the Bitcoin whitepaper.

In [1982](https://jimkrider.github.io/into-the-crypt/#year-1982), computer scientist [David Chaum](https://jimkrider.github.io/into-the-crypt/#person-david-chaum) published [*Blind Signatures for Untraceable Payments*](https://chaum.com/wp-content/uploads/2022/01/Chaum-blind-signatures.PDF) (`CRYPTO '82`), followed in October [1985](https://jimkrider.github.io/into-the-crypt/#year-1985) by [*Security Without Identification: Transaction Systems to Make Big Brother Obsolete*](https://chaum.com/wp-content/uploads/2022/01/Chaum-1985-Security-without-Identification.pdf) in *Communications of the ACM*. Chaum asked a simple question: physical cash lets you buy a cup of coffee without the bank knowing which coffee shop you visited, so why did electronic payments have to leave a permanent identity trail?

His solution was the **blind signature**—best understood as a digital version of carbon-paper envelopes. A customer generates a random serial number `M`, multiplies it by a secret blinding factor `r^v (mod N)`, and sends the scrambled envelope to their bank. The bank debits the customer's account and signs the outside of the envelope with its private RSA denomination key without ever seeing `M`. When the customer removes the blinding factor, they are left with a valid bank-signed coin that the bank can verify at deposit time without being able to link it back to the person who withdrew it.

Chaum did not leave this as an academic curiosity. He founded [DigiCash Inc.](https://jimkrider.github.io/into-the-crypt/#org-digicash-e-gold-liberty-reserve) in 1989 and launched a live U.S. dollar `eCash` pilot with [Mark Twain Bank](https://jimkrider.github.io/into-the-crypt/#org-mark-twain-bank-1995-ecash-pilot) in St. Louis from 1995 to 1998. Real customers opened accounts, withdrew blinded digital dollars, and spent them online.

Yet Chaum's original protocol had a practical bottleneck: every merchant had to contact the bank in real time before accepting a coin, otherwise a dishonest user could copy the file and spend the same coin twice. In 1988 (`CRYPTO '88`), Chaum, [Amos Fiat](https://jimkrider.github.io/into-the-crypt/#person-amos-fiat), and Moni Naor proved you could catch **offline** double-spending mathematically using a `cut-and-choose` identity-splitting scheme—except every coin had to carry 2K blinded numbers, making coins heavy and awkward.

Five years later, [Stefan Brands (`CRYPTO '93`) and Niels Ferguson (`EUROCRYPT '93`)](https://jimkrider.github.io/into-the-crypt/#person-stefan-brands-niels-ferguson) solved that coin bloat with clean algebra. Instead of 2K numbers, they encoded a user's identity into the slope `m` of a line `y = mx + b (mod q)`. Spend a coin once and the merchant receives one point on the line, which reveals nothing about the slope. Spend the same coin a second time and the bank receives two distinct points when both merchants settle, solves `m ≡ (y0 - y1) / (x0 - x1) (mod q)`, and unmasks the double-spender's real identity.

While Chaum, Brands, and Ferguson refined bank-issued electronic cash, a separate group of researchers quietly assembled the decentralized building blocks that did not need an issuing bank at all:

| Year | Precursor System or Paper | Architects | Core Cryptographic Primitive | Historical & Legal Outcome |
| :--- | :--- | :--- | :--- | :--- |
| 1982–1985 | [Blind Signatures](https://jimkrider.github.io/into-the-crypt/#term-blind-signatures) & Security Without ID | David Chaum | Blind RSA signatures (`r^v M mod N`) | Mark Twain Bank pilot (1995–1998); DigiCash filed Chapter 11 bankruptcy in Sept. 1998. |
| 1988 | Off-Line Untraceable e-Cash (`CRYPTO '88`) | Chaum, Fiat & Naor | Blind RSA plus `K`-pair cut-and-choose | Proved offline double-spend detection mathematically, though coins carried 2K numbers. |
| 1991 | Cryptographic Time-Stamping | [Haber & Stornetta](https://jimkrider.github.io/into-the-crypt/#person-stuart-haber-w-scott-stornetta) | Hash-chained linked blocks & Merkle trees | Cited directly in references 3–5 of the 2008 Bitcoin whitepaper as the chain-integrity basis. |
| 1992 | CPU [Proof-of-Work](https://jimkrider.github.io/into-the-crypt/#term-proof-of-work-pow) (*Pricing via Processing*) | [Dwork & Naor](https://jimkrider.github.io/into-the-crypt/#person-cynthia-dwork-moni-naor) | Asymmetric CPU computational puzzle | First formal Proof-of-Work mechanism, later generalized by Hashcash and Bitcoin. |
| 1992–1997 | Cypherpunk Manifestos & Smart Contracts | [May, Hughes](https://jimkrider.github.io/into-the-crypt/#person-timothy-may-eric-hughes) & [Szabo](https://jimkrider.github.io/into-the-crypt/#person-nick-szabo) | Public-key anonymity & code contracts | Defined ideological and contract architecture (*Formalizing Relationships*, Sept. 1997). |
| 1993 | Schnorr & Elliptic Off-Line Cash | Stefan Brands & Niels Ferguson | Blind Chaum-Pedersen & randomized RSA | Two-points-on-a-line slope recovery (`m`) eliminated cut-and-choose coin bloat. |
| 1996–1997 | NSA *How to Make a Mint* Audit | Law, Sabett & Solinas (`NSA`) | Formal cryptanalysis (`Protocols 1–5`) | Warned anonymous e-cash invites key compromise & extortion ([Read Full Dossier](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)). |
| 1997–1998 | Hashcash & `b-money` | [Adam Back](https://jimkrider.github.io/into-the-crypt/#person-adam-back) & [Wei Dai](https://jimkrider.github.io/into-the-crypt/#person-wei-dai) | SHA-1 hash puzzle & broadcast ledger | Cited directly in Bitcoin whitepaper references 1 (`b-money`) and 6 (`Hashcash`). |
| 1998–2005 | Bit Gold & Reusable Proofs of Work | Nick Szabo & [Hal Finney](https://jimkrider.github.io/into-the-crypt/#person-hal-finney) | PoW puzzle chains & IBM 4758 TPM | Bridged isolated CPU puzzles directly to unforgeable scarce digital units. |
| 2007–2013 | `e-gold` Plea & `Liberty Reserve` | [Douglas Jackson](https://jimkrider.github.io/into-the-crypt/#person-douglas-jackson-e-gold) & [Arthur Budovsky](https://jimkrider.github.io/into-the-crypt/#person-arthur-budovsky-liberty-reserve) | Centralized server account ledgers | DOJ `1:07-cr-00109` plea (2008); Liberty Reserve Sec. 311 (May 2013, `$6B+` laundered). |

### What the 1996 NSA Audit Actually Found

When Law, Sabett, and Solinas published *How to Make a Mint* ([Read Full Reference Dossier](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)), they walked through electronic-cash designs across five progressive protocols (`Protocols 1–5`). Their first distinction was legal as much as mathematical: **transaction privacy** (shielding payment messages from outside eavesdroppers) is very different from **untraceable anonymity** (concealing the payer from the issuing bank and law enforcement).

From there, the NSA authors identified five structural walls that stopped 1990s digital cash from scaling. First, a blind-signing bank had to isolate a separate private key for every denomination ($10 versus $50), otherwise a customer could trick the bank into signing a larger coin for a smaller debit. Second, passing an offline coin from person to person (`Chaum-Pedersen 1992`) appended fresh cryptographic payloads at every hop, bloating the coin and delaying forgery detection until someone finally deposited it.

Third, breaking a $100 digital coin into smaller change required `$w = 2^l` binary-tree divisibility (`O(log N)` storage) where spending any node disabled its ancestors and descendants—preventing overspending, but making separate purchases from the same root coin linkable. Fourth, algebra only caught offline double-spenders *after* the money was gone; stopping double-spending in real time required splitting the user's secret key across a user module and a bank-issued tamper-resistant hardware observer chip (`CRYPTO '92`).

Finally came the systemic failure mode that echoed forward into the 2010s and 2020s. If an issuing bank's denomination signing key leaked or was stolen by a hostile state, the bank had no way to distinguish genuine blind-signed coins from forged ones until aggregate deposits exceeded aggregate issuances. Citing von Solms & Naccache (1992) and the 1996 National Research Council cryptography report, the authors also warned that untraceable remote cash invited kidnapping ransoms, blackmail, and tax evasion—favoring privacy paired with court-authorized fair blind key escrow (`EUROCRYPT '95`).

What stands out thirty years later is how often the modern news cycle treats every item in that 1996 paper as a brand-new plot twist. When an exchange or bridge loses billions to North Korean hackers today, headlines frame it as "crypto encryption getting hacked"—even though Bitcoin and Ethereum base-layer cryptography recorded $0.00 in losses and the attacker simply stole a custodian's private signing key, the exact rogue-state scenario the NSA described in 1996. The same goes for ransomware panics, Peter Shor's 1994 quantum-factoring math recycled as breaking news, and the myth that Bitcoin is "untraceable" (Satoshi deliberately dropped Chaum's blind signatures in 2008 for a public ledger).

Real-world companies proved the commercial and legal flip side of the same vulnerability. [`DigiCash Inc.`](https://jimkrider.github.io/into-the-crypt/#org-digicash) burned through its capital and filed Chapter 11 bankruptcy in November [1998](https://jimkrider.github.io/into-the-crypt/#year-1998) (`Bankr. E.D. Mo. No. 98-53489`). [`e-gold Ltd.`](https://jimkrider.github.io/into-the-crypt/#org-e-gold) and its directors lost their motion to dismiss under `18 U.S.C. § 1960` ([`540 F. Supp. 2d 47`](https://jimkrider.github.io/into-the-crypt/#law-docket-e-gold-540-fsupp2d-47)) and pleaded guilty to unlicensed money transmission in July [2008](https://jimkrider.github.io/into-the-crypt/#year-2008) (`D.D.C. No. 1:07-cr-00109`). And [`Liberty Reserve S.A.`](https://jimkrider.github.io/into-the-crypt/#org-liberty-reserve) was dismantled in May [2013](https://jimkrider.github.io/into-the-crypt/#year-2013) through an S.D.N.Y. indictment (`No. 1:13-cr-00368`, alleging `$6B+` in illicit volume) and a FinCEN USA PATRIOT Act Section 311 finding (`78 FR 34169`).

Every centralized digital-cash system either ran out of money, got compromised at the key layer, or got shut down by a single enforcement order. That was the exact wall sitting in front of [Satoshi Nakamoto](https://jimkrider.github.io/into-the-crypt/#person-satoshi-nakamoto) in the autumn of 2008.

## 2. Forty-Six Days After Lehman: Bitcoin, the 184-Billion-Coin Bug & The Open-Source Stack (2008–2016)

On September 15, 2008, Lehman Brothers Holdings Inc. filed for Chapter 11 bankruptcy (`Bankr. S.D.N.Y. No. 08-13555`), freezing global credit markets overnight. Forty-six days later, on October 31, 2008, Satoshi Nakamoto posted [*Bitcoin: A Peer-to-Peer Electronic Cash System*](https://bitcoin.org/bitcoin.pdf) to the Cryptography Mailing List.

Bitcoin did not invent its cryptographic primitives from scratch; it solved the coordination problem between them. Six of the whitepaper's eight references point straight back to the 1990s and early-2000s literature: Wei Dai (`b-money`, ref. 1), Massias, Avila & Quisquater (1999, ref. 2), Stuart Haber and W. Scott Stornetta (1991–1997, refs. 3–5), and Adam Back (`Hashcash`, ref. 6), alongside [Ralph Merkle](https://jimkrider.github.io/into-the-crypt/#person-ralph-merkle) (1980, ref. 7) and William Feller (1957, ref. 8).

Instead of a bank blind-signing coins with a secret key, Bitcoin replaced the mint with a public ledger of unspent transaction outputs ([UTXOs](https://jimkrider.github.io/into-the-crypt/#term-utxo-unspent-transaction-output)). Miners competed using SHA-256 Proof-of-Work to append blocks roughly every 10 minutes, governed by automatic difficulty adjustments and a geometrically halving subsidy capped at 21,000,000 BTC. There was no central server to subpoena and no denomination signing key to steal.

On January 3, 2009, Nakamoto mined `Block 0` (the Genesis Block), embedding that morning's London *Times* headline (*"The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"*) into the unspendable 50 BTC coinbase field. `Bitcoin v0.1` launched publicly five days later on January 8, 2009. On January 12 (`Block 170`), Nakamoto sent 10 BTC to Hal Finney in the network's first peer-to-peer transfer, followed on May 22, 2010 by the first commercial goods settlement (10,000 BTC for two pizzas, roughly $41 at the time).

### The August 2010 Overflow Bug & The 2016 Scaling Ceiling

Early Bitcoin was not magically bug-free, and two technical episodes defined how the protocol handles both catastrophic bugs and throughput limits.

The first came on August 15, 2010. In `Block 74,638`, someone discovered an integer-overflow vulnerability ([CVE-2010-5139](https://jimkrider.github.io/into-the-crypt/#term-cve-2010-5139-value-overflow-bug)) in Bitcoin's transaction-validation code: two outputs summed to a number so large that the 64-bit integer wrapped around to a small positive value, bypassing the input check and minting **184,467,440,737.09551616 BTC** in a single transaction—nearly nine thousand times the protocol's hard cap. Within hours, core developers shipped patched release `Bitcoin 0.3.10`, and miners and full-node operators coordinated a **53-block chain reorganization** that orphaned the invalid block and restored the 21,000,000 BTC supply schedule.

The second episode was architectural. On January 14, 2016, [Joseph Poon and Thaddeus Dryja](https://jimkrider.github.io/into-the-crypt/#person-joseph-poon-thaddeus-dryja) published [*The Bitcoin Lightning Network: Scalable Off-Chain Instant Payments*](https://jimkrider.github.io/into-the-crypt/#term-lightning-network) (`DRAFT v0.5.9.2`). They did the blunt throughput math: matching Visa's 2013 holiday peak of 47,000 transactions per second on Bitcoin Layer 1 (which cleared `< 7` tps under 1 MB blocks) would require ~8 GB blocks and more than 400 TB of ledger growth per year—pricing ordinary users out of verifying the chain themselves.

Their solution was moving high-frequency payments off-chain into 2-of-2 multisig bidirectional payment channels enforced by Revocable Sequence Maturity Contracts (`RSMCs`) and Hashed Timelock Contracts (`HTLCs`). Participants could update balances thousands of times off-chain and broadcast only the opening, closing, or disputed settlement state back to Layer 1.

### The GitHub Reality Check: 37.1x Infrastructure vs. Meme Coins

Because this entire Schedule K project started back in August with meme coins, one of the first empirical questions I wanted to check in public GitHub data was whether open-source engineering actually mirrored the speculative noise on social media.

The numbers are not even close. Across 14 annual repository creation cohorts from 2013 through 2026, GitHub records **191,688 crypto infrastructure repositories** (core consensus clients, Layer-2 rollups, custody/MPC rails, wallets, and security verifiers) compared to **5,167 meme-coin repositories**—a lifetime engineering ratio of **37.1x**.

Even during the peak meme-coin wave of 2024 (657 meme-coin repos), 2025 (1,653), and 2026 (2,652), new infrastructure builds accelerated right alongside it—reaching 25,671 in 2025 (15.53x) and 30,208 in 2026 (11.39x). Meme coins dominate social media feeds; software infrastructure dominates the actual codebase.

Underneath those totals sits a core production stack of 42 flagship repositories (486,602 combined GitHub stars and 184,356 forks) that now power institutional ETP custody, Layer-2 settlement, and static smart-contract auditing:

| Created | Flagship Repository | Language | Verified Stars | Infrastructure Role |
| :--- | :--- | :--- | ---: | :--- |
| 2010-12-19 | `bitcoin/bitcoin` | C++ | 90,724 | Core Bitcoin reference node (39,459 forks); foundational SHA-256 consensus software. |
| 2013-12-06 | `dogecoin/dogecoin` | C++ | 15,208 | Scrypt meme/payment ledger (3,173 forks) merge-mined with Litecoin (84.0M cap). |
| 2013-12-26 | `ethereum/go-ethereum` | Go | 51,479 | Primary Ethereum execution client (`geth`, 22,105 forks) powering EVM & PoS finality. |
| 2015-08-17 | `argotorg/solidity` & `ethereum/EIPs` | C++ / Python | 25,778 | Smart-contract compiler (25,778 stars) and EIP/ERC standards registry (14,068 stars). |
| 2015-09-06 | `MetaMask/metamask-extension` | TypeScript | 13,270 | Non-custodial browser wallet connecting retail & institutional signers (5,620 forks). |
| 2016-01-16 | `lightningnetwork/lnd` | Go | 8,217 | Production Lightning daemon implementing Poon-Dryja payment channels (2,320 forks). |
| 2016-08-01 | `OpenZeppelin/openzeppelin-contracts` | Solidity | 27,362 | Audited `ERC-20`, `ERC-3643`, and `ERC-4626` smart-contract library (12,414 forks). |
| 2018-02-14 | `solana-labs/solana` | Rust | 14,988 | High-throughput L1 client later succeeded by `anza-xyz/agave` (2,000 stars). |
| 2021-09-08 | `foundry-rs/foundry` & `crytic/slither` | Rust / Python | 10,769 | Production smart-contract test suite (10,769 stars) and static analyzer (6,421 stars). |
| 2023-02-01 | `base/node` | Shell / Go | 68,267 | Leading Ethereum L2 node powering USDC settlement and `x402` machine payments. |

## 3. When Custody & Code Meet the Real World: Mt. Gox, Tether & Ethereum (2013–2017)

Bitcoin removed the central mint, which solved one problem and immediately exposed three others: ordinary users still needed exchanges to buy and sell coins, offshore traders needed a dollar-denominated balance that could move without bank wires, and developers wanted programmable contracts beyond Bitcoin's narrow UTXO script. Between 2014 and 2016, the market built all three layers—and ran straight back into the custodial and governance risks the NSA had warned about in 1996.

### First Came the Exchange Blowup: Mt. Gox (Feb. 2014)

Because most people did not want to compile a C++ node or safeguard raw private keys, trading concentrated rapidly on centralized exchanges—above all Tokyo's [Mt. Gox](https://jimkrider.github.io/into-the-crypt/#org-mt-gox), which handled the majority of global Bitcoin spot volume.

On February 24, 2014, Mt. Gox halted customer withdrawals. Four days later, on February 28, it filed for bankruptcy (`Tokyo District Court 2014 (Fu) No. 3830`) after disclosing **850,000 BTC** missing—roughly $460M at the time. About 200,000 BTC were later recovered and placed into its long-running civil rehabilitation proceeding (`2018 (Sa) No. 20`), which we track alongside the 2022 Chapter 11 estates in Part 1B.

Bitcoin's base ledger never missed a block. The failure was uninsured hot-wallet custody inside a centralized exchange—a live demonstration of the NSA's 1996 signing-key warning.

### Then Came the Offshore Dollar Workaround: Tether & CFTC Docket No. 22-04 (2014–2021)

Mt. Gox's collapse made traditional banks even more reluctant to wire dollars in and out of crypto exchanges. Eight months later, in October 2014, [Tether Limited](https://jimkrider.github.io/into-the-crypt/#org-tether-usdt) (originally launched as *Realcoin* by co-founders [Brock Pierce, Reeve Collins, and Craig Sellars](https://jimkrider.github.io/into-the-crypt/#person-brock-pierce-reeve-collins-craig-sellars)) offered a workaround on Bitcoin's Omni Layer—detailed in its whitepaper *Tether: Fiat Currencies on the Bitcoin Blockchain*—with a promise of tokens backed 1-to-1 by audited fiat reserves.

Traders adopted `USDt` rapidly as the dollar rail between offshore venues, but the reserve promise did not hold up under regulatory scrutiny. On October 15, 2021, the CFTC issued its administrative settlement order in *In re Tether Holdings Limited* ([CFTC Docket No. 22-04](https://jimkrider.github.io/into-the-crypt/reference/cftc-tether-docket-22-04/)), imposing a **$41.0M civil monetary penalty**.

The order documented two core facts about what actually sat behind `USDt` during its formative growth phase:

- **27.6% Reserve Coverage (218 of 791 Days):** Across the 26-month sample period from September 2, 2016 through November 1, 2018 (791 calendar days), Tether held sufficient fiat reserves in its own bank accounts to back circulating `USDt` tokens on only **218 days**—leaving **573 days** below circulating supply.
- **Bitfinex Commingling & Undisclosed Paper:** The CFTC order recorded large inter-company transfers with affiliated exchange [Bitfinex](https://jimkrider.github.io/into-the-crypt/#org-bitfinex)—including **$382,064,782** transferred from Bitfinex into Tether's newly opened bank account on September 15, 2017 and **$625.0M** transferred from Tether's reserve accounts to Bitfinex in November 2018—alongside undisclosed commercial-paper holdings and the absence of a completed financial-statement audit during the review window.

That 2021 enforcement order is the direct historical bridge to Volume 4 of this series: it explains why Tether later shifted aggressively into short-dated U.S. Treasury bills ($132.4B), why Circle placed $62.5B inside BlackRock's SEC-registered `USDXX` money-market fund, and why Congress wrote 1:1 High-Quality Liquid Asset (`HQLA`) mandates into the 2025 `GENIUS Act`:

![From Shadow Bank to Sovereign T-Bill Buyer: The Stablecoin Balance Sheet](https://jimkrider.github.io/assets/img/into-the-crypt-1a-stablecoin-balancesheet.svg)

### Beyond Bitcoin Payments: Alternative Chains, Ethereum & *The DAO* (2013–2016)

While exchanges and stablecoins were trying to solve custody and dollar settlement around Bitcoin, developers were also pushing beyond Bitcoin's deliberately narrow script. Early alternative networks tested both monetary parameters and community distribution—from [Litecoin](https://jimkrider.github.io/into-the-crypt/#org-litecoin-ltc)'s Scrypt proof-of-work (`84.0M LTC` cap) to [Dogecoin](https://jimkrider.github.io/into-the-crypt/#org-dogecoin-doge) (Dec. 6, 2013, `5.2B+` annual issuance), which adopted auxiliary Proof-of-Work merge-mining with Litecoin and proved early that internet culture alone could sustain real hash power and market liquidity.

The structural leap came with general-purpose smart contracts. [Vitalik Buterin](https://jimkrider.github.io/into-the-crypt/#person-vitalik-buterin)'s *Ethereum Whitepaper* (Jan. 2014) and [Dr. Gavin Wood](https://jimkrider.github.io/into-the-crypt/#person-dr-gavin-wood)'s *Ethereum Yellow Paper* (Apr. 2015, formalizing the EVM state-transition function `Upsilon` and modified Merkle Patricia trie) launched a programmable execution layer (`72.0M ETH` genesis supply).

On November 19, 2015, [Fabian Vogelsteller](https://jimkrider.github.io/into-the-crypt/#person-fabian-vogelsteller) and Buterin proposed `EIP-20` ([ERC-20](https://jimkrider.github.io/into-the-crypt/#term-erc-20-eip-20)), the fungible token interface that standardized stablecoins, governance tokens, and DeFi liquidity. That standard later branched into `ERC-3643` (2021 T-REX permissioned real-world asset tokens), `ERC-4626` (2021 tokenized yield vaults), and `EIP-4844` (2022 proto-danksharding blob transactions for Layer-2 rollups).

Smart-contract composability produced its first major governance test almost immediately. On June 17, 2016, an attacker exploited a recursive reentrancy bug in *The DAO*, draining **`3.6M ETH`** (~$60M at the time). At `Block 1,920,000`, the majority of node operators executed a state-reversing hard fork to return the funds, permanently splitting [Ethereum (`ETH`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-eth) from [Ethereum Classic (`ETC`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-classic-etc) and proving that even "immutable" smart-contract platforms rely on social consensus when catastrophic code bugs hit.

## 4. China Pulls the Plug: YinFa [2021] No. 237 and the 44-Day Hash-Rate Exodus (2013–2021)

For most of Bitcoin's first decade, the physical compute securing the network sat overwhelmingly inside mainland China. Mining operators built megawatt-scale facilities next to seasonal hydroelectric dams in Sichuan and Yunnan during the wet summer months, then trucked racks of ASICs north to coal-fired baseload grids in Xinjiang and Inner Mongolia for the winter.

Beijing dismantled that dominance in three deliberate stages ([Read Full Reference Dossier](https://jimkrider.github.io/into-the-crypt/reference/china-yinfa-2021-237/)):

1. **Stage 1 — Banking Ring-Fence (Dec. 5, 2013):** The People's Bank of China issued `YinFa [2013] No. 289`, prohibiting commercial banks and payment institutions from pricing, clearing, or insuring Bitcoin.
2. **Stage 2 — ICO & Domestic Exchange Shutdown (Sept. 4, 2017):** Seven Chinese ministries banned Initial Coin Offerings (`ICOs`) and shut down domestic RMB-to-crypto exchanges, pushing spot trading onto offshore venues and stablecoin rails.
3. **Stage 3 — Provincial Power Cutoffs & 10-Agency Total Ban (`May–Sept. 2021`):** On May 21, 2021, China's State Council Financial Stability and Development Committee (`FSDC`) ordered provincial authorities to crack down on Bitcoin mining and trading. Four months later, on September 24, 2021, the People's Bank of China and nine ministries and judicial authorities (`CAC`, `SPC`, `SPP`, `MIIT`, `MPS`, `SAMR`, `CBIRC`, `CSRC`, and `SAFE`) issued [**Circular `YinFa [2021] No. 237`**](https://jimkrider.github.io/into-the-crypt/#law-china-pboc-notice-yinfa-2021-no-237), paired with the National Development and Reform Commission (`NDRC`) industrial mining elimination order (`FaGaiYunXing [2021] No. 1283`). Every domestic crypto transaction, offshore exchange service offered online to mainland residents, and provincial mining power allocation became illegal.

### Inside the 44-Day Physical Shock (Apr. – Nov. 2021)

Between mid-May and early July 2021, provincial grid operators across Sichuan, Xinjiang, Inner Mongolia, and Yunnan cut power to industrial mining farms almost simultaneously. Hundreds of thousands of ASIC machines were unplugged, crated, and loaded onto cargo flights and container ships bound for North America and Central Asia.

The on-chain tape across that seven-month window captures both the shock and the speed of the physical relocation:

| Date | Authority & Event | BTC Spot Close | BTC `MVRV` | Network Hash Rate | Physical & Market Effect |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 2021-04-14 | Pre-Crackdown Bull High | $62,869.50 | 3.38x | 155.27 EH/s | $1,174.6B market cap; 1,149,773 active addresses pre-FSDC order. |
| 2021-05-19 | State Council FSDC Order Window | $37,642.52 | 1.89x | 155.63 EH/s | -40.1% price shock triggered immediate provincial miner shutoffs. |
| 2021-07-02 | Provincial Power Cutoff Trough | $33,782.95 | 1.75x | 89.18 EH/s | **-42.7% (-66.45 EH/s) drop in 44 days** while ASICs were in transit. |
| 2021-09-24 | PBoC 10-Agency Total Ban (`YinFa 237`) | $42,803.31 | 2.04x | 139.77 EH/s | **+56.7% rebound off July trough** as fleets came online in North America. |
| 2021-11-08 | 2021 Cycle All-Time High | $67,541.76 | 2.85x | 145.35 EH/s | $1,274.4B market cap; post-China hash rate nearly back to pre-ban levels. |

Two structural consequences stand out from that seven-month window. First, Bitcoin absorbed a -42.7% compute shock without halting a single block. Its difficulty adjustment stepped down automatically, keeping the ledger running while fleets re-energized on [ERCOT](https://jimkrider.github.io/into-the-crypt/#org-ercot-pjm-miso-caiso-nyiso) in Texas, `PJM` in Pennsylvania and Ohio, Canada, and Central Asia. By the time Beijing published `YinFa [2021] No. 237` on September 24, hash rate had already rebounded +56.7% off its July trough—putting 76.1% of the lost compute back online outside China—setting up the North American buildout that eventually pushed global hash rate past 1,052.23 EH/s (1.05 ZH/s) in November 2026.

Second, Beijing banned domestic crypto without abandoning digital settlement rails. While `YinFa [2021] No. 237` criminalized retail trading and mining inside mainland China, Chinese state institutions participated in the Bank for International Settlements' wholesale central-bank pilot ([Project mBridge](https://jimkrider.github.io/into-the-crypt/#org-bis-mbridge-project-agora)) alongside the Hong Kong Monetary Authority, which enacted its licensed stablecoin regime ([Hong Kong Stablecoins Ordinance, Cap. 656](https://jimkrider.github.io/into-the-crypt/#law-hong-kong-stablecoins-ordinance-cap-656)) effective August 1, 2025.

## Reference Dossiers & Navigating the 1982–2026 Timeline

For the complete primary-source tables, statutory citations, and technical breakdowns behind this essay, read the three companion Reference Dossiers published alongside Part 1A:
- [NSA *How to Make a Mint* (1996) — Protocols 1–5 & Key-Compromise Audit](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)
- [CFTC *In re Tether Holdings* (`Docket No. 22-04`) — The 27.6% Reserve Order](https://jimkrider.github.io/into-the-crypt/reference/cftc-tether-docket-22-04/)
- [China PBoC Circular `YinFa [2021] No. 237` — Three-Stage Ban & Hash-Rate Relocation](https://jimkrider.github.io/into-the-crypt/reference/china-yinfa-2021-237/)

China's [2021](https://jimkrider.github.io/into-the-crypt/#year-2021) exit moved Bitcoin's physical compute onto U.S. power grids—setting up the Texas and Pennsylvania energy-market battles covered in the 2021–2026 timeline nodes. First, though, the industry had to survive its [2022](https://jimkrider.github.io/into-the-crypt/#year-2022) balance-sheet blowup: eight Chapter 11 insolvency estates (`$75.57B` in claims), `$0.00` in Bitcoin and Ethereum base-layer 51% losses alongside `$13.30B` in custody and bridge heists (`71.9%` tied to North Korea), and state Bitcoin ATM elder-fraud bans.

Browse every year from `1982` through `2026`—and every term, person, protocol, or docket referenced above—in the live [**Into the Crypt Yearly Timeline & Master Index**](https://jimkrider.github.io/into-the-crypt/).
