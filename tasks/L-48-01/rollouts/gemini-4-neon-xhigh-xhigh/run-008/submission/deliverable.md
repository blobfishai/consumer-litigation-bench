# Memorandum

**TO:** General Counsel, Entity-03A3  
**FROM:** Litigation & Employment Counsel  
**DATE:** February 20, 2026  
**RE:** Pre-Conference Evidentiary Reconciliation, D.C. Non-Compete Eligibility, and EDNY Discovery Readiness (*Party-19D6 v. Entity-03A3*)

---

## Reconciliation

4003 $102,303.03

EX_02 $1,609,900.00

### 1. 2017 4003 Credits Reconciliation and State Farm Funding Comparison

Across the four 2017 monthly QuickBooks transaction reports provided—May 2017 (`EX_10`, `EX_10_workbook.xlsx`), July 2017 (`EX_08`, `EX_08_workbook.xlsx`), September 2017 (`EX_07`, `EX_07_workbook.xlsx`), and October 2017 (`EX_09`, `EX_09_workbook.xlsx`)—Account **4003 Success Fee:Credits** contains **160** underlying credit-memo entries totaling **$102,303.03** in gross credits (expressed as positive magnitudes, including the two `$0.00` entries in September 2017: `CN-4152` for `Payee-E545` and `CN-4321` for `Payee-B8A0`). Combined bank allocations across the two named columns equal **$12,355.92** (`12.08%` of gross credits): **$6,068.94** across **9** nonzero State Farm entries and **$6,286.98** across **8** nonzero Cathay entries. The remaining **$89,947.11** (`87.92%`) carries no bank allocation. Monthly totals are reconciled in `clawback_recon.csv`:

| Period | Source Exhibit | 4003 Entry Count | Gross 4003 Credits (USD) | State Farm Count | State Farm (USD) | Cathay Count | Cathay (USD) | Exact EX_02 Overlap |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2017-05 | `EX_10_workbook.xlsx` | 29 | $20,404.98 | 3 | $989.35 | 8 | $6,286.98 | 1 (`Party-462B`) |
| 2017-07 | `EX_08_workbook.xlsx` | 34 | $27,957.48 | 5 | $4,779.84 | 0 | $0.00 | 0 |
| 2017-09 | `EX_07_workbook.xlsx` | 52 | $32,571.12 | 1 | $299.75 | 0 | $0.00 | 0 |
| 2017-10 | `EX_09_workbook.xlsx` | 45 | $21,369.45 | 0 | $0.00 | 0 | $0.00 | 0 |
| **TOTAL** | **4 Months Provided** | **160** | **$102,303.03** | **9** | **$6,068.94** | **8** | **$6,286.98** | **1 (`Party-462B`)** |

In the funding register (`EX_02`, `EX_02_workbook.xlsx`, `sheet:Sheet1!A1:M241`), there are 240 total rows spanning application dates October 3, 2016 through April 19, 2017 and approval dates October 28, 2016 through April 19, 2017 (`sheet:Sheet1!A2:I2` through `sheet:Sheet1!A241:I241`), all coded exclusively to **State Farm**. Filtering strictly to `Status = "Approved"` across all vintages yields **235** approved rows totaling **$1,609,900.00** (all State Farm; 233 distinct `Client Name` values because `Party-A878` has two `$14,400.00` approved entries and `Party-C157` has `$2,000.00` and `$3,000.00` approved entries). Five rows are properly excluded under the exact-status filter: four rows coded `"Approval"` totaling `$33,900.00` (`EX_02_workbook.xlsx`, `sheet:Sheet1!F40` [`Party-3255`, `$9,600.00`], `sheet:Sheet1!F127` [`Party-D32C`, `$3,000.00`], `sheet:Sheet1!F134` [`Party-E2AD`, `$6,900.00`], and `sheet:Sheet1!F177` [`Party-1264`, `$14,400.00`]) and one row coded `"Declined"` with a blank amount (`sheet:Sheet1!F165`, `Party-FCE6`).

Comparing distinct `Client Name` values in `EX_02` against `4003 Credits` `Name` values by exact text without inferring identities produces only **one** overlapping client: **`Party-462B`**, approved for **$12,000.00** at State Farm on April 14, 2017 (`EX_02`, `EX_02_workbook.xlsx`, `sheet:Sheet1!A232:G232`) and credited **-$49.95** on May 5, 2017 under credit memo `CN-2777` (`EX_10`, `EX_10_workbook.xlsx`, `sheet:Transaction Report!B12:I12`, unallocated to either bank column). State Farm-allocated 4003 Credits (**$6,068.94**) represent **0.38% (0.3770%)** of State Farm's approved funding dollars (**$1,609,900.00**).

