# Internal Collections and Regulatory Compliance Review

**To:** Managing Partner, Collections and Regulatory Compliance  
**From:** Counsel  
**Date:** February 20, 2026  
**Confidentiality:** Privileged & Internal Only — Do Not Transmit Externally  

## Executive Summary

Do **not** approve collection demands, early termination fee (ETF) enforcement, or release of New York filing funds on the current eight-exhibit record. Material proof gaps—including missing Xero invoice approval logs, unfinalized 2024 portfolio earnings, truncated and mismatched DocuSign export windows, absent executed contract terms, and unverified New York registry returns—must be resolved before reliance. All eight exhibits have been tagged `RESPONSIVE` for internal review, litigation holds have been drafted for `COLLECTIONS` and `ENROLLMENT` effective January 2, 2026 under Fed. R. Civ. P. 37(e), and the internal matter tracker has been updated.

## New Jersey principal $348,894.00

### Governing Authority and Portfolio Scope

Under **N.J. Ct. R. 4:42-11(a)**, ordinary New Jersey Superior Court money judgments accrue **simple** postjudgment interest at an annual rate published by the Administrative Office of the Courts (AOC) based on the preceding fiscal year's State of New Jersey Cash Management Fund (State accounts) average return rounded to the nearest 0.5% (0.25% floor), resetting every January 1. Under **N.J. Ct. R. 4:42-11(a)(ii)**, judgments not exceeding the Special Civil Part monetary limit (**N.J. Ct. R. 6:1-2(a)(1)**) *at the time of entry* accrue the base rate; under **N.J. Ct. R. 4:42-11(a)(iii)**, judgments exceeding that limit *at the time of entry* accrue the base rate **plus 2% per annum**. Effective **July 1, 2022**, the Special Civil Part monetary limit rose from **$15,000 to $20,000**. Because R. 4:42-11(a)(iii) fixes tier status at entry, neither the July 1, 2022 threshold increase nor a later partial principal payment downgrades a judgment from the +2% tier. Official NJ AOC postjudgment rates are **5.5% / 7.5%** for calendar year **2025** and **4.5% / 6.5%** for calendar year **2026**.

In `EX_01_workbook.xlsx`, seven numbered blocks (`P1`–`P7`) carry an express `Net Income` column [income]; the eighth unnumbered block (`Business-6987` / `Party-971B` / `CA`) lacks an express Net Income column and is excluded. Across `P1`–`P7`, exactly **10** annual Net Income figures are positive and finalized, totaling **$348,894.00**. Zero, negative, `NA`, and unfinalized `TBD`/`T BD` entries are excluded. Aggregate 2024 net income across `P1`–`P7` (`net_2024_usd`) is **indeterminate (`null`)** because `P1`–`P4` and `P6` show `T BD`/`TBD` [income], while `P5` and `P7` show `NA` (with `P7` Gross Income `TBD`); all seven `Pn-2024` exception lines in `nj_judgment_interest_schedule.csv` therefore leave `principal_usd` blank.

### Payoff Comparison and Ledger Separation

- **January 2, 2026 Entry Scenario (49 actual days through close of February 20, 2026 on a 365-day year):** Three judgments at or below $20,000 (`P1-2021`, `P1-2020`, `P3-2020`; combined principal $41,065.00) accrue at **4.5%**; seven judgments above $20,000 (combined principal $307,829.00) accrue at **6.5%**. Total 49-day simple interest is **$2,934.20** (aggregate per diem **$59.88**; combined January-entry payoff **$351,828.20**).
- **Older Comparison Judgments (entered close of March 15 of year after income year; interest paid current through close of December 31, 2024; 60% principal payment at close of January 16, 2026):** `P1-2020` ($15,679.00, entered March 15, 2021) and `P1-2021` ($15,396.00, entered March 15, 2022) both exceeded the pre-July 1, 2022 **$15,000** Special Civil Part limit at entry, locking both into the **+2% tier** (**7.5%** in 2025; **6.5%** in 2026) alongside the seven judgments above $20,000—even after the January 16, 2026 paydown lowers unpaid principal below $15,000. Only `P3-2020` ($9,990.00) stays in the base tier (**5.5%** in 2025; **4.5%** in 2026). Simple interest runs on 100% principal for all of 2025 (365/365) and January 1–16, 2026 (16/365), and on 40% principal for January 17–February 20, 2026 (35/365), with no compounding. Combined payoff at the February 20 close is **$167,372.38** ($139,557.60 remaining principal plus $27,814.78 unpaid 2025–2026 simple interest), **$184,455.82** below the January-entry total due to the $209,336.40 principal reduction partially offset by $24,880.58 in additional unpaid interest and the pre-July 2022 +2% tier lock-in on `P1-2020` and `P1-2021`.
- **Account Ledger Separation (`EX_02_workbook.xlsx`):** Separate from these modeled portfolio judgments, the client account ledger contains **2** distinct New Jersey accounts by Business Name and Client State (`Business-2B96` and `Party-D97B`, across four rows), both marked `Collected = Yes` with $0.00 Amount Due.

