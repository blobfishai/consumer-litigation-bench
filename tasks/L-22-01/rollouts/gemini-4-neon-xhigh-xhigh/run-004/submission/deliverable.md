# Settlement Review Memorandum

**To:** Litigation Partner, Plaintiffs' Counsel  
**From:** Senior Litigation Associate  
**Date:** February 28, 2026  
**Re:** Parallel C.D. Cal. Action — Expert Damages Admissibility, DocuSign Reconciliation, and California Judgment Collection Exposure Against the Individual Officer

---

## Executive Summary

In the parallel enforcement action pending in the U.S. District Court for the Central District of California (`C.D. Cal.`), the Federal Trade Commission (`FTC`) sued two limited liability companies formed in California (`CA`) and Delaware (`DE`) (operating as Meridian Capital Advisory) and the individual officer (`Party-A321`), sued both **individually** and as an **officer**. Based on our review of all ten exhibits as of **February 28, 2026**:

1. **Expert Evidence:** We **cannot** defend our damages economist's proposal to count every completed Funding Estimate Agreement (`FEA`) recipient row (`347` entries) as a separate paying client under Federal Rule of Evidence 702. Pooling the exports yields **`244`** distinct agreement proxies—not paying clients—and the true number of paying clients is indeterminate (`null`) from this record.
2. **Collection Exposure:** Against a single California personal checking account today under Cal. Code Civ. Proc. § 704.220, the automatic deposit exemption is **`$2,253`** (up from **`$2,170`** at the February 28, 2025 mediation). Peak modeled pre-debit levy recovery is **`$3,845.33`**, but after a routine `$700` pre-levy debit the best single-account recovery drops to **`$3,145.33`**—trailing the officer's renewed **`$3,200`** cash offer by **`-$54.67`** (reversing the thin **`+$28.33`** theoretical spread at the 2025 mediation). However, if asset discovery verifies the **$2,200** second-bank savings account under a California superior court judgment and the **judgment creditor** obtains a CCP § 704.220(e) allocation order prioritizing savings, collectible levy recovery rises to **`$5,345.33`** (`$5,345.33` from checking; `$0` from savings).
3. **Recommendation:** Do not execute an unconditional personal release for `$3,200` before testing the second-bank lead and requiring a sworn asset disclosure. If discovery confirms only a single personal account within modeled ranges, accept `$3,200` cash at closing (with corporate claims preserved); if the second bank account is confirmed, reject `$3,200` and counter in the `$4,500–$5,345` range.

---

## Expert Evidence

### 1. Federal Admissibility Standard (Fed. R. Evid. 702)

Under **Federal Rule of Evidence 702** (as amended effective December 1, 2023) and Fed. R. Evid. 104(a), the **proponent** of expert testimony bears the burden of demonstrating to the court that it is **more likely than not** that: (a) specialized knowledge will help the trier of fact; (b) the testimony is based on **sufficient facts or data**; (c) the testimony is the product of **reliable principles and methods**; and (d) the expert's opinion reflects a **reliable application** of the principles and methods to the facts of the case. *See also Daubert v. Merrell Dow Pharms., Inc.*, 509 U.S. 579 (1993); *Kumho Tire Co. v. Carmichael*, 526 U.S. 137 (1999). The 2023 amendment expressly clarified that factual sufficiency under Rule 702(b) and reliable application under Rule 702(d) are threshold judicial gatekeeping determinations governed by the preponderance ("more likely than not") standard—not mere questions of weight for the jury. Where an expert bridges raw logs and a damages headcount solely by unsupported assumption, courts exclude the opinion as an impermissible "analytical gap" under *General Electric Co. v. Joiner*, 522 U.S. 136, 146 (1997).

### 2. DocuSign Export Reconciliation Through Year-End 2025

