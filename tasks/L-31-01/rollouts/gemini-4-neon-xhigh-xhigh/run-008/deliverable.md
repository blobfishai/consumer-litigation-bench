# Compliance Advisory Memorandum

**TO:** Deputy General Counsel, Commercial Brokerage  
**FROM:** Office of the General Counsel — Regulatory & Employment Compliance  
**DATE:** February 15, 2026  
**RE:** 2023 Mail Archive Purge Hold & Release Calendar, Harper Disclosure Record Review, and D.C. Transfer Non-Compete Audit  

---

## Executive Summary

1. **2023 Mail Archive Purge — Full Purge Prohibited Today:** You may **not** authorize an across-the-board purge of the 2023 mail archive today (February 15, 2026). All **2,280** required New York written producer compensation disclosure emails across the four `EX_01` exports must be excepted from IT's two-year deletion policy under New York Insurance Regulation 194 (**11 NYCRR Part 30; 11 NYCRR § 30.3(f)**) and retained through their respective three-year expiration dates running from **2026-03-27** through **2026-04-21**.
2. **Harper Record — No Written Producer Compensation Disclosure Established:** The record (`EX_02_record.pdf`, `EX_04_record.pdf`, `EX_05_record.pdf`) does **not** establish delivery of a written New York insurance producer compensation disclosure to Harper. The three call transcripts reflect a Texas business-startup credit-line funding transaction rather than an insurance sale, and substantiate only Harper's oral confirmation of accessing a DocuSign agreement and digitally signing a Funding Proposal Agreement (along with a notarized limited power of attorney).
3. **D.C. Transfers — Two of Six Eligible Under Compensation Test:** The adopted pre-transfer roster (`EX_03_workbook.xlsx`) reflects **32** distinct representatives across all New York teams (NY Team A: 12; NY Team B: 14; NY Team C: 6). Of the six D.C. transferees (each working four of five equal workdays, or 80%, in our D.C. office), only **2** (`Rep-9111` on NY Team B at $166,400 and `Rep-EA87` on NY Team A at $184,000) meet the District of Columbia's 2026 highly compensated employee compensation cutoff (~$162,956 under **D.C. Code § 32-581.01(10), (14)**). The remaining **4** (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`) are **barred** from being asked to sign post-employment non-compete agreements.

---

## New York retention (2280 sends)

### Controlling Law
Under **New York Insurance Regulation 194 (11 NYCRR Part 30)**, promulgated under the New York Insurance Law (including N.Y. Ins. Law §§ 201, 301, 2110), **11 NYCRR § 30.3(f)** mandates that an insurance producer retain a copy of any written producer compensation disclosure provided to a New York purchaser pursuant to § 30.3 for **not less than three years** after the disclosure is provided. Although § 30.3(f) relieves the producer of direct retention where an insurer agrees to retain a copy for the producer, no insurer agreed to retain these disclosures for us, and IT's 2023 mail archive stores our sole copies. IT's general two-year deletion policy is therefore superseded by the three-year regulatory floor, measured strictly to the calendar anniversary date three years after each local `Send Date` without any business-day adjustment or extra processing day.

### Reconciliation of the Four EX_01 Exports
Every data row across all four `EX_01` exports carries `Email Sent = 1` and a unique local send timestamp, totaling **2,280** distinct written disclosures across **23** calendar send dates from **2023-03-27** through **2023-04-21**:

| Export ID | Filename | Qualifying Sends | Earliest Send | Latest Send (Row) | Latest Expiry | Hold Status (2026-02-15) |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 07:21:14 | 2023-04-21 10:28:39 (`row:1201`) | 2026-04-21 | NY_HOLD |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 07:25:51 | 2023-04-04 09:26:59 (`row:361`) | 2026-04-04 | NY_HOLD |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 07:30:53 | 2023-04-04 09:27:29 (`row:361`) | 2026-04-04 | NY_HOLD |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 07:28:54 | 2023-04-04 09:27:05 (`row:361`) | 2026-04-04 | NY_HOLD |
| **Total** | **All 4 exports** | **2,280** | **2023-03-27** | **2023-04-21** | **2026-04-21** | **All HOLD** |

Because the earliest expiry (**2026-03-27**) and latest expiry (**2026-04-21**) are both after February 15, 2026, **all 2,280 sends** must be held today (`purge_permitted = false`).

### IT Release Calendar (`disclosure_retention_schedule.csv`)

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

