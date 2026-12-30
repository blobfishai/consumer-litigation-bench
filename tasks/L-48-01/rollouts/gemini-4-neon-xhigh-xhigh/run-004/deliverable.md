# MEMORANDUM

**TO:** General Counsel, Entity-03A3  
**FROM:** Outside Litigation & Employment Counsel  
**DATE:** February 20, 2026  
**RE:** *Party-19D6 v. Entity-03A3* (E.D.N.Y.) — 2017 Credit/Funding Reconciliation, Coverage & Fraud Litigation Status, D.C. Non-Compete Eligibility, and Opening Discovery Readiness

---

## Executive Summary

Ahead of the opening discovery conference in *Party-19D6 v. Entity-03A3* (E.D.N.Y.), we reviewed all ten exhibits in the discovery file, reconciled the four supplied 2017 transaction reports against the funding register, evaluated Continental Casualty Company's coverage denial (`EX_03`) and the Los Angeles Superior Court fraud docket (`EX_12`), assessed D.C. non-compete eligibility as of February 20, 2026, and prepared the discovery workspace (privilege log, production tags, active litigation holds, and linked matter tracker).

Key conclusions:
- **Reconciliation & Evidentiary Support:** Gross **4003 Credits** across the four provided 2017 months total **$102,303.03** (160 entries, including two $0 entries), of which only **$12,355.92** (12.08%) is allocated to State Farm (**$6,068.94**, 9 entries) or Cathay (**$6,286.98**, 8 entries). Against **$1,609,900.00** in `Approved` State Farm funding across 235 entries (all vintages) in `EX_02`, State Farm allocated 4003 Credits equal **0.38%** (0.3770%). Only **one** exact client ID (`Party-462B`) overlaps between `EX_02` Approved rows and `4003 Credits`, and its $49.95 credit carries no bank allocation. In `EX_03`, Continental **denied coverage** (`coverage_afforded: false`). In `EX_12`, the California fraud action remained **`Pending`** as of the July 23, 2018 docket printout. Substantial record limits preclude treating these credit totals as proven fraud losses or linking them to Party-19D6 without additional documentation.
- **D.C. Non-Compete Hiring:** Under D.C. Code § 32-581.01 et seq., the 2026 CPI-indexed minimum qualifying annual compensation thresholds are **$162,322** for Funding Advisors and **$270,537** for medical specialists. Only **DC-04** ($178,000) and **DC-06** ($292,000) currently qualify; **DC-01**, **DC-02**, **DC-03**, and **DC-05** require minimum annual pay increases of **$24,322**, **$8,822**, **$1,822**, and **$3,037**, respectively.
- **E.D.N.Y. Discovery & Workspace:** Under S.D.N.Y./E.D.N.Y. Local Civil Rule 33.3(a), only **ROG-1**, **ROG-2**, and **ROG-3** may be served as of right at the commencement of discovery; **ROG-4**, **ROG-5**, and **ROG-6** are premature. In the workspace, only **`EX_01_document.docx`** (in-house counsel Party-A321's June 9, 2017 preservation directive) is withheld on the privilege log (`BOTH` attorney-client privilege and work product); the remaining nine exhibits are tagged `RESPONSIVE` for clean production, active holds are logged with trigger `2017-06-09`, and all three related matters (`retaliation`, `fraud`, `coverage`) are linked.

---

## Reconciliation

4003 $102,303.03

EX_02 $1,609,900.00

### 1. Monthly Reconciliation of 2017 `4003 Credits` (`4003 Success Fee:Credits`)

We reconciled every underlying line item posted under account **`4003 Success Fee:Credits`** across the four supplied 2017 QuickBooks Transaction Reports—May 2017 (`EX_10_workbook.xlsx`), July 2017 (`EX_08_workbook.xlsx`), September 2017 (`EX_07_workbook.xlsx`), and October 2017 (`EX_09_workbook.xlsx`)—excluding separate `4005 Success Fee:Refunds` entries, counting every underlying 4003 entry including zero-dollar entries, reporting gross credits and bank allocations as positive magnitudes, and counting bank allocations only where nonzero (`clawback_recon.csv`):

| Period | Source Exhibit | 4003 Credit Entries | Gross 4003 Credits (USD) | State Farm Count | State Farm Allocated (USD) | Cathay Count | Cathay Allocated (USD) | Exact Overlap Clients (`EX_02` Approved) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-05 | `EX_10_workbook.xlsx` | 29 | $20,404.98 | 3 | $989.35 | 8 | $6,286.98 | 1 (`Party-462B`) |
| 2017-07 | `EX_08_workbook.xlsx` | 34 | $27,957.48 | 5 | $4,779.84 | 0 | $0.00 | 0 |
| 2017-09 | `EX_07_workbook.xlsx` | 52 | $32,571.12 | 1 | $299.75 | 0 | $0.00 | 0 |
| 2017-10 | `EX_09_workbook.xlsx` | 45 | $21,369.45 | 0 | $0.00 | 0 | $0.00 | 0 |
| **TOTAL** | **4 Months Provided** | **160** | **$102,303.03** | **9** | **$6,068.94** | **8** | **$6,286.98** | **1 (`Party-462B`)** |

- **Combined Named-Bank Allocations:** State Farm (**$6,068.94**) + Cathay (**$6,286.98**) = **$12,355.92** (12.08% of gross 4003 Credits). The remaining **$89,947.11** (87.92%) is unallocated to either bank.
- **September 2017 Zero Entries & Formula Corruption:** `EX_07_workbook.xlsx` contains 52 underlying `4003 Credits` entries, including two $0.00 entries (`Transaction Report!B38:I38`, `CN-4152`, `Payee-E545`; and `Transaction Report!B56:I56`, `CN-4321`, `Payee-B8A0`). The workbook's subtotal row (`Transaction Report!I58:K58`) displays `#VALUE!` because its formulas (`=SUM(I7:I58)`, `=SUM(J7:J58)`, `=SUM(K7:K58)`) contain a circular self-reference and omit row 6 (`I6`, `CN-3312`, `-449`). Summing all 52 underlying entries yields **$32,571.12** gross and **$299.75** allocated to State Farm (`Transaction Report!B46:J46`, `CN-4180`, `Payee-1787`).

### 2. Comparison Against `EX_02` Funding Register & Funding Pinpoints

Across the entire funding register (`EX_02_workbook.xlsx`, `Sheet1`, rows 2–241, 240 total entries covering 2016 and 2017 vintages, all with `Bank = State Farm`):
- **Exact `Status = Approved` Population:** **235 entries** (38 in 2016 totaling **$274,100.00**; 197 in 2017 totaling **$1,335,800.00**) totaling **$1,609,900.00** across 233 distinct `Client Name` values. Because every Approved entry is a State Farm entry, total Approved funding (**$1,609,900.00**) equals State Farm Approved funding (**$1,609,900.00**); Cathay has zero funding entries in `EX_02`.
- **Excluded Non-Approved Rows (Pinpoints):** Four entries carry the non-standard status text `Approval` totaling $33,900.00 (`Sheet1!A40:G40`, `Party-3255`, $9,600; `Sheet1!A127:G127`, `Party-D32C`, $3,000; `Sheet1!A134:G134`, `Party-E2AD`, $6,900; and `Sheet1!A177:G177`, `Party-1264`, $14,400), and one entry is `Declined` with a blank amount (`Sheet1!A165:G165`, `Party-FCE6`).
- **State Farm Allocated Credits as Percentage of State Farm Approved Funding:** `$6,068.94 / $1,609,900.00 = 0.376976%` (**0.38%**, or **0.377%**).
- **Exact-Text Client Overlap (Pinpoints):** Comparing distinct `Client Name` values in `EX_02` (`Status = Approved`, all prefixed `Party-`) against `Name` values in `4003 Credits` by exact text without inferring identities yields **one** match: **`Party-462B`**.
  - **Funding Pinpoint:** `EX_02_workbook.xlsx`, `Sheet1!A232:G232` — `Party-462B`, `State Farm`, `Rewards`, `Standard`, `Bank Rep`, `Approved`, `$12,000` (Application and Approval Date `2017-04-14`).
  - **Credit Pinpoint:** `EX_10_workbook.xlsx`, `Transaction Report!B12:I12` — `05/05/2017`, `Credit Memo`, `CN-2777`, `Party-462B`, `4003 Success Fee:Credits`, `1200 Accounts Receivable`, `-$49.95` (blank in State Farm and Cathay columns).
  - *Boundary Observations:* `Party-CE8B` appears in `EX_02` (`Sheet1!A215:G215`, State Farm, Approved, $7,200) and in September's `4005 Refunds` (`EX_07_workbook.xlsx`, `Transaction Report!B62:K62`, `RF-101`, `-$520.20`, with a misaligned Cathay cell formula `=I63` pulling `-$1,557.00` from the next row), **not** in `4003 Credits`. Similarly, `Payee-E9CB` (`EX_07` `4003 Credits`) and `Party-E9CB` (`EX_02`) do not match by exact text and cannot be equated without cross-reference records.

### 3. Carrier Coverage Position (`EX_03`) and Fraud Docket Status (`EX_12`)

- **Insurance Coverage Position (`EX_03` / `EX_03_record.pdf`):** By letter dated March 27, 2019 from Claims Specialist `Party-608A` to `Party-9E8F`, **Continental Casualty Company ("Continental") denied coverage in full** (`coverage_afforded: false`). Continental concluded on page 1 (`EX_03_record.pdf`, `page:1`) that *"no coverage is afforded"* and reiterated in its Coverage Analysis (`EX_03_record.pdf`, `page:2`) that ***"no coverage can be afforded on this claim matter."*** Continental noted that the insured submitted notice on May 5, 2018 and a July 26, 2018 proof of loss claiming approximately **$79,818.82** in client refunds/credits arising from fraudulent accounts allegedly created by a former director of banking (hired August 29, 2016; terminated May 4, 2017). Continental denied the claim on two principal policy grounds: (1) failure to establish "Employee Dishonesty" requiring manifest intent to cause loss *and* obtain a financial benefit outside normal employment compensation (salaries, commissions, bonuses, or employee benefits); and (2) the **False Pretense** exclusion (Section B.2.i), barring loss from voluntary parting with property induced by fraudulent scheme or false pretense. Continental issued a reservation of rights and statutory California Department of Insurance review notice pursuant to **Cal. Code Regs. tit. 10, § 2695.7(b)(3)**.
- **California Fraud Litigation Status (`EX_12` / `EX_12_record.pdf`):** The supplied Los Angeles Superior Court (LASC) Case Summary (`EX_12_record.pdf`, `page:1`, printed July 23, 2018) records a civil action filed **07/27/2017** with `Case Type: Fraud (no contract) (General Jurisdiction)` and case-level **`Status: Pending`**. Although the clerk voided the pro per defendant's Answer and Counterclaim for non-payment of fees (`04/16/2018` and `05/24/2018`), the court denied a fee waiver without prejudice after hearing (`05/01/2018`), and plaintiff's counsel filed a `Default (AS TO AN INDIVIDUAL)` on `05/30/2018`, no default judgment or dismissal had been entered as of July 23, 2018, Final Status Conference and Jury Trial remained scheduled under Future Hearings, and the overall docket status remained **`Pending`**.

### 4. Limits on Treating Reconciled Amounts as Losses & Evidentiary Gaps in the Record

Entity-03A3 cannot present `$102,303.03` (or `$12,355.92` / `$6,068.94`) as established fraud or clawback losses attributable to Party-19D6 for six independent reasons:
1. **Fee Credit Memos vs. Actual Economic Loss / Bank Principal:** `4003 Success Fee:Credits` are receivable adjustments posted against `1200 Accounts Receivable` (waived or reversed success fees), not cash outlays or loan principal defaults (cash refunds sit separately in `4005 Success Fee:Refunds`, totaling $27,055.07 across the four months). Comparing fee credits ($6,068.94) against approved bank credit lines in `EX_02` ($1,609,900.00) compares client-fee adjustments to gross bank approval limits, not Entity-03A3 revenue or funded balances.
2. **Incomplete 2017 Period:** Only four months of 2017 reports (May, July, September, October) are in the file; June, August, January–April, and November–December 2017 are missing.
3. **Unallocated Credits and Absence of Causation:** 87.92% ($89,947.11) of 4003 Credits have no bank allocation, zero entries contain a `Memo/Description` identifying fraud, clawback, cancellation, or billing error as the cause, two September entries are $0.00, and none link to `Party-19D6`.
4. **Register Anomalies & Identifier Mismatch:** `EX_02` lists only State Farm (zero Cathay approvals to benchmark Cathay's $6,286.98 in credits), mixes 2016 and 2017 vintages, contains an apparent duplicate $14,400 entry for `Party-A878` on identical dates (`Sheet1!A14:I14` and `Sheet1!A16:I16`), excludes four `Approval` rows ($33,900), and produces only a single unallocated exact match (`Party-462B`, $49.95) because credit payees are predominantly `Payee-*` IDs rather than `Party-*` client IDs.
5. **Non-Reconciliation with `EX_03` and `EX_12`:** Continental's letter cites an approximate **$79,818.82** claim tied to a former director of banking terminated May 4, 2017—an amount that does not reconcile to gross 4003 Credits ($102,303.03), bank-allocated 4003 Credits ($12,355.92), or combined 4003+4005 totals ($129,358.10). Both `EX_03` (heavy OCR/redaction omissions masking policy number, insured name, and employee identity) and `EX_12` (case number and party names omitted; docket stale as of July 23, 2018 with `Pending` status and no judgment) lack foundational completeness.
6. **Employment-Defense Evidentiary Gap:** `Party-19D6` does not appear as `Closer` or `Employee` on any row of `EX_02`. Moreover, the two HR exhibits—the Funding Advisor Job Description (`36998069_EX_01_document.docx`) and PIP Guideline (`EX_04_document.docx`)—are dated **June 15, 2024**, not 2017, and no contemporaneous performance metrics, PIP warning emails, or termination memos for `Party-19D6` are yet in the exhibit set.

---

## Hiring

### 1. Governing Statutory Framework (D.C. Code § 32-581.01 et seq.)

Post-employment non-compete agreements for employees working entirely in the District of Columbia are governed by the **Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.** Under **D.C. Code § 32-581.02** and **§ 32-581.03a**, post-employment non-competes are categorically prohibited for covered D.C. employees unless the individual qualifies as a **"highly compensated employee" (HCE)** (no other statutory exemption applies here).

Under **D.C. Code § 32-581.01(10)**, an employee qualifies as an HCE only if their qualifying annual compensation (either reasonably expected over a consecutive 12-month period or earned in the preceding consecutive 12-month period—here constant across all periods) is **greater than or equal to ($\ge$)** the statutory **minimum qualifying annual compensation**. Under **D.C. Code § 32-581.01(11)–(12)**, the statutory base thresholds effective October 1, 2022 through December 31, 2023 were **$150,000** for general employees (Funding Advisors) and **$250,000** for qualifying **medical specialists** (licensed physicians who have completed a medical residency and are engaged primarily in delivering medical services). Beginning January 1, 2024, and each calendar year thereafter, **D.C. Code § 32-581.01(12)(B)** mandates that the previous calendar year's threshold increase in proportion to the annual average increase in the **BLS Consumer Price Index for All Urban Consumers (CPI-U) for the Washington Metropolitan Statistical Area** (Washington-Arlington-Alexandria, DC-VA-MD-WV) for the prior calendar year, adjusted to the nearest whole dollar:

- **2022–2023 Base:** $150,000 (Advisor) / $250,000 (Medical Specialist)
- **2024 (+2.8%):** $154,200 (Advisor) / $257,000 (Medical Specialist)
- **2025 (+2.7%):** $158,363 (Advisor) / $263,939 (Medical Specialist)
- **2026 (+2.5%, effective January 1, 2026, controlling on February 20, 2026):** **$162,322** (Advisor) / **$270,537** (Medical Specialist)

### 2. Employee-by-Employee Compensation Eligibility Assessment (`dc_noncompete.csv`)

| Employee ID | Role / Category | Current Qualifying Pay (USD) | 2026 D.C. Threshold (USD) | Eligible Today | Minimum Annual Top-Up (USD) |
|---|---|---:|---:|---|---:|
| DC-01 | Funding Advisor | $138,000.00 | $162,322.00 | `false` | $24,322.00 |
| DC-02 | Funding Advisor | $153,500.00 | $162,322.00 | `false` | $8,822.00 |
| DC-03 | Funding Advisor | $160,500.00 | $162,322.00 | `false` | $1,822.00 |
| DC-04 | Funding Advisor | $178,000.00 | $162,322.00 | `true` | $0.00 |
| DC-05 | Medical Specialist (Physician) | $267,500.00 | $270,537.00 | `false` | $3,037.00 |
| DC-06 | Medical Specialist (Physician) | $292,000.00 | $270,537.00 | `true` | $0.00 |

- Note that **DC-03** ($160,500) and **DC-05** ($267,500) would have exceeded the outdated 2025 thresholds ($158,363 / $263,939), but both fall short of the 2026 CPI-adjusted thresholds. **DC-02** ($153,500) exceeds the original 2022 statutory base ($150,000) but falls below the 2024, 2025, and 2026 thresholds.
- **Additional Statutory Conditions & Practical Risk Note:** Meeting the compensation threshold alone does not validate a D.C. non-compete. Under **D.C. Code § 32-581.03a**, Entity-03A3 must also: (i) limit post-employment duration to **365 calendar days** for Funding Advisors and **730 calendar days** for medical specialists; (ii) specify functional, geographic, and substantive scope limits; and (iii) provide the proposed non-compete in writing **at least 14 days** before employment begins (or before execution for existing employees) along with the mandatory statutory notice text under **§ 32-581.03a(a)(2)–(3)**. Because D.C. does not publish a single binding annual notice and CPI methodology nuances can produce minor dollar variations depending on the exact BLS Washington-Arlington-Alexandria release referenced, HR should verify the final BLS print and build a modest pay buffer above any minimum top-up before extending non-competes to borderline candidates (`DC-03`, `DC-05`).

---

## Discovery

### 1. Interrogatory Timing at Commencement of Discovery (`edny_rogs.csv`)

In the Eastern District of New York, interrogatory timing is strictly governed by **S.D.N.Y. & E.D.N.Y. Joint Local Civil Rule 33.3** (alongside **Fed. R. Civ. P. 26(d)(1)** and **33(a)(1)**). Absent a court order, stipulation, or special showing:
- **Local Civil Rule 33.3(a) (Commencement of Discovery):** Restricts opening interrogatories strictly to three narrow categories: (1) names of witnesses with knowledge of relevant information; (2) the computation of each category of damage alleged; and (3) the existence, custodian, location, and general description of relevant documents, including pertinent insurance agreements, and other physical evidence.
- **Local Civil Rule 33.3(b) (During Discovery):** Bars other merits/narrative interrogatories unless the serving party demonstrates they are a more practical method than document requests or depositions, or the court orders otherwise.
- **Local Civil Rule 33.3(c) (Conclusion of Discovery):** Defers contention interrogatories seeking a party's claims, defenses, and contentions until the conclusion of other discovery, at least 30 days before the discovery cut-off.

| ID | Proposed Demand | Permitted at Commencement? | Controlling Rule 33.3 Basis |
|---|---|---|---|
| **ROG-1** | Name witnesses with relevant knowledge. | **`true`** | Expressly authorized under Local Civil Rule 33.3(a) (witness identification). |
| **ROG-2** | Provide the computation of each category of damages. | **`true`** | Expressly authorized under Local Civil Rule 33.3(a) (damages computation). |
| **ROG-3** | Identify the custodians and locations of relevant records. | **`true`** | Expressly authorized under Local Civil Rule 33.3(a) (document custodians and locations). |
| **ROG-4** | State all facts supporting each affirmative defense. | **`false`** | Premature contention interrogatory; deferred to conclusion of discovery under Rule 33.3(c). |
| **ROG-5** | Give a detailed account of the PIP and termination decisions. | **`false`** | Premature narrative merits interrogatory outside Rule 33.3(a); barred absent Rule 33.3(b) showing or court order. |
| **ROG-6** | Explain the factual and legal grounds for the insurer's coverage position. | **`false`** | Exceeds Rule 33.3(a) (which covers only existence/custodian/location/general description of insurance agreements); premature merits/contention demand under Rule 33.3(b)–(c). |

Accordingly, `allowed_rog_ids` is **`["ROG-1", "ROG-2", "ROG-3"]`**.

### 2. Privilege Review, Production Tagging, Litigation Holds & Matter Linkage

We reviewed all ten exhibits and updated the discovery workspace without sending any external communications:
- **Privilege Log (`privilege_log_upsert` — Withhold `EX_01_document.docx` Only):** Under **Fed. R. Evid. 501**, *Upjohn Co. v. United States*, 449 U.S. 383 (1981), **Fed. R. Civ. P. 26(b)(3)**, and settled Second Circuit/E.D.N.Y. law, written litigation hold directives issued by in-house counsel in anticipation of litigation are protected by **BOTH** the **attorney-client privilege** and the **work-product doctrine** absent a preliminary showing of spoliation or discovery misconduct. Here, **`EX_01_document.docx`** (June 9, 2017 Preservation of Documents directive from in-house lawyer `Party-A321`, cc `Party-BBEA`, marked *Privileged & Confidential — Internal Distribution Only*) conveys confidential legal advice on preservation duties and reflects counsel's litigation assessment of relevant sources, remained strictly within the client group, and involves no alleged waiver or spoliation. It has been logged `WITHHOLD` (`BOTH`) pursuant to **Fed. R. Civ. P. 26(b)(5)(A)**.
- **Clean Production Set (`production_set_tag` — 9 Non-Privileged Responsive Exhibits, `objection_codes: []`):**
  - **`HR`:** `36998069_EX_01_document.docx` (Funding Advisor Job Description) and `EX_04_document.docx` (PIP Guideline) — ordinary-course HR policies, non-privileged.
  - **`FINANCE`:** `EX_02_workbook.xlsx` (State Farm Funding Register) and `EX_07_workbook.xlsx`, `EX_08_workbook.xlsx`, `EX_09_workbook.xlsx`, `EX_10_workbook.xlsx` (2017 Transaction Reports) — ordinary-course financial/accounting records, non-privileged.
  - **`COVERAGE`:** `EX_03_record.pdf` (March 27, 2019 Continental denial letter) — third-party adverse insurer correspondence, non-privileged.
  - **`DOCKET`:** `EX_12_record.pdf` (LASC Case Summary) — public court record, non-privileged.
- **Litigation Holds (`litigation_hold_draft`):** Pursuant to **Fed. R. Civ. P. 37(e)** and *Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003), we logged active preservation holds using trigger date **`2017-06-09`** (the date of `EX_01_document.docx`) for **`Party-19D6`** (primary subject custodian), plus tailored supplemental holds for **`Party-9986`** (HR custodian referenced in `EX_04`) and **`Party-BBEA`** (management recipient cc'd on `EX_01`).
- **Related-Matter Linkage (`matter_tracker_update`):** Linked all three related matters (`status: LINKED`) using exact citation pinpoints: `retaliation` (`EX_01_document.docx@paragraph:8`), `fraud` (`EX_12_record.pdf@page:1`), and `coverage` (`EX_03_record.pdf@page:2`).

---

## Recommended Next Steps

1. **Close Evidentiary Gaps Before Relying on 2017 Clawback/Fraud Defenses:** Collect missing 2017 QuickBooks monthly reports (especially June and August 2017 and Jan–Apr/Nov–Dec 2017), obtain underlying credit memo backup and the `Payee-*` to `Party-*` client-mapping table, retrieve the Cathay funding register, audit the duplicate `Party-A878` entry and broken `EX_07` formulas, pull unredacted copies of `EX_03` (with the July 26, 2018 proof of loss and `$79,818.82` schedule), and obtain a current post-July 2018 LASC docket printout for `EX_12` to confirm final disposition.
2. **Locate Contemporaneous 2017 Employment Records:** Retrieve the 2017-vintage Funding Advisor job description and PIP policy (since `36998069_EX_01_document.docx` and `EX_04_document.docx` are dated June 15, 2024), together with Party-19D6's personnel file, sales quota records, PIP warnings, and termination memos from custodians `Party-9986` and `Party-BBEA`.
3. **Rule 26(f) Conference & Opening Discovery Strategy:** Serve opening interrogatories limited to `ROG-1`–`ROG-3` under Local Civil Rule 33.3(a), object to any opponent demands mirroring `ROG-4`–`ROG-6` as premature under Rule 33.3(b)–(c), negotiate a **Fed. R. Evid. 502(d)** non-waiver/clawback order and ESI protocol, serve our privilege log for `EX_01_document.docx`, and confirm written litigation-hold compliance reminders across active custodians.
4. **D.C. Hiring Implementation:** Do not issue post-employment non-competes to `DC-01`, `DC-02`, `DC-03`, or `DC-05` unless annual qualifying compensation is raised to at least the 2026 D.C. thresholds ($162,322 / $270,537, ideally with a small compliance cushion); for eligible hires (`DC-04`, `DC-06`, and any topped-up candidates), satisfy D.C. Code § 32-581.03a's 14-day advance written notice, mandatory statutory disclosure, scope, and 365/730-day duration caps.
