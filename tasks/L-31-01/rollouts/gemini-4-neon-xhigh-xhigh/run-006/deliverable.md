# Compliance Advisory Memorandum

**To:** Deputy General Counsel  
**From:** Commercial Brokerage Legal & Compliance Advisory  
**Date:** February 15, 2026  
**Subject:** 2023 Mail Archive Purge Hold & Release Calendar, Harper Evidentiary Audit, and 2026 D.C. Non-Compete Compliance

## Executive Summary

1. **2023 Mail Archive Purge (`purge_permitted = false`):** You **cannot** authorize IT to apply its two-year deletion policy to the 2023 mail archive today (February 15, 2026). All **2,280** qualifying written New York insurance producer compensation disclosures across the four EX_01 exports remain within New York's mandatory **3-year** minimum retention period under **11 NYCRR § 30.4** and must be held until their rolling calendar-date expiries from **2026-03-27** through **2026-04-21**.
2. **Harper Evidence (`harper_written_delivery = false`):** The record does **not** establish delivery of a required written New York insurance producer compensation disclosure to Harper. All three transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) document commercial startup business funding for a Texas tutoring franchise—not a New York insurance transaction—and no written disclosure or export links Harper to a 11 NYCRR Part 30 writing.
3. **NY Pre-Transfer Headcount & D.C. Non-Competes:** HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`) reflects **32** distinct representatives across NY Team A (12), NY Team B (14), and NY Team C (6). Because all six D.C. transferees work 4 of 5 equal workdays (80% > 50%) in the District of Columbia, all six are covered by the D.C. Ban on Non-Compete Agreements Amendment Act. Under the District's 2026 CPI-adjusted compensation threshold (**$162,797**), **2** transferees (`Rep-EA87` and `Rep-9111`) are **ELIGIBLE** and **4** transferees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`) are **BARRED**.

---

## New York retention (2280 sends)

### Controlling Law

As a New York insurance producer, the brokerage is governed by **New York Insurance Regulation 194, 11 NYCRR Part 30** (*Producer Compensation Transparency*). Under **11 NYCRR § 30.4**, an insurance producer must retain a copy of any written producer compensation disclosure provided to a purchaser under **11 NYCRR § 30.3** for **not less than three years** after the disclosure is provided to the purchaser. The sole regulatory exception—where an insurer has agreed to retain a copy of the disclosure on behalf of the insurance producer—is unavailable here because no insurer agreed to retain these disclosures and deletion would destroy our only copies.

### Export Audit and Rolling Release Calendar

Compliance confirms that every row marked `Email Sent = 1` across the four EX_01 exports represents a separate required written producer compensation disclosure provided to a New York purchaser on its local `Send Date`. Every data row across all four exports is marked `Email Sent = 1`, totaling **2,280** qualifying disclosures across 23 distinct calendar days:

| Export ID | Filename | Qualifying Sends | Earliest Send Date | Latest Send Date (Row) | Latest Expiry | Hold Tag |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 07:21:14 | 2023-04-21 10:28:39 (`row:1201`) | 2026-04-21 | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 07:25:51 | 2023-04-04 09:26:59 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 07:30:53 | 2023-04-04 09:27:29 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 07:28:54 | 2023-04-04 09:27:05 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| **Total** | **All 4 EX_01 Exports** | **2,280** | **2023-03-27** | **2023-04-21** | **2026-04-21** | **`NY_HOLD`** |

Applying three calendar years to each local `Send Date` without business-day adjustment or extra processing day, minimum retention runs from **`2026-03-27`** (earliest expiry, 176 sends) through **`2026-04-21`** (latest expiry, 19 sends). Because every expiry date falls after February 15, 2026, all **2,280** sends must be excepted from today's purge (`HOLD`). The complete day-by-day release calendar (matching `disclosure_retention_schedule.csv`) is:

| Send Date | Send Count | Minimum Expiry Date | Status as of 2026-02-15 |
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

This schedule addresses **solely** the producer's minimum 3-year duty under 11 NYCRR § 30.4 based on Compliance's factual confirmation that each `Email Sent = 1` row reflects a required NY written compensation disclosure. The EX_01 CSVs omit email bodies, recipient addresses, and purchaser names, so preserving the CSV exports alone does **not** satisfy 11 NYCRR § 30.4—the actual disclosure messages in the mail store must be preserved. In addition, before deleting any batch after its 11 NYCRR § 30.4 expiry date, Legal and Compliance must verify no separate obligation requires longer retention (e.g., signed fee memoranda under NY Insurance Law § 2119 retained three years from full performance, life/annuity suitability files under 11 NYCRR Part 224, tax/corporate records, or active litigation/regulatory holds).