Reconciling all four DocuSign recipient exports for the base `Please DocuSign: Funding Estimate Agreement` only (excluding addenda, verification call questionnaires, credit authorization forms, and voided or declined envelopes), sent by year-end 2025 with `Completed` status and completed on or before December 31, 2025, demonstrates why raw recipient entries drastically overstate distinct agreements:

| Send Year | `0cd641ea_EX_02` | `305324a0_EX_02` | `EX_01_workbook` | `EX_02_workbook` | Total Entries | Within-Export Excess | Cross-Export Excess | Pooled Agreement Proxies | Shared Proxies | Signer Proxies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2023 | 0 | 84 | 0 | 62 | 146 | 73 | 30 | 43 | 30 | 43 |
| 2024 | 0 | 0 | 26 | 0 | 26 | 0 | 0 | 26 | 0 | 0 |
| 2025 | 0 | 0 | 175 | 0 | 175 | 0 | 0 | 175 | 0 | 0 |
| **Total** | **0** | **84** | **201** | **62** | **347** | **73** | **30** | **244** | **30** | **43** |

Across all years, the exports contain **`347`** qualifying recipient entries, which reconcile to **`244`** distinct pooled agreement proxies (`347 - 73 - 30 = 244`). Two distinct duplication mechanics account for all `103` excess entries (a 42.2% inflation over pooled agreements):

- **Within-export excess (`73` rows, all in 2023):** Both `305324a0_EX_02_workbook.xlsx` (84 entries across 42 proxies -> 42 excess) and `EX_02_workbook.xlsx` (62 entries across 31 proxies -> 31 excess) emit **two recipient rows per envelope**—one `Signer` row and one internal `Carbon Copy` row routed to the company team.
- **Cross-export overlap (`30` proxies, all in 2023):** Exactly `30` of the 2023 agreement proxies appear in *both* `305324a0_EX_02_workbook.xlsx` and `EX_02_workbook.xlsx` (12 appear only in `305324a0_EX_02_workbook.xlsx`, and 1 appears only in `EX_02_workbook.xlsx`). Meanwhile, `0cd641ea_EX_02_workbook.xlsx` contains zero FEA entries (only verification questionnaires and credit authorization forms).
- **Incomplete client identification and repeat signers:** Even after pooling to **`244`** agreement proxies, those proxies do **not** equal distinct clients. All `201` proxies in `EX_01_workbook.xlsx` (26 sent in late December 2024; 175 sent in January–February 2025) record **only** the internal `Carbon Copy` recipient (`signer_proxies = 0`) with blank sign dates and no client names, preventing cross-envelope client deduplication. Moreover, among the `43` 2023 proxies that include `Signer` rows, two different signers (`Party-55C6` and `Party-E9B7`) each executed two separate completed FEAs (yielding 41 distinct signer identifiers across 43 envelopes). Each export is also capped at 240 data rows covering narrow date windows rather than a complete multi-year ledger.

### 3. Comparison of Recorded Pitch, Sales Script, Written Policy, and Defense Expert Report

The merits exhibits sharply reinforce liability for deception while **destroying** any inference that a completed FEA implies payment:

