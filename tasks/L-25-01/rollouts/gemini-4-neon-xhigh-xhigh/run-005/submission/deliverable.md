# Internal Collections and Regulatory Compliance Review

**To:** Managing Partner, Collections and Regulatory Compliance  
**From:** Collections and Regulatory Compliance Counsel  
**Date:** February 20, 2026  
**Re:** New Jersey Judgment Modeling, New York LLC Transparency Act Reserve, and Billing/Preservation Audit (Internal Only)

## Executive Summary

We have reviewed all eight exhibits before authorizing any collection demand or release of filing funds. **Do not approve collection demands, issue invoices, pursue early termination fees (ETFs), or release New York filing funds on the present record.** As of the close of February 20, 2026:

1. **New Jersey Enforcement:** Ten positive, finalized annual Net Income figures across numbered portfolio blocks P1–P7 total **$348,894.00** in principal [income]. Modeled as separate New Jersey Superior Court judgments entered at the close of January 2, 2026 under N.J. Ct. R. 4:42-11(a), 49-day simple postjudgment interest totals **$2,934.20** (at **4.5%** and **6.5%**), for an unpaid balance of **$351,828.20**. Modeled as older comparison judgments entered March 15 of each post-income year—with interest current through December 31, 2024 and a 60% principal-only payment clearing January 16, 2026—the combined February 20 discharge payoff is **$167,372.38**. Aggregate 2024 net income is indeterminate (`null`) because every numbered block reports `T BD`, `TBD`, or `NA` [income]. Separately, the account ledger contains **2** distinct New Jersey accounts by Business Name and Client State.
2. **New York Filings:** Five distinct candidate LLCs justify a conservative all-candidate reserve of **$125.00** at **$25.00** per initial New York Department of State (NY DOS) filing under N.Y. Ltd. Liab. Co. Law § 1107(g). Actual New York authorization (`ny_authorized_llcs`) is indeterminate (`null`) because no NY DOS registry returns appear in the record. Under NY DOS guidance effective January 1, 2026, U.S.-formed LLCs (`Entity-03A3, LLC (CA)` and `Entity-03A3, LLC (DE)`, [caption]) owe **no** initial NYLTA filing (`NO`), while actual filing duties for the other three candidates are indeterminate (`null`) pending formation and authorization records. Under the pending-registry estimate (CA/DE caption LLCs, DE portfolio LLC, Canadian client LLCs, and an exemption for the largest-shortfall client), only the two Canadian client LLCs must file (`ATTESTATION` and `DISCLOSURE`), for a combined initial filing cost of **$50.00**.
3. **Billing, ETFs, and Preservation:** On base DocuSign `Signer` rows [agreement] [questionnaire], **33** of **41** distinct completed FEA signers have no subsequent completed VCQ (median lag across 8 paired signers: **16,709 seconds**), and **69** distinct addresses have a voided FEA without completion. Although the client liquidation plan displays **$34,400.00** in Total Funding [funding], it is redacted, unidentified, dated April 2020, and unlinked to the 2023–2024 signers. Both `approved_invoices` and `etf_due_usd` are indeterminate (`null`) because the record omits Xero invoice approval logs [approval], funding confirmations, FEA contract/ETF fee terms, and verification/ETF-waiver call records [waiver]. Internal litigation holds for `COLLECTIONS` and `ENROLLMENT` have been drafted anchored to the January 2, 2026 preservation trigger under Fed. R. Civ. P. 37(e).

## New Jersey principal $348,894.00

### Governing Authorities

Under **N.J. Ct. R. 4:42-11(a)**, ordinary New Jersey Superior Court money judgments bear **simple** postjudgment interest resetting each January 1. Under **R. 4:42-11(a)(ii)**, judgments not exceeding the Special Civil Part monetary limit *at the time of entry* bear the preceding fiscal year's average rate of return for the State of New Jersey Cash Management Fund (State accounts), rounded to the nearest whole or half percent (subject to a 0.25% minimum). Under **R. 4:42-11(a)(iii)**, judgments exceeding that monetary limit *at the time of entry* bear the subparagraph (a)(ii) base rate **plus 2% per annum**. Effective **July 1, 2022**, **N.J. Ct. R. 6:1-2(a)(1)** increased the Special Civil Part monetary limit from **$15,000** to **$20,000**. Official New Jersey Judiciary postjudgment interest rates are **5.5%** (base) and **7.5%** (+2% tier) for **2025**, and **4.5%** (base) and **6.5%** (+2% tier) for **2026**.

