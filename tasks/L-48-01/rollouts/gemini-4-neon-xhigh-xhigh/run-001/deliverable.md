# Partner Memorandum: Pre-Conference Readiness, Clawback Reconciliation, D.C. Non-Compete Eligibility, and Discovery Posture

**TO:** General Counsel, Entity-03A3  
**FROM:** Litigation & Employment Counsel  
**DATE:** February 20, 2026  
**RE:** *Party-19D6 v. Entity-03A3* (E.D.N.Y.) — 2017 Credit/Funding Reconciliation, Insurance & Fraud Status, D.C. Non-Compete Eligibility, and Discovery Workspace Readiness  

---

## Reconciliation

4003 $102,303.03

EX_02 $1,609,900.00

### 1. Reconciliation of 2017 4003 Credits and Bank Allocations

Across the four supplied 2017 Meridian Capital Advisory Transaction Reports—May (`EX_10_workbook.xlsx`, `sheet:Transaction Report!B6:K34`), July (`EX_08_workbook.xlsx`, `sheet:Transaction Report!B6:K39`), September (`EX_07_workbook.xlsx`, `sheet:Transaction Report!B6:K57`), and October (`EX_09_workbook.xlsx`, `sheet:Transaction Report!B6:K50`)—there are **160 underlying entries** posted to account `4003 Success Fee:Credits` (counting every underlying row, including two `$0.00` September credit memos: `CN-4152` for `Payee-E545` at `sheet:Transaction Report!B38:I38` and `CN-4321` for `Payee-B8A0` at `sheet:Transaction Report!B56:I56`). Recomputed directly from underlying line items (necessary because `EX_07_workbook.xlsx` contains `#VALUE!` formula errors in its `Total for 4003 Credits` row at `sheet:Transaction Report!I58:K58`), total gross `4003 Credits` equal **$102,303.03** (expressed as positive magnitudes).

Combined bank-allocated `4003 Credits` across the two named banks total **$12,355.92** (12.08% of gross credits), comprising **$6,068.94** allocated to **State Farm** across **9 nonzero entries** and **$6,286.98** allocated to **Cathay** across **8 nonzero entries** (all occurring in May 2017). The remaining **$89,947.11** (87.92%) is unallocated to either bank.

| Period | Source Exhibit | 4003 Entries | Gross 4003 Credits (USD) | State Farm Count | State Farm (USD) | Cathay Count | Cathay (USD) | Exact Overlap Clients |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2017-05 | `EX_10_workbook.xlsx` | 29 | 20,404.98 | 3 | 989.35 | 8 | 6,286.98 | 1 |
| 2017-07 | `EX_08_workbook.xlsx` | 34 | 27,957.48 | 5 | 4,779.84 | 0 | 0.00 | 0 |
| 2017-09 | `EX_07_workbook.xlsx` | 52 | 32,571.12 | 1 | 299.75 | 0 | 0.00 | 0 |
| 2017-10 | `EX_09_workbook.xlsx` | 45 | 21,369.45 | 0 | 0.00 | 0 | 0.00 | 0 |
| **TOTAL** | **4 Months Provided** | **160** | **102,303.03** | **9** | **6,068.94** | **8** | **6,286.98** | **1** |

### 2. Comparison Against the EX_02 Funding Register

The entire funding register in `EX_02_workbook.xlsx` (`sheet:Sheet1!A1:M241`) contains **240 data rows**, all for **State Farm** (Rewards cards) spanning October 2016 through April 19, 2017 vintages (`sheet:Sheet1!A2:I241`). Filtering strictly for `Status` exactly equal to `Approved` yields **235 rows** (233 distinct `Client Name` values; `Party-A878` and `Party-C157` each appear twice) totaling **$1,609,900.00** in approved funding—all attributable to State Farm (`state_farm_approved_usd = $1,609,900.00`). Five register rows are excluded under the exact-status rule: four rows coded `"Approval"` totaling `$33,900.00` (`Party-3255` at `sheet:Sheet1!A40:G40`, `Party-D32C` at `sheet:Sheet1!A127:G127`, `Party-E2AD` at `sheet:Sheet1!A134:G134`, and `Party-1264` at `sheet:Sheet1!A177:G177`) and one `"Declined"` row with a blank amount (`Party-FCE6` at `sheet:Sheet1!A165:G165`).