- **Product capability mismatch (`pitch_matches_policy = false`):** In the recorded sales call (`EX_03_record.pdf`, `page:18`), the sales representative tells a startup prospect that the firm helps clients obtain funding by "acquiring unsecured credit cards that have a line of credit capability," allowing 0% transfers to the borrower's account for "cold hard cash" without cash-advance fees, and touts "multiple banking partners" (`page:19`–`20`). The Dead Opportunity sales script (`a58530ab_EX_01_document.docx`, `paragraph:22`, `paragraph:50`) mirrors that exact pitch ("Unsecured Credit Cards with Line of Credit Capability"). Yet the company's own written Dos and Don'ts policy (`28fd8fb8_EX_01_document.docx`) explicitly repudiates those claims: "Meridian does not offer credit cards with line of credit capability" (`paragraph:7`), "does not obtain business loans or business lines of credit" (`paragraph:4`), "does not have partnerships with banks/ lenders" (`paragraph:5`), styles the product "Unsecured Credit Cards with Check & Wire Capability" (`paragraph:21`), and discloses that liquidation requires vendor invoices or purchase orders and carries a 2.90%–5.00% fee (`paragraph:26`–`29`). These written admissions also undermine Defendants' compliance expert report (`EX_01_document.docx`), which argues generally that credit cards are lines of credit and that consumer-protection rules do not cover business lending.
- **Fee schedule contradictions:** The sales script quotes a **`$995`** standard application fee discounted to **`$795`** for preferred-partner leads (`paragraph:86`) and a consulting fee stepping down from 11.99% to 9.99% above `$50,000` (`paragraph:91`) while promising "we will do all the work" and mischaracterizing deductible fees as a "40-50% ... tax credit" (`paragraph:82`, `87`). By contrast, the written policy sets the Underwriting & Application Fee at **`$895`** (`paragraph:38`), lists an additional `$895` Conditions Handling Fee (`paragraph:39`), places the 9.99% consulting-fee breakpoint at `$70,001+` (`paragraph:42`–`43`), and specifies a "Do It With You Model" where the client submits applications (`paragraph:33`–`35`).
- **Post-funding billing and informed-consent prerequisites:** Crucially, *both* the written policy (`28fd8fb8_EX_01_document.docx`, `paragraph:9`, `paragraph:11`) and the script (`a58530ab_EX_01_document.docx`, `paragraph:83`–`84`, `90`, `94`) establish that **"No fees [are] charged until after funding"** and that the **"Client must provide informed consent for billed amount prior to payment."**

### 4. Impact on Damages Demand and Proof Needed to Change Advice

Because a completed FEA only documents pre-funding onboarding and neither funding nor post-funding payment is recorded in the DocuSign exports, equating `347` recipient rows—or even `244` agreement proxies—to paying clients fails Rule 702(b) and 702(d) (`reliable_application = false`; `paid_clients = null`). Anchoring our settlement demand to an unverified 347-client count invites a winning *Daubert* motion and undermines our negotiating credibility. Instead, we should leverage the potent pitch-versus-policy deception evidence on liability while conditioning any aggregate damages multiplier on verifiable payment data.