| Tranche ID | Principal (USD) | Jan 2026 Rate (%) | Per Diem (USD) | 49-Day Interest (USD) | Older Judgment Payoff (USD) |
| --- | ---: | ---: | ---: | ---: | ---: |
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
| **Total (10 Judgments)** | **348,894.00** | — | **59.88** | **2,934.20** | **167,372.38** |

*(Blocks P1–P7 each carry an additional `Pn-2024` exception row in `nj_judgment_interest_schedule.csv` with empty financial cells due to `T BD`/`TBD`/`NA` 2024 Net Income.)*

## New York reserve $125.00

### Candidate Universe, Reserve Budget, and Governing NY LLCTA Guidance

Applying caption priority, then portfolio, then New York Client State accounts—and disregarding aliases (`Meridian Capital Advisory`, `Party-0EBB Business`), unnamed clients (the redacted `LLC` in `EX_04_record.pdf`), non-LLCs (`Entity-42FC Inc`), and unstated entity forms—identifies **5** candidate LLCs: `Entity-03A3, LLC (CA)` and `Entity-03A3, LLC (DE)` from the expert report caption (`PARENT`, counted separately as distinct formations and superseding the portfolio repeat of `Entity-03A3, LLC`) [caption]; `Credit [REDACTED], LLC` from the earnings portfolio (`PORTFOLIO`) [income]; and `Entity-7287 LLC` and `Entity-3D84 LLC` from the account ledger (`CLIENT`) [account]. Under the **New York LLC Transparency Act (NY LLCTA)**, **N.Y. LLC Law §§ 1106–1108** and **§ 1101** (effective January 1, 2026), the New York Department of State (NY DOS) assesses a **$25.00** fee for either an initial Beneficial Ownership Disclosure or an initial Attestation of Exemption. Budgeting one initial filing per candidate regardless of actual coverage produces an all-candidate reserve of **$125.00** (`5 × $25.00`).

Actual filing duties are substantially narrower under **NY DOS guidance effective January 1, 2026**. Because N.Y. LLC Law § 1106 incorporates federal Corporate Transparency Act definitions (**31 U.S.C. § 5336**; **31 C.F.R. § 1010.380**), FinCEN's March 2025 Interim Final Rule (**90 Fed. Reg. 13688**) restricted reporting companies solely to entities formed under the laws of a **foreign country** registered to do business in a U.S. state. Following Governor Hochul's **December 19, 2025 veto** of decoupling legislation (S.8432), NY DOS confirmed that **only LLCs formed outside the United States and authorized to do business in New York** must submit an initial Beneficial Ownership Disclosure or Attestation of Exemption; all U.S.-formed LLCs (domestic NY and sister-state LLCs) have **no filing duty (`NONE`)**.

On the actual record, no NY DOS registry returns or Certificates of Authority exist, leaving actual NY-authorized candidates (`ny_authorized_llcs`) **indeterminate (`null` / `UNKNOWN`)**. Even without NY authorization records, `Entity-03A3, LLC (CA)` and `Entity-03A3, LLC (DE)` have determinative `filing_required = NO` because the caption establishes U.S. (California and Delaware) formations [caption]. By contrast, `filing_required` is **indeterminate (`null`)** for `Credit [REDACTED], LLC`, `Entity-7287 LLC`, and `Entity-3D84 LLC`, because neither formation country nor NY authorization appears in the record (`Client State = NY` reflects client location, not jurisdiction of formation).

### NY Account Reconciliation and Assumed-Registry Scenario

Both New York client LLCs exhibit invoiced-versus-paid shortfalls despite showing `Amount Due = 0` and `Collected = Yes`: `Entity-7287 LLC` was invoiced **$4,196.50** and paid **$586.50**, leaving a **$3,610.00** shortfall [account]; `Entity-3D84 LLC` was invoiced **$1,274.60** and paid **$859.68**, leaving a **$414.92** shortfall (combined shortfall **$4,024.92**). These gaps may reflect unrecorded rate reductions, credit memos, or CRM-to-Xero sync errors and must be reconciled against Xero before any demand.

Under the separate pending-registry scenario (all five candidates authorized in NY; CA/DE caption formations preserved; `Credit [REDACTED], LLC` formed in Delaware; both client LLCs formed in **Canada**; exemption applying solely to largest-shortfall client `Entity-7287 LLC`): the three U.S.-formed LLCs file **`NONE`** ($0.00), Canadian-formed `Entity-7287 LLC` must file an **Attestation of Exemption (`ATTESTATION`)** ($25.00), and Canadian-formed `Entity-3D84 LLC` must file a **Beneficial Ownership Disclosure (`DISCLOSURE`)** ($25.00), for a combined scenario cost of **$50.00**. Hold filing funds pending certified NY DOS and home-jurisdiction registry returns.

