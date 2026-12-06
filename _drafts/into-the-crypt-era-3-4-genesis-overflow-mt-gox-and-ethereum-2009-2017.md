---
layout: post
title: "Into the Crypt — Era III–IV (2009–2017): Genesis Block, 184B Overflow, Mt. Gox & Ethereum"
series_name: "Into the Crypt"
series_part: "Era III–IV (2009–2017)"
track: "schedule-k"
---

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


### Beyond Bitcoin Payments: Alternative Chains, Ethereum & *The DAO* (2013–2016)

While exchanges and stablecoins were trying to solve custody and dollar settlement around Bitcoin, developers were also pushing beyond Bitcoin's deliberately narrow script. Early alternative networks tested both monetary parameters and community distribution—from [Litecoin](https://jimkrider.github.io/into-the-crypt/#org-litecoin-ltc)'s Scrypt proof-of-work (`84.0M LTC` cap) to [Dogecoin](https://jimkrider.github.io/into-the-crypt/#org-dogecoin-doge) (Dec. 6, 2013, `5.2B+` annual issuance), which adopted auxiliary Proof-of-Work merge-mining with Litecoin and proved early that internet culture alone could sustain real hash power and market liquidity.

The structural leap came with general-purpose smart contracts. [Vitalik Buterin](https://jimkrider.github.io/into-the-crypt/#person-vitalik-buterin)'s *Ethereum Whitepaper* (Jan. 2014) and [Dr. Gavin Wood](https://jimkrider.github.io/into-the-crypt/#person-dr-gavin-wood)'s *Ethereum Yellow Paper* (Apr. 2015, formalizing the EVM state-transition function `Upsilon` and modified Merkle Patricia trie) launched a programmable execution layer (`72.0M ETH` genesis supply).

On November 19, 2015, [Fabian Vogelsteller](https://jimkrider.github.io/into-the-crypt/#person-fabian-vogelsteller) and Buterin proposed `EIP-20` ([ERC-20](https://jimkrider.github.io/into-the-crypt/#term-erc-20-eip-20)), the fungible token interface that standardized stablecoins, governance tokens, and DeFi liquidity. That standard later branched into `ERC-3643` (2021 T-REX permissioned real-world asset tokens), `ERC-4626` (2021 tokenized yield vaults), and `EIP-4844` (2022 proto-danksharding blob transactions for Layer-2 rollups).

Smart-contract composability produced its first major governance test almost immediately. On June 17, 2016, an attacker exploited a recursive reentrancy bug in *The DAO*, draining **`3.6M ETH`** (~$60M at the time). At `Block 1,920,000`, the majority of node operators executed a state-reversing hard fork to return the funds, permanently splitting [Ethereum (`ETH`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-eth) from [Ethereum Classic (`ETC`)](https://jimkrider.github.io/into-the-crypt/#org-ethereum-classic-etc) and proving that even "immutable" smart-contract platforms rely on social consensus when catastrophic code bugs hit.

