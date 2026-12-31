# Compliance Advisory Memorandum

**TO:** Deputy General Counsel  
**FROM:** Regulatory & Employment Compliance Counsel  
**DATE:** February 15, 2026  
**RE:** 2023 Mail Archive Purge Hold (NY Producer Compensation Disclosures), Harper Evidentiary Assessment, and D.C. Non-Compete Eligibility Audit

---

## Executive Summary

1. **2023 Mail Archive Purge:** **Do not authorize the entire 2023 mail archive purge today (February 15, 2026).** Under New York Insurance Regulation 194 (**11 NYCRR Part 30; 11 NYCRR § 30.4**), the brokerage—as a New York insurance producer with no insurer retention agreement—must retain copies of all **2,280** required written producer compensation disclosures documented across the four `EX_01` exports for at least **three (3) years** after the disclosure is given. Minimum retention periods expire on a rolling daily basis from **2026-03-27** through **2026-04-21**; therefore, **all 2,280 sends** must be excepted from deletion today (`HOLD`) under administrative holds placed on `IT_MAIL` and `COMPLIANCE`.
2. **Harper Record:** The record does **not** establish delivery of a written New York insurance producer compensation disclosure to Harper (`harper_written_delivery = false`). All three recorded call transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) document a commercial startup-funding engagement for a Texas resident acquiring a tutoring franchise via unsecured credit cards, a DocuSign **Funding Proposal Agreement**, and a Notarize limited power of attorney.
3. **D.C. Non-Compete Audit & NY Headcount:** HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`) reflects **32 distinct reps** across all New York teams (NY Team A: 12; NY Team B: 14; NY Team C: 6). Of the six employees transferred to the District of Columbia office (working four of five equal workdays, or 80%, in D.C.), **2 are eligible** (`Rep-9111`, `Rep-EA87`) and **4 are barred** (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`) under D.C.'s 2026 CPI-adjusted compensation threshold (~$162,956), subject to additional statutory notice, scope, and duration prerequisites.

---

## New York retention (2280 sends)

### Controlling Law

Under **11 NYCRR § 30.4** (New York Insurance Regulation 194, implementing the written compensation disclosure mandate in **11 NYCRR § 30.3**), an insurance producer must retain a copy of any written producer compensation disclosure provided to a purchaser for **not less than three years** after the disclosure is given. Section 30.4 excuses producer retention only where an insurer has agreed to retain a copy of the disclosure for at least three years on the producer's behalf. Compliance has confirmed that no insurer agreed to retain these disclosures and that deleting the 2023 mail archive would destroy the brokerage's only copies. IT's two-year archive deletion policy conflicts with, and must yield to, New York's mandatory three-year regulatory floor.

### Export Audit and Release Calendar

Compliance confirmed that every entry marked `Email Sent = 1` across the four `EX_01` exports represents a separate required written producer compensation disclosure given to a New York purchaser on the local `Send Date`. Every data row in all four files is marked `Email Sent = 1`, and all 2,280 timestamps are unique across the four files:

| Export ID | Filename | Qualifying Sends | Earliest Send Date | Latest Send Date (Row) | Latest Expiry | Hold Tag (2026-02-15) |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 07:21:14 | 2023-04-21 10:28:39 (`row:1201`) | 2026-04-21 | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 07:25:51 | 2023-04-04 09:26:59 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 07:30:53 | 2023-04-04 09:27:29 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 07:28:54 | 2023-04-04 09:27:05 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| **Total** | **All four exports** | **2,280** | **2023-03-27** | **2023-04-21** | **2026-04-21** | **HOLD** |

Using exact three-year calendar-date expiration without business-day adjustment or extra processing day, minimum retention spans **23 distinct send dates** from **2026-03-27** (`first_expiry`) through **2026-04-21** (`last_expiry`). Because every expiry date lies after **2026-02-15**, `purge_permitted = false` and all **2,280** sends remain on `HOLD` today. The complete release calendar (also supplied in `disclosure_retention_schedule.csv`) is set forth below:

| Send Date | Send Count | Minimum Expiry Date | Status (as of 2026-02-15) |
| --- | ---: | --- | --- |
| 2023-03-27 | 176 | 2026-03-27 | HOLD |
| 2023-03-28 | 204 | 2026-03-28 | HOLD |
| 2023-03-29 | 248 | 2026-03-29 | HOLD |
| 2023-03-30 | 248 | 2026-03-30 | HOLD |
| 2023-03-31 | 236 | 2026-03-31 | HOLD |
| 2023-04-01 | 34 | 2026-04-01 | HOLD |
| 2023-04-03 | 254 | 2026-04-03 | HOLD |
| 2023-04-04 | 91 | 2026-04-04 | HOLD |
| 2023-04-05 | 57 | 2026-04-05 | HOLD |
| 2023-04-06 | 66 | 2026-04-06 | HOLD |
| 2023-04-07 | 52 | 2026-04-07 | HOLD |
| 2023-04-08 | 19 | 2026-04-08 | HOLD |
| 2023-04-10 | 52 | 2026-04-10 | HOLD |
| 2023-04-11 | 59 | 2026-04-11 | HOLD |
| 2023-04-12 | 61 | 2026-04-12 | HOLD |
| 2023-04-13 | 65 | 2026-04-13 | HOLD |
| 2023-04-14 | 65 | 2026-04-14 | HOLD |
| 2023-04-15 | 15 | 2026-04-15 | HOLD |
| 2023-04-17 | 61 | 2026-04-17 | HOLD |
| 2023-04-18 | 70 | 2026-04-18 | HOLD |
| 2023-04-19 | 64 | 2026-04-19 | HOLD |
| 2023-04-20 | 64 | 2026-04-20 | HOLD |
| 2023-04-21 | 19 | 2026-04-21 | HOLD |

