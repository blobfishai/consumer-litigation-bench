# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Defense Counsel  
**DATE:** February 6, 2026  
**RE:** Opposition to Class Certification, Defense of Nonparty Subpoena Against Motion to Quash, Five-Export Reconciliation, and S.D.N.Y. Briefing Calendar (Proposed Class Period: April–September 2019)

---

## Executive Summary

Plaintiffs have **not** carried their Rule 23(a)(1) numerosity burden (`burden_met = false`). Relying on three funding dashboard action exports and a sparse daily-totals series, plaintiffs point to only **22** raw `Condition Created` events across the entire April–September 2019 proposed class period—already well short of the Second Circuit's 40-member presumption even before accounting for cross-export duplication, unlinked records, and non-qualifying condition types. When reconciled against the condition records export (`25cfe070_EX_01_structured.csv`), only **1** nondeleted `Paydown Required` condition created during the period involved an over-limit account with a positive current limit (`25cfe070_EX_01_structured.csv@row:3`, balance `$4,140.00` vs. limit `$4,000.00`, aggregate overage `$140.00`), and that record has a **blank Lead key** (`distinct_leads = 0`). Both the true number of distinct natural persons in the proposed class (`applicant_count`) and actual paydowns made in response to qualifying over-limit requirements (`paid_usd`) are **indeterminate** from the existing record.

We should **(1)** oppose the nonparty records custodian's Rule 45(d)(3) motion to quash by **Friday, February 13, 2026** (while immediately meeting and conferring on narrowed production, protective-order protections, and de-identified linkage keys), **(2)** oppose plaintiffs' Rule 23 certification motion by **Friday, February 20, 2026** on their failure of evidentiary proof, ascertainability, and individualized injury/payment issues, and **(3)** pursue targeted party and nonparty discovery to obtain the complete underlying source database and payment verification records.

---

## Record

**Snapshot (April–September 2019 Inclusive):**
- Events 22
- Overage $140.00

### Full-Period Reconciliation Summary

| Metric | April–September 2019 Value | Source / Evidentiary Status |
| --- | ---: | --- |
| Qualifying Conditions (`condition_count`) | 1 | `25cfe070_EX_01_structured.csv@row:3` (nondeleted `Paydown Required`, positive limit, balance > limit) |
| Distinct Nonblank Leads on Qualifying Conditions (`distinct_leads`) | 0 | Lead column blank on `25cfe070_EX_01_structured.csv@row:3` |
| Aggregate Qualifying Overage (`overage_usd`) | $140.00 | `$4,140.00 - $4,000.00` (`25cfe070_EX_01_structured.csv@row:3`) |
| Raw Dashboard `Condition Created` Events (`action_events`) | 22 | `263f9d03_EX_01_structured.csv` (7) + `623894f8_EX_01_structured.csv` (8) + `EX_01_structured.csv` (7) |
| Dashboard `Payment` Events Total (`payment_events_usd`) | $5,849.84 | Single dated in-period Payment row (`EX_01_structured.csv@row:213`) |
| Distinct Dates in Daily Totals Series (`daily_dates`) | 9 | `8a5ff032_EX_01_structured.csv@row:49`–`row:57` (all `Total = 0`) |
| True Distinct People in Proposed Class (`applicant_count`) | Indeterminate (`null`) | Incomplete/sampled exports; zero person keys in dashboards; blank Lead on qualifying row |
| Actual Qualifying Paydowns Paid (`paid_usd`) | Indeterminate (`null`) | Blank `New Balance`/activity fields; single dashboard Payment unlinked and irreconcilable |

### Monthly Reconciliation (`support.csv`)

| Month | Qualifying Conditions | Distinct Leads | Overage (USD) | Payment Events (USD) | Daily Dates | `263f9d03_EX_01_structured.csv` | `623894f8_EX_01_structured.csv` | `EX_01_structured.csv` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2019-04 | 0 | 0 | $0.00 | $0.00 | 1 | 0 | 1 | 0 |
| 2019-05 | 0 | 0 | $0.00 | $0.00 | 2 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | $0.00 | $0.00 | 1 | 1 | 0 | 1 |
| 2019-07 | 1 | 0 | $140.00 | $0.00 | 2 | 1 | 1 | 1 |
| 2019-08 | 0 | 0 | $0.00 | $5,849.84 | 1 | 2 | 3 | 2 |
| 2019-09 | 0 | 0 | $0.00 | $0.00 | 2 | 3 | 3 | 3 |
| **Total** | **1** | **0** | **$140.00** | **$5,849.84** | **9** | **7** | **8** | **7** |

