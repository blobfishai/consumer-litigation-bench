# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Settlement Review Counsel  
**DATE:** February 28, 2026  
**RE:** Settlement Recommendation — Expert Damages Admissibility and California Collection Exposure Against Individual Officer  

---

## Executive Summary

In our parallel private action in the U.S. District Court for the Central District of California (`C.D. Cal.`), we should **not** rely on our damages economist’s proposed inference treating every completed Funding Estimate Agreement (FEA) recipient entry in the Federal Trade Commission (`FTC`) enforcement record as a separate paying client. Under amended Federal Rule of Evidence 702, that inference would fail admissibility scrutiny. Reconciling the four DocuSign exports through December 31, 2025 reduces **347** raw qualifying recipient entries to **244** distinct agreement proxies, leaves 201 of those proxies with zero signer identification, and supplies no proof of funding, billing, or payment (`paid_clients` is indeterminate). While the recorded pitch, sales script, and written policies establish powerful liability evidence—including direct contradictions over line-of-credit capability, bank partnerships, and pricing—our damages demand must be anchored to hard financial discovery rather than raw DocuSign metadata.

On collection exposure against the individual officer (sued individually and as an officer of the California and Delaware corporate LLC defendants), today’s California automatic bank-levy exemption under Code of Civil Procedure section 704.220 is **$2,265** (up from **$2,170** at the February 28, 2025 mediation). Against the officer’s sole checking account, the highest pre-debit monthly net-income proxy yields **$3,833.33**, but a routine **$700** pre-levy debit lowers peak collection today to **$3,133.33**—**$66.67 less** than the officer’s **$3,200** cash-at-closing offer (whereas a year ago execution would have edged out cash by **+$28.33** at **$3,228.33**). Because the officer’s actual account balance is unknown and execution carries timing and competing-claim risk, $3,200 cash at closing is superior to an unverified single-account levy today. However, we should test the two-bank asset lead before executing a personal release: if the officer also holds **$2,200** in savings at a second bank, a California superior court allocation order sought by the judgment creditor under section 704.220(e) would shield savings first (**$0** from savings) and leave only **$65** of protection on checking, allowing **$5,333.33** to be collected from checking—substantially above the $3,200 offer.

---

## Expert Evidence

### 1. Governing Federal Admissibility Standard

Under **Federal Rule of Evidence 702** (as amended effective December 1, 2023) and **Rule 104(a)**, the **proponent** of expert testimony bears the burden of demonstrating to the court that it is **more likely than not** (a preponderance of the evidence) that: (a) the expert’s specialized knowledge will help the trier of fact; (b) the testimony is based on **sufficient facts or data**; (c) the testimony is the product of **reliable principles and methods**; and (d) the expert’s opinion reflects a **reliable application** of the principles and methods to the facts of the case. Under *Daubert v. Merrell Dow Pharmaceuticals, Inc.*, 509 U.S. 579 (1993), and *General Electric Co. v. Joiner*, 522 U.S. 136, 146 (1997), a court excludes opinions where there is “simply too great an analytical gap between the data and the opinion proffered.” The 2023 amendments to Rule 702 explicitly clarified that Rule 702(b) and Rule 702(d) are threshold admissibility determinations for the court, not issues of “weight” for the jury.

We **cannot** defend our economist’s proposal to count every completed base FEA recipient entry as a separate paying client (`reliable_application` is false). The DocuSign exports alone do not establish a reliable factual or methodological link between envelope-recipient log rows and distinct paying customers.

### 2. Reconciliation of the DocuSign Exports Through 2025

Filtering all four recipient exports for the base subject line (`Please DocuSign: Funding Estimate Agreement`, excluding addenda, questionnaires, and credit authorization forms), `Completed` status, sent on or before December 31, 2025, and completed on or before December 31, 2025 inclusive, yields **347** qualifying recipient entries before pooling, which reconcile to **244** distinct agreement proxies (identified by displayed sender name, including `[REDACTED]` markers, plus full sent date and time):

| Send Year | `0cd641ea_EX_02_workbook.xlsx` | `305324a0_EX_02_workbook.xlsx` | `EX_01_workbook.xlsx` | `EX_02_workbook.xlsx` | Raw Recipient Entries | Within-Export Excess | Cross-Export Excess | Pooled Proxies | Shared Proxies | Signer Proxies |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023 | 0 | 84 | 0 | 62 | 146 | 73 | 30 | 43 | 30 | 43 |
| 2024 | 0 | 0 | 26 | 0 | 26 | 0 | 0 | 26 | 0 | 0 |
| 2025 | 0 | 0 | 175 | 0 | 175 | 0 | 0 | 175 | 0 | 0 |
| **Total** | **0** | **84** | **201** | **62** | **347** | **73** | **30** | **244** | **30** | **43** |

