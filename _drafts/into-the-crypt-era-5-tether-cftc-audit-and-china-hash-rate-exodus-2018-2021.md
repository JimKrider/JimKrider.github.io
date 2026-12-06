---
layout: post
title: "Into the Crypt — Era V (2018–2021): Tether CFTC Audit & The 44-Day China Hash-Rate Exodus"
series_name: "Into the Crypt"
series_part: "Era V (2018–2021)"
track: "schedule-k"
---

### Then Came the Offshore Dollar Workaround: Tether & CFTC Docket No. 22-04 (2014–2021)

Mt. Gox's collapse made traditional banks even more reluctant to wire dollars in and out of crypto exchanges. Eight months later, in October 2014, [Tether Limited](https://jimkrider.github.io/into-the-crypt/#org-tether-usdt) (originally launched as *Realcoin* by co-founders [Brock Pierce, Reeve Collins, and Craig Sellars](https://jimkrider.github.io/into-the-crypt/#person-brock-pierce-reeve-collins-craig-sellars)) offered a workaround on Bitcoin's Omni Layer—detailed in its whitepaper *Tether: Fiat Currencies on the Bitcoin Blockchain*—with a promise of tokens backed 1-to-1 by audited fiat reserves.

Traders adopted `USDt` rapidly as the dollar rail between offshore venues, but the reserve promise did not hold up under regulatory scrutiny. On October 15, 2021, the CFTC issued its administrative settlement order in *In re Tether Holdings Limited* ([CFTC Docket No. 22-04](https://jimkrider.github.io/into-the-crypt/reference/cftc-tether-docket-22-04/)), imposing a **$41.0M civil monetary penalty**.

The order documented two core facts about what actually sat behind `USDt` during its formative growth phase:

- **27.6% Reserve Coverage (218 of 791 Days):** Across the 26-month sample period from September 2, 2016 through November 1, 2018 (791 calendar days), Tether held sufficient fiat reserves in its own bank accounts to back circulating `USDt` tokens on only **218 days**—leaving **573 days** below circulating supply.
- **Bitfinex Commingling & Undisclosed Paper:** The CFTC order recorded large inter-company transfers with affiliated exchange [Bitfinex](https://jimkrider.github.io/into-the-crypt/#org-bitfinex)—including **$382,064,782** transferred from Bitfinex into Tether's newly opened bank account on September 15, 2017 and **$625.0M** transferred from Tether's reserve accounts to Bitfinex in November 2018—alongside undisclosed commercial-paper holdings and the absence of a completed financial-statement audit during the review window.

That 2021 enforcement order is the direct historical bridge to Volume 4 of this series: it explains why Tether later shifted aggressively into short-dated U.S. Treasury bills ($132.4B), why Circle placed $62.5B inside BlackRock's SEC-registered `USDXX` money-market fund, and why Congress wrote 1:1 High-Quality Liquid Asset (`HQLA`) mandates into the 2025 `GENIUS Act`:

![From Shadow Bank to Sovereign T-Bill Buyer: The Stablecoin Balance Sheet](https://jimkrider.github.io/assets/img/into-the-crypt-1a-stablecoin-balancesheet.svg)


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

