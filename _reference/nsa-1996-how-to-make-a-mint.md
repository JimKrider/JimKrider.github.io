---
layout: reference
title: "NSA (1996): How to Make a Mint — The Cryptography of Anonymous Electronic Cash"
subtitle: "A primary-source technical breakdown of Law, Sabett, and Solinas's 1996 NSA cryptanalysis of blind-signature digital cash, double-spend unmasking, hardware observers, and key-escrow failure modes."
defined_term: "How to Make a Mint: The Cryptography of Anonymous Electronic Cash (NSA, 1996)"
permalink: /into-the-crypt/reference/nsa-1996-how-to-make-a-mint/
description: "Primary-source reference dossier on the 1996 NSA study How to Make a Mint (46 Am. U. L. Rev. 1131–1162) by Laurie Law, Susan Sabett, and Jerry Solinas, covering Protocols 1–5, double-spend algebra, transferability bloat, binary-tree divisibility, hardware observers, key compromise, and fair blind escrow."
citation: "Laurie Law, Susan Sabett & Jerry Solinas, How to Make a Mint: The Cryptography of Anonymous Electronic Cash, National Security Agency Office of Information Security Research and Technology (June 18, 1996), reprinted in 46 Am. U. L. Rev. 1131–1162 (1997)"
effective_date: "June 18, 1996 (NSA release); 1997 (American University Law Review)"
authority: "National Security Agency (NSA), Office of Information Security Research and Technology"
copyright_status: "Public Domain — U.S. federal government work authored by NSA employees in their official capacity (17 U.S.C. § 105)"
series_parts: "Into the Crypt — Part 1 (1982–2008)"
date: 2026-12-04 17:30:00 -0500
last_modified_at: 2026-12-06
---

On June 18, 1996 — more than twelve years before Satoshi Nakamoto posted the Bitcoin whitepaper to the Cryptography Mailing List — three researchers inside the National Security Agency's Office of Information Security Research and Technology released an unclassified 32-page cryptanalysis of anonymous electronic cash. Written by Laurie Law, Susan Sabett, and Jerry Solinas and reprinted the next year in *The American University Law Review* (`Vol. 46:1131–1162`), *How to Make a Mint: The Cryptography of Anonymous Electronic Cash* is a methodical engineering audit of six academic digital-cash architectures published between 1982 and 1995: `Chaum-Fiat-Naor`, `Brands`, `Ferguson`, `Okamoto-Ohta`, `Eng-Okamoto`, and `Stadler-Piveteau-Camenisch`.

Reading Law, Sabett, and Solinas directly shows that by 1996 cryptographers had already solved how to mint mathematically untraceable digital bills, and the NSA had already mapped every bottleneck that kept bank-issued blind-signature cash from scaling.

## 1. Privacy Versus Untraceable Anonymity

The paper opens with a distinction that still governs every stablecoin and central bank digital currency debate: **transaction privacy** (encrypting payment traffic so third-party eavesdroppers cannot read account details) versus **untraceable anonymity** (stripping the issuing bank and law enforcement of any mathematical ability to link a withdrawn coin to its subsequent merchant deposit).

Under David Chaum's 1982 blind-signature scheme (`CRYPTO '82`, using blind RSA `r^v M mod N`), a customer generates a random coin serial number, blinds it, and sends it to the issuing bank. The bank debits the account, signs the blinded string with its denomination private key, and returns it. Once unblinded, the coin carries a valid bank signature, yet the bank has never seen the serial number and cannot link withdrawal to deposit. Law, Sabett, and Solinas organized the literature into five progressive designs — **Protocols 1 through 5** (`46 Am. U. L. Rev. 1139–1143`) — moving from online-cleared blind coins to offline-verifiable schemes.

| NSA Study Section & Citation | Cryptographic Mechanism Audited | Mathematical / Hardware Parameter | Operational or Policy Risk Identified |
| :--- | :--- | :--- | :--- |
| Protocols 1–5 (`pp. 1139–1143`) | On-line vs. off-line blind-signature coins | Fixed denomination per bank secret key | Prevents blind-signing arbitrage; separate signing keys required for $10 vs. $50 coins. |
| Challenge-Response ID (`pp. 1143–1149`) | Cut-and-choose (2K) vs. `y = mx + b (mod q)` | Single spend leaks 1 point; double leaks slope `m` | Second spend lets bank solve `m ≡ (y0 - y1) / (x0 - x1) (mod q)` to unmask double-spenders. |
| Transferability (`Chaum-Pedersen 1992`, `p. 1150`) | Offline peer-to-peer coin forwarding | Every hop appends bit payload to coin | Coin grows with every hop, bounding max transfers and delaying forgery detection until deposit. |
| Binary-Tree Divisibility (1991–1995, `pp. 1151–1154`) | `$w = 2^l` binary tree (`O(log N)` memory) | Spend node disables ancestors & descendants | Prevents spending > root value `$w`, yet purchases from one root coin remain linkable. |
| Hardware Wallet Observers (`CRYPTO '92`, `pp. 1155–1157`) | User outer module + tamper-resistant observer chip | Secret key split via modular sum of two shares | Only hardware stops real-time offline double-spending; observer cannot leak spender identity. |
| Bank Key Compromise (`pp. 1157–1158`) | Hacked, leaked, or rogue-state signing key | Deposited value exceeding issued value triggers alert | Bank cannot distinguish genuine from forged blind coins; key rotation shrinks anonymity set. |
| Fair Blind Key Escrow (`EUROCRYPT '95`, `pp. 1158–1162`) | Escrow-encrypted withdrawal & deposit tags | Forward vs. backward court-ordered tracing | Warned of extortion, tax evasion & "information warfare"; favored privacy without anonymity. |