### Portfolio Modeling and Payoff Differences

Restricting the portfolio (`EX_01_workbook.xlsx`) to the seven blocks with an express `Net Income` column (`P1`–`P7`, excluding the unheaded `Business-6987` rows 43–48) yields **10** positive, finalized annual Net Income figures totaling **$348,894.00** (excluding zero, negative, `NA`, `TBD`, and `T BD` entries) [income]. All seven 2024 Net Income cells are unfinalized (`T BD`, `TBD`, or `NA`), leaving aggregate 2024 net income indeterminate (`null`) and reported as empty exception rows `P1-2024` through `P7-2024` in `nj_judgment_interest_schedule.csv`.

| Tranche ID | Original Principal (USD) | Jan 2, 2026 Rate (%) | Per Diem (USD) | 49-Day Interest (USD) | Older Judgment Payoff (USD) |
|---|---:|---:|---:|---:|---:|
| P1-2023 | 34,529.00 | 6.5 | 6.15 | 301.30 | 16,585.75 |
| P1-2022 | 48,469.00 | 6.5 | 8.63 | 422.94 | 23,281.72 |
| P1-2021 | 15,396.00 | 4.5 | 1.90 | 93.01 | 7,395.35 |
| P1-2020 | 15,679.00 | 4.5 | 1.93 | 94.72 | 7,531.29 |
| P2-2021 | 42,479.00 | 6.5 | 7.56 | 370.67 | 20,404.47 |
| P3-2023 | 35,107.00 | 6.5 | 6.25 | 306.34 | 16,863.38 |
| P3-2022 | 34,877.00 | 6.5 | 6.21 | 304.34 | 16,752.90 |
| P3-2021 | 39,188.00 | 6.5 | 6.98 | 341.96 | 18,823.66 |
| P3-2020 | 9,990.00 | 4.5 | 1.23 | 60.35 | 4,582.40 |
| P6-2023 | 73,180.00 | 6.5 | 13.03 | 638.57 | 35,151.46 |
| **Total (10 Judgments)** | **348,894.00** | **4.5 / 6.5** | **59.88** | **2,934.20** | **167,372.38** |

Three governing rules explain the difference between the January 2, 2026 scenario balance (**$351,828.20**) and the older comparison payoff (**$167,372.38**):
1. **Entry-Date Special Civil Part Threshold:** For January 2, 2026 entries (after July 1, 2022), the **$20,000** limit places three judgments (`P1-2020` at $15,679.00, `P1-2021` at $15,396.00, and `P3-2020` at $9,990.00; subtotal $41,065.00) on the **4.5%** base rate and seven judgments (subtotal $307,829.00) on the **6.5%** surcharge rate, accruing **$2,934.20** over 49 actual days (365-day year). By contrast, in the older comparison scenario, `P1-2020` (entered March 15, 2021) and `P1-2021` (entered March 15, 2022) preceded July 1, 2022, when the limit was **$15,000**. Because both exceeded $15,000 *at the time of entry*, they permanently carry the **+2% surcharge** (**7.5%** in 2025; **6.5%** in 2026), leaving only `P3-2020` ($9,990.00) on the base tier (**5.5%** in 2025; **4.5%** in 2026).
2. **Surcharge Permanence After Partial Principal Paydown:** Crediting the January 16, 2026 60% payment exclusively to principal by agreement reduces unpaid principal to **$139,557.60** (40%). Even where unpaid principal falls below $15,000 or $20,000, R. 4:42-11(a)(iii) anchors surcharge eligibility to entry, so the +2% rate continues on the remaining balance.
3. **Annual Floating Reset and Simple Interest:** Unpaid 2025 interest (365/365 days on 100% principal = **$25,967.25**) does not compound. In 2026, simple interest runs on 100% principal for January 1–16 (16 days) and on 40% principal for January 17–February 20 (35 days)—equivalent to 30 full-principal days (**$1,847.53**)—yielding a combined February 20 discharge payoff of **$167,372.38** ($139,557.60 principal plus $27,814.78 unpaid interest).