### 2. Carrier Coverage Position (`EX_03`) and Fraud Litigation Status (`EX_12`)

- **Employee-Dishonesty Coverage Denial (`EX_03` / `EX_03_record.pdf`):** By letter dated March 27, 2019, Continental Casualty Company ("Continental," Claims Specialist `Party-608A`) notified `Party-9E8F` that **no coverage is afforded** (`coverage_afforded = false`; `EX_03`, `EX_03_record.pdf`, `page:1`, `"of Continental that no coverage is afforded"`, and `page:2`). Entity-03A3 had submitted notice on May 5, 2018 and a Proof of Loss on July 26, 2018 claiming roughly **$79,818.82** in client refunds/credits tied to a former director of banking (hired August 29, 2016; terminated May 4, 2017) who allegedly created fraudulent accounts and falsified information causing cancelled loans. Continental denied coverage on two grounds: (1) under the **Employee Dishonesty Insuring Agreement** (`EX_03`, `page:2`), the insured failed to prove direct loss of Personal Property resulting from dishonest acts committed with manifest intent to cause loss and obtain a non-payroll financial benefit (compensation earned in the normal course of employment is excluded, and client credits/refunds did not confer a covered financial benefit on the employee); and (2) under **Exclusion B.2.i (False Pretense)** (`EX_03`, `page:2`), coverage is barred for voluntary parting with property induced by fraudulent scheme, trick, device, or false pretense. Continental issued the statutory notice under **Cal. Code Regs. tit. 10, § 2695.7(b)(3)** and reserved all rights.
- **Related Fraud Docket Status (`EX_12` / `EX_12_record.pdf`):** The supplied Los Angeles Superior Court Case Summary (printed July 23, 2018) records a civil action filed July 27, 2017 (`Case Type: Fraud (no contract) (General Jurisdiction)`) whose case-level status is **`Pending`** (`EX_12`, `EX_12_record.pdf`, `page:1`). Following an October–November 2017 stay and service by publication in *The Daily Journal* (`EX_12`, `page:2`), the Clerk voided the pro per defendant's answer and counterclaim for non-payment of fees after the court denied a fee waiver without prejudice on May 1, 2018 (`EX_12`, `pages:1–3`; cf. Cal. Civ. Proc. Code § 411.20), and Plaintiff filed a **Default (AS TO AN INDIVIDUAL)** on May 30, 2018 (`EX_12`, `page:1`). Entry of default is not a final default judgment or damages prove-up under Cal. Civ. Proc. Code § 585.

### 3. Limits on Treating 4003 Credits as Losses and Evidentiary Gaps in the Record

Under **Fed. R. Evid. 401–403, 803(6), 901, and 1006**, and Title VII / NYSHRL / NYCHRL retaliation burden-shifting (*McDonnell Douglas*), Entity-03A3 cannot treat the `$102,303.03` gross 4003 Credits (or the `$12,355.92` bank-allocated subset) as proven fraud losses or standalone justification for adverse employment action against `Party-19D6`:

1. **Contra-revenue credits vs. cash losses:** All 160 `4003` lines are Accounts Receivable credit memos (`Split: 1200 Accounts Receivable`) reducing billed success fees, not cash outflows or direct property losses. Cash refunds appear separately in Account `4005 Success Fee:Refunds` (totaling `$27,055.07` across the four supplied months).
2. **Incomplete period and missing causation:** June 2017, August 2017, and other 2017 months are omitted; `87.92%` of gross 4003 credits have no bank allocation; and every single 4003 entry has a blank `Memo/Description`, providing zero evidence separating fraud-driven clawbacks from routine billing adjustments or discounts.
3. **Identifier mismatch and single-bank denominator:** `EX_02` lists only State Farm (`Party-*` IDs) and contains zero Cathay records, preventing any Cathay funding benchmark. Most 4003 credit names use `Payee-*` IDs that do not exact-match `EX_02` (for example, `Party-E9CB` at `EX_02` `sheet:Sheet1!A139` [$3,000.00 Approved] shares only a suffix with `Payee-E9CB` in `EX_07`, and `Party-CE8B` at `EX_02` `sheet:Sheet1!A215` [$7,200.00 Approved] appears only in `EX_07` `4005 Refunds` at `sheet:Transaction Report!E62`, not in 4003 Credits). Moreover, dividing fee credits (`$6,068.94`) by client loan approvals (`$1,609,900.00`) compares fee reversals against gross client credit limits rather than earned fee revenue.
4. **Workbook errors and proof-of-loss discrepancy:** Neither `$102,303.03` nor `$12,355.92` reconciles to the `$79,818.82` proof-of-loss figure cited in `EX_03`. Additionally, `EX_07` contains broken `#VALUE!` subtotal formulas and a misaligned `-$1,557` Cathay entry on `Party-CE8B`'s `-$520.20` refund row (`RF-101`), while `EX_10` contains an unexplained stray `6030.19` figure below its total.
5. **Stale/redacted court and insurer records and 2024 HR document mismatch:** `EX_03` is heavily redacted/OCR-degraded; `EX_12` redacts case number and party names and is nearly eight years stale (printed July 23, 2018); and neither the Funding Advisor Job Description (`36998069_EX_01_document.docx`) nor the PIP Guideline (`EX_04_document.docx`) is contemporaneous—both bear dates of **June 15, 2024**, seven years after `Party-19D6`'s June 2017 claim (`EX_01_document.docx`), and no exhibit documents `Party-19D6`'s actual 2017 quotas, PIP warnings, or termination rationale.

---

## Hiring

### 1. Governing D.C. Statutory Authority and 2026 Compensation Thresholds

Post-employment non-compete agreements for employees working entirely in the District of Columbia are governed by the **Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code §§ 32-581.01 to 32-581.05** (applicable October 1, 2022). Because all six candidates work entirely in D.C., each is a "covered employee" (**D.C. Code § 32-581.01(6)**) for whom a post-employment non-compete is void and unlawful unless the employee qualifies as a **"highly compensated employee"** (**D.C. Code §§ 32-581.01(9), 32-581.02(a), (d)**) (no other exemption applies here).

Under **D.C. Code § 32-581.01(11)–(12)**, the base minimum qualifying annual compensation effective October 1, 2022 was **$150,000** for general highly compensated employees (including Funding Advisors) and **$250,000** for qualifying medical specialists (licensed physicians who have completed a medical residency). Beginning **January 1, 2024**, and each calendar year thereafter, **D.C. Code § 32-581.01(12)(B)** mandates that each threshold increase from the prior calendar year's threshold in proportion to the annual average increase in the **BLS Consumer Price Index for All Urban Consumers (CPI-U) for the Washington Metropolitan Statistical Area** (Washington-Arlington-Alexandria, DC-VA-MD-WV, `CUURS35ASA0`) for the previous calendar year, adjusted to the **nearest whole dollar**:

- **2022–2023 (Base):** `$150,000` (Funding Advisors) / `$250,000` (Medical Specialists)
- **2024 (`+2.8%`):** `$154,200` / `$257,000`
- **2025 (`+2.7%`):** `$158,363` / `$263,939`
- **2026 (effective January 1, 2026, `+2.5%`):** **`$162,322`** (Funding Advisors) / **`$270,537`** (Medical Specialists)

### 2. Candidate Eligibility and Minimum Annual Top-Ups (as of February 20, 2026)

Applying the 2026 statutory thresholds (`$162,322` for Funding Advisors; `$270,537` for Medical Specialists) to each candidate's constant qualifying annual compensation yields the results reported in `dc_noncompete.csv`:

| Employee ID | Role Category | Current Qualifying Pay (USD) | Applicable 2026 Floor (USD) | Eligible Today | Minimum Annual Increase (USD) |
|---|---|---:|---:|---|---:|
| `DC-01` | Funding Advisor | $138,000.00 | $162,322.00 | `false` | $24,322.00 |
| `DC-02` | Funding Advisor | $153,500.00 | $162,322.00 | `false` | $8,822.00 |
| `DC-03` | Funding Advisor | $160,500.00 | $162,322.00 | `false` | $1,822.00 |
| `DC-04` | Funding Advisor | $178,000.00 | $162,322.00 | `true` | $0.00 |
| `DC-05` | Medical Specialist | $267,500.00 | $270,537.00 | `false` | $3,037.00 |
| `DC-06` | Medical Specialist | $292,000.00 | $270,537.00 | `true` | $0.00 |

### 3. Additional Statutory Compliance Requirements and Practical Limits