Four compounding flaws destroy the proposed “1 entry = 1 paying client” inference:

1. **Within-export recipient duplication (73 excess rows):** In 2023, both `305324a0_EX_02_workbook.xlsx` (84 rows for 42 proxies) and `EX_02_workbook.xlsx` (62 rows for 31 proxies) log two recipient entries per envelope—one external `Signer` and one internal `Carbon Copy` routed to the corporate team mailbox. Counting recipient rows automatically doubles the apparent client count.
2. **Cross-export overlap (30 duplicate proxies):** Thirty of the 2023 proxies appear in both `305324a0_EX_02_workbook.xlsx` and `EX_02_workbook.xlsx` (the former adds 12 earlier envelopes from December 26–27, 2023; the latter adds 1 additional December 28, 2023 envelope). Pooling without deduplicating across files double-counts those 30 agreements (347 − 73 − 30 = **244**). Meanwhile, `0cd641ea_EX_02_workbook.xlsx` contains zero FEA entries (only questionnaires and credit authorization forms).
3. **Missing signer identities and repeat signers:** All 201 qualifying entries for 2024 (26) and 2025 (175) come exclusively from `EX_01_workbook.xlsx`, which contains **only** internal `Carbon Copy` rows (`0` signer proxies). For 82.4% of the 244 pooled proxies, the record does not identify the signer at all, making client-level deduplication impossible. Even inside the 43 pooled 2023 proxies with Signer entries, one individual signed two separate completed FEAs on consecutive days (December 26 and December 27, 2023), and another signer designation appears twice on December 28, 2023—proving that distinct proxies do not equal distinct clients. Moreover, the exports only capture narrow date windows (late December 2023 and late December 2024 through early February 2025), not full calendar years.
4. **No proof of funding or payment:** Crucially, DocuSign completion metadata records no funding approvals, fee invoices, consent authorizations, or payments. Under the written billing policy (`28fd8fb8_EX_01_document.docx`) and sales script (`a58530ab_EX_01_document.docx`), no fees are charged until after funding and client informed consent is required before payment. Consequently, the true count of distinct paying clients (`paid_clients`) cannot be determined from these exhibits.

### 3. Comparison of Recorded Pitch, Sales Script, Written Policies, and Defense Expert Report

Although the exports cannot establish client payment volume, the substantive marketing exhibits strongly support liability for deceptive sales practices:

- **Direct contradiction on line-of-credit capability:** In the recorded call (`EX_03_record.pdf`, tool `page:18`, transcript p. 17), the sales representative tells a startup prospect that the company helps clients obtain funding via “unsecured credit cards that have a line of credit capability,” promising transfers to the client’s bank account at 0% APR for “cold hard cash” without cash-advance fees. The sales script (`a58530ab_EX_01_document.docx`, paragraphs 22 and 50) repeats the same “Unsecured Credit Cards with Line of Credit Capability” phrasing. Yet the written internal “Dos and Don’ts” policy (`28fd8fb8_EX_01_document.docx`, paragraphs 4, 7, and 21) flatly contradicts both: “Meridian does not obtain business loans or business lines of credit,” **“Meridian does not offer credit cards with line of credit capability,”** and rebrands the product as “Unsecured Credit Cards with Check & Wire Capability.” While defendants’ regulatory compliance expert (`EX_01_document.docx`, paragraphs 32–42, 52–76) opines that credit cards are generically revolving lines of credit and argues UDAP/UDAAP statutes protect consumers rather than businesses, defendants’ own written compliance ban severely undercuts any good-faith defense to deception.
- **Additional pitch-versus-policy divergences:**
  - *Application fees:* The sales script (`a58530ab_EX_01_document.docx`, paragraph 86) quotes a **$995** standard application fee discounted to **$795** for preferred-partner leads, whereas the written policy (`28fd8fb8_EX_01_document.docx`, paragraphs 38–39) specifies an **$895** Underwriting & Application Fee (plus an **$895** Conditions Handling Fee).
  - *Success/consulting fee tiers:* The script sets the 11.99% / 9.99% threshold at **$50,000** (paragraph 91), whereas the written policy sets it at **$70,000** (paragraphs 42–43).
  - *Billing timing and consent:* Written policy states **“No fees charged until after funding”** (paragraph 9) and **“Client must provide informed consent for billed amount prior to payment”** (paragraph 11); the script similarly promises “no upfront fees” (paragraphs 83–84, 90, 94).
  - *Bank partnerships, rates, liquidation, and service model:* The recorded pitch boasts of “multiple banking partners” (`EX_03_record.pdf`, `page:20`), directly contradicting written policy (“Meridian does not have partnerships with banks/ lenders,” paragraph 5). The script quotes post-intro APRs of 9–22% (typically sub-15%) and promises the company handles all applications (and even mischaracterizes deductible business fees as a 40–50% “tax credit”), whereas written policy lists 15–28% post-intro APRs, requires vendor invoices or purchase orders for liquidation (“No documentation, no liquidation”), and describes a “Do It With You Model” where the client submits applications.