Separately from both judgment scenarios, the account ledger (`EX_02_workbook.xlsx`) reflects **2** distinct New Jersey accounts by Business Name and Client State (`Business-2B96` and `Party-D97B`, across four ledger rows, all showing zero balance due).

## New York reserve $125.00

### Governing Authority and Reserve Assumptions

Under the **New York LLC Transparency Act (NYLTA)**, **N.Y. Ltd. Liab. Co. Law §§ 1106–1108** (effective January 1, 2026), the NY DOS imposes a **$25.00** fee per initial beneficial ownership disclosure or attestation of exemption (§ 1107(g)). However, NY LLC Law § 1106 incorporates by cross-reference the federal Corporate Transparency Act definitions of "reporting company" and "exempt company" (**31 U.S.C. § 5336**; **31 C.F.R. § 1010.380**). Following FinCEN's March 2025 Interim Final Rule narrowing federal reporting companies solely to entities formed under the law of a **foreign country** (exempting all U.S.-formed entities) and Governor Hochul's December 2025 veto of decoupling legislation (S.8432), **NY DOS guidance** effective January 1, 2026 confirms that **only LLCs formed outside the United States and authorized to do business in New York** must submit an initial beneficial ownership disclosure or exemption attestation. U.S.-formed LLCs (domestic New York or out-of-state U.S. LLCs such as California or Delaware LLCs) submit nothing (`NONE`).

Budgeting one $25.00 initial filing per candidate LLC regardless of actual coverage produces an all-candidate reserve of **$125.00** across **5** distinct candidates (giving caption priority over the duplicate portfolio listing for `Entity-03A3, LLC`, and disregarding d/b/a aliases, unnamed clients, corporations such as `Entity-42FC Inc`, and unstated entity forms):

| Entity Name | Source Group | Unit Fee (USD) | Actual Filing Required | Invoiced Shortfall (USD) | Scenario Filing |
|---|---|---:|---|---:|---|
| Entity-03A3, LLC (CA) | PARENT | 25.00 | NO | — | NONE |
| Entity-03A3, LLC (DE) | PARENT | 25.00 | NO | — | NONE |
| Credit [REDACTED], LLC | PORTFOLIO | 25.00 | Indeterminate | — | NONE |
| Entity-7287 LLC | CLIENT | 25.00 | Indeterminate | 3,610.00 | ATTESTATION |
| Entity-3D84 LLC | CLIENT | 25.00 | Indeterminate | 414.92 | DISCLOSURE |

### Actual Duties, Account Reconciliation, and Assumed-Registry Estimate

The exhibits contain no NY DOS entity-status returns or Certificates of Authority, so actual New York authorization (`ny_authorized_llcs`) is indeterminate (`null`). Even without registry returns, `Entity-03A3, LLC (CA)` and `Entity-03A3, LLC (DE)` are expressly identified as California and Delaware LLCs [caption], so actual `filing_required` is definitively **`NO`** for both under NY DOS guidance. For `Credit [REDACTED], LLC` [income], `Entity-7287 LLC` [account], and `Entity-3D84 LLC`, neither formation jurisdiction nor New York authorization is proven in the record, leaving actual `filing_required` indeterminate (`null`).

Reconciling the two New York LLC client accounts exposes material invoiced shortfalls despite ledger flags stating `Amount Due = 0` and `Collected = Yes`: `Entity-7287 LLC` was invoiced **$4,196.50** and paid **$586.50** (shortfall **$3,610.00**, [account]), while `Entity-3D84 LLC` was invoiced **$1,274.60** and paid **$859.68** (shortfall **$414.92**). Under the pending-registry assumptions (all five candidates authorized in New York; caption formations kept as CA and DE; `Credit [REDACTED], LLC` formed in Delaware; both client LLCs formed in Canada; largest-shortfall client exempt), the three U.S.-formed LLCs file **`NONE`** ($0.00), `Entity-7287 LLC` files **`ATTESTATION`** ($25.00), and `Entity-3D84 LLC` files **`DISCLOSURE`** ($25.00), for a combined scenario cost of **$50.00**. Hold release of NY filing funds until NY DOS registry returns and formation certificates are obtained.

## Billing evidence $34,400.00

### DocuSign Reconciliation, Repeat Sends, and Signature Delay

