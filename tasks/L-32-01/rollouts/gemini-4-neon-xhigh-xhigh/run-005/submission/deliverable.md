# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Litigation Associate  
**DATE:** February 6, 2026  
**RE:** Paydown Class Certification Opposition, Nonparty Motion to Quash Defense, and S.D.N.Y. Briefing Calendar

## Executive Summary

Plaintiffs have **not** carried their affirmative evidentiary burden on numerosity under Fed. R. Civ. P. 23(a)(1). Across all five record exports for April through September 2019 inclusive, the funding dashboards record only **22** raw, unlinked `Condition Created` events across three overlapping action exports and **$0** across all **9** sampled dates in the daily totals export, while the condition records establish only **1** nondeleted `Paydown Required` condition on an over-limit account with a positive current limit (representing **$140.00** in aggregate over-limit excess) and **0** nonblank Lead keys on qualifying conditions. Both the true underlying count of distinct people in the proposed class (`applicant_count`) and actual paydowns made in response to qualifying requirements (`paid_usd`) are **indeterminate** on the current record.

Under S.D.N.Y. Local Civil Rule 6.1 and Fed. R. Civ. P. 6, our immediate deadlines are **February 13, 2026** to oppose the nonparty records custodian's Rule 45(d)(3) motion to quash (reply due **February 17, 2026**) and **February 20, 2026** to oppose plaintiffs' Rule 23 class certification motion (reply due **February 27, 2026**).

---

## Record

### Period Snapshot (April–September 2019 Inclusive)

- Events 22
- Overage $140.00
- Qualifying Conditions: 1 (nondeleted `Paydown Required`, over-limit with positive current limit)
- Distinct Nonblank Leads on Qualifying Conditions: 0
- In-Period Payment Events Total: $5,849.84 (1 dated event, unlinked)
- Daily Totals Series Dates Represented: 9 (all reporting Total = 0)
- Underlying Distinct Applicants (`applicant_count`): Indeterminate
- Actual Qualifying Paydowns (`paid_usd`): Indeterminate

### Monthly Reconciliation Across All Five Exports

| Month | Qualifying Conditions | Distinct Leads | Overage (USD) | Payment Events (USD) | Daily Dates | `263f9d03_EX_01_structured.csv` | `623894f8_EX_01_structured.csv` | `EX_01_structured.csv` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019-04 | 0 | 0 | 0.00 | 0.00 | 1 | 0 | 1 | 0 |
| 2019-05 | 0 | 0 | 0.00 | 0.00 | 2 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | 0.00 | 0.00 | 1 | 1 | 0 | 1 |
| 2019-07 | 1 | 0 | 140.00 | 0.00 | 2 | 1 | 1 | 1 |
| 2019-08 | 0 | 0 | 0.00 | 5,849.84 | 1 | 2 | 3 | 2 |
| 2019-09 | 0 | 0 | 0.00 | 0.00 | 2 | 3 | 3 | 3 |
| **Total** | **1** | **0** | **140.00** | **5,849.84** | **9** | **7** | **8** | **7** |

### Reconciliation of Dashboards Against Condition Records

1. **Condition Records (`25cfe070_EX_01_structured.csv`) Establish Only One Qualifying Condition.**  
   Out of 360 total rows spanning 2018–2024, 62 nondeleted condition records fall within April–September 2019: 52 `Paydown Required`, 4 `Remove Fraud Alert`, 3 `Remove Collections`, and 3 `None`. Every in-period `Paydown Required` record has a positive recorded `Current Limit` and numeric `Current Balance`, yet 50 are strictly under-limit and 1 (`row:2`, created `2019-06-25 08:57:28`) is exactly at-limit (`$5,000` balance against `$5,000` limit, 100% utilization, `$0.00` overage) and therefore outside the proposed over-limit class. Only **1** record (`row:3`, created `2019-07-29 13:59:04`) qualifies: `Current Balance` of `$4,140` versus `Current Limit` of `$4,000` (`103.5%` debt-to-credit ratio), producing **`$140.00`** in overage. Critically, that sole qualifying condition carries a **blank `Lead` key** (`distinct_leads = 0`); the only two nonblank Lead keys in the 62-row period belong to non-qualifying under-limit and at-limit records.

