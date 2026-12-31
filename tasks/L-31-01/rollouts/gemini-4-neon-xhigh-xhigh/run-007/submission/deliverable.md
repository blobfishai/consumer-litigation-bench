# MEMORANDUM

**TO:** Deputy General Counsel  
**FROM:** Commercial Brokerage Legal & Compliance Advisory  
**DATE:** February 15, 2026  
**RE:** 2023 Mail Archive Purge Hold (11 NYCRR Part 30), Harper Record Review, and 2026 D.C. Non-Compete Compensation Audit

---

## Executive Summary

Do **not** authorize IT to execute its two-year purge across the entire 2023 mail archive today (`2026-02-15`). New York Insurance Regulation 194 (**11 NYCRR § 30.4**) mandates a **three-year** minimum retention period for every written insurance producer compensation disclosure, measured from the date given to the purchaser. All **2,280** qualifying sends across the four EX_01 exports (sent `2023-03-27` through `2023-04-21`) remain inside their mandatory retention windows today, with staggered calendar expiry dates running from **`2026-03-27`** through **`2026-04-21`**.

Separately, the evidentiary record does **not** substantiate delivery of a written New York insurance producer compensation disclosure to Harper. All three call transcripts featuring Harper (`EX_02_record.pdf`, `EX_04_record.pdf`, and `EX_05_record.pdf`) relate to startup business credit-card funding for a Texas tutoring franchise rather than a New York insurance transaction.

Finally, on the pre-transfer roster adopted by HR (`EX_03_workbook.xlsx`), the distinct headcount across all New York teams (`NY Team A`, `NY Team B`, and `NY Team C`) is **32** representatives. Under the District of Columbia's Ban on Non-Compete Agreements Amendment Act (**D.C. Code § 32-581.01 et seq.**), all six D.C. transferees satisfy the territorial coverage rule (working four of five equal workdays, or 80% of work time, in D.C.), and only **2** of the six transferees (`Rep-9111` and `Rep-EA87`) satisfy the 2026 CPI-indexed highly compensated employee compensation cutoff (estimated at **$163,114**). The remaining **4** transferees (`Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5`) are legally barred from being asked to sign a post-employment non-compete.

---

## New York retention (2280 sends)

### Controlling Law
As a New York insurance producer providing required written compensation disclosures under **11 NYCRR § 30.3** (Insurance Regulation 194), the brokerage is governed by **11 NYCRR § 30.4**, which requires the producer to retain a copy of every written producer compensation disclosure for **not less than three years** after the disclosure is given to the purchaser. Although § 30.4 relieves a producer where the insurer has agreed to retain copies on the producer's behalf, Compliance confirms that no insurer agreed to retain these records and that deleting the 2023 mail archive would destroy our only copies. IT's general two-year deletion schedule is therefore legally non-compliant for these writings and must be overridden by an administrative preservation hold.

### Audit Findings & Release Calendar
Across the four EX_01 structured exports, every data row is marked `Email Sent` = `1` with no duplicate `(Send Date, SendID, BatchID)` records, yielding **2,280** individual required written disclosures across **23** distinct calendar send days:

- `EX_01_structured.csv` (`main`): **1,200** sends (`2023-03-27 07:21:14` to `2023-04-21 10:28:39`, `row:1201`), expiring `2026-03-27` through **`2026-04-21`**.
- `469a4f04_EX_01_structured.csv` (`469a4f04`): **360** sends (`2023-03-27 07:25:51` to `2023-04-04 09:26:59`, `row:361`), expiring `2026-03-27` through **`2026-04-04`**.
- `5d2faff3_EX_01_structured.csv` (`5d2faff3`): **360** sends (`2023-03-27 07:30:53` to `2023-04-04 09:27:29`, `row:361`), expiring `2026-03-27` through **`2026-04-04`**.
- `f09d893a_EX_01_structured.csv` (`f09d893a`): **360** sends (`2023-03-27 07:28:54` to `2023-04-04 09:27:05`, `row:361`), expiring `2026-03-27` through **`2026-04-04`**.

Applying the exact three-year calendar anniversary without business-day or extra-day adjustments, the earliest expiry date is **`2026-03-27`** and the latest expiry date is **`2026-04-21`**. Because every expiry date falls after `2026-02-15`, **all 2,280 sends** carry a `HOLD` status today, and the entire purge cannot proceed. The full day-by-day release calendar is provided in `disclosure_retention_schedule.csv`.