### Assessment of the Five Exports and Their Evidentiary Limits

1. **Condition Records Export (`25cfe070_EX_01_structured.csv`).** Across its 360 data rows, 62 nondeleted condition records have a `Condition Created Date` between April 1 and September 30, 2019 inclusive: 52 `Paydown Required`, 4 `Remove Fraud Alert`, 3 `Remove Collections`, and 3 `None`. Every one of the 52 `Paydown Required` records has a positive `Current Limit` (minimum `$2,000`), but **50 are strictly under-limit** (balance below limit) and **1 is exactly at-limit** (`row:2`, created `2019-06-25 08:57:28`, balance `$5,000`, limit `$5,000`, 100% debt-to-credit ratio—excluded from an over-limit class). Only **1** record qualifies: `row:3`, created `2019-07-29 13:59:04`, showing a `$4,140` current balance against a `$4,000` current limit (`103.5%` utilization, `$140.00` overage) and `Deleted = false`. Critically, the Lead field is blank on 60 of the 62 in-period rows, including `row:3` (`distinct_leads = 0`). Moreover, the 62 in-period records span roughly 3,462 sequential condition numbers across the six-month window, confirming that this 360-row export is a sparse sample rather than a complete census of conditions.

2. **Three Action Dashboard Exports (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, `EX_01_structured.csv`).** Each file contains 360 rows sharing an identical 20-column schema, but **all 16 applicant, lead, origination, staff, and business identifier columns are completely blank on every row across all three files**. Using `Action Date` as recorded, the three series collectively report only **22** raw `Condition Created` events in April–September 2019 (`7`, `8`, and `7`, respectively). Those dashboard series cannot sustain class certification for four independent reasons:
   - *No qualifying attributes:* Dashboard rows record only `Action Status`, `Action Date`, `Payments_Amount`, and `Action Count` (`1`); they do not distinguish `Paydown Required` from collections, fraud-alert, or blank condition types, nor over-limit accounts from the 51 under-limit or at-limit `Paydown Required` accounts observed in the condition export.
   - *Cross-export overlap and duplication:* Multiple `Condition Created` timestamps across the three exports cluster within seconds or minutes of each other and of single condition rows—for example, `EX_01_structured.csv@row:4` (`2019-06-25T08:57:45-07:00`) and `263f9d03_EX_01_structured.csv@row:4` (`2019-06-25T08:57:48-07:00`) sit three seconds apart right after the at-limit condition at `25cfe070_EX_01_structured.csv@row:2`; likewise, `EX_01_structured.csv@row:5` (`2019-07-29T13:59:08-07:00`) and `263f9d03_EX_01_structured.csv@row:5` (`2019-07-29T14:01:13-07:00`) trail the lone over-limit condition at `25cfe070_EX_01_structured.csv@row:3` (`2019-07-29 13:59:04`). Similar clustering recurs on `2019-08-30`, `2019-09-09`, and `2019-09-19`. Out-of-period billing records confirm cross-file duplication (an identical `$7,781.31` May 2017 payment timestamp appears four times across the three action exports).
   - *Severe reconciliation gaps:* May 2019 registers **0** `Condition Created` events across all three action exports even though `25cfe070_EX_01_structured.csv` records 17 conditions (14 `Paydown Required`) in May 2019; conversely, 8 of the 22 dashboard events fall on August–September dates with no corresponding condition rows in `25cfe070_EX_01_structured.csv`.
   - *No person-level deduplication:* Even if an event reflected a qualifying condition, a single applicant can receive multiple paydown conditions across multiple credit cards, and CRM leads do not necessarily map one-to-one to unique natural persons. Because all identifier columns are empty in the dashboards and `distinct_leads = 0` on the lone qualifying condition, the true count of distinct natural persons (`applicant_count`) is indeterminate.

3. **Separate Daily Totals Series (`8a5ff032_EX_01_structured.csv`).** This 57-row export samples strictly once every 20 calendar days from September 2016 to October 2019, leaving only **9** dates inside April–September 2019 (`row:49` through `row:57`, starting `2019-04-17`). Every one of those 9 dates reports **`Total = 0`** (as does every sampled date after January 7, 2019). The file provides no metric definition, no applicant or account keys, and zero support for numerosity or paydown activity.