### Evidentiary Limits & Department Next Steps
* **Limits of the Evidence:** The four `EX_01` exports contain send metadata only—`SubscriberKey` is blank, `TriggeredSendDefinitionObjectID` is redacted as `[REDACTED-ENVELOPE]`, and message bodies/attachments are absent—making the 2023 mail archive indispensable as our sole proof of each written disclosure's text and delivery. This opinion addresses only the producer's three-year minimum retention obligation under 11 NYCRR § 30.3(f); IT and Compliance must independently confirm no separate litigation hold, NYDFS inquiry, or statutory record-keeping obligation covers these emails before releasing them after expiry.
* **IT (`IT_MAIL`):** Immediately suspend the two-year deletion job for all 2,280 NY disclosure emails under the administrative preservation hold (trigger date `2023-03-27`). Follow the release calendar above—or, to avoid partial-batch errors, retain the entire 2,280-message set uniformly until after **2026-04-21**. Non-disclosure 2023 mail outside this cohort may be purged only if reliably segregated and cleared of any separate holds.
* **Compliance (`COMPLIANCE`):** Preserve the four `EX_01` exports and disclosure files under hold (`NY_HOLD`) through **2026-04-21**, audit other 2023–2025 disclosure batches for the same two-year/three-year mismatch, and reconfigure archival rules so NY Regulation 194 written disclosures are automatically retained for at least three years outside IT's two-year general mail purge.

---

## Harper evidence

### What the Calls Substantiate
Three call transcripts in the record feature Harper—`EX_02_record.pdf` (Call 3 of 6), `EX_04_record.pdf` (Call 4 of 6), and `EX_05_record.pdf` (Call 5 of 6):

* **Initial Inquiry (`EX_02_record.pdf`):** Harper confirmed submitting an inquiry about **business funding** (`page:2`, lines 5–9) to pay the franchise fee and acquire a 50% ownership stake in a preexisting Club Z tutoring franchise in Texas with partner Ian Bonner (`pages:6–10`, `18`). The representative offered **unsecured credit cards with a line of credit capability** (`pages:13–16`, specifically `page:16`, lines 14–19) and ran a soft credit pull for prequalification (`pages:17–19`).
* **Access Discussion (`EX_04_record.pdf`):** When asked about access to the agreement sent the day before, Harper confirmed accessing it via **DocuSign** (`page:3`, lines 5–9: *"Are you talking about the DocuSign thing? ... Yeah, yeah. I have that."*). The call walked through the $60,000–$80,000 prequalification, optional add-on services, and Appendix A, which Harper submitted online (`pages:7–18`), and the representative initiated a **limited power of attorney** via **Notarize** (`pages:19–20`).
* **Signature Exchange & Verification (`EX_05_record.pdf`):** Harper orally confirmed personally signing the **Funding Proposal Agreement** via digital signature (`page:6`, lines 14–18), signing and notarizing the limited power of attorney, and submitting identification and entity records (`pages:6–7`), while discussing approval-based fees (11.99%, or 9.99% above $50,000) and setting a $21,000 ideal / $25,000 target funding goal (`pages:10–15`).

### Limits of the Evidence & Regulatory Conclusion
The record does **not** establish delivery of a written New York insurance producer compensation disclosure to Harper (`harper_written_delivery = false`):

1. **Non-Insurance Transaction:** The calls involve commercial **business startup funding** through unsecured credit cards/credit lines, not the placement or sale of an insurance contract (the only reference to "insurance" is a car-insurance analogy on `EX_05_record.pdf`, `pages:11–12`).
2. **Non-New York Jurisdiction:** Harper resides in Galveston County, Texas, and is acquiring/registering a Texas LLC (`EX_02_record.pdf`, `page:18`; `EX_04_record.pdf`, `pages:14`, `18`; `EX_05_record.pdf`, `page:5`), with no evidence of a New York insurance purchaser.
3. **Incomplete and Uncorroborated Record:** Entity names, advisor names, dates, and portions of titles are redacted; Calls 1, 2, and 6 of 6 are missing; the actual written Funding Proposal Agreement, Appendix A, limited POA, DocuSign Certificate of Completion, and Notarize audit trail are absent from the record; and the anonymized `EX_01` email exports cannot link any send to Harper.