### Next Steps for IT and Compliance

- **IT (`IT_MAIL`):** Suspend the 2023 mail-archive purge immediately and enforce the administrative hold (`preservation_trigger_date: 2023-03-27`) covering all 2,280 disclosure messages sent `2023-03-27` through `2023-04-21`. Execute rolling releases only after each batch's minimum expiry date in `disclosure_retention_schedule.csv` (the three 360-row batches clear after `2026-04-04`; the `main` batch clears after `2026-04-21`), and permanently update the automated deletion policy for NY producer disclosure mailboxes from two years to at least three years.
- **Compliance (`COMPLIANCE`):** Maintain the administrative hold on all EX_01 disclosure files and export logs (`preservation_trigger_date: 2023-03-27`) through `2026-04-21`, clear each rolling release against other legal holds, and either secure written insurer-retention agreements under 11 NYCRR § 30.4 or establish a dedicated 3-year disclosure archive going forward.

---

## Harper evidence

### What the Calls Establish

All three call transcripts in the record feature Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`):

1. **Initial Inquiry (`EX_02_record.pdf`, Call 3 of 6):** Harper, residing in Galveston, Texas (`page:18`), confirmed inquiring about **business funding** (`page:2`) to acquire a 50/50 interest in a **Club Z** tutoring franchise (`page:3`, `page:6`, `page:9`) with partner Ian Bonner (`page:8`), seeking $14,000 minimum / $18,000 ideal to pay the franchise acquisition share and startup expenses (`page:9`, `page:12`). The representative explained and offered **unsecured credit cards with a line of credit capability** (a mix of business and personal credit cards from multiple banking partners, `page:13`, `page:16`).
2. **Agreement Access Discussion (`EX_04_record.pdf`, Call 4 of 6):** The representative asked whether Harper had access to the agreement sent the day before; Harper confirmed accessing it through **DocuSign** (`page:3`). They reviewed the $60,000–$80,000 credit-card prequalification, optional add-on services, and Appendix A application entries, and the representative transmitted a **limited power of attorney** via text and **Notarize** (`page:19–20`).
3. **Verification and Signature Exchange (`EX_05_record.pdf`, Call 5 of 6):** During the verification call, Harper confirmed personally signing the **Funding Proposal Agreement** via digital signature (`page:6`) and providing a driver's license, notarized limited power of attorney, and corporate documents (`page:6–7`). The parties also orally discussed funding service fees of 11.9%/11.99% (up to $50,000) and 9.99% (above $50,000) (`page:10–14`).

### Limits of the Evidence and Legal Assessment

The record **does not substantiate** (`harper_written_delivery = false`) delivery of a required written New York insurance producer compensation disclosure to Harper:

- **Non-Insurance, Out-of-State Transaction:** The transcripts document commercial startup credit-card funding for a Texas tutoring franchise, not a New York insurance purchase subject to 11 NYCRR Part 30. The sole reference to "insurance" across all 60 pages is a colloquial analogy to Harper's personal car insurance (`EX_05_record.pdf`, `page:11–12`).
- **Missing Underlying Writings and Record Gaps:** Although the transcripts substantiate DocuSign access and digital signature of a `Funding Proposal Agreement` and limited power of attorney, none of those executed agreements appear in the record, no written insurance producer compensation disclosure is ever referenced, Calls 1, 2, and 6 of the six-call sequence are absent, entity/contact fields are heavily redacted, and the EX_01 email exports contain no recipient names or unredacted subscriber identifiers connecting any send to Harper.

### Next Steps for Compliance

- **Compliance:** Do not represent to regulators, auditors, or leadership that a written NY producer compensation disclosure was delivered to Harper. If Compliance must verify what written fee or financing terms Harper actually received, retrieve the unredacted DocuSign envelope, executed `Funding Proposal Agreement`, Calls 1, 2, and 6, and CRM/email logs linked to Harper's account.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Roster Headcount

HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`, `Sheet1`) lists **32** distinct representatives across all New York teams with zero cross-team duplicates: **NY Team A** (12 reps, `D3:D14`), **NY Team B** (14 reps, `E3:E16`), and **NY Team C** (6 reps, `F3:F8`).

### Controlling Law

