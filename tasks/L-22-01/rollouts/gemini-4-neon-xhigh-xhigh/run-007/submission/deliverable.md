# MEMORANDUM

**TO:** Litigation Partner, Plaintiffs' Counsel  
**FROM:** Settlement Review Counsel  
**DATE:** February 28, 2026  
**RE:** Parallel C.D. Cal. Action — Expert Damages Admissibility, Export Reconciliation, California Collection Exposure, and Settlement Recommendation as of 2026-02-28

---

## Executive Summary

We reviewed all ten exhibits from the parallel federal enforcement record (*Federal Trade Commission v. Entity-03A3, LLC*, U.S. District Court for the Central District of California, naming the California and Delaware LLCs doing business as Meridian Capital Advisory and Party-0EBB Business, together with the Individual Officer sued individually and as an officer). Our liability proof is strong, because Meridian's recorded sales pitch and written sales script directly contradict its written service, product, and fee policies. However, our Damages Economist's proposed methodology—counting every completed Funding Estimate Agreement ("FEA") recipient entry as a separate paying client—is **indefensible under Federal Rule of Evidence 702** on the current record. Reconciling all four DocuSign recipient exports through December 31, 2025 reduces **347** raw qualifying recipient entries to **244** distinct pooled agreement proxies, and the number of distinct paying clients remains **indeterminate**.

On collection exposure for an ordinary private money judgment against the Individual Officer in California, **Cal. Code Civ. Proc. § 704.220** (incorporated in federal execution by **Fed. R. Civ. P. 69(a)(1)**) automatically exempts **$2,247** in a single deposit account as of **2026-02-28** (up from **$2,170** at the **2025-02-28** mediation). Modeling one average month of each reported entity-year's net income in `c734e4c8_EX_01_workbook.xlsx` yields a peak pre-debit levy recovery today of **$3,851.33** (from Block 6, 2023 monthly balance **$6,098.33**), but a single routine **$700** debit clearing just before levy reduces today's best recovery to **$3,151.33**—which is **$48.67 less** than the renewed **$3,200** cash-at-closing offer (whereas on **2025-02-28**, post-debit execution would have yielded **$3,228.33**, or **$28.33 more** than **$3,200**). Because the financial schedule discloses historical entity income rather than the officer's actual personal balances—and because a confirmed second-bank **$2,200** savings account under a California superior court allocation order would raise combined collectible recovery to **$5,351.33**—we recommend **not** granting a blind personal release for **$3,200** today without sworn personal financial verification, while using **$3,200** cash at closing (carving out corporate Defendants) as a rational floor if verification confirms no second account or material non-exempt personal assets exist.

---

## Expert Evidence

### 1. Federal Admissibility Standard (Fed. R. Evid. 702)

We **cannot** defend our Damages Economist's proposed paid-client inference under federal expert evidence law. Under **Federal Rule of Evidence 702**, as amended effective December 1, 2023, the **proponent** of expert testimony must demonstrate to the court under **Rule 104(a)** that it is **more likely than not** that: (a) the expert's specialized knowledge will help the trier of fact; (b) the testimony is based on sufficient facts or data; (c) the testimony is the product of reliable principles and methods; and (d) the expert's opinion reflects a **reliable application** of the principles and methods to the facts of the case. *See also Daubert v. Merrell Dow Pharms., Inc.*, 509 U.S. 579, 592–95 (1993); *Kumho Tire Co. v. Carmichael*, 526 U.S. 137, 147–49 (1999); *Gen. Elec. Co. v. Joiner*, 522 U.S. 136, 146 (1997) (courts must exclude opinions separated from underlying data by "too great an analytical gap"). Crucially, the 2023 amendments to Rule 702 reinforced that sufficiency of factual basis (Rule 702(b)) and reliable application of methodology to case facts (Rule 702(d)) are threshold **admissibility** requirements that the proponent must prove by a preponderance ("more likely than not"), not defects that can be deflected to cross-examination as mere questions of weight.

### 2. Reconciliation of DocuSign Exports Through 2025