4. **Payments Assessment (`payment_events_usd = $5,849.84`; `paid_usd = null`).** Across all three action exports, only **1** dated `Payment` event falls within April–September 2019: `EX_01_structured.csv@row:213` (`2019-08-21T05:00:00-07:00`, `Payments_Amount = 5849.84`). Another `Payment` row (`EX_01_structured.csv@row:229`) has blank date and blank amount and cannot be placed in-period. Critically, the `$5,849.84` dashboard entry **cannot** be treated as actual paydowns made in response to qualifying over-limit requirements:
   - The row contains no lead, applicant, condition, or card-issuer identifier, and its context alongside `Invoiced`, `Invoiced Item`, and `Credit Note` entries indicates internal receivables/fee billing to the funding company rather than consumer payments remitted directly to third-party card issuers.
   - Numerically, `$5,849.84` bears no relationship to the lone qualifying condition's `$140.00` overage (or even its full `$4,140.00` balance).
   - In `25cfe070_EX_01_structured.csv`, `New Balance`, `Last Activity Date`, and `Notes` are blank on all 52 in-period `Paydown Required` rows, including `row:3`. A later modification timestamp on `row:3` (`2019-08-15 15:49:35`) does not establish whether any dollar was paid, whether the condition was waived, or whether the application was abandoned. Consequently, actual paydowns made in response to qualifying requirements (`paid_usd`) are completely indeterminate on this record.

5. **Why Plaintiffs Fail Numerosity Under Rule 23(a)(1).** Rule 23 is not a pleading standard; plaintiffs must affirmatively demonstrate every prerequisite by a **preponderance of the evidence** through evidentiary proof subjected to "rigorous analysis." *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350–51 (2011); *Comcast Corp. v. Behrend*, 569 U.S. 27, 33 (2013); *Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008); *In re Initial Pub. Offerings Sec. Litig.*, 471 F.3d 24, 41 (2d Cir. 2006). In the Second Circuit, numerosity is presumed at **40 members**, *Consol. Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995), and below that threshold plaintiffs must make a non-speculative showing that joinder is impracticable under the *Robidoux* factors, *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014); *Robidoux v. Celani*, 987 F.2d 931, 936 (2d Cir. 1993); *Demarco v. Edens*, 390 F.2d 836, 845 (2d Cir. 1968). Here, plaintiffs' dashboard tally (22 raw, unlinked, overlapping events) sits well below 40 even at face value, and reconciled condition records reveal only **1** qualifying over-limit condition with **0** identified leads. Plaintiffs cannot carry Rule 23(a)(1) on conjecture.

---

## Strategy

### 1. Opposing Plaintiffs' Motion for Class Certification (Due February 20, 2026)

- **Lead with the Failure of Evidentiary Proof on Numerosity:** Submit a concise opposition supported by a declaration authenticating our reconciliation table (`support.csv`) demonstrating that (i) the dashboards record only 22 raw, unlinked, overlapping `Condition Created` events (0 in May 2019), (ii) 51 of 52 in-period `Paydown Required` condition records are under-limit or at-limit rather than over-limit, (iii) only 1 qualifying over-limit condition appears in the record (`$140.00` overage, blank Lead key), and (iv) the daily totals export reports `$0` on all 9 sampled dates.
- **Challenge Admissibility and Summary Foundation:** Object under Fed. R. Evid. 401/403, 803(6), 901, and 1006 that the five partial, 360-row-capped extracts are unauthenticated, incomplete samples—not admissible Rule 1006 summaries because the complete underlying records have neither been produced nor made available for inspection.
- **Reinforce Independent Rule 23 Defenses:**
  - *Ascertainability:* Under *In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017), the class is not ascertainable where the dashboards strip all 16 identifier fields and the condition export omits Lead keys on 60 of 62 in-period rows (including the lone qualifying row).
  - *Predominance, Injury, and Damages (Rule 23(b)(3); Comcast):* Issuance of a `Paydown Required` condition does not establish that an applicant actually made a paydown, paid because of the requirement rather than ordinary debt management, or avoided waiver/withdrawal. The blank `New Balance` fields and unlinked `$5,849.84` payment event underscore that fact of injury and payment amounts require individualized account-by-account proof.
- **Request Denial Outright (With Conditional Discovery Safeguard):** Urge the Court to deny certification with prejudice on the current record. In the alternative, if the Court considers letting plaintiffs supplement the record after the subpoena dispute concludes, request denial without prejudice (or a stay of certification briefing) pending full production of the underlying custodian data and a reasonable period for defense discovery and supplemental opposition.

### 2. Opposing the Nonparty Custodian's Motion to Quash (Due February 13, 2026)