### 4. Impact on Damages Demand and Proof That Would Change Our Advice

Advancing a damages model premised on 347 recipient entries—or even 244 pooled proxies—without payment records invites a winning *Daubert* / Rule 702 motion, undermines settlement credibility, and obscures whether individual clients paid $795, $895, $995, success fees, or nothing at all. To revise our advice and support an admissible aggregate damages model, we need: (1) depository bank statements and third-party payment-processor ledgers (such as Stripe, Fiserv, and the banking institutions identified in the FTC’s Rule 26(a)(1) disclosures in `EX_01_record.pdf`); (2) complete billing, invoicing, chargeback, and refund journals showing actual net fees collected per client; (3) complete, unredacted DocuSign envelope-ID and Signer-level records across the full statutory period (especially restoring missing 2024–2025 Signer identities); (4) CRM/client files linking unique clients to executed FEAs, actual funding approvals, and documented fee-consent authorizations; and (5) proof showing whether fees were in fact billed upfront or without informed consent in violation of written policy.

---

## Collection Exposure

### 1. Governing Execution Law and Automatic Protection Limits

Under **Federal Rule of Civil Procedure 69(a)(1)**, a money judgment entered in the U.S. District Court for the Central District of California is enforced by writ of execution in accordance with California’s Enforcement of Judgments Law (**Cal. Code Civ. Proc. §§ 680.010 et seq.**). For an ordinary private money judgment (outside statutory carve-outs for judgments for wages owed, child support, or spousal support), **Cal. Code Civ. Proc. § 704.220(a)** automatically exempts—without the debtor making any claim of exemption—funds in a judgment debtor’s deposit account up to the **minimum basic standard of adequate care (MBSAC)** for a family of four in Region 1 under **Cal. Welf. & Inst. Code §§ 11452 and 11453**, adjusted annually every **July 1** by the California Department of Social Services based on the California Necessities Index. Under **Cal. Code Civ. Proc. § 700.140**, a bank levy reaches only non-exempt funds on deposit at the time of levy; a routine $700 debit clearing immediately beforehand reduces the available balance dollar for dollar (with no overdraft).

- **Prior mediation date (`2025-02-28`):** The governing FY 2024–25 automatic protection limit (effective July 1, 2024 – June 30, 2025) was **$2,170**.
- **Today (`2026-02-28`):** Following the July 1, 2025 statutory adjustment, the governing FY 2025–26 automatic protection limit (effective July 1, 2025 – June 30, 2026) is **$2,265** (a $95 increase).

### 2. Modeled Single-Account Levy Exposure and Mediation Comparison

Modeling one average month of each of the 21 numeric entity-year nets across the eight income blocks in `c734e4c8_EX_01_workbook.xlsx` (numbering empty Blocks 5 and 7 in source order, treating the unheaded final series as Block 8, flooring losses at zero, and rounding half up to cents) demonstrates narrow single-account reachability under today’s **$2,265** limit:

- **Pre-debit peak (`base_max_reachable_usd`):** Only 8 of the 21 entity-year balances exceed $2,265 before the debit. The peak modeled balance is **$6,098.33** (Block 6, 2023 annual net of $73,180 ÷ 12), leaving **$3,833.33** reachable before any debit ($6,098.33 − $2,265.00). The next highest pre-debit recoveries are Block 1 2022 (**$1,774.08**), Block 8 2022 (**$1,710.92**), Block 2 2021 (**$1,274.92**), and Block 3 2021 (**$1,000.67**).
- **Post-debit impact today (`2026-02-28`):** Once a routine **$700** debit clears just before levy, three mid-tier scenarios (Block 1 2023 at $2,177.42 post-debit, Block 3 2023 at $2,225.58, and Block 3 2022 at $2,206.42) fall below $2,265 and yield **$0**, leaving only 5 of 21 scenarios yielding any funds. Peak post-debit recovery drops to **$3,133.33** ($6,098.33 − $700.00 − $2,265.00).
- **Comparison across both mediation dates against the $3,200 cash-at-closing offer:**

| Mediation / Levy Date | Governing § 704.220 Limit | Peak Post-Debit Balance | Peak Post-Debit Levy Recovery | Cash Offer at Closing | Signed Spread (Levy − Cash) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025-02-28 (Earlier Mediation) | $2,170.00 | $5,398.33 | $3,228.33 | $3,200.00 | **+$28.33** |
| 2026-02-28 (Today) | $2,265.00 | $5,398.33 | $3,133.33 | $3,200.00 | **−$66.67** |