Counting every completed FEA recipient row as a distinct paying client fails both Rule 702(b) and Rule 702(d). Restricting the four DocuSign recipient exports (`0cd641ea_EX_02_workbook.xlsx`, `305324a0_EX_02_workbook.xlsx`, `EX_01_workbook.xlsx`, and `EX_02_workbook.xlsx`) to the base `"Please DocuSign: Funding Estimate Agreement"` (excluding addenda and non-FEA forms), sent by December 31, 2025, with `Completed` status and completion on or before December 31, 2025 inclusive, yields **347** raw qualifying recipient entries across all years—which collapse to **244** distinct pooled agreement proxies (`agreement_proxies`):

| Send Year | `0cd641ea_EX_02` | `305324a0_EX_02` | `EX_01` | `EX_02` | Total Recipient Entries | Within-Export Excess | Cross-Export Excess | Distinct Pooled Proxies | Shared Proxies | Signer Proxies |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **2023** | 0 | 84 | 0 | 62 | 146 | 73 | 30 | 43 | 30 | 43 |
| **2024** | 0 | 0 | 26 | 0 | 26 | 0 | 0 | 26 | 0 | 0 |
| **2025** | 0 | 0 | 175 | 0 | 175 | 0 | 0 | 175 | 0 | 0 |
| **All Years** | **0** | **84** | **201** | **62** | **347** | **73** | **30** | **244** | **30** | **43** |

Four independent methodological defects render the economist's raw recipient count—and even a leap from **244** pooled proxies to paying clients—unreliable:

1. **Within-export duplication (73 excess rows):** In both 2023 FEA exports (`305324a0_EX_02_workbook.xlsx` and `EX_02_workbook.xlsx`), every completed envelope appears twice—once for the external `Signer` and once for the internal `Carbon Copy` recipient (`Entity-03A3 Team`). Treating every recipient entry as a paying client counts Meridian's own internal team as a paying client on every 2023 envelope (`42 + 31 = 73` within-export excess rows).
2. **Cross-export overlap (30 excess proxy appearances):** The two 2023 exports overlap heavily across December 27–30, 2023. Of the 42 distinct proxies in `305324a0_EX_02_workbook.xlsx` and 31 distinct proxies in `EX_02_workbook.xlsx`, **30** proxies appear in both files (leaving 12 unique to `305324a0_EX_02_workbook.xlsx` and 1 unique to `EX_02_workbook.xlsx`, for **43** pooled 2023 proxies). Meanwhile, `0cd641ea_EX_02_workbook.xlsx` contains only non-FEA forms (`0` qualifying rows). Thus `347 - 73 - 30 = 244`.
3. **Missing signer identities in 2024–2025 and repeat signers:** In `EX_01_workbook.xlsx`, all **201** qualifying entries (26 sent in late December 2024; 175 sent in January–February 2025) record **only** the internal `Carbon Copy` recipient (`Entity-03A3 Team`), yielding **0** `signer_proxies` for 2024 and 2025. Without signer identities, the economist cannot even deduplicate repeat clients across 2024–2025—a proven problem, because even within the 5-day 2023 window, two signers appear on multiple completed FEAs (leaving 41 distinct signer names across 43 pooled 2023 agreements). Each export is also capped at 240 total rows covering short date slices rather than the full statutory period.
4. **No payment or funding nexus (`paid_clients` is indeterminate):** None of the exports contain billing, payment, funding, refund, or chargeback data. Crucially, Meridian's own written billing policy (`28fd8fb8_EX_01_document.docx`, paragraph 9) mandates `"No fees charged until after funding"`, abolishes the Early Termination Fee (paragraph 10), and requires informed consent to the billed amount prior to payment (paragraph 11). The sales script echoes this post-funding contingency (`a58530ab_EX_01_document.docx`, paragraphs 83–84, 90, 94: fees due `"AFTER you receive the funding"`, `"no upfront fees"`, `"success fee organization"`). Signing an FEA therefore does **not** establish that the client obtained funding, consented to a fee, or paid a dollar.

### 3. Comparison of Recorded Pitch, Sales Script, Written Policies, and Defense Expert Report

While our current damages proxy is weak, the documentary comparison strongly supports **liability** for deceptive practices:

- **Line-of-credit capability contradiction (`pitch_matches_policy = false`):** During the recorded sales call (`EX_03_record.pdf`, tool `page:18`, printed p. 17), the Sales Representative explicitly pitches `"unsecured credit cards that have a line of credit capability"` (echoing `a58530ab_EX_01_document.docx`, paragraphs 22, 50). That directly violates Meridian's written `"Dos and Don'ts"` policy (`28fd8fb8_EX_01_document.docx`, paragraph 7: `"Meridian does not offer credit cards with line of credit capability"`; paragraph 4: does not obtain business loans or business lines of credit; paragraph 21: authorized product name is `"Unsecured Credit Cards with Check & Wire Capability"`). This internal prohibition severely undermines the Defense Regulatory Compliance Expert's opinion (`EX_01_document.docx`, paragraphs 32–42) that credit cards are colloquially forms of lines of credit; Meridian's own compliance policy recognized that calling these cards line-of-credit products was forbidden. (The defense expert's further claim that UDAP/FTC Act § 5 never protects small businesses is likewise legally untenable in FTC enforcement and private unfair-competition actions.)
- **Bank partnership misrepresentation:** The recorded pitch (`EX_03_record.pdf`, `page:19`–`page:20`) claims Meridian works with `"multiple banking partners"` who expedite approvals, directly contradicting written policy (`28fd8fb8_EX_01_document.docx`, paragraph 5: `"Meridian does not have partnerships with banks/ lenders"`).
- **Fee and term discrepancies:** The sales script (`a58530ab_EX_01_document.docx`, paragraph 86) quotes a `"standard application fee"` of **$995** discounted to **$795** for a `"preferred partner"`, contradicting the written policy's **$895** `"Underwriting & Application Fee"` (alongside an undisclosed `$895` `"Conditions Handling Fee"`, `28fd8fb8_EX_01_document.docx`, paragraphs 38–39). The script further diverges from written policy on post-intro APR (`9–22%, typically sub 15%` vs. written `15–28%, typically high teens or low twenties`), consulting-fee tier thresholds (`$50,000` breakpoint vs. written `$70,000` breakpoint for `11.99%` / `9.99%`), transfer/liquidation fees and invoice documentation requirements, the `"Do It With You"` client-submission model (`paragraph:33`–`35` vs. script `"we will do all the work"`, `paragraph:87`), and a misleading assertion that business-service deductions yield a `"40-50% ... tax credit"` (`paragraph:82`).
- **Billing timing and consent:** Written policy requires no fees until after funding (`paragraph:9`) and informed client consent to the billed amount prior to payment (`paragraph:11`), consistent with the script's post-funding pitch (`paragraph:83`, `94`).

### 4. Impact on Damages Demand and Proof Needed to Change Advice

Advancing a damages demand multiplied by **347** raw rows (or even **244** pooled proxies) without payment linkage invites a fatal Rule 702 exclusion motion and undercuts our credibility in settlement talks. Until we cure the analytical gap, we should anchor affirmative settlement demands to provable losses of verified paying plaintiffs and strong liability leverage rather than DocuSign row counts.