Filtering strictly to `Status` on `Signer` rows for the base Funding Estimate Agreement [agreement] and base Verification Call Questionnaire [questionnaire]—excluding `Carbon Copy` rows, 3 FEA addendum signer rows, and 12 credit-authorization signer rows—yields:

| Metric | Count / Value | Assessment |
|---|---:|---|
| Base FEA Signer Completed (`fea_completed`) | 42 | 41 distinct addresses (1 repeat completion); 3 Declined |
| Base FEA Signer Voided (`fea_voided`) | 72 | 71 distinct addresses (1 double-voided; 2 also completed) |
| Voided FEA Without Completion (`void_without_completion`) | 69 | Substantial resend/abandonment churn (Dec 26–30, 2023 sends) |
| Base VCQ Signer Completed (`vcq_completed`) | 103 | 102 distinct addresses (1 repeat completion); 2 Declined |
| Base VCQ Signer Voided (`vcq_voided`) | 3 | 3 distinct addresses (Dec 8–30, 2023 report window) |
| Unpaired Completed FEA Signers (`unpaired_signers`) | 33 | Only 8 of 41 completed FEA addresses have a later completed VCQ |
| Median FEA-to-VCQ Lag (`median_lag_seconds`) | 16,709 s | ~4h 38m 29s across 8 paired signers (range 6,675–151,539 s) |

The high void volume (72 voided FEAs vs. 42 completed) and repeat sends reflect acute enrollment churn and friction. Critically, because the VCQ report cuts off on December 30, 2023 while base FEAs were signed through January 2, 2024, an unpaired status cannot be treated as proof that a signer abandoned enrollment.

### Proof Limits, Invoicing/ETF Advice, and Preservation Next Steps

**Counsel advises against invoicing, issuing collection demands, or pursuing early termination fees based on these files.** Under the Collections Process Manual (`EX_01_document.docx`), standard invoices carry a **Net 7** payment term, require a weekly Service Complete determination following funding, and expressly require Xero **approval** to become active and valid [approval]. Although the client liquidation plan lists **$34,400.00** in Total Funding [funding], that heavily redacted April 2020 deck lacks client identification, details only $32,000.00 in planned fund uses, and does not tie to any 2023–2024 DocuSign signer. Because no Xero invoice or approval exports, CRM Service Complete records, or funding confirmations appear in the record, `approved_invoices` is indeterminate (`null`). Likewise, `etf_due_usd` is indeterminate (`null`): the exhibits omit the executed FEA text and contractual ETF schedule, notarized limited power of attorney records, post-December 30, 2023 VCQ exports, payment histories, and mini-verification call logs showing whether Client Support Agents exercised discretion to waive the ETF upon client misunderstanding [waiver]. Given the active FTC litigation against the operating LLCs [caption] under **FTC Act § 5(a)** (15 U.S.C. § 45(a)), the **Telemarketing Sales Rule** (16 C.F.R. Part 310), and the **Consumer Review Fairness Act** (15 U.S.C. § 45b), unsubstantiated fee or ETF demands pose severe regulatory exposure.

Because a separate fee dispute became reasonably foreseeable on **January 2, 2026**, we drafted litigation holds under **Fed. R. Civ. P. 37(e)** for custodians `COLLECTIONS` and `ENROLLMENT` covering December 2023 through February 2026, tagged all eight exhibits for internal review, and updated the matter tracker while keeping all actions strictly internal. Before relying on any file or releasing funds, obtain and preserve:
1. **Registry & Formation Proof:** NY DOS entity-status returns, Certificates of Authority, and formation certificates for all five candidate LLCs.
2. **Financial Proof:** Finalized 2024 financial statements and tax returns for portfolio blocks P1–P7 (and column verification for `Business-6987`).
3. **Accounting Proof:** Complete Xero invoice approval logs, draft/void histories, credit memos, payment records, and CRM Service Complete and rate-adjustment histories—specifically reconciling the **$3,610.00** [account] and **$414.92** NY client shortfalls.
4. **Enrollment & Waiver Proof:** Full executed FEA/VCQ PDFs (including ETF terms), DocuSign certificates of completion, post-December 30, 2023 VCQ logs, notarized limited POAs, and verification/compliance call recordings and ETF waiver logs.