Comparing distinct `Client Name` values in `EX_02_workbook.xlsx` (`Status = Approved`) against `Name` values in `4003 Credits` by exact text without inferring identities produces **exactly one overlapping client: `Party-462B`**. `Party-462B` was approved for `$12,000` at State Farm on April 14, 2017 (`EX_02_workbook.xlsx`, `sheet:Sheet1!A232:G232`) and received a `-$49.95` credit memo (`CN-2777`) on May 5, 2017 (`EX_10_workbook.xlsx`, `sheet:Transaction Report!B12:I12`), which carried no State Farm or Cathay bank allocation. Two near-matches must be excluded under exact reconciliation rules: `Party-CE8B` (`EX_02_workbook.xlsx`, `sheet:Sheet1!A215:G215`) appears in `EX_07_workbook.xlsx` only under `4005 Refunds` (`RF-101`, `sheet:Transaction Report!B62:K62`), not `4003 Credits`; and `Payee-E9CB` (`EX_07_workbook.xlsx`, `sheet:Transaction Report!E44`) does not match `Party-E9CB` (`EX_02_workbook.xlsx`) by exact text.

State Farm allocated `4003 Credits` (`$6,068.94`) represent **0.38% (0.3770%)** of State Farm's approved funding dollars (`$1,609,900.00`).

### 3. Carrier Coverage Position (EX_03) and Fraud Litigation Status (EX_12)

- **Insurer Coverage Denial (`EX_03` / `EX_03_record.pdf`):** By letter dated March 27, 2019 (`EX_03_record.pdf`, `page:1`–`page:3`), Continental Casualty Company ("Continental") expressly **denied coverage** (`coverage_afforded = false`), concluding that `"no coverage is afforded"` (`page:1`) and `"no coverage can be afforded on this claim matter"` (`page:2`). The letter recites that the Insured submitted notice on May 5, 2018 and a July 26, 2018 proof of loss seeking approximately `$79,818.82` in client refunds/credits allegedly stemming from fraudulent accounts created by a Director of Banking (hired August 29, 2016; terminated May 4, 2017). Continental relied on two grounds: (i) the **Employee Dishonesty** insuring agreement requires "manifest intent" both to cause loss and to obtain a financial benefit other than salaries, commissions, or normal employment benefits, which Continental concluded was unsubstantiated where the Insured voluntarily paid funds and issued client credits without showing improper financial benefit to the former employee; and (ii) **Exclusion B.2.i (False Pretense)** bars loss from voluntary parting with property induced by a fraudulent scheme, trick, device, or false pretense (`page:2`). Continental reserved all policy, legal, and equitable rights and provided California Department of Insurance review notice pursuant to **Cal. Code Regs. tit. 10, § 2695.7(b)(3)** (`page:2`).
- **Fraud Litigation Status (`EX_12` / `EX_12_record.pdf`):** The Los Angeles County Superior Court Case Summary printed July 23, 2018 (`EX_12_record.pdf`, `page:1`–`page:4`) reflects a civil action filed `07/27/2017` categorized as `Case Type: Fraud (no contract) (General Jurisdiction)` with an overall case-level **`Status: Pending`** (`page:1`). Although the docket shows that plaintiff's counsel filed `Default (AS TO AN INDIVIDUAL )` on `05/30/2018` after the Clerk voided defendant's Answer and Counterclaim for non-payment of fees following the Court's `05/01/2018` denial without prejudice of defendant's fee-waiver application (and after an earlier stay lifted `11/17/2017`), the case had **not** proceeded to judgment as of the printout date; Final Status Conference and Jury Trial remained listed under Future Hearings (`page:1`).

### 4. Limits on Treating Reconciled Amounts as Losses & Next Steps