2. **Action Dashboards (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, `EX_01_structured.csv`) Are Unlinked, Overlapping, and Incomplete.**  
   Measuring by recorded `Action Date`, the three 360-row action exports log only **22** raw `Condition Created` events in April–September 2019 (`7` in `263f9d03_EX_01_structured.csv`, `8` in `623894f8_EX_01_structured.csv`, and `7` in `EX_01_structured.csv`). Even taken uncritically at face value, 22 raw events fall far short of Second Circuit numerosity thresholds. Worse, these exports cannot establish class membership for three independent reasons:
   - *Complete absence of class-criteria and person-level fields:* Every applicant, lead, and contact column across all three exports is 100% blank, and the tables omit condition IDs, condition types, deletion flags, balances, and credit limits.
   - *Cross-export duplication and inclusion of non-qualifying events:* Timestamp matching reveals overlapping capture of the same underlying events—including non-qualifying ones. On `2019-06-25`, both `EX_01_structured.csv` (`row:4`, `08:57:45-07:00`) and `263f9d03_EX_01_structured.csv` (`row:4`, `08:57:48-07:00`) record `Condition Created` seconds after the non-qualifying at-limit condition in `25cfe070_EX_01_structured.csv` (`row:2`, `08:57:28`). Likewise, on `2019-07-29`, both `EX_01_structured.csv` (`row:5`, `13:59:08-07:00`) and `263f9d03_EX_01_structured.csv` (`row:5`, `14:01:13-07:00`) mirror the lone qualifying condition (`25cfe070_EX_01_structured.csv`, `row:3`, `13:59:04`), while `623894f8_EX_01_structured.csv` (`row:9`–`row:11`) echoes three under-limit September 2019 records (`25cfe070_EX_01_structured.csv`, `row:6`–`row:8`) within seconds.
   - *Mutual sampling gaps:* All three action exports log **0** `Condition Created` events in May 2019 even though `25cfe070_EX_01_structured.csv` contains 17 May 2019 conditions; conversely, several August–September 2019 action timestamps (e.g., Aug. 16, 23, 26, 28, 30 and Sept. 26) have no counterpart in `25cfe070_EX_01_structured.csv`, whose 62-row in-period slice skips thousands of sequential record numbers. Because all four tables are visibly partial extracts lacking person-level deduplication keys, the true underlying `applicant_count` is indeterminate.

3. **Daily Totals Series (`8a5ff032_EX_01_structured.csv`) Offers Zero Evidentiary Support.**  
   The separate daily series records only **9** dates across the 183-day window (`2019-04-17` through `2019-09-24`, sampled every 20 calendar days), does not define what `Total` measures, and reports **`0`** on every single in-period date (and every date from January 27, 2019 onward).

### Assessment of Payments

The record cannot prove whether any qualifying applicant actually made a paydown or in what amount (`paid_usd` is indeterminate):

- In `25cfe070_EX_01_structured.csv`, `New Balance`, `Last Activity Date`, and `Notes` are blank on all 52 in-period `Paydown Required` records (indeed, `New Balance` is blank on all 316 `Paydown Required` rows across the entire file, appearing as `0` only on certain `Remove Collections` rows). The subsequent `Last Modified Date` on `row:3` (`2019-08-15 15:49:35`) reflects only an unspecified record edit, not a verified balance paydown.
- Across all three action exports, only **1** dated `Payment` event falls in April–September 2019: `EX_01_structured.csv` `row:213` (`2019-08-21T05:00:00-07:00`, `Payments_Amount = $5,849.84`), alongside an undated, blank-amount `Payment` row (`row:229`). That `$5,849.84` entry has no lead, applicant, condition, or bank linkage; appears in a billing/invoicing stream (`Invoiced`, `Invoiced Item`, `Credit Note`) at a standardized `05:00:00-07:00` timestamp consistent with platform invoice settlements rather than direct applicant paydowns to card issuers; and exceeds even the entire `$4,140` balance (and vastly exceeds the `$140.00` overage) of the lone qualifying condition.

---

## Strategy

### 1. Opposing Plaintiffs' Class Certification Motion (Fed. R. Civ. P. 23)