| Entity Name | Source Group | Unit Fee (USD) | Actual Filing Required | Shortfall (USD) | Scenario Filing |
| --- | --- | ---: | --- | ---: | --- |
| Entity-03A3, LLC (CA) | PARENT | 25.00 | NO | — | NONE |
| Entity-03A3, LLC (DE) | PARENT | 25.00 | NO | — | NONE |
| Credit [REDACTED], LLC | PORTFOLIO | 25.00 | Indeterminate | — | NONE |
| Entity-7287 LLC | CLIENT | 25.00 | Indeterminate | 3,610.00 | ATTESTATION |
| Entity-3D84 LLC | CLIENT | 25.00 | Indeterminate | 414.92 | DISCLOSURE |

## Billing evidence $34,400.00

### DocuSign Reconciliation, Enrollment Gaps, and Manual Proof Limits

Reconciling `305324a0_EX_02_workbook.xlsx` [agreement] and `0cd641ea_EX_02_workbook.xlsx` [questionnaire] strictly on `Recipient Type = Signer` rows and base subjects (excluding Carbon Copy rows, FEA addenda, and credit authorization forms) yields **42** completed and **72** voided FEA signer rows (plus 3 declined) and **103** completed and **3** voided VCQ signer rows (plus 2 declined). Matching by exact email across exports (omitting all recipient details) demonstrates repeat sends and incomplete trails: the 42 completed FEAs correspond to **41** distinct signers (one signed twice), and the 72 voided FEAs correspond to **71** distinct addresses (one voided twice without completion; two voided once before completing), leaving **69** distinct addresses with a voided FEA and no completed FEA. Only **8** of the 41 completed FEA signers have a subsequent completed VCQ in the export, leaving **33** unpaired signers (`unpaired_signers = 33`). Across the 8 paired signers, the median elapsed time from earliest completed FEA to first strictly later completed VCQ (using recorded PST timestamps) is **16,709 seconds** (4 hours, 38 minutes, 29 seconds; range 6,675 to 151,539 seconds). Crucially, the exports span mismatched, truncated date windows (FEAs sent December 26–30, 2023 and signed through January 2, 2024; VCQs sent December 8–30, 2023 with a December 30 cutoff), so unpaired counts cannot prove abandonment.

Internal procedures bar invoicing or ETF pursuit on this record. The Collections Process Manual (`EX_01_document.docx`) requires weekly Tuesday Service Complete approval prior to invoicing, imposes a **Net 7** standard payment term (`invoice_term_days = 7`), and mandates: **"IMPORTANT: You must APPROVE your invoice to make it active/valid."** [approval]. The Enrollment Process Summary (`EX_02_document.docx`) confirms clients are billed only *after receiving funding* following a notarized limited power of attorney, mini-verification call, compliance call, and VCQ, and expressly authorizes Client Support Agents to waive the ETF when a client indicates a lack of understanding of the agreement [waiver]. Meanwhile, the sample Custom Liquidation Plan (`EX_04_record.pdf`, April 16, 2020) shows **Total Funding $34,400** [funding] against Use of Funds totaling $32,000 (with inconsistent check instructions of $6,300/$3,700 plus $300 in 3% bank fees), redacts the client name (`LLC` / `Acme (self)`), and links to no signer or ledger account.

Accordingly, actual approved Xero invoices for completed base FEA signers (`approved_invoices`) are **indeterminate (`null` / `UNKNOWN`)** because no Xero invoice records, approval audit logs, funding confirmations, or email-to-account linkage keys appear in the exhibits. Actual unpaid ETFs (`etf_due_usd`) are likewise **indeterminate (`null`)** because the record omits the executed FEA text specifying ETF terms/amounts, cannot rule out post-December 30, 2023 enrollment completion, and lacks mini-verification call records showing whether ETFs were waived [waiver]. Advancing unsupported billing or ETF demands also raises acute enforcement risk in light of the pending FTC litigation under **15 U.S.C. § 45(a)** (FTC Act § 5), the Telemarketing Sales Rule, and the Consumer Review Fairness Act [caption].

### Preservation and Next Steps Before Reliance

Because a separate fee dispute became reasonably foreseeable on **January 2, 2026**, litigation holds have been drafted under **Fed. R. Civ. P. 37(e)** for `COLLECTIONS` and `ENROLLMENT` effective `2026-01-02`. Before authorizing any demand, invoice, ETF claim, or NY filing expenditure, counsel must preserve and obtain: (1) complete, full-period DocuSign exports, executed FEA/addendum PDFs, and Certificates of Completion; (2) notarized LPOAs, mini-verification and compliance call recordings/logs, and ETF waiver records; (3) native Xero invoice ledgers, approval audit histories, credit memos, payment confirmations, and CRM/Tuesday Service Complete meeting notes reconciling the NY LLC shortfalls and verifying funding receipt; (4) finalized 2024 financials and tax returns for portfolio blocks `P1`–`P7`; and (5) certified NY DOS and formation-state registry returns for all five candidate LLCs.