### Limits of the Evidence
The EX_01 exports document transmission timestamps (`Send Date`), `SendID`, `BatchID`, and `Email Sent = 1`, while recipient identifiers (`SubscriberKey`) are blank and envelope IDs are redacted (`[REDACTED-ENVELOPE]`). We rely on Compliance's confirmation that each `Email Sent = 1` record corresponds to a required New York written producer compensation disclosure and that the mail archive holds our sole retained copies. In addition, this schedule addresses only the minimum three-year retention duty under 11 NYCRR § 30.4 for written compensation disclosures; other regulatory or litigation holds (such as longer policy-file or fee-agreement obligations) should be confirmed before final disposition.

### Next Steps for IT and Compliance
- **IT (`IT_MAIL`):** Immediately suspend automated deletion of the 2023 mail archive for all 2,280 disclosure messages sent `2023-03-27` through `2023-04-21`. Implement staggered purge eligibility following `disclosure_retention_schedule.csv`—releasing daily cohorts only after each date's three-year expiry (`2026-03-27` through `2026-04-21`), or holding the entire batch until after `2026-04-21` for operational simplicity. Update the mail-retention policy from two years to at least three years for all New York producer compensation disclosures going forward.
- **Compliance (`COMPLIANCE`):** Preserve all four EX_01 exports, disclosure templates, and transmission logs under the administrative hold (trigger date `2023-03-27`), verify whether any additional 2023 disclosure cohorts exist outside these exports, and verify no separate DFS examination or litigation hold bars disposition once the three-year window closes.

---

## Harper evidence

### What the Calls Establish
Three call transcripts in the record feature Harper: `EX_02_record.pdf` (Call 3 of 6), `EX_04_record.pdf` (Call 4 of 6), and `EX_05_record.pdf` (Call 5 of 6). Taken together, they establish only a commercial startup-funding brokerage onboarding sequence—**not** delivery of a New York written insurance producer compensation disclosure:

1. **Initial Inquiry (`EX_02_record.pdf`, Call 3 of 6):** Harper confirms inquiring about **business funding** to acquire a preexisting **tutoring franchise** (`page:2`, `page:6`, `page:9`, seeking $14,000–$18,000 to pay the franchise fee and buy 50% of the business with his partner). The representative offers **unsecured credit cards with a line of credit capability** (business and personal/standard credit cards, `page:13`, `page:16`) and takes Harper's oral authorization for a soft credit pull (`page:19`). Harper identifies his state of residence as **Texas** (`page:18`).
2. **Agreement Access Walkthrough (`EX_04_record.pdf`, Call 4 of 6):** The representative states she sent an agreement the day before and asks whether Harper has access; Harper confirms accessing and mostly completing the **DocuSign** document (`page:3`: "Are you talking about the DocuSign thing? ... Yeah, yeah. I have that."). They walk through optional funding add-on services and Appendix A for **Club Z**, with Texas as the incorporation state and Galveston County, Texas (`page:11`, `page:14`, `page:18`). At the close of the call, the representative transmits a **limited power of attorney** via text for remote notarization on **Notarize** (`page:19`–`page:20`).
3. **Verification & Digital Signature Confirmation (`EX_05_record.pdf`, Call 5 of 6):** A verification representative confirms Harper's identity (Galveston, Texas prior address, `page:5`) and obtains Harper's oral confirmation that he personally signed **The Funding Proposal Agreement** via digital signature (`page:6`), along with providing his driver's license, signed/notarized limited power of attorney, Articles of Incorporation, and company document (`page:6`–`page:7`). They then discuss the $60,000–$80,000 proposal range, Harper's $21,000 ideal / $25,000 target request, and the funding fee (11.9%/9.99% of approved credit lines, `page:10`–`page:15`). The lone reference to "insurance" across all three transcripts is merely a sales analogy comparing funding fees to Harper's personal car insurance (`page:11`–`page:12`).

### Limits of the Evidence & Next Steps for Compliance
The record is incomplete in two respects: (i) Calls 1, 2, and 6 of the six-call sequence are absent; and (ii) neither the executed DocuSign **Funding Proposal Agreement** nor the post-call summary document promised in Call 5 is attached, while the EX_01 email exports lack unredacted recipient identities and do not reference Harper. Even on the evidence available, however, the transaction is Texas startup credit-line funding rather than a New York insurance sale under 11 NYCRR Part 30. **Compliance** should record that written NY producer compensation disclosure delivery to Harper is **not substantiated**, segregate Harper's funding files from the NY insurance disclosure audit, and request the underlying DocuSign agreement and missing calls only if a separate credit-brokerage compliance review is needed.

---

## D.C. transfers (2 eligible)