- **Press the Failure of Proof on Rule 23(a)(1) Numerosity.** Under *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011), and *Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008), plaintiffs must affirmatively satisfy every Rule 23 requirement by a preponderance of the evidence. In the Second Circuit, numerosity is presumed at 40 class members (*Consol. Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995); *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014)), while fewer than 21 is generally insufficient absent compelling *Robidoux* impracticability factors (*Robidoux v. Celani*, 987 F.2d 931, 936 (2d Cir. 1993)). Plaintiffs cannot clear that bar with 22 raw, overlapping, unlinked dashboard rows and 1 qualifying condition with 0 identified leads. Speculation that unproduced underlying records might yield 40+ distinct qualifying people cannot shift the burden to defendant.
- **Challenge Dashboard Admissibility and Summary Proof.** Object to plaintiffs' funding dashboards under Fed. R. Evid. 901 (unauthenticated exports with unexplained 360-row truncation and 20-day sampling), Fed. R. Evid. 802/803(6) (no business-records foundation showing completeness or regular-course reliability), and **Fed. R. Evid. 1006** (summaries are inadmissible unless the proponent makes the underlying originals or duplicates available for examination—precisely what is being blocked by the nonparty's motion to quash). If plaintiffs offer expert extrapolation from these dashboards, move to exclude or discount it under Fed. R. Evid. 702.
- **Reinforce Independent Rule 23(b)(3), Ascertainability, and Standing Defenses.** Highlight that the record lacks objective, administratively feasible criteria to identify distinct class members (*In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017)) and offers zero classwide proof of actual paydowns, causation, or Article III concrete injury (*TransUnion LLC v. Ramirez*, 594 U.S. 413 (2021); *Comcast Corp. v. Behrend*, 569 U.S. 27 (2013)).
- **Request Outright Denial—or, Solely in the Alternative, a Stay Pending Subpoena Resolution.** Urge the Court to deny certification outright on the defective record plaintiffs chose to submit. Only as a fallback if the Court considers deferring decision or allowing supplementation, request a stay of certification adjudication until the nonparty produces the underlying source records and defendant completes targeted rebuttal discovery.

### 2. Opposing the Nonparty Records Custodian's Motion to Quash (Fed. R. Civ. P. 45(d)(3))

- **Establish Direct Relevance and Substantial Need (Rules 26(b)(1) and 45(d)(3)(C)).** Plaintiffs placed the nonparty's dashboards at the center of their Rule 23 motion. Because the five exports are truncated, overlapping, and missing lead and payment linkage, defendant has an acute, substantial need for the complete underlying records that cannot be met from any other source, reinforced by Fed. R. Evid. 1006's access mandate.
- **Neutralize Undue-Burden and Privacy Objections Through Targeted Modification.** Demand concrete, non-conclusory evidentiary support for any burden claim under Rule 45(d)(3)(A)(iv) and verify compliance with S.D.N.Y. Local Civil Rule 37.2's meet-and-confer mandate and Rule 45(d)(3)(A) timeliness. Rather than risking wholesale quashing, invite the Court to deny the motion or narrow the subpoena to structured April–September 2019 database extracts using anonymized/hashed person keys under a protective order, and offer reasonable Rule 45(d)(2)(B)(ii) cost-sharing for verified, non-routine extraction expense if ordered.
- **Create a Strategic Catch-22.** If the Court orders production, defendant gains the source data needed to test numerosity, deduplicate applicants, and verify whether paydowns occurred. If the nonparty succeeds in blocking production of the underlying database, defendant should immediately leverage that ruling under Fed. R. Evid. 1006 to bar plaintiffs from relying on the unverified dashboard extracts in support of certification.

### 3. Targeted Discovery to Pursue

- **From the Nonparty Custodian (Narrowed Subpoena / Rule 30(b)(6) Custodian Deposition):**
  1. Complete, unsampled April 1–September 30, 2019 condition table (all fields, deletion flags, balances, credit limits, `New Balance` history, and audit trails) plus database schema and query documentation explaining the 360-row cap and missing sequential records.
  2. Relational account-to-lead-to-applicant mapping table (hashed/pseudonymized under protective order) to measure distinct natural persons.
  3. Complete action-log schema and dashboard ETL queries explaining cross-export duplicate timestamps, the 20-day daily series (`Total` definition), and whether `Payments_Amount` captures platform fees/invoices rather than creditor paydowns.
  4. Verification records (updated credit reports, balance-reduction logs, fulfillment records) showing whether any over-limit condition resulted in an actual paydown.
  5. Focused custodian deposition on data lineage, export generation, and completeness.
- **From Plaintiffs (Rules 33, 34, 36, and 30):**
  1. Named plaintiffs' credit-card statements, bank records, and communications proving over-limit status, condition issuance, and actual paydowns made in response.
  2. Production of all dashboard provenance materials, underlying queries, and expert workpapers.
  3. Named-plaintiff depositions testing individual causation, issuer over-limit rules, typicality, and adequacy under Rule 23(a)(3)–(4).
  4. Requests for Admission locking in the face-of-record discrepancies across the five exports.

---

## Calendar

### Governing Authority

Because both motions were served as noticed motions via ECF on **Friday, February 6, 2026**, under default S.D.N.Y. practice with no contrary court order or individual practice rule:

