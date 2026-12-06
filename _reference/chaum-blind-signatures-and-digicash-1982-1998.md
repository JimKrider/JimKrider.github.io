---
layout: reference
title: "Blind Signatures, Slope Unmasking & The Chapter 11 of DigiCash (1982–1998)"
subtitle: "A primary-source technical and commercial breakdown of David Chaum's blind-signature e-cash, Brands and Ferguson's double-spend algebra, Okamoto's divisible trees, Mark Twain Bank's live dollar pilot, and DigiCash's 1998 bankruptcy."
defined_term: "Chaum Blind Signatures & DigiCash (1982–1998)"
permalink: /into-the-crypt/reference/chaum-blind-signatures-and-digicash-1982-1998/
description: "Primary-source dossier covering David Chaum's CRYPTO '82 blind signatures, U.S. Patent 4,759,063 (1983/1988), Chaum-Fiat-Naor (1988), Brands and Ferguson (1993) slope unmasking, Okamoto-Ohta divisibility, Mark Twain Bank's eCash pilot (1995–1998), and In re DigiCash Inc. (Bankr. E.D. Mo. 98-53489)."
citation: "David Chaum, CRYPTO '82 (1982); CACM 28(10):1030–1044 (Oct. 1985); U.S. Patent 4,759,063 (filed Aug. 22, 1983, granted July 19, 1988); In re DigiCash, Inc., Bankr. E.D. Mo. Case No. 98-53489 (Nov. 4, 1998)"
effective_date: "1982 (CRYPTO '82) through November 4, 1998 (Chapter 11 petition)"
authority: "Academic Cryptology Literature / U.S. Patent & Trademark Office / U.S. Bankruptcy Court (E.D. Mo.)"
copyright_status: "Academic papers cited for primary-source analysis; U.S. Patent 4,759,063 and federal bankruptcy docket records are public record"
series_parts: "Into the Crypt — Part 1 (1982–2008)"
date: 2026-12-06 12:00:00 -0500
last_modified_at: 2026-12-06
---

Sixteen years before Satoshi Nakamoto proposed a peer-to-peer ledger without an issuing bank, computer scientist David Chaum tried to build digital bearer cash *inside* the banking system. Between 1982 and 1998, Chaum and a generation of cryptographers solved almost every mathematical problem of untraceable electronic payments—blind issuance, offline double-spend detection, divisible change, and hardware observers—and deployed live U.S. dollar `eCash` accounts through Mark Twain Bank in St. Louis.

Yet on November 4, 1998, DigiCash, Inc. filed for Chapter 11 bankruptcy protection (`Bankr. E.D. Mo. Case No. 98-53489`). Tracing the primary papers, patent filings, and trial records shows why brilliant cryptography was not enough when every coin still depended on a single issuing bank's private key and merchant-acquiring network.

## 1. The Blind-Signature Core (`1982–1988`)

In *Blind Signatures for Untraceable Payments* (`CRYPTO '82`) and *Security Without Identification: Transaction Systems to Make Big Brother Obsolete* (*Communications of the ACM*, Oct. 1985, `Vol. 28, No. 10`), Chaum framed a simple design conflict: electronic networks were turning every retail purchase into a permanent identity record, whereas physical cash let a payer settle without telling the bank *where* or *with whom* the bill was spent.

Chaum's mathematical trick—patented in `U.S. Patent No. 4,759,063` (*Blind Signature Systems*, filed **August 22, 1983**, `Appl. No. 524,896`, granted **July 19, 1988**)—works like signing a piece of carbon-lined paper sealed inside an envelope:

1. **Client Blinding:** A customer generates a random coin serial number `M`, chooses a secret random blinding factor `r`, and computes `M' = r^v * M (mod N)` using the bank's public RSA exponent `v` and modulus `N`.
2. **Blind Signing:** The bank debits the customer's checking account and raises `M'` to its private denomination key `d`, returning `S' = (M')^d ≡ r * M^d (mod N)`. The bank never sees `M`.
3. **Unblinding & Deposit:** The customer divides out `r` modulo `N`, yielding a clean bank-signed bearer coin `S = M^d (mod N)`. When a merchant later deposits `(M, S)` at the bank, the bank verifies `S^v ≡ M (mod N)` and checks that `M` has not been deposited before, crediting the merchant without ever knowing which customer withdrew `M`.

| Primary Source & Date | Core Technical Contribution | Operational Requirement or Bottleneck | Historical / Legal Outcome |
| :--- | :--- | :--- | :--- |
| Chaum (`CRYPTO '82`, `1982`) & `US 4,759,063` (`1983`/`1988`) | Blind RSA signatures (`r^v M mod N`) for untraceable bearer coins | Required **online** spent-serial verification at checkout to stop double-spending | Patented July 19, 1988; core mechanism behind DigiCash's `ecash` software |
| Chaum, Fiat & Naor (`CRYPTO '88`, `1988`) | **Offline** double-spend detection via `2K` cut-and-choose identity shares | Every coin carried `2K` blinded terms, creating heavy storage and bandwidth bloat | Proved offline e-cash was possible without real-time bank clearing |
| Okamoto & Ohta (`1991`), Eng & Okamoto (`1994`), Okamoto (`1995`) | Binary-tree divisible coins (`w = 2^l`, `O(log N)` storage) | Spending a node disabled ancestors/descendants; coins from one root remained linkable | Solved exact change without visiting the mint for every denomination |
| Chaum & Pedersen (`CRYPTO '92`, `1992`) | Hardware wallet **observer chips** & transferable offline cash | Transferable coins grew with every hop; real-time prevention needed tamper-resistant chips | Highlighted the hardware vs. software trust boundary in digital cash |
| Brands (`CRYPTO '93`) & Ferguson (`EUROCRYPT '93`) | Single-term **slope recovery** (`y = mx + b mod q`) for offline e-cash | Eliminated `2K` cut-and-choose bloat; double-spending leaked identity slope `m` | Audited as Protocols 2–4 in the 1996 NSA *How to Make a Mint* paper |

