# Compliance Advisory Memorandum

**TO:** Deputy General Counsel, Commercial Brokerage  
**FROM:** Regulatory & Employment Compliance Counsel  
**DATE:** February 15, 2026  
**RE:** 2023 Mail Archive Purge Hold, Harper Evidentiary Review, and D.C. Non-Compete Eligibility Audit

## Executive Summary

You **cannot** authorize IT to execute its two-year deletion policy across the entire 2023 mail archive on February 15, 2026. All **2,280** New York written producer compensation disclosures logged across the four EX_01 exports remain within New York's mandatory three-year retention window under **11 NYCRR § 30.3(f)** (NY Insurance Regulation 194) and must be preserved until their respective calendar expiry dates between **2026-03-27** and **2026-04-21**. Separately, the three Harper call transcripts (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) do **not** establish delivery of a required written New York insurance producer compensation disclosure; they document a Texas tutoring-franchise business startup funding arrangement structured around unsecured business and standard credit cards. Finally, on the HR-adopted pre-transfer roster (`EX_03_workbook.xlsx`), total distinct NY headcount is **32**, and under the District of Columbia's indexed 2026 highly compensated employee threshold (approximately **$162,798** under **D.C. Code § 32-581.01(13)**), only **2** of the 6 D.C. transferees (`Rep-EA87` and `Rep-9111`) are eligible to be asked to sign a post-employment non-compete, while the remaining **4** (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`) are statutorily barred.

## New York retention (2280 sends)

### Controlling Law

Under New York Insurance Regulation 194, **11 NYCRR Part 30** (specifically **11 NYCRR § 30.3(f)**), a licensed New York insurance producer must retain a copy of any written compensation disclosure provided to a purchaser pursuant to § 30.3 for **not less than three (3) years** after the disclosure is given. Although § 30.3(f) relieves the producer of this duty if an insurer has agreed to retain the disclosure on the producer's behalf, no insurer agreed to do so here, and IT's 2023 mail store holds our sole copies. Accordingly, the 3-year regulatory retention floor supersedes IT's 2-year internal deletion policy. (By contrast, 11 NYCRR Part 243's 6-year schedule governs insurers rather than producers, and NY Insurance Law § 2119(c)(2) separately addresses broker fee memoranda; this analysis addresses the producer's § 30.3(f) written compensation disclosures alone, using exact calendar expiry dates without business-day or processing adjustments.)

### Export Summary and IT Release Calendar

Across all four EX_01 exports, every row carries `Email Sent = 1`, totaling **2,280** individual disclosures across **23** distinct calendar days from **2023-03-27** through **2023-04-21**:

| Export ID | Filename | Qualifying Sends | Earliest Send | Latest Send | Latest Row | Latest Expiry | Tag |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 07:21:14 | 2023-04-21 10:28:39 | `row:1201` | 2026-04-21 | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 07:25:51 | 2023-04-04 09:26:59 | `row:361` | 2026-04-04 | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 07:30:53 | 2023-04-04 09:27:29 | `row:361` | 2026-04-04 | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 07:28:54 | 2023-04-04 09:27:05 | `row:361` | 2026-04-04 | `NY_HOLD` |

Because every send expires after February 15, 2026 (`first_expiry`: **2026-03-27**; `last_expiry`: **2026-04-21**), all **2,280** sends must be excepted from today's purge (`HOLD` status in `disclosure_retention_schedule.csv`):

| Send Date | Send Count | Expiry Date | Status (as of 2026-02-15) |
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

The EX_01 exports contain send-log metadata (`BatchID`, `SendID`, `Send Date`, `Email Sent = 1`, and redacted envelope identifiers) rather than email bodies, attachments, or recipient addresses. This schedule relies on Compliance's confirmation that each `Email Sent = 1` entry represents a separate required written NY producer compensation disclosure and that IT's mail archive holds our only copies.

### Next Steps for IT and Compliance

- **IT (`IT_MAIL` hold, trigger `2023-03-27`):** Suspend the two-year deletion policy on the 2023 mail store immediately and except all 2,280 NY disclosure emails. Release cohorts no earlier than their exact calendar expiry dates in `disclosure_retention_schedule.csv` (from `2026-03-27` through `2026-04-21`), or hold the full cohort through `2026-04-21` pending Compliance sign-off that no separate legal holds apply. Update automated retention rules for NY producer disclosure mail from 2 years to at least 3 years.
- **Compliance (`COMPLIANCE` hold, trigger `2023-03-27`):** Preserve all four EX_01 exports and disclosure files through at least `2026-04-21`, audit whether later 2023–2025 NY disclosures reside solely in IT's mail store, and establish an independent compliance archive or documented insurer retention agreements.

## Harper evidence

### What the Calls Establish

The record does **not** establish delivery of a required written New York insurance producer compensation disclosure under 11 NYCRR Part 30 to Harper. All three transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) document a **commercial business startup funding** transaction for a Texas tutoring franchise (**Club Z**, Galveston, Texas, with 50/50 partner Ian Bonner), not a New York insurance sale:

1. **`EX_02_record.pdf` (Call 3 of 6 — Initial Inquiry):** Harper confirmed inquiring about **business funding** (`page:2`), stated the requested $18,000 ($14,000 minimum) would pay the franchise fee to buy the tutoring business (`page:9`), and was offered **unsecured credit cards with a line of credit capability** (`page:16`) after verbally authorizing a soft credit pull (`page:19`).
2. **`EX_04_record.pdf` (Call 4 of 6 — Access Discussion):** Harper confirmed having access to the previously sent agreement via **DocuSign** (`page:3`), walked through completing Appendix A and optional add-on services, and received a limited power of attorney via text / Notarize (`pages:19–20`).
3. **`EX_05_record.pdf` (Call 5 of 6 — Signature & Verification Exchange):** Harper verbally confirmed personally signing the **Funding Proposal Agreement** via digital signature (`page:6`), along with providing a driver's license, a notarized limited power of attorney, and entity documents (`pages:6–7`), and discussed origination fees (11.9%/11.99%, or 9.99% above $50,000 on approved credit lines) (`pages:10–14`). The only mention of "insurance" in any transcript is a sales analogy to Harper's personal car insurance (`EX_05_record.pdf`, `pages:11–12`).

### Limits of the Evidence

Only Calls 3, 4, and 5 of the 6-call sequence are in the record (Calls 1, 2, and 6 are absent); transcript covers and party names are partially redacted; no underlying written documents (no signed Funding Proposal Agreement, DocuSign envelope or completion certificate, email transmission, or written compensation disclosure) appear in the file; and Harper does not appear in any EX_01 export. Thus, the calls substantiate only Harper's oral business-funding inquiry, DocuSign access, and verbal confirmation of signing a Funding Proposal Agreement—not written delivery of an 11 NYCRR Part 30 insurance producer compensation disclosure.

### Next Steps for Compliance

Compliance must **not** represent to NY DFS or auditors that a written NY insurance producer compensation disclosure was delivered to Harper. If Harper's file requires review under commercial-financing or brokerage rules, Compliance should obtain Calls 1, 2, and 6, the executed DocuSign Funding Proposal Agreement and completion certificate, any verification summary document promised on Call 5 (`EX_05_record.pdf`, `page:5`), and any applicable state commercial-financing disclosure records.

## D.C. transfers (2 eligible)

### Pre-Transfer NY Headcount and Controlling Law

On the HR-adopted pre-transfer roster (`EX_03_workbook.xlsx`, `Sheet1`), total distinct headcount across all three New York teams is **32** (`NY Team A`: 12; `NY Team B`: 14; `NY Team C`: 6).

Under the District of Columbia **Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), **D.C. Code § 32-581.01 et seq.**, employers may not require or even request a "covered employee" to sign a post-employment non-compete agreement (§ 32-581.02(a)). Because all six transferred ordinary brokerage employees work four of five equal workdays (**80% > 50%**) in the D.C. office, D.C. law applies (§ 32-581.01(6)). They may be asked to sign a post-employment non-compete **only** if they qualify as "highly compensated employees" (HCEs) under § 32-581.01(10)—meaning total annual compensation earned in the preceding 12 months or reasonably expected in a consecutive 12-month period equals or exceeds D.C.'s **minimum qualifying annual compensation** under § 32-581.01(13).

Starting from the statutory **$150,000** baseline (effective Oct. 1, 2022 and calendar year 2023) for non-medical employees, D.C. Code § 32-581.01(13)(B) indexes the threshold each January 1 beginning January 1, 2024 in proportion to the annual average increase in the BLS Consumer Price Index for All Urban Consumers (CPI-U) for the Washington-Arlington-Alexandria Metropolitan Statistical Area for the previous calendar year, adjusted to the nearest whole dollar ($154,200 for 2024; $158,364 for 2025; approximately **$162,798** for 2026).

### Transferee Compensation Audit

Applying the 2026 D.C. compensation test (`dc_noncompete_audit.csv`):

| Rep ID | Roster Team | Annual USD | Status |
| --- | --- | ---: | --- |
| `Rep-24DB` | NJ Team | 148,000 | BARRED |
| `Rep-EBFD` | UT Team Startup | 155,500 | BARRED |
| `Rep-9FA7` | NY Team C | 160,800 | BARRED |
| `Rep-72A5` | NY Team C | 160,800 | BARRED |
| `Rep-9111` | NY Team B | 166,400 | ELIGIBLE |
| `Rep-EA87` | NY Team A | 184,000 | ELIGIBLE |

Notably, `NY Team C` ($160,800) would have exceeded the stale 2025 threshold but falls below the indexed 2026 threshold.

### Limits of the Evidence

`EX_03_workbook.xlsx` carries a template caption (`"Lendio - Team and Rep Mapping Template (Example)"` at `Sheet1!A1`) and omits payroll figures, hire dates, and titles; compensation relies entirely on HR's adopted team schedule. HR should verify actual payroll and D.C. work-location logs before presenting any restrictive covenant.

### Next Steps for HR

- **Barred Transferees (4):** Do **not** request post-employment non-competes from `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, or `Rep-72A5`; even asking a non-HCE covered employee to sign violates D.C. Code § 32-581.02(a) and creates exposure to administrative penalties and statutory damages (§ 32-581.04). Rely instead on confidentiality/trade-secret nondisclosure agreements and narrowly tailored conflict-of-interest policies permissible under § 32-581.02(b).
- **Eligible HCEs (2):** Satisfying the 2026 compensation test is necessary but not sufficient for `Rep-EA87` and `Rep-9111`. Before execution, HR must (1) confirm actual/expected statutory compensation and D.C. work percentage, (2) specify functional and geographic scope and limit any post-employment restriction to **365 calendar days or fewer** (§ 32-581.03(a)(1)), (3) deliver the written agreement at least **14 days** before required execution (§ 32-581.03(a)(2)), and (4) furnish the mandatory statutory notice prescribed by **D.C. Code § 32-581.03a(b)**.

## Recommendations and Conclusion

1. **IT:** Halt the 2023 mail purge immediately, enforce hold `IT_MAIL` (trigger `2023-03-27`), and follow `disclosure_retention_schedule.csv` (earliest release `2026-03-27`; final release `2026-04-21`).
2. **Compliance:** Maintain hold `COMPLIANCE` through `2026-04-21`; do not assert written NY compensation disclosure delivery to Harper; pull missing calls and underlying DocuSign records if commercial-financing review is needed.
3. **HR:** Restrict D.C. non-compete requests strictly to `Rep-EA87` and `Rep-9111` (subject to 365-day cap, 14-day advance delivery, and mandatory D.C. Code § 32-581.03a(b) notice) and withhold non-competes from `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`.