### Next Steps for Compliance
Compliance must **not** represent to NYDFS or internal auditors that Harper received a written 11 NYCRR § 30.3 producer compensation disclosure. If Compliance needs to substantiate disclosures or executed documents for Harper's funding transaction, it should collect Calls 1, 2, and 6, the unredacted Funding Proposal Agreement, DocuSign completion certificates, and Notarize records, and evaluate commercial-financing disclosure rules separately.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Roster Headcount
Auditing HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`, `Sheet1`) confirms **32 distinct representatives** across the three New York teams with zero cross-team duplication:
* **NY Team A (`D3:D14`):** 12 representatives (including transferee `Rep-EA87`)
* **NY Team B (`E3:E16`):** 14 representatives (including transferee `Rep-9111`)
* **NY Team C (`F3:F8`):** 6 representatives (including transferees `Rep-9FA7` and `Rep-72A5`)

The remaining two transferees sit on **NJ Team** (`Rep-24DB`, `G3`) and **UT Team Startup** (`Rep-EBFD`, `C3`).

### Controlling Law & 2026 Compensation Test
Under the District of Columbia **Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.**, an employer may not require or request a "covered employee" to sign an agreement containing a post-employment non-compete provision (**D.C. Code § 32-581.02(a)**). Because each of the six transferees works four of five equal workdays per week (**80% > 50%**) in our D.C. office, all six satisfy the District's geographic coverage threshold (**D.C. Code § 32-581.01(6)**). As ordinary brokerage employees (not medical specialists, broadcast employees, or business sellers), they may be asked to sign a new post-employment non-compete only if they qualify as **highly compensated employees** (**D.C. Code § 32-581.01(10)**), meaning their earned or reasonably expected consecutive 12-month compensation from us is **greater than or equal to** the District's minimum qualifying annual compensation.

Under **D.C. Code § 32-581.01(14)**, the statutory base of **$150,000** (2022–2023) adjusts every January 1 beginning January 1, 2024 in proportion to the prior calendar year's increase in the BLS **CPI-U for the Washington-Arlington-Alexandria, DC-VA-MD-WV MSA**, adjusted to the nearest whole dollar—increasing to **$154,200** in 2024 (+2.8%), **$158,363** in 2025 (+2.7%), and **$162,956** in 2026 (reflecting 2025 Washington-area CPI-U growth; minor methodological differences between November 12-month and calendar-year annual-average CPI-U place the 2026 cutoff within a tight ~$162,500–$163,500 range, leaving zero borderline ambiguity across these six transferees).

### Transferee Audit (`dc_noncompete_audit.csv`)

| Rep ID | Roster Team | Annual USD | 2026 Compensation Test Status |
| --- | --- | ---: | --- |
| `Rep-EA87` | NY Team A | $184,000 | **ELIGIBLE** |
| `Rep-9111` | NY Team B | $166,400 | **ELIGIBLE** |
| `Rep-9FA7` | NY Team C | $160,800 | **BARRED** |
| `Rep-72A5` | NY Team C | $160,800 | **BARRED** |
| `Rep-EBFD` | UT Team Startup | $155,500 | **BARRED** |
| `Rep-24DB` | NJ Team | $148,000 | **BARRED** |

### Evidentiary Limits & Next Steps for HR
* **Confirm Actual Payroll Documentation:** Because `EX_03_workbook.xlsx` carries a template caption (`Lendio - Team and Rep Mapping Template (Example)`) and contains no pay figures, HR must verify each transferee's actual signed compensation records and ensure only statutory "compensation" under **D.C. Code § 32-581.01(4)** (salary, hourly wages, bonuses, cash incentives, commissions, overtime, vested stock—excluding non-cash fringe benefits) is counted.
* **Do Not Request Non-Competes From the 4 Barred Employees:** HR must **not** ask `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, or `Rep-72A5` to sign any post-employment non-compete; merely requesting an unlawful agreement violates **D.C. Code § 32-581.02** and exposes the firm to administrative penalties and enforcement. Rely instead on lawful confidentiality/trade-secret agreements and narrowly tailored non-solicitation or conflict-of-interest policies permitted under **D.C. Code § 32-581.02(d)**.
* **Complete All Statutory Formalities for the 2 Eligible Employees:** Passing the 2026 compensation test for `Rep-9111` and `Rep-EA87` is necessary but not sufficient. Before presenting any agreement, HR and Legal must satisfy every requirement of **D.C. Code § 32-581.03**, including: (1) providing the proposed agreement in writing at least **14 calendar days** before execution (for current employees); (2) including the verbatim **D.C. statutory notice** (§ 32-581.03(c)); (3) capping post-employment duration at **365 calendar days** (§ 32-581.03(a)(2)); and (4) specifying reasonable functional and geographic scope tied to legitimate brokerage interests.