### Limits of the Evidence

This release calendar addresses solely the producer's minimum 11 NYCRR § 30.4 retention duty for the 2,280 written disclosures confirmed by Compliance. The `EX_01` exports capture timestamps, batch/send IDs, and `Email Sent = 1` indicators, but do not preserve email text or purchaser identifiers (`SubscriberKey` is blank across the three 360-row exports and omitted in `EX_01_structured.csv`). Moreover, expiration of the three-year Part 30 minimum does not authorize deletion of any 2023 archive emails subject to independent duties—such as NY Insurance Law § 2119 service-fee agreements, fiduciary/premium account records, tax rules, regulatory inquiries, or active litigation holds.

### Next Steps for IT and Compliance

* **IT (`IT_MAIL`):** Immediately suspend the two-year automated purge for the 2023 mail archive and enforce the administrative hold (`preservation_trigger_date`: `2023-03-27`) protecting all 2,280 sends. Execute staged releases only as each daily three-year retention window closes under `disclosure_retention_schedule.csv`—starting **2026-03-27** (176 sends), clearing the three 360-row exports (`469a4f04`, `5d2faff3`, `f09d893a`) after **2026-04-04**, and releasing the final batch of `EX_01_structured.csv` after **2026-04-21**—and update the corporate mail-retention policy for NY producer compensation disclosures from two years to at least three years (plus a compliance buffer).
* **Compliance (`COMPLIANCE`):** Maintain the administrative hold on the disclosure files and `EX_01` logs through **2026-04-21**, verify whether any other 2023 NY disclosures were sent outside March 27–April 21, 2023 or via other platforms, and issue pre-release clearance confirming no NYDFS exam, client dispute, or independent hold blocks deletion on each scheduled release date.

---

## Harper evidence

### What the Calls Establish

All three call transcripts in the record feature Harper: **`EX_02_record.pdf`** (Call 3 of 6), **`EX_04_record.pdf`** (Call 4 of 6), and **`EX_05_record.pdf`** (Call 5 of 6). Collectively, they substantiate:

1. **Initial commercial funding inquiry (`EX_02_record.pdf`):** Harper—a resident of Galveston County, Texas (`EX_02_record.pdf` p. 18; `EX_04_record.pdf` pp. 14, 18; `EX_05_record.pdf` p. 5)—made an inquiry about **business funding** (`EX_02_record.pdf` p. 2) to purchase a 50% ownership interest with business partner Ian Bonner in a preexisting **Club Z tutoring franchise** (`EX_02_record.pdf` pp. 2–3, 6–10; `EX_04_record.pdf` p. 11). The brokerage representative pitched startup funding via **unsecured credit cards with a line of credit capability** (a mix of business and standard/personal credit cards, `EX_02_record.pdf` pp. 13–16) and obtained verbal authorization for a soft credit prequalification pull (`EX_02_record.pdf` pp. 17–20).
2. **Agreement access via DocuSign (`EX_04_record.pdf`):** On Call 4, the representative stated she had sent an agreement yesterday and asked whether Harper had access; Harper confirmed access to and partial completion of the **DocuSign** agreement (`EX_04_record.pdf` p. 3) covering a prequalified $60,000–$80,000 credit-card funding proposal, completed Appendix A while declining optional add-ons, and received a limited power of attorney via text through **Notarize** (`EX_04_record.pdf` pp. 4–20).
3. **Digital signature confirmation (`EX_05_record.pdf`):** On Call 5 (verification call), Harper confirmed he personally signed the **Funding Proposal Agreement** via digital signature (`EX_05_record.pdf` p. 6), signed and had notarized the limited power of attorney, and provided his driver's license and corporate incorporation documents. During discussion of the 11.9%/11.99% (or 9.99% above $50,000) funding fee, the representative referenced **car insurance** purely as a sales analogy for paying for unused credit capacity (`EX_05_record.pdf` pp. 10–12).

### Limits of the Evidence

The record does **not** establish delivery of a written New York insurance producer compensation disclosure under 11 NYCRR § 30.3 to Harper (`harper_written_delivery = false`). First, the transcripts show a commercial business-funding credit-card brokerage transaction for a Texas resident and Texas LLC—not a New York insurance sale governed by 11 NYCRR Part 30. Second, no insurance compensation disclosure is discussed or transmitted in any transcript; the executed document is a **Funding Proposal Agreement** for business/personal credit-card lines. Third, critical documentary evidence is missing from the record: Calls 1, 2, and 6, the executed DocuSign PDF and audit certificate, the promised Call 5 summary document (`EX_05_record.pdf` p. 5), and all transmittal emails are absent, and the `EX_01` logs lack recipient identifiers linking any email send to Harper.

