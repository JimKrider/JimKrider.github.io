---
layout: reference
title: "Stored-Value Cards, Bank Pilots & The First Federal E-Money Rulebook (1994–1999)"
subtitle: "How Mondex, CyberCash, Congress, the Federal Reserve, the FDIC, the OCC, and FinCEN drew the first U.S. regulatory perimeter around electronic money—ten years before Bitcoin."
defined_term: "Federal E-Money Rulebook (1994–1999)"
permalink: /into-the-crypt/reference/federal-emoney-rulebook-1995-1999/
description: "Primary-source dossier on Mondex (1994), Citibank US Patent 5,453,601 (1995), CyberCash RFC 1898 (1996), House Banking Hearing Serial No. 104-42 (1995), Fed Reg E 61 FR 19696 (1996), FDIC General Counsel's Opinion No. 8 (61 FR 40490), BIS CPSS (1996), OCC CA #267 (1998), and FinCEN MSB Final Rule 64 FR 45438 (1999)."
citation: "61 FR 19696 (May 2, 1996); 61 FR 40490 (Aug. 2, 1996); House Banking Serial No. 104-42 (Oct. 11, 1995); OCC CA #267 (Jan. 12, 1998); 64 FR 45438 (Aug. 20, 1999)"
effective_date: "1994 through August 20, 1999 (FinCEN MSB Final Rule)"
authority: "U.S. Congress / Federal Reserve Board / FDIC / OCC / U.S. Treasury / FinCEN / BIS CPSS"
copyright_status: "Public Domain — U.S. federal agency rulemakings, congressional hearings, and OCC interpretive letters (17 U.S.C. § 105); BIS & patent records cited for primary-source analysis"
series_parts: "Into the Crypt — Part 1 (1982–2008)"
date: 2026-12-06 12:00:00 -0500
last_modified_at: 2026-12-06
---

Long before federal agencies debated stablecoins or spot crypto exchange-traded products, U.S. banking and anti-money-laundering regulators spent `1995–1999` writing a complete legal taxonomy for digital cash. Triggered by smart-card stored-value pilots (`Mondex`, `Visa Cash`) and early internet payment protocols (`DigiCash`, `CyberCash`), Congress, the Federal Reserve, the Federal Deposit Insurance Corporation (`FDIC`), the Office of the Comptroller of the Currency (`OCC`), the Bank for International Settlements (`BIS`), and the Financial Crimes Enforcement Network (`FinCEN`) published the exact rules that later governed digital-gold issuers and crypto exchanges.

## 1. Commercial Stored-Value & Network Pilots (`1994–1996`)

While academic cryptographers focused on blind-signature software, major commercial banks tested hardware smart cards and server-mediated internet wallets:

- **Mondex Smart-Card Purse (`1994`):** Developed by Tim Jones and Graham Higgins at National Westminster Bank (`NatWest`) and Midland Bank and piloted in Swindon, UK starting in `1994`, Mondex stored electronic value directly inside a tamper-resistant smart-card microchip. Cardholders could transfer funds chip-to-chip without contacting a central clearinghouse—functioning like physical bearer coins, with an audit trail capped at the last ten transactions per card.
- **Citibank Electronic-Monetary System (`U.S. Patent 5,453,601`, `1995`):** Filed by Sholom S. Rosen on behalf of Citibank, N.A. (`Nov. 15, 1991`) and granted **September 26, 1995**, `U.S. Patent 5,453,601` designed an interoperable electronic-monetary network using cryptographic circulation modules and central-bank-style settlement controls for bank-issued digital notes.
- **CyberCash (`RFC 1898`, `Feb. 1996`):** Documented by Donald E. Eastlake III, Brian Boesch, Steve Crocker, and Magdalena Yesil in Internet Engineering Task Force (`IETF`) `RFC 1898`, CyberCash provided an encrypted client-server protocol linking consumer PC wallets to merchant servers and conventional credit-card / Automated Clearing House (`ACH`) rails.

## 2. The 1995–1999 Federal Rulebook: Reg E, Deposit Insurance & MSBs

On **October 11, 1995**, the U.S. House Committee on Banking and Financial Services convened *The Future of Money* (`104th Congress, Serial No. 104-42`), bringing Federal Reserve, Treasury, and industry witnesses together to ask whether private stored-value cards and internet cash threatened seigniorage, consumer protections, or Bank Secrecy Act (`BSA`) visibility. Within four years, federal agencies issued five foundational primary documents:

| Date | Agency & Citation | Core Legal Classification or Determination | Long-Term Impact on Digital Assets |
| :--- | :--- | :--- | :--- |
| **May 2, 1996** | Federal Reserve Board (`61 FR 19696`, Docket `R-0919`) | Proposed Regulation E tiers: `off-line unaccountable`, `off-line accountable`, `on-line accountable`, and `$100` de minimis exemption | Created the legal distinction between **unhosted bearer balances** and **account-based intermediary liabilities** |
| **Aug. 2, 1996** | FDIC General Counsel's Opinion No. 8 (`61 FR 40490`) | Stored-value balances in non-bank or unallocated pooled accounts are **not** insured deposits under `12 U.S.C. § 1813(l)` | Established that pooled e-money reserves lack pass-through FDIC insurance unless structured as segregated customer accounts |
| **Aug.–Sept. 1996** | BIS CPSS (*Security of Electronic Money*) & U.S. Treasury Conference (`Sept. 19, 1996`) | Audited cryptographic/hardware tamper resistance, velocity caps, and central-bank reserve tracking | Framed global AML/BSA expectations for offline vs. online electronic money |
| **Jan. 12, 1998** | OCC Conditional Approval `#267` (`App. 97-WO-08-0006`) | Authorized Zions First National Bank to establish a digital-signature certification authority (`CA`) subsidiary under `12 U.S.C. § 24(Seventh)` | Placed public-key cryptographic identity verification inside the "business of banking" |
| **Aug. 20, 1999** | FinCEN MSB Final Rule (`64 FR 45438`, `31 CFR 103.11`) | Defined **Money Services Businesses (`MSBs`)** and required federal registration, BSA reporting, and AML controls (`effective Sept. 20, 1999`) | Created the exact registration regime later enforced against `e-gold`, `Liberty Reserve`, and crypto exchanges |

## 3. Why `61 FR 19696`, `61 FR 40490` & `64 FR 45438` Still Govern

Two structural lines drawn in `1996–1999` never disappeared:

1. **Uninsured Bearer Risk (`FDIC Op. No. 8`):** In `61 FR 40490`, the FDIC divided stored-value systems into four legal buckets—`Bank Primary–Customer Account`, `Bank Primary–Reserve`, `Bank Secondary–Advance`, and `Bank Secondary–Pre-Acquisition`—and concluded that most pooled stored-value obligations were commercial liabilities of the issuer rather than FDIC-insured deposits. Two decades later, that exact distinction re-emerged in stablecoin reserve disclosures and bank-failure contagion.
2. **The `MSB` Perimeter (`64 FR 45438`):** By codifying federal registration for money transmitters (`31 CFR 103.11`, later recodified at `31 CFR 1010.100(ff)`), FinCEN ensured that any centralized issuer or exchanger moving convertible value for customers fell under federal BSA supervision—a legal tripwire Congress reinforced in `2001` via Section 373 of the USA PATRIOT Act.

For the full narrative context connecting these bank pilots and agency rules to early cryptographic cash and Bitcoin's 2008 launch, return to [*Into the Crypt — Part 1*](https://jimkrider.github.io/2026/12/04/into-the-crypt-part-1a-origins-and-china-hash-rate-exodus/).