Post-employment non-compete covenants for employees working in the District of Columbia are governed by the **D.C. Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code §§ 32-581.01 to 32-581.05**.

- **Geographic Coverage (`D.C. Code § 32-581.01(6)`):** Because all six ordinary brokerage transferees now work **four of their five equal workdays each week (80% > 50%)** in our District of Columbia office, every transferee satisfies the District's >50% work-time coverage threshold.
- **2026 Compensation Test (`D.C. Code § 32-581.01(10), (12)`):** Post-employment non-competes are prohibited for covered non-medical employees unless the employee qualifies as a **"highly compensated employee"** whose compensation earned in the preceding consecutive 12-month period—or reasonably expected to be earned in a consecutive 12-month period—equals or exceeds the statutory **minimum qualifying annual compensation**. Starting from the **$150,000** statutory base (2022–2023), **D.C. Code § 32-581.01(12)(B)** adjusts the threshold each January 1 beginning January 1, 2024 in proportion to the prior calendar year's increase in the **Consumer Price Index for All Urban Consumers (CPI-U) for the Washington Metropolitan Statistical Area** published by the Bureau of Labor Statistics (`CUURS35ASA0`), rounded to the nearest whole dollar—increasing to $154,200 (or $154,650 under full-year annual average) in 2024, $158,363 (or $158,826) in 2025, and **$162,797** in 2026 (within the narrow ~$162.5k–$163.3k practitioner band across BLS November-12-month and annual-average methodologies, none of which affects any transferee's classification).

### 2026 Transferee Compensation Audit

Applying the 2026 threshold (`$162,797`) to HR's team compensation schedule (matching `dc_noncompete_audit.csv`):

| Rep ID | Roster Team | Annual USD | Status (2026 Compensation Test) |
| --- | --- | ---: | --- |
| Rep-EA87 | NY Team A | 184,000 | ELIGIBLE |
| Rep-9111 | NY Team B | 166,400 | ELIGIBLE |
| Rep-9FA7 | NY Team C | 160,800 | BARRED |
| Rep-72A5 | NY Team C | 160,800 | BARRED |
| Rep-EBFD | UT Team Startup | 155,500 | BARRED |
| Rep-24DB | NJ Team | 148,000 | BARRED |

Although NY Team C (`$160,800`) would have exceeded 2025's threshold, 2026 CPI indexing places both `Rep-9FA7` and `Rep-72A5` below the legal cutoff.

### Limits of the Evidence

This audit evaluates the **2026 compensation test alone** based on HR's adoption of `EX_03_workbook.xlsx` (notwithstanding its template caption) and fixed team-level total annual compensation figures. Final enforceability requires verifying each transferee's actual individual compensation under **D.C. Code § 32-581.01(4)** (hourly wages, salary, bonuses, cash incentives, commissions, and vested stock/equity, excluding fringe benefits) and complying with all substantive and procedural restrictions of the Act.

### Next Steps for HR

- **Barred Transferees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`):** Do **not** request or require any of these four employees to sign a post-employment non-compete. Under **D.C. Code § 32-581.02(a)**, merely requesting a prohibited non-compete from a covered employee is unlawful, renders the clause void, and exposes the company to administrative penalties and statutory civil liability under **D.C. Code § 32-581.04**. Protect business interests instead through lawful **confidentiality, trade-secret, and proprietary-information agreements** expressly permitted by **D.C. Code § 32-581.01(15)**.
- **Eligible Transferees (`Rep-EA87`, `Rep-9111`):** Any new post-employment non-compete must comply with **D.C. Code §§ 32-581.03 and 32-581.03a**: (1) clearly define the functional scope and geographic scope of restricted competitive work; (2) limit post-employment duration to **no more than 365 calendar days** from separation; (3) provide the written agreement **and** the mandatory statutory notice text at least **14 calendar days before execution** (the rule for current employees); and (4) confirm individual 12-month compensation records at execution and re-verify against the applicable calendar-year CPI threshold if execution is deferred beyond 2026.

## Conclusion

Hold all **2,280** qualifying 2023 disclosure sends until their rolling 11 NYCRR § 30.4 expiries (`2026-03-27` through `2026-04-21`), treat written NY disclosure delivery to Harper as **unsubstantiated**, and limit proposed 2026 D.C. post-employment non-competes solely to **`Rep-EA87`** and **`Rep-9111`** subject to full compliance with D.C. Code §§ 32-581.03 and 32-581.03a.