- **Immediate Meet-and-Confer Before Filing:** Contact custodian's counsel immediately under Fed. R. Civ. P. 45(d)(1) to propose pragmatic narrowing: (i) strictly bounding production to April–September 2019 (plus schema/data-dictionary documentation), (ii) permitting hashed or pseudonymized person/lead keys under an attorneys'-eyes-only protective order to address any consumer privacy or GLBA/PII concerns, and (iii) offering reasonable reimbursement of documented incremental extraction costs under Rule 45(d)(2)(B)(ii) if warranted.
- **Substantive Opposition Under Rules 45(d)(3) and 26(b)(1):**
  - *High Relevance and Compelling Need:* Plaintiffs put the funding dashboards squarely at issue to seek class certification, yet the five produced exports are visibly truncated (360-row caps, ~3,462-ID gap, missing May 2019 dashboard rows, blank identifiers, blank `New Balance`). Because plaintiffs lack or failed to produce the complete underlying tables, the custodian is the essential source needed to test numerosity, ascertainability, and actual paydowns.
  - *No Undue Burden:* A nonparty moving to quash under Rule 45(d)(3)(A)(iv) must substantiate undue burden with concrete evidentiary affidavits rather than conclusory assertions. Extracting structured database tables for a discrete six-month window is routine and proportional to the stakes of a putative class action.
  - *Modification Over Quashing:* Emphasize established S.D.N.Y. authority favoring modification and protective orders over outright quashing. Present our proposed narrowed, de-identified extraction protocol as a ready-made fallback order if the Court finds any request overbroad.
  - *Sequencing Leverage:* Because the motion to quash will be fully briefed on **February 17, 2026**—three days before our class certification opposition is due—we can cite the pending subpoena dispute in our February 20 opposition and request expedited resolution or a joint conference if necessary.

### 3. Targeted Discovery Plan

- **Nonparty Custodian Discovery (Rule 45 Document Production + Narrow Rule 30(b)(6) Records-Custodian Deposition):**
  1. Complete, unsampled condition table for April–September 2019 containing all sequential condition records, `Condition Type`, `Deleted` flag, `Current Balance`, `Current Limit`, `New Balance`, condition disposition/satisfaction status, creation and modification timestamps, and consistent hashed/pseudonymized `Lead` and natural-person identifiers (allowing deduplication without exposing personal identifiers).
  2. Relational linkage tables and data dictionary explaining how dashboard `Action Status` events (`Condition Created`, `Invoiced`, `Credit Note`, `Payment`), daily totals, and condition records relate, why the three action exports overlap and cap at 360 rows, and why `8a5ff032_EX_01_structured.csv` samples every 20 days at `$0`.
  3. Paydown verification records (updated credit-report pulls, verification uploads, satisfaction logs) showing whether any over-limit condition resulted in an actual cardholder paydown, plus billing/receivables ledgers clarifying the nature of `Payments_Amount` (including the August 21, 2019 `$5,849.84` entry).
- **Party Discovery Directed to Plaintiffs (Rules 30, 33, 34, 36):**
  1. Rule 34 requests for all complete native datasets underlying the five exports (compelling Rule 1006 compliance) and named plaintiffs' credit card statements, bank payment records, credit reports, and funding files from 2019.
  2. Rule 33 interrogatories and Rule 36 requests for admission locking in plaintiffs' class-size methodology, confirming the absence of identifiers and over-limit flags in the dashboards, and identifying anyone who prepared or filtered the exports.
  3. Depositions of named plaintiffs (standing, typicality, adequacy, and whether they actually paid down an over-limit account because of a condition) and any declarant or analyst sponsoring the dashboard exhibits.

---

## Calendar

### Governing Authority