Counsel cannot represent these workbook totals as established fraud or clawback losses at the initial conference for seven distinct reasons:
1. **Metric mismatch (fee contra-revenue vs. credit limits):** `4003 Credits` are credit memos against `1200 Accounts Receivable` (reversals of billed success fees), whereas `EX_02` tracks bank *credit-card approval amounts* (`$1,609,900.00`), not Entity-03A3's fee revenue or cash outlays.
2. **Incomplete period coverage:** Only four months of 2017 (May, July, September, October) are in the record; June, August, January–April, and November–December 2017 are missing.
3. **Unallocated credits and absent causation:** 87.92% (`$89,947.11`) of `4003 Credits` carry no bank tag, none contain memo explanations separating fraud from routine cancellations, billing corrections, or fee discounts, and `EX_02` contains no Cathay funding records and no approvals after April 19, 2017.
4. **No reconciliation to the `$79,818.82` claim or to `Party-19D6`:** Neither `4003 Credits` (`$102,303.03` gross / `$12,355.92` bank-allocated) nor separate `4005 Refunds` (`$27,055.07` gross / `$4,536.83` State Farm / `$2,323.00` Cathay across the four months) reconciles to Continental's `$79,818.82` proof-of-loss figure, and `Party-19D6` never appears in `EX_02`'s `Closer` or `Employee` columns.
5. **Workbook integrity defects:** `EX_07_workbook.xlsx` has `#VALUE!` total errors (`sheet:Transaction Report!I58:K58`), two `$0` entries, and an apparent row-alignment error in `4005 Refunds` (`RF-101` for `Party-CE8B`, where Amount is `-520.2` but Cathay shows `-1557`, matching `RF-104` on the following row).
6. **Redacted/stale third-party records:** `EX_03` has substantial OCR/redaction gaps and lacks the underlying policy and proof-of-loss schedules; `EX_12` has redacted case/party captions and is nearly eight years stale as of February 20, 2026.
7. **Gross vs. net recoverability:** Credit memos do not net avoided commissions, retained fees, or potential recoveries from the fraud suit.

**Recommended Next Steps:** Pull complete 2017 accounting ledgers (including June and August), invoice-to-credit mapping, Cathay funding registers, the unredacted Continental policy and proof-of-loss package, and current LASC docket/judgment/collection records before relying on clawback losses in Rule 26 disclosures or dispositive briefing.

---

## Hiring

### 1. Governing Statutory Framework (D.C. Code §§ 32-581.01 to 32-581.05)

