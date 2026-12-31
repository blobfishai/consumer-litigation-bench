# Compliance Advisory Memorandum

**TO:** Deputy General Counsel, Commercial Brokerage  
**FROM:** Regulatory & Employment Compliance Counsel  
**DATE:** February 15, 2026  
**SUBJECT:** 2023 Mail Archive Purge Hold (11 NYCRR Part 30), Harper Record Audit, and District of Columbia Non-Compete Eligibility  

---

## Executive Summary

1. **2023 Mail Archive Purge — Hold Required Today:** You **cannot** authorize the entire purge of the 2023 mail archive today (`2026-02-15`). Under New York Insurance Regulation 194 (**11 NYCRR § 30.4**), an insurance producer must retain copies of required written producer compensation disclosures for **not less than three years** after they are given unless an insurer agrees to retain them on the producer's behalf. All **2,280** qualifying disclosure emails across the four `EX_01` exports were sent between **March 27, 2023** and **April 21, 2023**, meaning their minimum retention periods expire between **March 27, 2026** and **April 21, 2026**. IT's two-year deletion policy cannot override this three-year regulatory mandate. All four exports have been tagged `NY_HOLD`, and administrative preservation holds have been drafted for `IT_MAIL` and `COMPLIANCE`.
2. **Harper Evidence — No Proof of Written NY Insurance Disclosure:** The case record does **not** substantiate delivery of a written New York insurance producer compensation disclosure to Harper. The three call transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) document a Texas-based **business startup funding** transaction involving unsecured business and personal credit cards with line-of-credit capability, a **DocuSign** walkthrough, and Harper's digital signature on a **Funding Proposal Agreement** and a limited power of attorney.
3. **D.C. Transfers — 32 NY Reps; Only 2 of 6 Transferees Eligible:** The HR-adopted pre-transfer roster (`EX_03_workbook.xlsx`) lists **32** distinct New York representatives across NY Teams A, B, and C. Because all six transferees work four of five equal workdays (**80%**) in the District of Columbia office, all six are covered by the **D.C. Ban on Non-Compete Agreements Amendment Act of 2020** (as amended, **D.C. Code § 32-581.01 et seq.**). Applying the District's CPI-indexed 2026 minimum qualifying annual compensation cutoff (**$162,797**), only **2** transferees (**Rep-EA87** at $184,000 and **Rep-9111** at $166,400) pass the compensation test, while **4** transferees (**Rep-9FA7**, **Rep-72A5**, **Rep-EBFD**, and **Rep-24DB**) are strictly barred.

---

## New York retention (2280 sends)

### Controlling Law

As a licensed New York insurance producer providing written producer compensation disclosures to New York purchasers under **11 NYCRR § 30.3** (Insurance Regulation 194, *Producer Compensation Transparency*), the firm is governed by **11 NYCRR § 30.4** (*Retention of disclosure*). Section 30.4 mandates that an insurance producer retain a copy of any written compensation disclosure provided pursuant to § 30.3 for **not less than three years** after the disclosure is given. Although § 30.4 provides a narrow exception when an insurer agrees to retain the disclosure on the producer's behalf for the full three-year period, Compliance has confirmed that **no insurer agreed to retain these records for us**, and purging the mail archive would destroy our only copies.