## 2. Denomination Keys and Double-Spend Unmasking

Because the issuing bank signs coins blindly, it cannot inspect a coin's face value inside the blinded payload. In Protocols 1–5, the bank enforces value by maintaining a **separate signing key for each fixed denomination** ($10 vs. $50), preventing blind-signing arbitrage at the cost of rigid coin management.

In an **online** system (such as DigiCash's `eCash` pilot at Mark Twain Bank in St. Louis, 1995–1998), merchants query the bank's spent-coin database at checkout. In an **offline** system, merchants accept coins without calling the bank, requiring post-hoc double-spend unmasking (`pp. 1143–1149`):

- **Cut-and-choose (`Chaum-Fiat-Naor`, `CRYPTO '88`):** Each coin carries `K` pairs of encrypted identity shares (2K numbers). A merchant challenge forces the payer to reveal one half of each pair; double-spending against two distinct challenges exposes both halves of at least one pair and reveals the cheater's identity, but 2K terms bloat every coin.
- **Two points on a line (`Brands`, `CRYPTO '93`; `Ferguson`, `EUROCRYPT '93`):** Brands (Schnorr/elliptic-curve) and Ferguson (randomized RSA) encoded payer identity as the slope `m` in `y = mx + b (mod q)`. One honest spend answers challenge `x0` with a single point `(x0, y0)`, preserving anonymity. A second spend answers `x1` with `(x1, y1)`, giving the bank two points on the line to solve `m ≡ (y0 - y1) / (x0 - x1) (mod q)` directly without cut-and-choose bloat.

## 3. Transferability Bloat, Binary-Tree Divisibility, and Hardware Observers

Even with compact double-spend algebra, the NSA authors documented three hard protocol constraints:

1. **Transferability Bloat (`Chaum-Pedersen 1992`, `p. 1150`):** Every offline peer-to-peer hop appends fresh proof bits to the coin, making it grow with every transfer, capping circulation hops, and delaying forgery detection until deposit.
2. **Binary-Tree Divisibility (`Okamoto-Ohta` / `Eng-Okamoto`, 1991–1995, `pp. 1151–1154`):** Structuring a root coin of value `$w = 2^l` as a binary tree requires `O(log N)` storage and disables all ancestors and descendants of any spent node so total spend never exceeds `$w`, but separate purchases from one root coin remain cryptographically linkable.
3. **Hardware Wallet Observers (`CRYPTO '92`, `pp. 1155–1157`):** Catching a double-spender after the fact fails against stolen identities. Preventing real-time offline double-spending requires splitting the coin's secret key as a modular sum of two shares across a user's outer module and a bank-issued, tamper-resistant **observer chip** that blocks double-spends without leaking payer identity.

## 4. Bank Key Compromise and Fair Blind Key Escrow

On key management (`pp. 1157–1158`), **bank signing-key compromise** is catastrophic: a stolen or rogue-state denomination private key allows undetectable forgery because the bank cannot distinguish genuine from forged blind coins until aggregate deposits exceed aggregate issuances, and rotating keys shrinks the remaining anonymity set.

Citing von Solms and Naccache (1992) and the 1996 National Research Council cryptography report (`pp. 1158–1162`), Law, Sabett, and Solinas warned that untraceable remote electronic cash invites money laundering, tax evasion, kidnapping ransom, blackmail, extortion, and `"information warfare"`. They evaluated **fair blind key escrow (`Stadler-Piveteau-Camenisch`, `EUROCRYPT '95`)** — encrypting withdrawal and deposit tags for court-ordered forward or backward tracing — and concluded that payment networks should protect consumer **privacy** without granting **untraceable anonymity**.

## 5. Why It Matters in *Into the Crypt* Part 1

In [Into the Crypt — Part 1 (1982–2008)](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/), *How to Make a Mint* explains why Satoshi Nakamoto's October 31, 2008 Bitcoin design abandoned blind-signature banks altogether. By replacing secret denomination keys with a public, hash-chained `UTXO` ledger ordered by `SHA-256` Proof-of-Work, Bitcoin eliminated bank key compromise, transferability bloat, binary-tree linkability, and hardware observer chips in one move — trading untraceable anonymity for **pseudonymous public verification**. That public transaction graph is why law enforcement later traced 11 major sovereign forfeitures, from Silk Road (2013–2021) to the 127,271 BTC Prince Holding Group action (2025), without any blind-signature escrow key.

*Public-domain note: As a work prepared by officers or employees of the United States Government (National Security Agency) as part of their official duties, the June 18, 1996 NSA text is in the public domain under `17 U.S.C. § 105`.*