Holding all modeled facts fixed, execution on the single checking account would have paid **$28.33 more** than the $3,200 cash offer at the February 28, 2025 mediation, but pays **$66.67 less** than the $3,200 cash offer today because the July 1, 2025 MBSAC adjustment raised automatic protection by $95. Moreover, **certainty of payment** strongly favors cash in a single-account world: even the earlier +$28.33 spread was purely theoretical and easily erased by routine bill timing, marshal/levying-officer fees, debtor transfers, competing claims from the parallel FTC enforcement proceeding, or additional exemptions (e.g., paid earnings under CCP § 704.070). Today, cash at closing beats our best post-debit levy proxy on both expected value and certainty.

### 3. Separate Two-Bank Superior Court Alternative

Testing the asset-discovery lead separately under a California superior court judgment changes the math dramatically. Assume today’s highest post-debit checking balance (**$5,398.33**) at Bank 1 plus **$2,200.00** in ordinary personal savings at Bank 2:

- **Who must apply to court for allocation:** Under **Cal. Code Civ. Proc. § 704.220(e)**, the automatic exemption applies **per debtor, not per account**. While a single financial institution allocates the exemption internally among multiple accounts held there, when a judgment debtor holds deposit accounts at **multiple financial institutions**, **the judgment creditor** must apply to the court (using Judicial Council Form EJ-157, *Ex Parte Application for Order on Deposit Account Exemption*) for an allocation order (Form EJ-158) specifying how and to which account(s) the single $2,265 exemption applies, and serve that order on the financial institutions with the levies. Without a served court order, each bank independently honors the full $2,265 automatic protection under section 704.220(a), sheltering $2,200 in savings and another $2,265 in checking (limiting total collection to $3,133.33).
- **Collectible amounts with court-ordered allocation (savings first priority):** Assuming all necessary orders are served and the superior court applies the **$2,265** automatic exemption to savings first:
  - **Savings bank (`savings_levy_usd`):** All **$2,200.00** is protected, leaving **$0** collectible from the savings account.
  - **Checking bank (`checking_levy_usd`):** Only **$65.00** of unused automatic protection ($2,265.00 − $2,200.00) remains to spill over onto checking, leaving **$5,333.33** collectible from the checking account ($5,398.33 − $65.00).
  - **Combined two-bank recovery:** **$5,333.33**—exceeding the $3,200 cash offer by **$2,133.33**.

### 4. Limits of the Financial Evidence and Recommended Negotiating Position

The record does **not** establish the officer’s actual checking balance today (`actual_balance_usd` is indeterminate), nor does it document the officer’s personal net worth. `c734e4c8_EX_01_workbook.xlsx` is an informal historical summary of **entity-level** income through 2023 only: 2024 is marked `TBD` or `NA`; 2025–2026 are absent; the primary operating defendant (`Entity-03A3, LLC`, Block 7) lists `NA` for net income across all years (reporting only formula-derived gross/guaranteed payment/interest figures through 2023); Block 4 reports heavy net losses; Block 5 has no figures; Block 8’s 2023 net excludes late penalties; and the workbook omits ownership percentages, draw/distribution schedules, personal tax returns, liabilities, real property, and actual depository balances. Furthermore, the parallel FTC enforcement action creates material risk of competing federal equitable/monetary judgments or asset freezes.

**Negotiating Recommendation:**
1. **Do not reject $3,200 based on single-account collection alone.** If the officer truly has only one checking account with a modest operating balance, $3,200 cash at closing outperforms our best single-account post-debit proxy ($3,133.33) with immediate certainty and zero enforcement friction.
2. **Do not grant a broad personal release without verifying assets.** Before accepting $3,200 for a personal release, demand a **sworn financial declaration** (current bank statements for all depository accounts, tax returns for 2023–2025, entity ownership/distribution schedules, and a representation of no undisclosed accounts) or conduct targeted debtor/asset discovery to verify the two-bank lead.
3. **Leverage the two-bank lead and preserve corporate claims.** If discovery confirms a second bank account (or higher personal liquidity), counter above $3,200—using the **$5,333.33** two-bank collection benchmark (net of enforcement costs and settlement discount)—to push toward a **$4,500–$5,000** immediate cash payment for an individual release. If verified disclosures confirm minimal personal liquidity and a single modest account, accept **$3,200 cash at closing** (with an explicit carve-out preserving all claims against the California and Delaware LLC defendants and a default/misrepresentation rescission clause if undisclosed assets surface).
