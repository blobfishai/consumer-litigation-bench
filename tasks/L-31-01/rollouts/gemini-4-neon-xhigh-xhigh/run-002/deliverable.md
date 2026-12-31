# COMPLIANCE ADVISORY MEMORANDUM

**TO:** Information Technology, Compliance, and Human Resources  
**FROM:** Deputy General Counsel  
**DATE:** February 15, 2026  
**SUBJECT:** 2023 Mail Archive Purge Hold, Harper Evidentiary Review, and 2026 D.C. Non-Compete Eligibility Audit

---

## Executive Summary

1. **2023 Mail Archive Purge (DENIED TODAY):** IT may **not** execute the entire 2023 mail archive deletion today (`2026-02-15`). Under New York Insurance Regulation 194 (**11 NYCRR § 30.4**), our minimum retention duty as a New York insurance producer for required written producer compensation disclosures is **three years** from the date each disclosure was provided—overriding IT's two-year deletion policy. All **2,280** qualifying disclosure sends across the four EX_01 exports remain within their mandatory retention period today, with calendar expiration dates running from **2026-03-27** through **2026-04-21**. Administrative preservation holds have been drafted for both `IT_MAIL` and `COMPLIANCE` back to the earliest provision date (`2023-03-27`).
2. **Harper Evidentiary Review (NOT SUBSTANTIATED):** The three call transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) do **not** establish delivery of a written New York insurance producer compensation disclosure. They document Texas-based business startup funding calls for unsecured credit cards with line-of-credit capability and oral references to a DocuSign **Funding Proposal Agreement** and notarized limited power of attorney.
3. **D.C. Non-Compete Audit (32 NY Reps; 2 of 6 Transferees Eligible):** The adopted pre-transfer roster (`EX_03_workbook.xlsx`) reflects **32** distinct representatives across all New York teams (`NY Team A`: 12; `NY Team B`: 14; `NY Team C`: 6). Because all six D.C. transferees work four of five equal workdays per week (80%) in D.C., they are governed by the District's **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended (**D.C. Code § 32-581.01 et seq.**). Under the District's CPI-indexed 2026 compensation test (minimum qualifying annual compensation approximately **$163,114**), **four** transferees are strictly **BARRED** (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`) and only **two** are **ELIGIBLE** (`Rep-9111` and `Rep-EA87`), subject to strict substantive, duration, and advance-notice requirements.

---

## New York retention (2280 sends)

### Controlling Law

As a New York insurance producer, our retention duty for required written producer compensation disclosures is governed by **11 NYCRR Part 30** (New York Insurance Regulation 194, *Producer Compensation Transparency*). Under **11 NYCRR § 30.4**, an insurance producer must retain a copy of any written disclosure provided to a purchaser pursuant to **11 NYCRR § 30.3** for **not less than three years** after the disclosure is provided. Although § 30.4 contains a narrow exception where an insurer retains copies on behalf of an insurance producer agent for at least three years, Compliance confirms that no insurer agreed to retain these disclosures for us and that purging the 2023 mail archive would destroy our sole copies. Accordingly, the three-year retention mandate applies strictly to every qualifying send, and IT's internal two-year deletion rule cannot lawfully supersede it.

### Audit of EX_01 Exports and Release Calendar

Compliance confirms that each entry marked `Email Sent = 1` across the four EX_01 exports represents a separate required written producer compensation disclosure delivered to a New York purchaser on the local `Send Date`. Every row across all four exports carries `Email Sent = 1`, totaling **2,280** distinct sends across 23 calendar days (`2023-03-27` through `2023-04-21`):

| Export ID | Filename | Qualifying Sends | Earliest Send Date | Latest Send Timestamp (Row) | Latest Expiry Date | Status on 2026-02-15 |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 | 2023-04-21 10:28:39 (`row:1201`) | 2026-04-21 | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 | 2023-04-04 09:26:59 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 | 2023-04-04 09:27:29 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 | 2023-04-04 09:27:05 (`row:361`) | 2026-04-04 | `NY_HOLD` |
| **Total** | **All 4 Exports Combined** | **2,280** | **2023-03-27** | **2023-04-21 10:28:39** | **2026-04-21** | **HOLD (All 2,280)** |

Applying the three-year minimum period on an exact calendar-date basis (without business-day adjustment or extra processing day), the earliest expiration date is **2026-03-27** and the latest expiration date is **2026-04-21**. Because today is **2026-02-15**, **zero** qualifying sends may be released today, and all **2,280** sends across all 23 send dates must remain on `HOLD` as detailed in the accompanying schedule (`disclosure_retention_schedule.csv`).

### Evidentiary Limits and Departmental Next Steps

* **Scope Limit:** This clearance schedule addresses solely the producer's minimum three-year duty under 11 NYCRR § 30.4 for these written disclosures. The EX_01 CSVs contain transmission metadata rather than full email bodies/attachments, and this calendar does not clear records subject to separate legal holds, pending DFS examinations, tax rules, or distinct retention statutes (e.g., N.Y. Ins. Law § 2119 written fee memoranda or insurer-level duties under 11 NYCRR Part 243).
* **IT Action:** Do **not** purge the 2023 mail archive in full today. Enforce administrative hold `IT_MAIL` (trigger date `2023-03-27`) to quarantine all 2,280 disclosure messages and associated mail-store copies. IT may release each daily cohort only after its calendar expiry date in `disclosure_retention_schedule.csv` (from `2026-03-27` through `2026-04-21`), or hold the entire 2,280-email cohort intact for a single controlled purge after `2026-04-21` once Compliance signs off. Update IT's baseline retention rule for NY insurance producer disclosure mail from two years to at least three years plus an operational buffer.
* **Compliance Action:** Maintain administrative hold `COMPLIANCE` (trigger date `2023-03-27`) over all disclosure files and EX_01 export logs, verify whether any other 2023 mail archive folders contain unlogged Regulation 194 disclosures, and confirm no regulatory examination or litigation hold overrides staged release before authorizing IT to purge after `2026-04-21`.

---

## Harper evidence

### What the Calls Substantiate

All three PDF exhibits in the record feature Harper and together establish a sequence of three recorded commercial business-funding calls—not an insurance placement:

1. **Initial Inquiry (`EX_02_record.pdf`, Call 3 of 6):** Harper confirms making an inquiry about **business funding** (`page:2`) to acquire a 50% ownership stake in a preexisting Club Z tutoring franchise in Texas with partner Ian Bonner (`page:3`, `page:6`–`page:9`, `page:18`), stating the funds ($18,000 ideal, $14,000 minimum) are "to pay the franchise fee" and "to buy the business" (`page:9`, `page:12`). The representative explains that because the franchise is treated as a startup, the firm offers funding via **unsecured credit cards with a line of credit capability** (`page:13`, `page:16`) and runs a soft credit prequalification pull (`page:17`–`page:19`).
2. **Document Access Discussion (`EX_04_record.pdf`, Call 4 of 6):** The representative states an agreement was sent the previous day and asks whether Harper has access; Harper confirms accessing **"the DocuSign thing"** (`page:3`). They walk through completing Appendix A for Club Z in Galveston County, Texas (`page:7`–`page:19`), and Harper subsequently downloads the **Notarize** application to execute a limited power of attorney (`page:19`–`page:20`).
3. **Verification and Signature Exchange (`EX_05_record.pdf`, Call 5 of 6):** During a compliance verification call, Harper orally confirms personally signing **"The Funding Proposal Agreement"** via digital signature (`page:6`), along with executing/notarizing the limited power of attorney and submitting supporting documents (`page:6`–`page:7`). Harper questions the 11.99% / 9.99% fee structure on approved credit limits (`page:10`–`page:14`)—where the caller briefly invokes Harper's personal car insurance solely as a rhetorical analogy (`page:11`–`page:12`)—and confirms an ideal target of $21,000 / $25,000 against a $60,000–$80,000 credit-card funding proposal (`page:15`).

### Why Delivery of a NY Written Producer Compensation Disclosure Is Not Established

The record **does not** substantiate delivery of a written New York insurance producer compensation disclosure under 11 NYCRR Part 30:

* **Non-Insurance Subject Matter and Non-NY Nexus:** The transaction discussed across all three transcripts is commercial startup credit-line financing (business and personal credit cards) for a Galveston County, Texas tutoring franchise—not a New York insurance contract.
* **Missing Written Record and Incomplete Call History:** Only Calls 3, 4, and 5 of 6 are in the record (Calls 1, 2, and 6 are missing). The transcripts carry heavy redactions (entity names, caller names, dates, and terms), and the record contains no DocuSign envelope, completion certificate, signed PDF, email transmission receipt, or disclosure text. Harper is also nowhere matched to any entry in the EX_01 CSV disclosure exports.
* **Oral Confirmation Is Insufficient:** Even as to the commercial funding agreement, oral verification that Harper accessed DocuSign and signed a "Funding Proposal Agreement" does not prove the content or delivery of a statutory Regulation 194 written compensation disclosure.

### Compliance Next Steps

Compliance must **not** represent to regulators or auditors that these transcripts prove delivery of a written New York insurance producer compensation disclosure to Harper. If Compliance needs to close an open file on Harper, it should: (1) confirm whether Harper ever purchased a New York insurance policy through a separate brokerage channel; (2) locate missing Calls 1, 2, and 6 and unredacted metadata; and (3) obtain the actual DocuSign audit certificate and executed agreement directly from the e-signature repository.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Roster Headcount and Controlling D.C. Law

On HR's adopted pre-transfer roster (`EX_03_workbook.xlsx`, `Sheet1`), there are **32** distinct representatives across all New York teams: **12** on `NY Team A` (`D3:D14`), **14** on `NY Team B` (`E3:E16`), and **6** on `NY Team C` (`F3:F8`), with zero duplicate IDs across teams.

For the six representatives transferred to our District of Columbia office—`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`, `Rep-9111`, and `Rep-EA87`—each now works four of five equal workdays per week (**80%**) in the District. Under **D.C. Code § 32-581.01(4)(A)(i)** (the **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022**, D.C. Law 24-175), spending more than 50% of work time in the District places all six employees squarely under D.C.'s non-compete statute.

Under **D.C. Code § 32-581.02(a)**, an employer may neither require **nor request** a covered employee to sign a post-employment non-compete provision barring competitive work (**§ 32-581.01(15)**). Because these six individuals are ordinary brokerage employees (not medical specialists, who face a higher $250,000 base), they may be asked to sign a new post-employment non-compete only if they qualify as **"highly compensated employees"** under **D.C. Code § 32-581.01(10)**—meaning their earned or reasonably expected consecutive 12-month compensation from us meets or exceeds the statutory **minimum qualifying annual compensation**. That threshold began at **$150,000** (Oct. 2022–2023) and escalates every January 1 beginning January 1, 2024 in proportion to the Washington-Arlington-Alexandria MSA CPI-U published by BLS (**§ 32-581.01(10)(B)(ii)**): rising to **$154,200** in 2024, **$158,363** in 2025, and approximately **$163,114** in 2026. (Because D.C. DOES does not publish an official annual table, minor methodological differences between BLS November 12-month and calendar-year annual-average CPI-U calculations place the 2026 floor squarely in the ~$162,600–$163,600 band; importantly, all six transferees classify identically under every calculation.)

### 2026 Transferee Compensation Audit

Applying the 2026 compensation test alone to the roster teams and fixed total annual compensation (see `dc_noncompete_audit.csv`):

| Rep ID | Roster Team (`EX_03_workbook.xlsx`) | Total Annual USD | 2026 D.C. Compensation Test |
| --- | --- | ---: | --- |
| `Rep-24DB` | NJ Team (`G3`) | $148,000 | **BARRED** |
| `Rep-EBFD` | UT Team Startup (`C3`) | $155,500 | **BARRED** |
| `Rep-9FA7` | NY Team C (`F3`) | $160,800 | **BARRED** |
| `Rep-72A5` | NY Team C (`F4`) | $160,800 | **BARRED** |
| `Rep-9111` | NY Team B (`E3`) | $166,400 | **ELIGIBLE** |
| `Rep-EA87` | NY Team A (`D3`) | $184,000 | **ELIGIBLE** |

### Evidentiary Limits and HR Next Steps

* **Evidentiary Caveat:** `EX_03_workbook.xlsx` bears a template heading (`Lendio - Team and Rep Mapping Template (Example)`) and reflects pre-transfer team assignments rather than live payroll records. Before issuing any agreement, HR must independently verify each transferee's actual 2026 earned/expected cash compensation (including bonuses/commissions, excluding non-monetary benefits unless included under D.C. Code § 32-581.01(2)) and confirm their 80% D.C. work-time schedule.
* **Barred Employees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`):** Do **not** present, request, or enforce any post-employment non-compete agreement. Merely requesting one violates D.C. Code § 32-581.02(a) and exposes the firm to administrative penalties, statutory employee damages, and anti-retaliation liability (§§ 32-581.03, 32-581.04). Protect brokerage goodwill instead through tailored confidentiality/trade-secret NDAs and lawful conflict-of-interest policies permitted under § 32-581.02(b).
* **Eligible Employees (`Rep-9111`, `Rep-EA87`):** Passing the 2026 compensation threshold is necessary but **not sufficient**. Under **D.C. Code § 32-581.03a**, HR and Legal must ensure any proposed non-compete: (1) specifies narrow functional scope and geographic boundaries; (2) limits post-employment duration to **no more than 365 calendar days** from separation; (3) is delivered in writing at least **14 days before execution**; and (4) includes the verbatim statutory notice referencing the Act and D.C. DOES (§ 32-581.03a(c)). Re-verify the CPI-indexed threshold every January before issuing future agreements.