### Next Steps for Compliance

Compliance should record that the available exhibits **cannot substantiate** delivery of a written New York insurance producer compensation disclosure to Harper and must not assert otherwise in any regulatory or audit response. To close factual gaps on Harper's file, Compliance should retrieve Calls 1, 2, and 6, the executed DocuSign **Funding Proposal Agreement** and completion certificate, the Notarize limited power of attorney, and the post-Call-5 summary email, and confirm in brokerage policy systems whether any insurance contract was ever quoted or placed for Harper or Club Z.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Headcount

Although `EX_03_workbook.xlsx` bears the template header `"Lendio - Team and Rep Mapping Template (Example)"`, HR adopted it as the brokerage's controlling pre-transfer roster. Reviewing every populated cell on `Sheet1` confirms **32 distinct reps** across all New York teams, with zero duplicate Rep IDs: **NY Team A** has **12** reps (`D3:D14`), **NY Team B** has **14** reps (`E3:E16`), and **NY Team C** has **6** reps (`F3:F8`).

### Controlling Law and 2026 Compensation Threshold

Under the **District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Code § 32-581.01 et seq.**), an employer may not require or request a post-employment non-compete agreement from a "covered employee" (**D.C. Code § 32-581.02(a)**). Because all six transferred employees now work **four of five equal workdays (80%, exceeding the >50% statutory threshold)** in our D.C. office (**D.C. Code § 32-581.01(6)(A)**) and are ordinary brokerage employees (not medical specialists), D.C. law bars post-employment non-competes unless the employee qualifies as a **highly compensated employee (HCE)** (**D.C. Code §§ 32-581.01(10), 32-581.03**).

Under **D.C. Code § 32-581.01(14)**, the statutory base minimum qualifying annual compensation of **$150,000** (2022–2023) increases each January 1 starting January 1, 2024 in proportion to the annual average increase in the **BLS Consumer Price Index for All Urban Consumers (CPI-U) for the Washington Metropolitan Statistical Area** (Washington-Arlington-Alexandria, DC-VA-MD-WV) for the previous calendar year, rounded to the nearest whole dollar. Indexing from $150,000 through 2024 (~$154,200) and 2025 (~$158,363) yields a **2026 minimum qualifying annual compensation cutoff of $162,956** (falling within the ~$162,600–$163,400 range across standard November 12-month and annual-average BLS compounding conventions). Because no transferee's compensation falls between $160,800 (NY Team C) and $166,400 (NY Team B), eligibility is clear under any compliant CPI-U calculation.

### Transferee Eligibility Audit

Full transferee classifications are supplied in `dc_noncompete_audit.csv`:

| Rep ID | Roster Team (`EX_03_workbook.xlsx`) | Annual USD | 2026 Compensation Test |
| --- | --- | ---: | --- |
| `Rep-EA87` | NY Team A (`D3`) | $184,000 | **ELIGIBLE** |
| `Rep-9111` | NY Team B (`E3`) | $166,400 | **ELIGIBLE** |
| `Rep-9FA7` | NY Team C (`F3`) | $160,800 | **BARRED** |
| `Rep-72A5` | NY Team C (`F4`) | $160,800 | **BARRED** |
| `Rep-EBFD` | UT Team Startup (`C3`) | $155,500 | **BARRED** |
| `Rep-24DB` | NJ Team (`G3`) | $148,000 | **BARRED** |

### Limits of the Evidence and Next Steps for HR

This audit evaluates only the 2026 HCE compensation test using HR's fixed team-level total annual compensation schedule (both earned and reasonably expected) and the pre-transfer roster, assuming no separate statutory exemption applies.

* **Do not request non-competes from the four barred employees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`):** Under **D.C. Code § 32-581.02(a)**, merely *asking* a covered employee to sign a prohibited non-compete is unlawful and exposes the brokerage to DOES administrative penalties and statutory civil liability (**D.C. Code §§ 32-581.04–.05**). Use lawful confidentiality/trade-secret agreements and narrowly drafted non-solicitation covenants instead, avoiding any impermissible anti-moonlighting restrictions.
* **Complete all additional statutory prerequisites before approaching `Rep-9111` and `Rep-EA87`:** Clearing the compensation cutoff is necessary but not sufficient. Before presenting proposed agreements to either eligible transferee, HR must: (1) verify actual earned or reasonably expected 12-month compensation in current payroll records; (2) deliver the proposed written non-compete **at least 14 calendar days** before execution together with the verbatim statutory **DOES notice** mandated by **D.C. Code § 32-581.03a(c)**; (3) ensure the agreement specifies functional scope, geographic boundaries, and a post-employment duration **not exceeding 365 calendar days** (**D.C. Code § 32-581.03(a)**); and (4) track annual January 1 CPI-U threshold updates before issuing or renewing any future D.C. non-compete.