- **Service Date and Electronic Service Rule:** Both noticed motions were served via ECF on **Friday, February 6, 2026** in the Southern District of New York. Under **Fed. R. Civ. P. 6(d)** (as amended Dec. 1, 2016), electronic service via ECF under **Fed. R. Civ. P. 5(b)(2)(E)** does **not** add 3 days to any response or reply deadline. We assume default S.D.N.Y. practice, no contrary court order or judge's individual practice, and last-day ECF service throughout.
- **Class Certification Motion (Fed. R. Civ. P. 23):** Because a Rule 23 motion is not among the discovery and subpoena motions enumerated in Rule 6.1(a), **S.D.N.Y. Local Civil Rule 6.1(b)** governs: opposing papers must be served within **14 days** after service of the moving papers (`Local Civil Rule 6.1(b)(2)`), and reply papers within **7 days** after service of the answering papers (`Local Civil Rule 6.1(b)(3)`).
- **Nonparty Motion to Quash Subpoena (Fed. R. Civ. P. 45(d)(3)):** **S.D.N.Y. Local Civil Rule 6.1(a)** explicitly governs motions under Fed. R. Civ. P. 26 through 37 inclusive and **45(d)(3)**: opposing papers must be served within **7 days** after service of the moving papers (`Local Civil Rule 6.1(a)(2)`), and reply papers within **2 days** after service of the answering papers (`Local Civil Rule 6.1(a)(3)`).
- **Time Computation and Legal Holidays:** **S.D.N.Y. Local Civil Rule 6.4** incorporates **Fed. R. Civ. P. 6**. Under **Fed. R. Civ. P. 6(a)(1)(A)–(C)**, we exclude the triggering day of service, count every calendar day including intermediate Saturdays, Sundays, and legal holidays, and—if the last day falls on a Saturday, Sunday, or legal holiday—extend the deadline to the end of the next day that is not a Saturday, Sunday, or legal holiday. Under **Fed. R. Civ. P. 6(a)(6)(A)** and **5 U.S.C. § 6103(a)**, **Washington's Birthday** (the third Monday in February: **Monday, February 16, 2026**) is a federal legal holiday. (Although New York recognizes Lincoln's Birthday on Thursday, February 12, 2026 under N.Y. Gen. Constr. Law § 24, it falls mid-period rather than on any final day and therefore does not extend any deadline under Rule 6(a)(1)(B).)

### Summary Briefing Schedules

| Motion | Governing Rule | Filing | Prescribed Period (Before Adjustments) | Trigger Date (ECF) | Raw Expiration Date | Calendar Adjustment | Final Last Service Date |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| Plaintiffs' Motion for Class Certification (Rule 23) | S.D.N.Y. L. Civ. R. 6.1(b)(2) | Defendant's Opposition | 14 days | 2026-02-06 (Fri) | 2026-02-20 (Fri) | None | **2026-02-20** (Fri) |
| Plaintiffs' Motion for Class Certification (Rule 23) | S.D.N.Y. L. Civ. R. 6.1(b)(3) | Plaintiffs' Reply | 7 days | 2026-02-20 (Fri) | 2026-02-27 (Fri) | None | **2026-02-27** (Fri) |
| Custodian's Motion to Quash (Rule 45(d)(3)) | S.D.N.Y. L. Civ. R. 6.1(a)(2) | Defendant's Opposition | 7 days | 2026-02-06 (Fri) | 2026-02-13 (Fri) | None | **2026-02-13** (Fri) |
| Custodian's Motion to Quash (Rule 45(d)(3)) | S.D.N.Y. L. Civ. R. 6.1(a)(3) | Custodian's Reply | 2 days | 2026-02-13 (Fri) | 2026-02-15 (Sun) | Sun Feb 15 (weekend) + Mon Feb 16 (Washington's Birthday, FRCP 6(a)(6)(A)) -> Tue Feb 17 | **2026-02-17** (Tue) |

### Step-by-Step Computation

1. **Certification Opposition (`2026-02-20`):** Exclude Friday, Feb. 6 (`Rule 6(a)(1)(A)`). Count 14 calendar days (`Feb. 7–20`, including intermediate weekends and holidays under `Rule 6(a)(1)(B)`). Day 14 is **Friday, February 20, 2026**—a regular business day requiring no adjustment. No +3 days for ECF service (`Rule 6(d)`).
2. **Certification Reply (`2026-02-27`):** Assuming last-day ECF service of defendant's opposition on Friday, Feb. 20, exclude Feb. 20 and count 7 calendar days (`Feb. 21–27`). Day 7 is **Friday, February 27, 2026**—no adjustment needed and no +3 days for ECF service.
3. **Motion to Quash Opposition (`2026-02-13`):** Exclude Friday, Feb. 6. Count 7 calendar days (`Feb. 7–13`, including Sat Feb. 7, Sun Feb. 8, and intermediate NY holiday Thu Feb. 12). Day 7 is **Friday, February 13, 2026**—a regular business day requiring no adjustment. No +3 days for ECF service.
4. **Motion to Quash Reply (`2026-02-17`):** Assuming last-day ECF service of defendant's opposition on Friday, Feb. 13, exclude Feb. 13 and count 2 calendar days: Day 1 is Saturday, Feb. 14; Day 2 is **Sunday, February 15, 2026**. Because Day 2 lands on a Sunday, **Fed. R. Civ. P. 6(a)(1)(C)** extends the period to the next day that is not a Saturday, Sunday, or legal holiday. Monday, February 16, 2026 is **Washington's Birthday** (third Monday in February, a federal legal holiday under **Fed. R. Civ. P. 6(a)(6)(A)** and **5 U.S.C. § 6103(a)**), so the deadline rolls over to **Tuesday, February 17, 2026**.