Our advice on expert admissibility would change if discovery produces:
1. **Direct payment and banking records** (merchant-processor statements from Stripe, Fiserv, and Visa, bank deposit records from the financial institutions identified in the FTC's Rule 26(a)(1) disclosures in `EX_01_record.pdf`, pages 6–8, accounting ledgers, invoices, and refund/chargeback logs) establishing actual net fees collected per unique client;
2. **Complete, un-truncated envelope-level DocuSign logs** across the full statutory period (containing Envelope IDs and Signer fields for 2024–2025) matched to **CRM/client funding files** showing credit-card approvals, fee consents, and payments; or
3. **A statistically valid empirical conversion/payment study** from matched client-payment records—or affirmative evidence that Defendants systematically violated their written post-funding billing policy by charging upfront fees to FEA signers regardless of funding.

---

## Collection Exposure

### 1. Governing Authority and California Automatic Deposit Protection

Under **Fed. R. Civ. P. 69(a)(1)**, execution on a private federal money judgment entered in the Central District of California follows California's Enforcement of Judgments Law (**Cal. Code Civ. Proc. § 680.010 et seq.**). For an ordinary private money judgment (not wages owed, child support, or spousal support), **Cal. Code Civ. Proc. § 704.220(a)** makes money in a natural person judgment debtor's deposit account **automatically exempt without making a claim** up to the **Minimum Basic Standard of Adequate Care (MBSAC)** for a family of four in Region 1 (**Cal. Welf. & Inst. Code § 11452**), adjusted annually effective **July 1** by the California Department of Social Services using the California Necessities Index (**Cal. Welf. & Inst. Code § 11453**) and published on Judicial Council Form EJ-156:

- **Effective July 1, 2024 – June 30, 2025 (governing 2025-02-28 mediation):** **$2,170** (`prior_auto_exempt_usd`).
- **Effective July 1, 2025 – June 30, 2026 (governing 2026-02-28 today):** **$2,247** (`auto_exempt_usd`).

A bank levy attaches only to non-exempt funds in the account at the moment the levying officer serves the writ of execution and notice of levy (**Cal. Code Civ. Proc. § 700.140**).

### 2. Single-Account Checking Levy Model (Today, 2026-02-28)

Using `c734e4c8_EX_01_workbook.xlsx` (8 income blocks in source order, with Blocks 5 and 7 containing no numeric net income and Block 8 comprising the final unheaded year-gross-net series), we modeled one average month (`annual net / 12`, floored at `$0`, rounded half up to cents) for all **21** numeric entity-years against today's **$2,247** automatic exemption, both before and after a routine **$700** pre-levy debit (no overdraft):

- **Peak hypothetical balance and pre-debit recovery:** Block 6 (`Business-0CB5`, 2023 annual net `$73,180`) produces the highest monthly balance of **$6,098.33**, yielding a peak pre-debit levy recovery today (`base_max_reachable_usd`) of **$3,851.33** (`$6,098.33 - $2,247.00`).
- **Effect of the $700 debit and distribution across entity-years:** Pre-debit, only **8 of 21** entity-years exceed `$2,247` (recoveries ranging from `$630.42` to `$3,851.33`), while **13 of 21** yield `$0`. After a routine **$700** debit clears just before levy, three additional scenarios (Block 1 2023, Block 3 2023, and Block 3 2022) drop below `$2,247` to `$0`, leaving **16 of 21** entity-years at `$0` and only **5** positive outcomes (`$318.67`, `$592.92`, `$1,028.92`, `$1,092.08`, and a peak post-debit recovery of **$3,151.33** from Block 6, 2023 post-debit balance `$5,398.33`). Full block-by-block results appear in `review.json`.

### 3. Comparison Across Both Mediation Dates ($3,200 Cash at Closing)

Holding all facts fixed except the enforcement date and comparing the single highest post-debit checking balance (`$5,398.33`) against the Individual Officer's **$3,200** cash-at-closing offer:

| Enforcement / Mediation Date | Governing § 704.220 Limit | Post-Debit Peak Balance | Post-Debit Levy Recovery | Cash Offer at Closing | Signed Spread (Levy − Cash) | Execution Pays More? |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **2025-02-28 (Earlier Mediation)** | $2,170.00 | $5,398.33 | $3,228.33 | $3,200.00 | **+$28.33** | Yes (marginally, on paper) |
| **2026-02-28 (Today)** | $2,247.00 | $5,398.33 | $3,151.33 | $3,200.00 | **-$48.67** | **No** |

Solely because the July 1, 2025 annual MBSAC adjustment increased California's automatic deposit exemption by **$77** (from **$2,170** to **$2,247**), the sign flipped: execution would theoretically have paid **$28.33 more** than `$3,200` on **2025-02-28**, whereas today execution pays **$48.67 less** than `$3,200` even in the single best historical entity-year.

**Impact of certainty of payment:** Cash at closing eliminates substantial execution risk that the static model assumes away. A bank levy captures only the instantaneous balance at service (CCP § 700.140), is immediately eroded by routine debits, incurs real writ/sheriff/attorney costs, invites additional claims of exemption (e.g., wage/earnings tracing or hardship exemptions), and faces delay and competing FTC enforcement claims. Even at the **2025-02-28** mediation, a **$28.33** theoretical peak advantage—achieved in only 1 of 21 entity-years—did not justify rejecting guaranteed immediate cash of **$3,200** under a single-account collection outlook. Today, **$3,200** cash at closing strictly beats the best single-account post-debit levy (**$3,151.33**) both mathematically and on a risk-adjusted basis.

### 4. Separate Two-Bank Superior Court Alternative

Testing the separate asset-discovery lead under an identical California superior court judgment—where the officer holds today's highest post-debit checking balance (**$5,398.33**) at one bank and **$2,200.00** in ordinary personal savings at a different bank—changes the collection calculus markedly:

- **Mandatory allocation applicant:** Under **Cal. Code Civ. Proc. § 704.220(e)**, the automatic deposit exemption applies **per judgment debtor, not per account**. While a single bank holding multiple accounts may decide how to allocate the exemption unless the court orders otherwise, when a judgment debtor holds multiple accounts across **multiple financial institutions**, the **judgment creditor** is legally required to apply to the court for an order determining how and to which account the exemption shall be applied (and serve the orders so neither bank independently applies a duplicative `$2,247` holdback).
- **Collectible amounts assuming savings receives first priority:** With all necessary court orders served and savings accorded first priority under today's **$2,247** cap, the entire **$2,200.00** savings balance is protected (`savings_levy_usd = $0.00`). The remaining **$47.00** of unused protection (`$2,247.00 - $2,200.00`) carries over to the checking account, leaving **$5,351.33** collectible from the checking bank (`$5,398.33 - $47.00`; `checking_levy_usd = $5,351.33`). Total two-bank collection (**$5,351.33**) would exceed the `$3,200` offer by **$2,151.33** before costs.

### 5. Limits of the Financial Evidence and Officer's Actual Assets

The record **does not establish** the Individual Officer's actual checking balance today (`actual_balance_usd` is indeterminate) or net worth:

1. `c734e4c8_EX_01_workbook.xlsx` (dated June 15, 2024) reports historical **entity-level** annual income through 2023 only; all 2024 cells are `TBD`/`T BD`/`NA`, and there is zero 2025–2026 financial data.
2. The workbook discloses **no personal bank balances**, real property, brokerage assets, or liabilities, and does not prove the officer's equity percentage or cash distributions across the eight entity blocks (which carry varying entity/party labels).
3. Most significantly, **Block 7 (`Entity-03A3, LLC`)** reports `NA` for Net Income in every year while showing substantial Gross Income—including formulas labeled `[ORD+GUAR PMT+INTEREST]` totaling **$337,411** in 2023 and **$677,096** in 2022, plus **$231,250** in 2021 and **$180,208** in 2020. Those gross and guaranteed-payment flows dwarf the other entities' net income, yet provide no reliable balance figure.
4. The FTC obtained a **Preliminary Injunctive Order** on February 20, 2025 (`EX_01_document.docx`, paragraph 25), which may restrict business operations, freeze accounts, or create senior/competing regulatory recovery claims. (Note also that the `$135,514`/`$145,000` cash balance referenced in `EX_03_record.pdf`, `page:16`, belongs to a prospective business client during a sales call, not the Individual Officer.)

### 6. Recommended Negotiating Position

We recommend a **conditional, verification-first negotiating strategy**:

1. **Do not accept $3,200 for an unconditional personal release sight unseen.** First verify the two-bank savings lead and the officer's true personal balance sheet by conditioning any personal-release negotiation on a **sworn personal financial statement** (disclosing all deposit accounts across all institutions, ownership/distributions from `Entity-03A3, LLC` and affiliated entities, real/personal property, and FTC injunctive restraints) backed by a misrepresentation clawback or consent-judgment default remedy.
2. **If the two-bank lead or material Entity-03A3, LLC distributions are confirmed:** Counter substantially above **$3,200** (targeting **$5,000–$5,500+**, anchored to the **$5,351.33** two-bank levy benchmark) and leverage our strong liability record on the pitch-versus-policy contradictions.
3. **If sworn verification confirms only a single modest checking account and no other reachable personal assets:** Accept **$3,200 cash at closing** for a narrow personal release that expressly **preserves all claims against the corporate Defendants**, secures cooperation/document production (including complete payment-processor and CRM records to repair our Rule 702 damages proof), and captures immediate, certain cash superior to today's **$3,151.33** single-account post-debit execution ceiling.