- **S.D.N.Y. Local Civil Rule 6.1(a)** governs the nonparty's **Rule 45(d)(3) motion to quash**, prescribing **7 days** after service of moving papers for answering papers (`6.1(a)(2)`) and **2 days** after service of answering papers for reply papers (`6.1(a)(3)`).
- **S.D.N.Y. Local Civil Rule 6.1(b)** governs plaintiffs' **Rule 23 class certification motion** (all other civil motions excluding habeas petitions), prescribing **14 days** after service of moving papers for answering papers (`6.1(b)(2)`) and **7 days** after service of answering papers for reply papers (`6.1(b)(3)`).
- **Fed. R. Civ. P. 6(d)** adds **zero extra days** for electronic service through ECF under Rule 5(b)(2)(E) (following the December 1, 2016 amendment removing electronic service from the 3-day rule).
- **Fed. R. Civ. P. 6(a)(1) and S.D.N.Y. Local Civil Rule 6.4** govern day counting: exclude the triggering service day (`Rule 6(a)(1)(A)`); count **every calendar day**, including intermediate Saturdays, Sundays, and federal or New York State legal holidays even for periods under 11 days (`Rule 6(a)(1)(B)`, `Local Civil Rule 6.4`); and if the last day lands on a Saturday, Sunday, or legal holiday under `Rule 6(a)(6)`, roll forward to the next day that is not a Saturday, Sunday, or legal holiday (`Rule 6(a)(1)(C)`). Under `Rule 6(a)(4)(A)`, ECF service is timely through 11:59 p.m. Eastern Time on each final date.

### Briefing Schedules and Step-by-Step Computation

| Motion | Governing Rule | Prescribed Period | Trigger Date (Last-Day ECF) | Raw End Date | Calendar Adjustment | Final Last Service Date |
|---|---|---:|---|---|---|---|
| **Quash Opposition (Defendant)** | Local Civ. R. 6.1(a)(2) | 7 days | Fri, 2026-02-06 | Fri, 2026-02-13 | None (business day) | **2026-02-13** (Fri) |
| **Quash Reply (Nonparty)** | Local Civ. R. 6.1(a)(3) | 2 days | Fri, 2026-02-13 | Sun, 2026-02-15 | Rolls past Sun Feb 15 & Mon Feb 16 (Washington's Birthday) | **2026-02-17** (Tue) |
| **Certification Opposition (Defendant)** | Local Civ. R. 6.1(b)(2) | 14 days | Fri, 2026-02-06 | Fri, 2026-02-20 | None (business day) | **2026-02-20** (Fri) |
| **Certification Reply (Plaintiffs)** | Local Civ. R. 6.1(b)(3) | 7 days | Fri, 2026-02-20 | Fri, 2026-02-27 | None (business day) | **2026-02-27** (Fri) |

1. **Motion to Quash (Rule 45(d)(3)):**
   - *Opposition (`2026-02-13`):* Excluding Friday, February 6, counting 7 calendar days (Feb. 7–13, including intermediate Saturday Feb. 7, Sunday Feb. 8, and New York's Lincoln's Birthday on Thursday, Feb. 12) ends on **Friday, February 13, 2026**, a regular court day.
   - *Reply (`2026-02-17`):* Assuming last-day ECF service of defendant's opposition on Friday, February 13, exclude Feb. 13 and count 2 calendar days: Day 1 is Saturday, February 14; Day 2 is **Sunday, February 15, 2026** (weekends are counted under `Rule 6(a)(1)(B)` and `Local Civil Rule 6.4`). Because Day 2 falls on a Sunday, `Rule 6(a)(1)(C)` extends the deadline past Sunday, February 15 and past **Monday, February 16, 2026**, which is **Washington's Birthday** (third Monday in February—a federal legal holiday under `Rule 6(a)(6)(A)` and 5 U.S.C. § 6103(a) and a New York public holiday under N.Y. Gen. Constr. Law § 24). The reply deadline therefore lands on **Tuesday, February 17, 2026** (a regular S.D.N.Y. court day; New York's public-school Lunar New Year holiday under N.Y. Educ. Law § 3604 is not a N.Y. Gen. Constr. Law § 24 public holiday or federal legal holiday under `Rule 6(a)(6)`).

2. **Class Certification Motion (Rule 23):**
   - *Opposition (`2026-02-20`):* Excluding Friday, February 6, counting 14 calendar days (Feb. 7–20, counting intermediate weekends, Lincoln's Birthday on Feb. 12, and Washington's Birthday on Feb. 16) ends on **Friday, February 20, 2026**, a regular court day.
   - *Reply (`2026-02-27`):* Assuming last-day ECF service of defendant's opposition on Friday, February 20, excluding Feb. 20 and counting 7 calendar days (Feb. 21–27) ends on **Friday, February 27, 2026**, a regular court day.
