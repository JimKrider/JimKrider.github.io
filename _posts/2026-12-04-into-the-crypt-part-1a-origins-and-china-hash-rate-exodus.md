---
layout: post
title: "Into the Crypt — Part 1A: Cryptographic Origins, Bitcoin & The 2021 China Hash-Rate Exodus"
subtitle: "The NSA's 1996 electronic-cash audit, Bitcoin's 2010 overflow rollback, GitHub's 37.1x infrastructure ratio, Tether's 27.6% CFTC reserve order, and China's 44-day hash-rate exodus."
date: 2026-12-04 17:30:00 -0500
series_name: "Into the Crypt"
series_part: "Week 1 · Part 1A (1982–2021)"
category_label: "Schedule K"
track: "schedule-k"
reading_time: "16 min read"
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

Three NSA cryptographers—[Laurie Law, Susan Sabett, and Jerry Solinas](https://jimkrider.github.io/into-the-crypt/#person-laurie-law-susan-sabett-jerry-solinas)—wrote that twelve years before Satoshi Nakamoto posted the Bitcoin whitepaper. They were not speculating about sci-fi money. They were auditing six working academic electronic-cash architectures (`Chaum-Fiat-Naor`, `Brands`, `Ferguson`, `Okamoto-Ohta`, `Eng-Okamoto`, and `Stadler-Piveteau-Camenisch`) that cryptographers had been building since 1982, and they laid out the exact mathematical, hardware, and legal bottlenecks of digital bearer cash.

If you want to understand why Wall Street ETFs, `$195B` in stablecoin Treasury reserves, `$13.3B` in custody heists, and Texas power-grid queues look the way they do in 2026, you have to start with the actual mechanics of how this plumbing evolved between 1982 and 2021. Skimming past the early papers and court orders makes crypto look like a random sequence of price bubbles. Reading the primary records shows a single, continuous engineering problem playing out over four decades: **how to settle value digitally without creating a central choke point that gets hacked, goes bankrupt, or gets shut down.**

---

## 1. Before Bitcoin: Blind Signatures, Bankruptcies & The 1996 NSA Audit (1982–2013)

Most histories of crypto start in 2008. That skips twenty-six years of foundational cryptography—including five of the eight papers Satoshi Nakamoto explicitly cited in the Bitcoin whitepaper.

In 1982, computer scientist [David Chaum](https://jimkrider.github.io/into-the-crypt/#person-david-chaum) published [*Blind Signatures for Untraceable Payments*](https://chaum.com/wp-content/uploads/2022/01/Chaum-blind-signatures.PDF) (`CRYPTO '82`), followed in October 1985 by [*Security Without Identification: Transaction Systems to Make Big Brother Obsolete*](https://chaum.com/wp-content/uploads/2022/01/Chaum-1985-Security-without-Identification.pdf) in *Communications of the ACM*. Chaum's mathematical trick was clean: a customer generates a random serial number `M`, multiplies it by a blinding factor `r^v (mod N)`, and sends the blinded blob to their bank. The bank signs it with its private RSA denomination key and debits the customer's account. The customer then strips out the blinding factor, leaving a valid bank-signed digital coin that the bank cannot link back to the withdrawal when a merchant later deposits it.

Chaum commercialized the protocol as `eCash` through [DigiCash Inc.](https://jimkrider.github.io/into-the-crypt/#org-digicash-e-gold-liberty-reserve) (1989–1998) and ran a live U.S. dollar pilot with Mark Twain Bank in St. Louis from 1995 to 1998. But online clearing had an obvious bottleneck: every merchant had to ping the bank in real time to verify a coin had not already been spent.

In 1988 (`CRYPTO '88`), Chaum, Amos Fiat, and Moni Naor proved you could detect **offline** double-spending mathematically using a `cut-and-choose` identity-splitting protocol—except each coin had to carry `2K` blinded numbers, making coins bloated. Five years later, Stefan Brands (`CRYPTO '93`) and Niels Ferguson (`EUROCRYPT '93`) replaced `cut-and-choose` with Schnorr/elliptic-curve and randomized RSA `"two-points-on-a-line"` equations (`y = mx + b (mod q)`). Spend a coin once and you reveal one point on the line, keeping your identity hidden; spend the same coin twice and the bank receives two distinct points, solves for the slope `m ≡ (y0 - y1) / (x0 - x1) (mod q)`, and unmasks the double-spender's real identity.

Meanwhile, a parallel track of cryptographers built the decentralized pieces that did not require an issuing bank at all:

| Year | Precursor System or Paper | Architects | Core Cryptographic Primitive | Historical & Legal Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `1982–1985` | [Blind Signatures](https://jimkrider.github.io/into-the-crypt/#term-blind-signatures) & Security Without ID | David Chaum | Blind RSA signatures (`r^v M mod N`) | Mark Twain Bank pilot (`1995–1998`); DigiCash filed Chapter 11 bankruptcy in Sept. 1998. |
| `1988` | Off-Line Untraceable e-Cash (`CRYPTO '88`) | Chaum, Fiat & Naor | Blind RSA plus `K`-pair cut-and-choose | Proved offline double-spend detection mathematically, though coins carried `2K` numbers. |
| `1991` | Cryptographic Time-Stamping | [Haber & Stornetta](https://jimkrider.github.io/into-the-crypt/#person-stuart-haber-w-scott-stornetta) | Hash-chained linked blocks & Merkle trees | Cited directly in footnotes 2–4 of the 2008 Bitcoin whitepaper as the chain-integrity basis. |
| `1992` | CPU [Proof-of-Work](https://jimkrider.github.io/into-the-crypt/#term-proof-of-work-pow) (*Pricing via Processing*) | [Dwork & Naor](https://jimkrider.github.io/into-the-crypt/#person-cynthia-dwork-moni-naor) | Asymmetric CPU computational puzzle | First formal Proof-of-Work mechanism, later generalized by Hashcash and Bitcoin. |
| `1992–1997` | Cypherpunk Manifestos & Smart Contracts | May, Hughes & [Szabo](https://jimkrider.github.io/into-the-crypt/#person-nick-szabo) | Public-key anonymity & code contracts | Defined ideological and contract architecture (*Formalizing Relationships*, Sept. 1997). |
| `1993` | Schnorr & Elliptic Off-Line Cash | Stefan Brands & Niels Ferguson | Blind Chaum-Pedersen & randomized RSA | Two-points-on-a-line slope recovery (`m`) eliminated cut-and-choose coin bloat. |
| `1996–1997` | NSA *How to Make a Mint* Audit | Law, Sabett & Solinas (`NSA`) | Formal cryptanalysis (`Protocols 1–5`) | Warned anonymous e-cash invites key compromise & extortion ([Read Full Dossier](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)). |
| `1997–1998` | Hashcash & `b-money` | [Adam Back](https://jimkrider.github.io/into-the-crypt/#person-adam-back) & [Wei Dai](https://jimkrider.github.io/into-the-crypt/#person-wei-dai) | SHA-1 hash puzzle & broadcast ledger | Cited directly in Bitcoin whitepaper footnotes 1 (`b-money`) and 6 (`Hashcash`). |
| `1998–2005` | Bit Gold & Reusable Proofs of Work | Nick Szabo & [Hal Finney](https://jimkrider.github.io/into-the-crypt/#person-hal-finney) | PoW puzzle chains & IBM 4758 TPM | Bridged isolated CPU puzzles directly to unforgeable scarce digital units. |
| `2007–2013` | `e-gold` Plea & `Liberty Reserve` | Douglas Jackson & Arthur Budovsky | Centralized server account ledgers | DOJ `1:07-cr-00109` plea (`2008`); Liberty Reserve Sec. 311 (`May 2013`, `$6B+` laundered). |

### What the 1996 NSA Audit Actually Found

When Law, Sabett, and Solinas published *How to Make a Mint* ([Read Full Reference Dossier](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)), they separated electronic-cash designs into five progressive protocols (`Protocols 1–5`) and drew a sharp line between **transaction privacy** (shielding messages from outside eavesdroppers) and **untraceable anonymity** (hiding the payer from the bank and law enforcement). Their audit pinpointed five structural limits that kept 1990s digital cash from scaling:

1. **Fixed-denomination key isolation (`Protocols 1–5`):** A blind-signing bank had to maintain a separate private key for every coin denomination (`$10` vs. `$50`), otherwise a customer could trick the bank into signing a `$50` coin for `$10`.
2. **Transferability bloat (`Chaum-Pedersen 1992`):** Forwarding a digital coin offline from Alice to Bob to Carol appended fresh cryptographic payloads at every hop, capping how many times a coin could circulate and delaying forgery detection until someone finally deposited it at a bank.
3. **Divisibility linkability (`$w = 2^l` binary trees):** Breaking one `$100` digital coin into smaller change required `O(log N)` binary-tree storage where spending any node disabled its ancestors and descendants—preventing overspending, but letting observers link purchases back to the same root coin.
4. **Offline double-spending required tamper-resistant hardware (`CRYPTO '92`):** Math alone only caught double-spenders *after* the fact. Stopping offline double-spending in real time required splitting the user's secret key across a user module and a bank-issued tamper-resistant hardware observer chip.
5. **Central key compromise & extortion (`pp. 1157–1162`):** If a bank's denomination signing key leaked or was stolen by a hostile state, the bank could not tell genuine coins from forged coins until total deposits exceeded total issuances. Citing von Solms & Naccache (`1992`) and the 1996 National Research Council cryptography report, the authors also warned that fully anonymous remote cash invited kidnapping ransoms, blackmail, and tax evasion—favoring privacy paired with court-authorized fair blind key escrow (`EUROCRYPT '95`).

Real-world deployments proved the flip side of the same coin: centralized issuers always have a single corporate or legal choke point. `DigiCash Inc.` filed Chapter 11 bankruptcy in September 1998. `e-gold Ltd.` and its directors pleaded guilty to unlicensed money transmission in July 2008 (`D.D.C. No. 1:07-cr-00109`). And `Liberty Reserve S.A.` was dismantled in May 2013 through an S.D.N.Y. indictment (`No. 1:13-cr-00368`, alleging `$6B+` in illicit volume) and a FinCEN USA PATRIOT Act Section 311 finding (`31 CFR 1010.659`).

Every centralized digital-cash system either ran out of money, got compromised at the key layer, or was shut down by a single court order. That was the exact problem sitting on the table in the autumn of 2008.

---

## 2. Forty-Six Days After Lehman: Bitcoin, the 184-Billion-Coin Bug & The Open-Source Stack (2008–2016)

On September 15, 2008, Lehman Brothers Holdings Inc. filed for Chapter 11 bankruptcy (`Bankr. S.D.N.Y. No. 08-13555`). Forty-six days later, on October 31, 2008, [Satoshi Nakamoto](https://jimkrider.github.io/into-the-crypt/#person-satoshi-nakamoto) posted [*Bitcoin: A Peer-to-Peer Electronic Cash System*](https://bitcoin.org/bitcoin.pdf) to the Cryptography Mailing List.

Bitcoin did not invent its components from scratch; it solved the coordination problem between them. Five of the whitepaper's eight citations point directly back to the 1990s literature: Wei Dai (`b-money`, footnote 1), Haber and Stornetta (footnotes 2–4), and Adam Back (`Hashcash`, footnote 6), alongside Ralph Merkle (`1980`, footnote 5), William Feller (`1957`, footnote 7), and Massias, Serret-Avila & Quisquater (`1999`, footnote 8). Instead of a bank blind-signing coins with a secret key, Bitcoin replaced the mint with a public ledger of unspent transaction outputs ([UTXOs](https://jimkrider.github.io/into-the-crypt/#term-utxo-unspent-transaction-output)), SHA-256 Proof-of-Work blocks targeted every `10` minutes, automatic difficulty adjustments, and a hard supply cap of `21,000,000 BTC`.

On January 3, 2009, Nakamoto mined `Block 0` (the Genesis Block), hardcoding that morning's London *Times* headline (*"The Times 03/Jan/2009 Chancellor on brink of second bailout for banks"*) into the unspendable `50 BTC` coinbase parameter. `Bitcoin v0.1` launched publicly on January 8, 2009. Four days later, on January 12, 2009 (`Block 170`), Nakamoto sent `10 BTC` to Hal Finney in the first peer-to-peer transaction—followed on May 22, 2010 by the first commercial goods settlement (`10,000 BTC` for two pizzas, `~$41` at the time).

Two early technical crises defined how Bitcoin handles both emergency bugs and throughput ceilings:

- **The `184.467 Billion BTC` Value-Overflow Exploit (`Aug. 15, 2010`):** In `Block 74,638`, an attacker exploited an integer-overflow bug (`CVE-2010-5139`) to create `184,467,440,737.09551616 BTC` in a single transaction—nearly nine thousand times the protocol's `21,000,000 BTC` cap. Core developers shipped patched release `Bitcoin 0.3.10` within hours, and node operators and miners coordinated a **`53`-block chain reorganization** to orphan the invalid block and restore the supply schedule.
- **The Layer-1 Scaling Math (`Jan. 14, 2016`):** In [*The Bitcoin Lightning Network: Scalable Off-Chain Instant Payments*](https://jimkrider.github.io/into-the-crypt/#term-lightning-network) (`DRAFT v0.5.9.2`), [Joseph Poon and Thaddeus Dryja](https://jimkrider.github.io/into-the-crypt/#person-joseph-poon-thaddeus-dryja) laid out why Bitcoin Layer 1 could never directly clear global retail payments. Matching Visa's 2013 holiday peak (`47,000` transactions per second versus Bitcoin's `< 7` tps under `1 MB` blocks) on-chain would require `~8 GB` blocks and more than `400 TB` of ledger growth per year—pricing ordinary users out of running full nodes. Their solution moved high-frequency transfers into 2-of-2 multisig bidirectional payment channels enforced by Revocable Sequence Maturity Contracts (`RSMCs`) and Hashed Timelock Contracts (`HTLCs`), broadcasting only channel opens, closes, or disputes back to Layer 1.

### The GitHub Reality Check: `37.1x` Infrastructure vs. Meme Coins

Because this entire Schedule K investigation started back in August with meme coins, one of the first things I checked in public GitHub telemetry was whether open-source developer effort actually mirrored the speculative noise on social media.

It does not. Across `14` annual repository creation cohorts from `2013` through `2026`, GitHub records **`191,688` crypto infrastructure repositories** (L1 consensus clients, Layer-2 rollups, custody/MPC rails, wallets, and security verifiers) against **`5,167` meme-coin repositories**—a lifetime engineering ratio of **`37.1x`**:

![GitHub Annual Repository Census (2013–2026): Infrastructure vs. Meme Coins](https://jimkrider.github.io/assets/img/into-the-crypt-1a-github-repos.svg)

Even when meme-coin repository creation surged to `657` in 2024, `1,653` in 2025, and `2,652` in 2026, new infrastructure builds accelerated alongside it—hitting `25,671` in 2025 (`15.53x`) and a record `30,208` in 2026 (`11.39x`). Underneath those totals sits a core stack of `42` flagship repositories (`486,602` combined GitHub stars and `184,356` forks) that now power institutional ETP custody, Layer-2 settlement, and static smart-contract auditing:

| Created | Flagship Repository | Language | Verified Stars | Infrastructure Role |
| :--- | :--- | :--- | ---: | :--- |
| `2010-12-19` | `bitcoin/bitcoin` | C++ | `90,724` | Core Bitcoin reference node (`39,459` forks); foundational SHA-256 consensus software. |
| `2013-12-06` | `dogecoin/dogecoin` | C++ | `15,208` | Scrypt meme/payment ledger (`3,173` forks) merge-mined with Litecoin (`84.0M` cap). |
| `2013-12-26` | `ethereum/go-ethereum` | Go | `51,479` | Primary Ethereum execution client (`geth`, `22,105` forks) powering EVM & PoS finality. |
| `2015-08-17` | `argotorg/solidity` & `ethereum/EIPs` | C++ / Python | `25,778` | Smart-contract compiler (`25,778` stars) and EIP/ERC standards registry (`14,068` stars). |
| `2015-09-06` | `MetaMask/metamask-extension` | TypeScript | `13,270` | Non-custodial browser wallet connecting retail & institutional signers (`5,620` forks). |
| `2016-01-16` | `lightningnetwork/lnd` | Go | `8,217` | Production Lightning daemon implementing Poon-Dryja payment channels (`2,320` forks). |
| `2016-08-01` | `OpenZeppelin/openzeppelin-contracts` | Solidity | `27,362` | Audited `ERC-20`, `ERC-3643`, and `ERC-4626` smart-contract library (`12,414` forks). |
| `2018-02-14` | `solana-labs/solana` | Rust | `14,988` | High-throughput L1 client later succeeded by `anza-xyz/agave` (`2,000` stars). |
| `2021-09-08` | `foundry-rs/foundry` & `crytic/slither` | Rust / Python | `10,769` | Production smart-contract test suite (`10,769` stars) and static analyzer (`6,421` stars). |
| `2023-02-01` | `base/node` | Shell / Go | `68,267` | Leading Ethereum L2 node powering USDC settlement and `x402` machine payments. |

---

## 3. When Custody & Code Meet the Real World: Mt. Gox, Tether & Ethereum (2013–2017)

Bitcoin removed the central mint, which solved one problem and immediately exposed three others: ordinary users still needed exchanges to buy and sell coins, offshore traders needed a dollar-denominated balance that could move without bank wires, and developers wanted programmable contracts beyond Bitcoin's UTXO script. Between 2014 and 2016, the market built all three layers—and ran straight back into the custodial and governance risks the NSA had warned about in 1996.

### First Came the Exchange Blowup: Mt. Gox (`Feb. 2014`)

Because most people did not want to run a C++ node or manage raw private keys, trading concentrated rapidly on centralized exchanges—above all Tokyo's [Mt. Gox](https://jimkrider.github.io/into-the-crypt/#org-mt-gox), which handled the majority of global Bitcoin spot volume.

On February 24, 2014, Mt. Gox halted customer withdrawals. Four days later, on February 28, it filed for bankruptcy (`Tokyo District Court 2014 (Fu) No. 3830`) after disclosing **`850,000 BTC`** missing (`~$460M` at the time; `200,000 BTC` were later recovered and placed into its civil rehabilitation proceeding `2018 (Sa) No. 20`, which we track alongside the 2022 Chapter 11 estates in Part 1B).

Bitcoin's base ledger never missed a block. The failure was uninsured hot-wallet custody inside a centralized exchange—a live demonstration of the NSA's 1996 signing-key warning.

### Then Came the Offshore Dollar Workaround: Tether & CFTC `Docket No. 22-04` (`2014–2021`)

Mt. Gox's collapse made traditional banks even more reluctant to wire dollars in and out of crypto exchanges. Eight months later, in October 2014, [Tether Limited](https://jimkrider.github.io/into-the-crypt/#org-tether-usdt) (originally *Realcoin*, authored by Brock Pierce, Reeve Collins, and Craig Sellars) offered a workaround: *Tether: Fiat Currencies on the Bitcoin Blockchain*, launched on Bitcoin's Omni Layer with a promise of tokens backed 1-to-1 by audited fiat reserves.

Traders adopted `USDt` rapidly as the dollar rail between offshore venues, but the reserve promise did not hold up under regulatory scrutiny. On October 15, 2021, the CFTC issued its administrative settlement order in *In re Tether Holdings Limited* (`CFTC Docket No. 22-04`), imposing a **`$41.0M` civil monetary penalty** ([Read Full Reference Dossier](https://jimkrider.github.io/into-the-crypt/reference/cftc-tether-docket-22-04/)). The order documented what actually sat behind `USDt` during its formative growth phase:

- **`27.6%` Reserve Coverage (`218` of `791` Days):** Across the `26`-month sample period from September 2, 2016 through November 1, 2018 (`791` calendar days), Tether held sufficient fiat reserves in its own bank accounts to back circulating `USDt` tokens on only **`218` days**—leaving **`573` days** below circulating supply.
- **Bitfinex Commingling & Undisclosed Paper:** The CFTC order recorded large inter-company transfers with affiliated exchange Bitfinex—including **`$382,064,782`** transferred on September 15, 2017 and **`$625.0M`** transferred in November 2018—alongside undisclosed commercial-paper holdings and the absence of a completed financial-statement audit during the review window.

![Inside CFTC Docket No. 22-04: Tether's 791-Day Fiat Reserve Audit (Sept. 2, 2016 – Nov. 1, 2018)](https://jimkrider.github.io/assets/img/into-the-crypt-1a-tether-cftc-audit.svg)

That 2021 enforcement order is the direct historical bridge to Volume 4 of this series: it explains why Tether later shifted aggressively into short-dated U.S. Treasury bills (`$132.4B`), why Circle placed `$62.5B` inside BlackRock's SEC-registered `USDXX` money-market fund, and why Congress wrote 1:1 High-Quality Liquid Asset (`HQLA`) mandates into the 2025 `GENIUS Act`.

### Beyond Bitcoin Payments: Alternative Chains, Ethereum & *The DAO* (`2013–2016`)

While exchanges and stablecoins were trying to solve custody and dollar settlement around Bitcoin, developers were also pushing beyond Bitcoin's deliberately narrow script. Early alternative networks tested both monetary parameters and community distribution—from Litecoin's Scrypt proof-of-work (`84.0M LTC` cap) to [Dogecoin](https://jimkrider.github.io/into-the-crypt/#org-dogecoin-doge) (`Dec. 6, 2013`, `5.2B+` annual issuance), which adopted auxiliary Proof-of-Work merge-mining with Litecoin and proved early that internet culture alone could sustain real hash power and market liquidity.

The structural leap came with general-purpose smart contracts. [Vitalik Buterin](https://jimkrider.github.io/into-the-crypt/#person-vitalik-buterin)'s *Ethereum Whitepaper* (`Jan. 2014`) and Dr. Gavin Wood's *Ethereum Yellow Paper* (`Apr. 2015`, formalizing the EVM state-transition function `Upsilon` and modified Merkle Patricia trie) launched a programmable execution layer (`72.0M ETH` genesis supply). On November 19, 2015, Fabian Vogelsteller and Buterin proposed `EIP-20` (`ERC-20`), the fungible token interface that standardized stablecoins, governance tokens, and DeFi liquidity—later extended by `ERC-3643` (`2021` T-REX permissioned real-world asset tokens), `ERC-4626` (`2021` tokenized yield vaults), and `EIP-4844` (`2022` proto-danksharding blob transactions for Layer-2 rollups).

Smart-contract composability produced its first major governance test almost immediately. On June 17, 2016, an attacker exploited a recursive reentrancy bug in *The DAO*, draining **`3.6M ETH`** (`~$60M` at the time). At `Block 1,920,000`, the majority of node operators executed a state-reversing hard fork to return the funds, permanently splitting [Ethereum (`ETH`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-eth) from Ethereum Classic (`ETC`) and proving that even "immutable" smart-contract platforms rely on social consensus when catastrophic code bugs hit.

---

## 4. China Pulls the Plug: `YinFa [2021] No. 237` and the 44-Day Hash-Rate Exodus (2013–2021)

For most of Bitcoin's first decade, the physical compute securing the network sat overwhelmingly inside mainland China, plugged into seasonal hydroelectric power in Sichuan and Yunnan and coal-fired baseload grids in Xinjiang and Inner Mongolia.

Beijing dismantled that dominance in three deliberate stages ([Read Full Reference Dossier](https://jimkrider.github.io/into-the-crypt/reference/china-yinfa-2021-237/)):

1. **Stage 1 — Banking Ring-Fence (`Dec. 5, 2013`):** The People's Bank of China issued `YinFa [2013] No. 289`, prohibiting commercial banks and payment institutions from pricing, clearing, or insuring Bitcoin.
2. **Stage 2 — ICO & Domestic Exchange Shutdown (`Sept. 4, 2017`):** Seven Chinese ministries banned Initial Coin Offerings (`ICOs`) and shut down domestic RMB-to-crypto exchanges, forcing trading onto offshore venues and stablecoin rails.
3. **Stage 3 — Provincial Power Cutoffs & 10-Agency Total Ban (`May–Sept. 2021`):** On May 21, 2021, China's State Council Financial Stability and Development Committee (`FSDC`) ordered provincial authorities to crack down on Bitcoin mining and trading. Four months later, on September 24, 2021, the People's Bank of China and nine ministries and judicial authorities (`CAC`, `SPC`, `SPP`, `MIIT`, `MPS`, `SAMR`, `CBIRC`, `CSRC`, and `SAFE`) issued [**Circular `YinFa [2021] No. 237`**](https://jimkrider.github.io/into-the-crypt/#law-china-pboc-notice-yinfa-2021-no-237), paired with the National Development and Reform Commission (`NDRC`) industrial mining elimination directive (`FaGaiYunXing [2021] No. 1283`). Every domestic crypto transaction, offshore exchange service offered online to mainland residents, and provincial mining power allocation became illegal.

### Zooming Into the 44-Day Shock (`Apr. – Nov. 2021`)

Looking at a five-year chart hides what actually happened on the ground during the summer of 2021. Zooming tightly into the **April 14 – November 8, 2021** window on a `0–180 EH/s` scale shows the exact physical mechanics of the shutoff and relocation:

![The 44-Day Shock: Bitcoin Hash Rate During China's 2021 Crackdown (Apr – Nov 2021)](https://jimkrider.github.io/assets/img/into-the-crypt-1a-china-hashrate.svg)

| Date | Authority & Event | BTC Spot Close | BTC `MVRV` | Network Hash Rate | Physical & Market Effect |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `2021-04-14` | Pre-Crackdown Bull High | `$62,869.50` | `3.38x` | `155.27 EH/s` | `$1,174.6B` market cap; `1,149,773` active addresses pre-FSDC order. |
| `2021-05-19` | State Council FSDC Order Window | `$37,642.52` | `1.89x` | `155.63 EH/s` | `-40.1%` price shock triggered immediate provincial miner shutoffs. |
| `2021-07-02` | Provincial Power Cutoff Trough | `$33,782.95` | `1.75x` | `89.18 EH/s` | **`-42.7%` (`-66.45 EH/s`) drop in 44 days** while ASICs were boxed and shipped. |
| `2021-09-24` | PBoC 10-Agency Total Ban (`YinFa 237`) | `$42,803.31` | `2.04x` | `139.77 EH/s` | **`+56.7%` rebound off July trough** as fleets came online in North America. |
| `2021-11-08` | 2021 Cycle All-Time High | `$67,541.76` | `2.85x` | `145.35 EH/s` | `$1,274.4B` market cap; post-China hash rate nearly back to pre-ban levels. |

Two details jump out from that seven-month tape:
- **The network absorbed a `-42.7%` compute shock without halting.** As Sichuan, Xinjiang, Inner Mongolia, and Yunnan cut power, Bitcoin's difficulty adjustment stepped down automatically, blocks continued clearing, and miners loaded container ships with ASIC hardware bound for [ERCOT](https://jimkrider.github.io/into-the-crypt/#org-ercot-pjm-miso-caiso-nyiso) in Texas, `PJM` in Pennsylvania and Ohio, Canada, and Central Asia. By the time Beijing published `YinFa [2021] No. 237` on September 24, `56.7%` of the lost hash rate was already back online outside China—and over the next five years that North American buildout scaled the global network past `1,052.23 EH/s` (`1.05 ZH/s` in November 2026).
- **Beijing banned domestic crypto without abandoning digital rails.** While `YinFa [2021] No. 237` criminalized retail trading and mining inside mainland China, Chinese state institutions participated in the Bank for International Settlements' wholesale central-bank settlement pilot ([Project mBridge](https://jimkrider.github.io/into-the-crypt/#org-bis-mbridge-project-agora)) alongside the Hong Kong Monetary Authority, which enacted its licensed stablecoin regime (`Hong Kong Stablecoins Ordinance, Cap. 656`) effective August 1, 2025.

---

## Reference Dossiers & What Comes Next in Part 1B

For the complete primary-source tables, statutory citations, and technical breakdowns behind this essay, read the three companion Reference Dossiers published alongside Part 1A:
- [NSA *How to Make a Mint* (1996) — Protocols 1–5 & Key-Compromise Audit](https://jimkrider.github.io/into-the-crypt/reference/nsa-1996-how-to-make-a-mint/)
- [CFTC *In re Tether Holdings* (`Docket No. 22-04`) — The `27.6%` Reserve Order](https://jimkrider.github.io/into-the-crypt/reference/cftc-tether-docket-22-04/)
- [China PBoC Circular `YinFa [2021] No. 237` — Three-Stage Ban & Hash-Rate Relocation](https://jimkrider.github.io/into-the-crypt/reference/china-yinfa-2021-237/)

China's 2021 exit moved Bitcoin's physical compute onto U.S. power grids—setting up the Texas and Pennsylvania energy-market battles we unpack in Volume 5. First, though, the industry had to survive its own 2022 balance-sheet blowup. Next Friday (**December 11, 2026**) in **Part 1B**, we walk through the eight Chapter 11 insolvency estates (`$75.57B` in claims), why `$0.00` in Bitcoin and Ethereum base-layer 51% losses sits right next to `$13.30B` in custody and bridge heists (`71.9%` tied to North Korea), and how `$389M` in 2025 Bitcoin ATM elder fraud pushed states like Minnesota to ban crypto kiosks outright.

Browse any term, person, protocol, or docket referenced above in the live [**Into the Crypt Master Index**](https://jimkrider.github.io/into-the-crypt/).