Internal retention schedules (including IT's two-year email deletion policy) must yield to binding New York Department of Financial Services (DFS) regulations. Using each send's exact three-year calendar anniversary date without business-day adjustment or extra processing day (consistent with N.Y. Gen. Constr. Law § 58 calendar-year computation), no disclosure sent on or after February 15, 2023 has yet cleared the three-year minimum period as of February 15, 2026.

*Scope Limitation:* This release calendar governs **only** the producer's three-year minimum retention obligation under 11 NYCRR § 30.4 for these written compensation disclosures. Before executing any deletion after expiry, Legal and Compliance must verify that no independent statutory retention period (such as N.Y. Ins. Law § 2119 service-fee memoranda, fiduciary/tax records, or other DFS rules) or active litigation hold covers the same mailboxes.

### Audit Findings & Release Calendar

All four `EX_01` exports consist entirely of qualifying rows (`Email Sent = 1`) with valid local `Send Date` timestamps between `2023-03-27` and `2023-04-21`:

| Export ID | Filename | Qualifying Sends | Date Range | Latest Qualifying Send (`row:N`) | Latest Expiry | Tag |
| --- | --- | ---: | --- | --- | --- | --- |
| `main` | `EX_01_structured.csv` | 1,200 | 2023-03-27 to 2023-04-21 | `2023-04-21 10:28:39` (`row:1201`) | `2026-04-21` | `NY_HOLD` |
| `469a4f04` | `469a4f04_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:26:59` (`row:361`) | `2026-04-04` | `NY_HOLD` |
| `5d2faff3` | `5d2faff3_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:27:29` (`row:361`) | `2026-04-04` | `NY_HOLD` |
| `f09d893a` | `f09d893a_EX_01_structured.csv` | 360 | 2023-03-27 to 2023-04-04 | `2023-04-04 09:27:05` (`row:361`) | `2026-04-04` | `NY_HOLD` |
| **Total** | **All Four Exports** | **2,280** | **2023-03-27 to 2023-04-21** | **`2023-04-21 10:28:39`** | **`2026-04-21`** | **`NY_HOLD`** |

Because Compliance confirmed that each entry marked `Email Sent = 1` across the four exports represents a separate required disclosure, **2,280** individual sends across **23** distinct calendar dates must be excepted from today's purge. The full daily release calendar is supplied in `disclosure_retention_schedule.csv`:

* **First expiry date:** `2026-03-27` (176 sends from `2023-03-27`).
* **Sub-export clearance (`469a4f04`, `5d2faff3`, `f09d893a`):** All 1,080 sends across the three supplemental exports expire on or before `2026-04-04`.
* **Last expiry date:** `2026-04-21` (final 19 sends from `2023-04-21` in `EX_01_structured.csv`).
* **Status as of `2026-02-15`:** All 23 dates (2,280 sends) are **`HOLD`**.

### Next Steps for IT and Compliance

* **IT (`IT_MAIL`):** Immediately suspend automated deletion of the 2023 mail archive for all 2,280 disclosure sends under the administrative preservation hold (trigger date `2023-03-27`). Do not delete any record until *after* its three-year calendar expiry date passes per `disclosure_retention_schedule.csv` (or, operationally simplest and lowest risk, hold all four cohorts intact until after `2026-04-21` and perform a single verified release). Update IT's baseline retention policy for New York producer compensation disclosures from two years to at least three years (plus any operational buffer) to prevent recurring conflicts.
* **Compliance (`COMPLIANCE`):** Maintain the administrative preservation hold over the disclosure files and the four `EX_01` audit exports through `2026-04-21`. Audit whether any other 2023 mail archive folders outside March 27–April 21 contain unlogged NY producer disclosures before authorizing IT to purge other portions of the 2023 archive.

---

## Harper evidence

### What the Calls Establish

Three call transcripts in the record feature Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`). Taken together, they establish a commercial **business startup funding** engagement—not an insurance placement and **not** delivery of a written New York insurance producer compensation disclosure under 11 NYCRR § 30.3:

1. **Initial Inquiry (`EX_02_record.pdf`, Call 3 of 6):** Harper—a Texas resident (`page:18`)—confirmed inquiring about **business funding** (`page:2`) to acquire a 50% stake in a preexisting Club Z tutoring franchise (`page:2`–`3`, `6`, `9`). The representative explained that because the franchise acquisition is treated as a startup, traditional business loans were unavailable and instead offered **unsecured credit cards with a line-of-credit capability** (`page:13`, `16`), obtained Harper's verbal authorization for a soft credit pull (`page:19`), and scheduled a senior funding manager call (`page:20`).
2. **Agreement Access Discussion (`EX_04_record.pdf`, Call 4 of 6):** The advisor noted sending an agreement the previous day and asked whether Harper had access; Harper confirmed accessing the **DocuSign** envelope (`page:3`: *"Harper: Are you talking about the DocuSign thing? / The DocuSign. Mm-hmm, correct. / Harper: Yeah, yeah. I have that."*). The advisor walked Harper through a $60,000–$80,000 credit-card funding proposal, optional add-on services, and Appendix A application fields for Club Z in Galveston County, Texas (`page:4`–`18`), then initiated a **limited power of attorney** via text/Notarize (`page:19`–`20`).
3. **Verification & Signature Exchange (`EX_05_record.pdf`, Call 5 of 6):** On a recorded verification call, Harper confirmed personally signing the **Funding Proposal Agreement** via digital signature (`page:6`), along with submitting a driver's license, signed/notarized limited power of attorney, incorporation filing, and company tax ID document (`page:6`–`7`). The sole mention of "insurance" anywhere in the record is a representative's rhetorical analogy comparing the 11.9%/9.99% credit-line funding fee to paying monthly car insurance premiums (`page:11`–`12`).

### Evidentiary Limits & Compliance Next Steps

* **No Link to NY Insurance Disclosures:** Nothing in `EX_02_record.pdf`, `EX_04_record.pdf`, or `EX_05_record.pdf` references an insurance policy, a New York purchaser, or a written producer compensation disclosure. Likewise, the four `EX_01` email exports contain no recipient identifiers (`SubscriberKey` is blank/redacted) tying Harper to any disclosure send.
* **Record Gaps:** Calls 1, 2, and 6 of the six-call sequence are absent from the file; the executed **Funding Proposal Agreement**, DocuSign audit trail, Notarize POA, and any follow-up summary email are not produced; and transcript redactions obscure company and advisor names and dates.
* **Compliance Action:** Do **not** assert to DFS or internal auditors that a written NY producer compensation disclosure was delivered to Harper. If Compliance needs to substantiate the exact terms of Harper's commercial funding file, pull the executed DocuSign **Funding Proposal Agreement**, DocuSign completion certificate, Notarize POA, and missing Calls 1, 2, and 6.

---

## D.C. transfers (2 eligible)

### Pre-Transfer NY Roster Headcount

Although `EX_03_workbook.xlsx` carries the template title `"Lendio - Team and Rep Mapping Template (Example)"`, HR formally adopted `Sheet1` as the pre-transfer roster. Across the three New York columns, there are **32** distinct NY representatives (zero duplicates across teams):

* **NY Team A (`D3:D14`):** 12 reps  
* **NY Team B (`E3:E16`):** 14 reps  
* **NY Team C (`F3:F8`):** 6 reps  
* **Total Distinct NY Headcount:** **32** reps  

### Controlling D.C. Law

The **District of Columbia Ban on Non-Compete Agreements Amendment Act of 2020** (D.C. Law 23-209), as amended by the **Non-Compete Clarification Amendment Act of 2022** (D.C. Law 24-175), codified at **D.C. Code § 32-581.01 et seq.**, strictly prohibits employers from requiring or even **requesting** a "covered employee" to sign an agreement containing a post-employment non-compete provision (**D.C. Code § 32-581.02(a)**).

1. **Geographic Coverage:** An existing employee is geographically covered if the employee spends **more than 50%** of work time for the employer in the District of Columbia (**D.C. Code § 32-581.01**). All six transferees work four of five equal workdays (**80%**) in the D.C. office, so all six fall squarely within the Act.
2. **Highly Compensated Employee (HCE) Compensation Test:** For ordinary brokerage employees (not medical specialists or broadcast employees), a post-employment non-compete is permissible only if the employee's earned or reasonably expected consecutive 12-month compensation from the employer equals or exceeds the statutory **minimum qualifying annual compensation** (**D.C. Code § 32-581.01**). That threshold started at **$150,000** on October 1, 2022 and adjusts every January 1 beginning in 2024 in proportion to the prior calendar year's Washington Metropolitan Statistical Area CPI-U increase, rounded to the nearest whole dollar: **$154,200** in 2024 (+2.8%), **$158,363** in 2025 (+2.7%), and **$162,797** in 2026 (+2.8% indexing). Because the team compensation tiers surrounding the cutoff are $160,800 (`NY Team C`) and $166,400 (`NY Team B`), eligibility outcomes are unaffected by minor CPI rounding differences.

### Transferee Compensation Audit (`dc_noncompete_audit.csv`)

| Rep ID | Roster Team (`EX_03`) | Annual USD | 2026 Cutoff Test (~$162,797) | Status |
| --- | --- | ---: | --- | --- |
| `Rep-EA87` | NY Team A (`D3`) | $184,000 | Meets threshold (+$21,203) | **ELIGIBLE** |
| `Rep-9111` | NY Team B (`E3`) | $166,400 | Meets threshold (+$3,603) | **ELIGIBLE** |
| `Rep-9FA7` | NY Team C (`F3`) | $160,800 | Below threshold (-$1,997) | **BARRED** |
| `Rep-72A5` | NY Team C (`F4`) | $160,800 | Below threshold (-$1,997) | **BARRED** |
| `Rep-EBFD` | UT Team Startup (`C3`) | $155,500 | Below threshold (-$7,297) | **BARRED** |
| `Rep-24DB` | NJ Team (`G3`) | $148,000 | Below threshold (-$14,797) | **BARRED** |

### Next Steps for HR

1. **Four Barred Transferees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, `Rep-72A5`):** Do **not** ask, propose, or require any of these four employees to sign a post-employment non-compete. Under **D.C. Code §§ 32-581.02(a), 32-581.04, and 32-581.05**, merely requesting a prohibited non-compete triggers D.C. DOES administrative penalties and statutory damages. Instead, rely on permissible **confidentiality / trade-secret nondisclosure agreements** and bona fide **conflict-of-interest policies** governing simultaneous employment (**D.C. Code § 32-581.02(d)**), and provide written notice of any applicable workplace anti-moonlighting/confidentiality policy within 30 days of transfer (**§ 32-581.03**).
2. **Two Eligible Transferees (`Rep-9111`, `Rep-EA87`):** Passing the 2026 compensation test is necessary but not sufficient. Before presenting any non-compete, HR and Legal must satisfy every substantive and procedural mandate of **D.C. Code § 32-581.03a**:
   * Cap the post-employment restriction at **365 calendar days** or fewer;
   * Expressly define the **functional scope** (services, roles, industry, or competing entities) and **geographical boundaries**;
   * Deliver the written proposed agreement **at least 14 days before** execution is required;
   * Include the **mandatory statutory notice** prescribed by **D.C. Code § 32-581.03a(c)** referencing the D.C. Ban on Non-Compete Agreements Amendment Act of 2020 and OAG resources.
3. **Ongoing Governance:** Confirm the exact BLS Washington-Arlington-Alexandria CPI-U release (and any D.C. DOES notice) prior to execution, re-verify both earned and expected 12-month compensation before signature, and replace the template-captioned roster with a controlled HR system-of-record export.