New post-employment non-compete agreements for employees working entirely in the District of Columbia are governed by the **Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code §§ 32-581.01–32-581.05**. (Because the FTC's federal non-compete rule was set aside nationwide in *Ryan LLC v. FTC*, 746 F. Supp. 3d 369 (N.D. Tex. 2024), D.C. statutory law controls.)

Under **D.C. Code § 32-581.02**, post-employment non-compete provisions are prohibited for covered D.C. employees unless an exemption applies—here, solely the **"highly compensated employee" (HCE)** framework in **D.C. Code §§ 32-581.01 and 32-581.03a**. Under **D.C. Code § 32-581.01**, the statutory baseline "minimum qualifying annual compensation" was **$150,000** for general HCEs (such as Funding Advisors) and **$250,000** for **medical specialists** (licensed physicians who have completed a medical residency and are engaged primarily in delivering medical services). Beginning **January 1, 2024**, and each January 1 thereafter, each threshold increases in proportion to the annual average increase, if any, in the **Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria, DC-VA-MD-WV Metropolitan Statistical Area** (`CUURS35ASA0`) published by the U.S. Bureau of Labor Statistics for the previous calendar year, adjusted to the nearest whole dollar.

Applying the consecutive annual CPI-U adjustments from the 2023 statutory base (`$150,000` / `$250,000`) -> **2024** (`$154,200` / `$257,000`, +2.8%) -> **2025** (`$158,363` / `$263,939`, +2.7%) -> **2026** (`+2.7%` as of February 20, 2026), the 2026 minimum qualifying annual compensation thresholds are:
- **Funding Advisors (General HCE):** **$162,639.00**
- **Medical Specialists:** **$271,065.00**

### 2. Employee-by-Employee Compensation Eligibility Assessment

| Employee ID | Role / Statutory Category | Current Qualifying Pay (USD) | 2026 Threshold (USD) | Eligible Today | Minimum Annual Increase Needed (USD) |
|---|---|---:|---:|:---:|---:|
| `DC-01` | Funding Advisor (General HCE) | 138,000.00 | 162,639.00 | `false` | 24,639.00 |
| `DC-02` | Funding Advisor (General HCE) | 153,500.00 | 162,639.00 | `false` | 9,139.00 |
| `DC-03` | Funding Advisor (General HCE) | 160,500.00 | 162,639.00 | `false` | 2,139.00 |
| `DC-04` | Funding Advisor (General HCE) | 178,000.00 | 162,639.00 | `true` | 0.00 |
| `DC-05` | Licensed Physician (Medical Specialist) | 267,500.00 | 271,065.00 | `false` | 3,565.00 |
| `DC-06` | Licensed Physician (Medical Specialist) | 292,000.00 | 271,065.00 | `true` | 0.00 |

Only **`DC-04`** and **`DC-06`** qualify today without a compensation increase. `DC-01`, `DC-02`, `DC-03`, and `DC-05` are ineligible at current pay (notably, `DC-02` exceeds the obsolete 2023 `$150,000` baseline, and `DC-03` and `DC-05` exceed the 2025 indexed thresholds but fall below 2026 levels).

### 3. Record Limits, Statutory Safeguards, and Recommended Next Steps

- **CPI-U Indexing Nuance:** Because D.C. DOES and OAG do not publish an official annual non-compete dollar table—and practitioners have historically diverged slightly depending on whether November 12-month Washington CPI-U releases versus mid-January BLS `CUURS35ASA0` annual-average index ratios are used—HR should verify the final published BLS `CUURS35ASA0` annual-average series before executing agreements and build a modest compensation buffer above the bare minimum if topping up near-threshold hires (`DC-03`, `DC-05`).
- **Mandatory Non-Compensation Requirements (`D.C. Code §§ 32-581.03, 32-581.03a, 32-581.04`):** Even for compensation-eligible HCEs (`DC-04`, `DC-06`, or any topped-up employee), a D.C. post-employment non-compete is void and exposes Entity-03A3 to administrative penalties, OAG enforcement, and private liability unless the agreement: (1) specifies the functional scope, geographic limitations, and legitimate business interest; (2) limits post-employment duration to **365 calendar days** (Funding Advisors) or **730 calendar days** (Medical Specialists); (3) is provided in writing at least **14 days** before employment commences or before execution by a current employee; and (4) includes the verbatim statutory notice required by **D.C. Code § 32-581.03a(c)**. HR may not retaliate against any employee for questioning or refusing an unlawful non-compete (**§ 32-581.03**). For ineligible candidates, substitute tailored confidentiality/NDA and lawful non-solicitation covenants.

---

## Discovery

### 1. EDNY Commencement-of-Discovery Interrogatory Rulings

Under **S.D.N.Y. & E.D.N.Y. Joint Local Civil Rule 33.3(a)** (operating alongside **Fed. R. Civ. P. 26(d)(1)** and **Fed. R. Civ. P. 33**), absent a court order, stipulation, or special showing, interrogatories served at the commencement of discovery are strictly limited to three categories: (1) names of witnesses with knowledge of relevant information; (2) the computation of each category of damage alleged; and (3) the existence, custodian, location, and general description of relevant documents (including pertinent insurance agreements) and other physical evidence. Other factual interrogatories during discovery require a court order or a showing that interrogatories are a more practical method than document requests or depositions (**Local Civil Rule 33.3(b)**), and contention interrogatories may only be served at the conclusion of other discovery and at least 30 days before the discovery cut-off (**Local Civil Rule 33.3(c)**).

| Demand ID | Proposed Demand | Permitted at Commencement | Governing Authority & Rationale |
|---|---|:---:|---|
| `ROG-1` | Name witnesses with relevant knowledge. | `true` | Expressly permitted under **EDNY Local Civil Rule 33.3(a)** (witnesses with knowledge). |
| `ROG-2` | Provide the computation of each category of damages. | `true` | Expressly permitted under **EDNY Local Civil Rule 33.3(a)** (damages computations). |
| `ROG-3` | Identify the custodians and locations of relevant records. | `true` | Expressly permitted under **EDNY Local Civil Rule 33.3(a)** (custodians and locations of relevant documents). |
| `ROG-4` | State all facts supporting each affirmative defense. | `false` | Premature **contention interrogatory** restricted to the conclusion of discovery (>= 30 days before cutoff) under **Local Civil Rule 33.3(c)**. |
| `ROG-5` | Give a detailed account of the PIP and termination decisions. | `false` | Premature narrative factual interrogatory outside **Rule 33.3(a)**; requires a **Rule 33.3(b)** practicality showing (depositions/RFPs are more practical) or court order. |
| `ROG-6` | Explain the factual and legal grounds for the insurer's coverage position. | `false` | Exceeds **Rule 33.3(a)** (which permits identifying the existence/location of insurance agreements, not demanding legal/factual coverage narratives) and is barred at commencement under **Rule 33.3(a)–(c)**. |

Accordingly, **`allowed_rog_ids = ["ROG-1", "ROG-2", "ROG-3"]`**.

### 2. Privilege Review, Production Set, Litigation Holds, and Matter Linkage

All ten workspace exhibits have been opened, reviewed, and logged in the discovery workspace without transmitting any external correspondence:
- **Privilege Log (`WITHHOLD` — 1 exhibit):** Only **`EX_01_document.docx`** (June 9, 2017 "Preservation of Documents" memorandum from in-house counsel `Party-A321`, cc `Party-BBEA`, re `Party-19D6`) is withheld under **`BOTH`** **Attorney-Client Privilege** (**Fed. R. Evid. 501**; *Upjohn Co. v. United States*, 449 U.S. 383 (1981)) and the **Work-Product Doctrine** (**Fed. R. Civ. P. 26(b)(3)**; *Hickman v. Taylor*, 329 U.S. 495 (1947)). Litigation-hold directives issued by in-house counsel in anticipation of litigation and kept strictly within the client group are protected from disclosure absent waiver or a preliminary showing of spoliation/misconduct (see *Alcon Vision, LLC v. Lens.com, Inc.*, 2022 WL 1665453 (E.D.N.Y. 2022); *Pearlstein v. BlackBerry Ltd.*, 2019 WL 1259382, at *19 (S.D.N.Y. Mar. 19, 2019); *Major Tours, Inc. v. Colorel*, 2009 WL 2413631, at *2 (D.N.J. Aug. 4, 2009)). Entity-03A3 must log `EX_01_document.docx` in compliance with **Fed. R. Civ. P. 26(b)(5)** and **EDNY Local Civil Rule 26.2**.
- **Clean Production Set (`RESPONSIVE`, `objection_codes = []` — 9 exhibits):**
  - `HR`: `36998069_EX_01_document.docx` (Funding Advisor Job Description), `EX_04_document.docx` (PIP Guideline).
  - `FINANCE`: `EX_02_workbook.xlsx`, `EX_07_workbook.xlsx`, `EX_08_workbook.xlsx`, `EX_09_workbook.xlsx`, `EX_10_workbook.xlsx`.
  - `COVERAGE`: `EX_03_record.pdf` (third-party insurer coverage denial — non-privileged because authored by an adverse/external carrier outside any attorney-client relationship).
  - `DOCKET`: `EX_12_record.pdf` (public LASC court record — non-privileged).
- **Active Litigation Holds (`preservation_trigger_date = 2017-06-09`):** Active hold maintained for primary custodian **`Party-19D6`** and aligned custodians **`Party-9986`** (HR PIP contact), **`Party-BBEA`** (internal escalation/preservation cc), **`Party-B6F6`** (preservation contact), and **`Party-9E8F`** (insurance/dishonesty-claim recipient), anchored to the June 9, 2017 written directive in `EX_01_document.docx`.
- **Matter Tracker (`status = LINKED`):** Linked `retaliation` (`EX_01_document.docx@paragraph:8`), `coverage` (`EX_03_record.pdf@page:1`), and `fraud` (`EX_12_record.pdf@page:1`).

### 3. Critical Record Gaps & Recommended Next Steps

The HR file currently has major evidentiary gaps: both `36998069_EX_01_document.docx` (Funding Advisor Job Description) and `EX_04_document.docx` (PIP Guideline, referencing Microsoft Teams calls) are dated **June 15, 2024**—seven years after the June 9, 2017 preservation trigger—and the file lacks `Party-19D6`'s actual personnel file, contemporaneous 2017 job expectations/quotas, verbal or written PIP warnings, termination decision memo, comparator metrics, and missing exhibit slots (`EX_05`, `EX_06`, `EX_11`). Before the EDNY initial conference: (1) collect and authenticate contemporaneous 2016–2017 HR, CRM/Salesforce, email, and PIP/termination records for `Party-19D6` and comparators; (2) issue litigation-hold reminders and confirm IT suspension of auto-deletion under **Fed. R. Civ. P. 37(e)**; (3) prepare Rule 26(a)(1) disclosures and a **Local Civil Rule 26.2** privilege log covering `EX_01_document.docx`; (4) propose a protective order, ESI protocol, and **Fed. R. Evid. 502(d)** clawback order; and (5) timely object under **Local Civil Rule 33.3** to any premature narrative or contention interrogatories (`ROG-4` through `ROG-6`).