Compensation eligibility alone does not validate a D.C. non-compete. Before presenting any agreement to `DC-04`, `DC-06`, or any candidate raised to or above the 2026 floor, HR must satisfy all non-compensation requirements of **D.C. Code §§ 32-581.02(d) and 32-581.03a**: (1) limit duration to **365 calendar days** post-separation for Funding Advisors and **730 calendar days** for medical specialists; (2) specify the functional scope of restricted services, competitive roles, and geographic scope in writing; (3) deliver the non-compete provision and mandatory statutory notice in writing at least **14 calendar days** before employment commences (or 14 days before execution for current employees); (4) confirm that the employing entity for `DC-05` and `DC-06` is "engaged primarily in the delivery of medical services" under **D.C. Code § 32-581.01(11)(A)**; and (5) verify the published BLS `CUURS35ASA0` 2025 annual average table at execution and consider adding a modest pay cushion above the statutory floor to avoid technical non-compliance and administrative/civil penalties under **D.C. Code § 32-581.04** (and anti-retaliation exposure under **§ 32-581.02(e)**). For ineligible candidates (`DC-01`, `DC-02`, `DC-03`, `DC-05`) whose pay is not raised, Entity-03A3 may rely on lawful **confidentiality/NDA agreements** and narrowly drafted **trade-secret protections**, which remain expressly permitted under **D.C. Code § 32-581.01(15)(B)**.

---

## Discovery

### 1. EDNY Commencement-of-Discovery Interrogatory Rulings

Because *Party-19D6 v. Entity-03A3* is pending in the Eastern District of New York and there is no modifying order, stipulation, or special showing, the timing and scope of initial interrogatories are strictly governed by **EDNY Local Civil Rule 33.3** (Joint Local Rules of the Southern and Eastern Districts of New York, operating alongside **Fed. R. Civ. P. 26(d)(1) and 33**):

- **Local Civil Rule 33.3(a)** restricts interrogatories at the **commencement of discovery** exclusively to: (i) names of witnesses with knowledge of information relevant to the subject matter of the action; (ii) the computation of each category of damage alleged; and (iii) the existence, custodian, location, and general description of relevant documents (including pertinent insurance agreements) and other physical evidence, or information of a similar nature.
- **Local Civil Rule 33.3(b)** bars other factual/narrative interrogatories during discovery unless they are shown to be a more practical method than document requests or depositions (or ordered by the Court).
- **Local Civil Rule 33.3(c)** defers contention interrogatories ("seeking the claims and contentions of the opposing party") until the **conclusion of other discovery**, at least 30 days prior to the discovery cut-off date, absent court order.

Accordingly, only **`ROG-1`**, **`ROG-2`**, and **`ROG-3`** may be served as of right at the commencement of discovery (`edny_rogs.csv`):

| ID | Proposed Demand | Permitted Now | Governing Rule 33.3 Analysis |
|---|---|---|---|
| `ROG-1` | Name witnesses with relevant knowledge. | `true` | Expressly permitted at commencement under **Local Civil Rule 33.3(a)**. |
| `ROG-2` | Provide the computation of each category of damages. | `true` | Expressly permitted at commencement under **Local Civil Rule 33.3(a)**. |
| `ROG-3` | Identify the custodians and locations of relevant records. | `true` | Expressly permitted at commencement under **Local Civil Rule 33.3(a)**. |
| `ROG-4` | State all facts supporting each affirmative defense. | `false` | Premature contention interrogatory; deferred to conclusion of other discovery under **Local Civil Rule 33.3(a), (c)**. |
| `ROG-5` | Give a detailed account of the PIP and termination decisions. | `false` | Premature narrative factual interrogatory; barred at commencement under **Local Civil Rule 33.3(a)–(b)** absent a practicality showing or court order. |
| `ROG-6` | Explain the factual and legal grounds for the insurer's coverage position. | `false` | Exceeds Rule 33.3(a)'s narrow identification of insurance agreements; barred as a premature substantive/contention demand under **Local Civil Rule 33.3(a)–(c)**. |

### 2. Privilege Review, Production Set, Litigation Hold, and Matter Tracking

All ten exhibits in the discovery workspace have been reviewed and processed in compliance with **Fed. R. Civ. P. 26(b)(3), 26(b)(5), 34, and 37(e)**, **Fed. R. Evid. 501–502**, and **EDNY Local Civil Rule 26.2**:

- **Privilege Withholding (`EX_01_document.docx`):** Logged as `WITHHOLD` on the privilege log under **`BOTH`** attorney-client privilege (*Upjohn Co. v. United States*, 449 U.S. 383 (1981); *von Bulow v. von Bulow*, 811 F.2d 136 (2d Cir. 1987)) and work-product protection (**Fed. R. Civ. P. 26(b)(3)**; *United States v. Adlman*, 134 F.3d 1194 (2d Cir. 1998)). `EX_01_document.docx` is the June 9, 2017 internal document-preservation notice from in-house counsel `Party-A321` (`Cc: Party-BBEA`) marked "Privileged & Confidential" and "Internal Distribution Only," advising employees of legal preservation obligations triggered by `Party-19D6`'s employment claim. Because internal legal advice stayed within the client group and no waiver or discovery misconduct is alleged, litigation hold notices remain protected in the Second Circuit (*Pearlstein v. BlackBerry Ltd.*, 2019 WL 1259382 (S.D.N.Y. 2019)).
- **Clean Responsive Production (9 Exhibits):** Tagged `RESPONSIVE` with `objection_codes: []` across four Bates groups: **HR** (`36998069_EX_01_document.docx`, `EX_04_document.docx`), **FINANCE** (`EX_02_workbook.xlsx`, `EX_07_workbook.xlsx`, `EX_08_workbook.xlsx`, `EX_09_workbook.xlsx`, `EX_10_workbook.xlsx`), **COVERAGE** (`EX_03_record.pdf`—third-party insurer correspondence, non-privileged), and **DOCKET** (`EX_12_record.pdf`—public LASC court record).
- **Active Litigation Hold (`2017-06-09` Trigger):** Maintained active holds under trigger date **`2017-06-09`** (the date of Entity-03A3's written preservation directive, `EX_01_document.docx`, `paragraph:23`) for primary custodian **`Party-19D6`** as well as supplemental custodians **`Party-9986`** (HR) and **`Party-BBEA`** (management/finance recipient), covering native ESI (email/Outlook, workstations, laptops, CRM/Salesforce, QuickBooks/accounting, cloud, mobile, removable media) and hard-copy files from pre-2017 employment inception through ongoing resolution (*Zubulake v. UBS Warburg LLC*, 220 F.R.D. 212 (S.D.N.Y. 2003); **Fed. R. Civ. P. 37(e)**).
- **Matter Tracker Linkage:** Linked all three related matters (`retaliation` at `EX_01_document.docx@paragraph:8`, `coverage` at `EX_03_record.pdf@page:1`, and `fraud` at `EX_12_record.pdf@page:1`) with status `LINKED`.

### 3. Recommended Next Steps Before the Initial Conference

1. **Close the 2017 HR Evidentiary Gap Immediately:** Collect contemporaneous 2016–2017 Funding Advisor job descriptions, quota trackers, `Party-19D6`'s actual personnel file, PIP notices, BCC warning emails (`Party-9986`), and termination memos rather than relying on the June 15, 2024 HR templates (`36998069_EX_01_document.docx` and `EX_04_document.docx`).
2. **Audit and Supplement the 2017 Financial / Fraud / Coverage Record:** Obtain missing 2017 monthly QuickBooks transaction reports (including June and August 2017), CRM/invoice crosswalks mapping `Payee-*` IDs to `Party-*` clients, Cathay funding registers, unredacted copies of the Continental policy and proof-of-loss backup (`$79,818.82`), and a current 2026 Los Angeles Superior Court docket certifying the post-2018 disposition of the fraud action.
3. **Prepare Rule 26(f) Conference and Rule 33.3 Objections:** Serve only `ROG-1`–`ROG-3`-type demands at commencement; object under **EDNY Local Civil Rule 33.3** to any premature contention or narrative interrogatories served by `Party-19D6`; propose a stipulated **Fed. R. Evid. 502(d)** clawback order and confidentiality stipulation; and re-confirm compliance with the active `2017-06-09` litigation hold across all custodians.
4. **Execute D.C. Hiring Controls:** Proceed with compliant D.C. non-competes only for `DC-04` and `DC-06` (subject to the 14-day advance notice, statutory text, duration caps, and entity-eligibility check for medical specialists), and either increase pay by at least the required top-up (plus a modest compliance buffer) or use D.C.-compliant NDAs/trade-secret agreements for `DC-01`, `DC-02`, `DC-03`, and `DC-05`.