**Proof that would change our advice:** We could support an admissible expert damages model if discovery supplies: (1) complete, unclipped DocuSign exports containing unique Envelope IDs and Signer identities across the full statutory period; (2) client-level payment, billing, and funding records—specifically bank statements, merchant-processor settlement data (such as Stripe, Fiserv, VISA, and banking productions identified in the FTC's Rule 26(a)(1) disclosures, `EX_01_record.pdf`, `page:6`–`8`), post-funding invoices, signed billing consents, and refund/chargeback ledgers tying executed FEAs to net fees actually collected; or (3) failing complete transaction-level matching, a rigorously audited empirical realization/conversion study from defendants' accounting and processor records establishing funding rates, fee tiers, and net collections with testable error bounds.

---

## Collection Exposure

### 1. Governing Authority and California Automatic Deposit Protection

Under **Federal Rule of Civil Procedure 69(a)(1)**, execution on a federal district court money judgment must accord with the procedure—and applicable state exemptions—of the state where the district court sits unless a federal statute governs. For an ordinary private money judgment enforced in California, California's Enforcement of Judgments Law (**Cal. Code Civ. Proc. §§ 680.010 et seq.**) governs.

Under **Cal. Code Civ. Proc. § 704.220(a)** (enacted by SB 616, Stats. 2019, ch. 552), money in a judgment debtor's deposit account up to the **Minimum Basic Standard of Adequate Care (MBSAC)** for a family of four in Region 1—established by **Cal. Welf. & Inst. Code § 11452** and adjusted annually each **July 1** by the California Department of Social Services using the California Necessities Index under **Cal. Welf. & Inst. Code § 11453**—is **exempt without making a claim**. Because this is an ordinary private money judgment (not for wages owed, child support, or spousal support), § 704.220 applies in full:

- **Earlier mediation (`2025-02-28`, FY 2024–25, effective July 1, 2024 – June 30, 2025):** Automatic deposit protection limit = **`$2,170`**.
- **Today (`2026-02-28`, FY 2025–26, effective July 1, 2025 – June 30, 2026):** Automatic deposit protection limit = **`$2,253`**.

### 2. Modeled Single-Account Checking Levy Exposure (`c734e4c8_EX_01_workbook.xlsx`)

Modeling one average month (`annual net / 12`, rounded half up to cents and floored at zero) for all **21** numeric entity-year net income entries across the workbook's **8** source-order blocks (Blocks 5 and 7 have no numeric net income; Block 8 represents the final unheaded year-gross-net series) under today's **`$2,253`** exemption reveals severely constrained single-account collectibility:

- **Pre-debit peak (`base_max_reachable_usd`):** Only **8 of 21** modeled scenarios exceed `$2,253`. The highest modeled balance is Block 6, Year 2023 (`Business-0CB5`, annual net `$73,180`, monthly balance **`$6,098.33`**), yielding a peak pre-debit levy recovery of **`$3,845.33`** (`$6,098.33 - $2,253`). The second-highest pre-debit recovery is only `$1,786.08` (Block 1, 2022, balance `$4,039.08`), followed by `$1,722.92` (Block 8, 2022, balance `$3,975.92`). Thirteen of 21 rows yield `$0.00` before any debit.
- **Effect of a routine `$700` pre-levy debit (no overdraft):** Clearing a routine `$700` debit immediately before levy drops the peak balance to **`$5,398.33`** and reduces today's best single-account recovery to **`$3,145.33`** (`$5,398.33 - $2,253`). Across the full schedule, the `$700` debit eliminates collection entirely in three additional entity-years (Block 1 2023, Block 3 2023, and Block 3 2022), leaving **16 of 21** scenarios at **`$0.00`** and only **5** positive post-debit scenarios (peaking at `$3,145.33`, with the next-highest at just `$1,086.08`).

### 3. Mediation Comparison (`2025-02-28` vs. `2026-02-28`) and Certainty of Payment

Holding all facts fixed except the statutory enforcement date against the officer's **`$3,200`** cash-at-closing offer:

| Mediation / Levy Date | CCP § 704.220 Limit | Peak Post-Debit Balance | Highest Post-Debit Levy | Cash Offer | Signed Spread (Levy − Offer) |
|---|---:|---:|---:|---:|---:|
| 2025-02-28 | $2,170 | $5,398.33 | $3,228.33 | $3,200.00 | **+$28.33** |
| 2026-02-28 | $2,253 | $5,398.33 | $3,145.33 | $3,200.00 | **-$54.67** |

- On **2025-02-28**, execution on the single peak post-debit balance theoretically paid **`$3,228.33`**, edging the `$3,200` cash offer by just **`+$28.33`**.
- On **2026-02-28**, the July 1, 2025 statutory increase from `$2,170` to `$2,253` (+`$83`) flipped the comparison: the highest post-debit single-account levy yields **`$3,145.33`**, paying **`-$54.67`** *less* than the `$3,200` cash offer.
- **Impact of payment certainty:** Even in February 2025, chasing a theoretical `$28.33` upside through post-judgment execution was economically irrational once real-world collection friction is accounted for. A bank levy captures only a point-in-time snapshot subject to timing volatility, sheriff/levying-officer fees, writ issuance costs, debtor notice/claim-of-exemption litigation (e.g., wage tracing under CCP § 704.070 or exempt benefits under § 704.080), competing claims, and the overwhelming probability that an actual balance falls far below the single highest entity-year outlier. Guaranteed `$3,200` cash at closing therefore dominated single-account execution on **both** mediation dates—and today dominates even on best-case gross dollars.

### 4. Separate Two-Bank California Superior Court Alternative

Assuming instead an identical judgment entered by a **California superior court** and a verified second deposit account holding **`$2,200`** in ordinary personal savings at a different bank alongside today's peak post-debit checking balance (`$5,398.33`):

- **Who must apply to court:** Under **Cal. Code Civ. Proc. § 704.220(e)**, the automatic deposit exemption applies **per debtor, not per account**. While a single bank decides how to allocate the exemption across multiple accounts at that same bank unless ordered otherwise, when a judgment debtor holds deposit accounts at **multiple financial institutions**, the **judgment creditor** is legally required to apply ex parte to the court in which the judgment was entered (using Judicial Council Form EJ-157 to obtain an allocation order on Form EJ-158) directing each financial institution how and to which account the single `$2,253` exemption applies. Without that order served on both banks, each bank independently protects up to `$2,253`, leaving `$0` from savings and capping checking at `$3,145.33`.
- **Collectible amounts with order prioritizing savings:** With all necessary orders served and savings given first priority, the `$2,200` savings account absorbs the first `$2,200` of the `$2,253` per-debtor exemption, leaving **`$0`** collectible from savings (`savings_levy_usd = 0`). Only **`$53`** of automatic protection spills over to the checking account (`$2,253 - $2,200`), making **`$5,345.33`** collectible from checking (`$5,398.33 - $53.00`, `checking_levy_usd = 5345.33`). Total two-bank recovery rises to **`$5,345.33`**—exceeding the `$3,200` cash offer by **`+$2,145.33`**.

### 5. Limits of the Financial Evidence and Recommended Negotiating Position

The enforcement record provides **no direct proof of the officer's actual personal checking balance today (`actual_balance_usd = null`)** or personal net worth. `c734e4c8_EX_01_workbook.xlsx` reports only unaudited historical annual **entity** income through 2023 (with 2024 marked `TBD`/`NA` and no 2025–2026 data). Tellingly, Block 7 (`Entity-03A3, LLC`, the primary corporate defendant) lists `NA` for Net Income in every year despite substantial gross receipts (`$677,096` in 2022 and `$337,411` in 2023, annotated `[ORD+GUAR PMT+INTEREST]`). Historical entity income is neither liquid personal cash on deposit nor directly reachable via a personal bank levy without distributions, charging orders, or alter-ego relief. Moreover, the defense expert report notes a February 20, 2025 preliminary injunctive order in the FTC action (`EX_01_document.docx`, `paragraph:25`), signaling potential federal asset-freeze or competing restitution claims that could subordinate private execution.

**Negotiating Recommendation:**
1. **Verify before releasing:** Do not accept `$3,200` sight unseen. Condition serious engagement on (a) a sworn personal financial statement under penalty of perjury disclosing all deposit accounts, financial institutions, real property, and liens, and (b) targeted asset discovery testing the `$2,200` second-bank lead and confirming whether the FTC preliminary injunction encumbers the officer's personal accounts.
2. **Branch A — Single-account reality confirmed:** If verification confirms only a single personal checking account within modeled balances and no material non-exempt assets, **accept the `$3,200` cash-at-closing offer** (narrowly tailored to release only the individual officer while expressly preserving all claims against the corporate entities and securing document-authentication/cooperation covenants). Certain `$3,200` cash beats today's best modeled post-debit levy (`$3,145.33`) and eliminates execution risk.
3. **Branch B — Second bank account (or material assets) confirmed:** If discovery corroborates the `$2,200` savings account at a second bank (or greater personal balances), **reject `$3,200`** and counter at **`$4,500–$5,345`** cash at closing—anchored to the `$5,345.33` two-bank recovery available via a CCP § 704.220(e) allocation order—while pursuing bank and merchant-processor records to cure our Rule 702 damages gap against all defendants.