## 2. Solving Offline Double-Spending: Cut-and-Choose vs. Slope Unmasking

Chaum's 1982 online protocol forced every merchant to call the bank's database before handing over goods. In `1988`, Chaum, Amos Fiat, and Moni Naor (`CRYPTO '88`) removed the real-time bank check by embedding the withdrawer's identity inside `K` pairs of blinded challenge strings (`2K` numbers). At checkout, the merchant picked a random challenge bit for each pair, forcing the payer to open half of each pair. An honest payer revealed nothing; a double-spender faced a second merchant's different challenge, exposing both halves of at least one pair and revealing their identity when both transcripts reached the bank.

In `1993`, Stefan Brands (`CRYPTO '93`, using Schnorr / discrete-log representations) and Niels Ferguson (`EUROCRYPT '93`, using randomized RSA) replaced that `2K` bloat with linear algebra over a prime-order group `q`. The customer's identity was encoded as the slope `m` of a line `y = mx + b (mod q)`:

- **Single Spend (Anonymous):** A merchant sends one random challenge `x0`. The payer returns `y0 = m*x0 + b (mod q)`. One point `(x0, y0)` on a line leaves infinitely many possible slopes, so the payer stays anonymous.
- **Double Spend (Unmasked):** Spending the same coin at a second merchant draws a second challenge `x1 != x0` and produces `(x1, y1)`. When both merchants deposit the transcripts, the bank holds two points on the same line and solves `m ≡ (y0 - y1) / (x0 - x1) (mod q)` directly, recovering the double-spender's identity.

Brands's formulation also integrated Chaum and Torben Pedersen's `1992` **wallet with observers** (`CRYPTO '92`): splitting the secret key across the user's device and a bank-issued tamper-resistant smart-card observer chip so double-spends could be blocked *in real time* offline rather than merely punished after the fact.

## 3. DigiCash, Mark Twain Bank & The 1998 Chapter 11 Petition

Chaum founded **DigiCash B.V.** in Amsterdam in `1989` to commercialize blind-signature `ecash`. In October `1994`, DigiCash executed the first World Wide Web `ecash` payment trial using "cyberbucks." One year later, in October `1995`, **Mark Twain Bank** of St. Louis, Missouri launched the first live U.S. dollar `ecash` accounts.

In the Mark Twain Bank architecture, DigiCash chose the **online** variant of Chaum's 1982 protocol rather than offline smart-card observers:

- **One-Sided Anonymity:** Customers downloaded `ecash` client software, funded an account at Mark Twain Bank, withdrew blinded digital coins onto their PCs, and spent them at participating online merchants. Payers were untraceable to the bank, while merchants had to maintain accounts to clear coins online and prevent double-spending.
- **Key Management & Distribution Bottlenecks:** Because every coin denomination required its own RSA signing key at the issuing bank, and because banks were reluctant to issue non-interoperable cryptographic liabilities to non-customers, merchant and bank adoption remained tiny—never reaching more than a handful of banks (including Mark Twain Bank, Deutsche Bank, Credit Suisse, and Advance Bank in Australia) and small specialty merchants.
- **Chapter 11 Filing (`1998`):** Mercantile Bancorporation acquired Mark Twain Bank in `1997` and wound down the `ecash` pilot in `1998`. On **November 4, 1998**, DigiCash, Inc. filed for Chapter 11 bankruptcy in the U.S. Bankruptcy Court for the Eastern District of Missouri (`Case No. 98-53489`), with its patents and remaining assets acquired by eCash Technologies in `1999`.

## 4. Why DigiCash Still Matters

DigiCash proved two lasting lessons documented in [*Into the Crypt — Part 1*](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/). First, consumer payment privacy works mathematically—Chaum's blind signatures remain the foundation of modern privacy-preserving credentials and zero-knowledge token designs. Second, a digital currency tied to a single bank's private RSA signing key inherits every institutional constraint of correspondent banking: denomination key rotation, merchant onboarding friction, regulatory compliance, and single-entity insolvency risk.