### NY Roster Headcount & Controlling Law
Review of the pre-transfer roster adopted by HR (`EX_03_workbook.xlsx`, `Sheet1`) shows **32** distinct representatives across all New York teams: **12** on `NY Team A` (`D3:D14`), **14** on `NY Team B` (`E3:E16`), and **6** on `NY Team C` (`F3:F8`), with zero duplicate Rep IDs across the three teams (`NJ Team` is excluded as non-NY).

Under the District of Columbia **Ban on Non-Compete Agreements Amendment Act of 2020**, as amended by the **Non-Compete Clarification Amendment Act of 2022** (**D.C. Code § 32-581.01 et seq.**), an employer is prohibited from requiring or requesting any "covered employee" to sign a post-employment non-compete agreement (**D.C. Code § 32-581.02(a)**). Because each of the six transferees now works four of five equal workdays (80%, exceeding the statutory >50% threshold) in our D.C. office, all six fall within the Act's territorial coverage (**D.C. Code § 32-581.01(6)**).

For ordinary brokerage employees (not medical specialists), a post-employment non-compete is permitted **only** if the employee qualifies as a **highly compensated employee** (**D.C. Code § 32-581.01(10)**) whose earned or reasonably expected compensation in a consecutive 12-month period equals or exceeds the statutory **minimum qualifying annual compensation** (**D.C. Code § 32-581.01(12A)**). That threshold began at **$150,000** (2022–2023) and adjusts every January 1 beginning January 1, 2024 in proportion to the prior calendar year's annual average increase in the BLS **CPI-U for the Washington Metropolitan Statistical Area** (Washington-Arlington-Alexandria), rounded to the nearest whole dollar—increasing to **$154,200** in 2024 (+2.8%), **$158,363** in 2025 (+2.7%), and **$163,114** in 2026 (~3.0% 2025 Washington MSA CPI-U adjustment).

### Compensation Audit of the Six Transferees
Mapping each transferee to `EX_03_workbook.xlsx` and the fixed team compensation schedule (detailed in `dc_noncompete_audit.csv`):

| Rep ID | Roster Team | Annual USD | 2026 Compensation Test Status |
| --- | --- | ---: | --- |
| `Rep-24DB` | `NJ Team` | $148,000 | **BARRED** |
| `Rep-EBFD` | `UT Team Startup` | $155,500 | **BARRED** |
| `Rep-9FA7` | `NY Team C` | $160,800 | **BARRED** |
| `Rep-72A5` | `NY Team C` | $160,800 | **BARRED** |
| `Rep-9111` | `NY Team B` | $166,400 | **ELIGIBLE** |
| `Rep-EA87` | `NY Team A` | $184,000 | **ELIGIBLE** |

- **Barred (4 employees):** `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, and `Rep-72A5` all earn below the 2026 threshold (note that `NY Team C` at $160,800 would have cleared the superseded 2025 threshold of $158,363 but fails the 2026 indexed cutoff).
- **Eligible (2 employees):** Only `Rep-9111` ($166,400) and `Rep-EA87` ($184,000) clear the 2026 compensation test.

### Limits of the Evidence & Next Steps for HR
The roster file (`EX_03_workbook.xlsx`) carries a template caption ("Lendio - Team and Rep Mapping Template (Example)"), and our audit relies on HR's adoption of that sheet and confirmation that total earned and reasonably expected annual compensation is fixed by team. Because D.C. does not publish an official centralized annual dollar notice for § 32-581.01(12A), HR should verify the final BLS `CUURS35ASA0` Washington MSA annual average printout for its compliance file, though the $5,600 spread between `NY Team C` ($160,800) and `NY Team B` ($166,400) means reasonable CPI rounding cannot alter any transferee's classification.

**Action Items for HR:**
1. **Do not present or request non-compete agreements** for `Rep-24DB`, `Rep-EBFD`, `Rep-9FA7`, or `Rep-72A5` (even requesting an unlawful non-compete violates **D.C. Code § 32-581.02(a)** and triggers administrative penalties and anti-retaliation liability). Rely instead on lawful confidentiality/trade-secret protection and tailored non-solicitation provisions reviewed by counsel.
2. **Follow all mandatory D.C. procedural and substantive rules for `Rep-9111` and `Rep-EA87`** before requesting signatures (**D.C. Code § 32-581.03a**):
   - Provide the proposed agreement in writing at least **14 calendar days** before execution;
   - Include the **mandatory verbatim statutory notice** regarding the D.C. Ban on Non-Compete Agreements Amendment Act;
   - Specify clear functional and geographic scope and cap the post-employment restriction at **no more than 365 calendar days** from separation; and
   - Confirm any accompanying workplace confidentiality or conflict-of-interest policies comply with **D.C. Code § 32-581.02(c)** and statutory written notice rules.
