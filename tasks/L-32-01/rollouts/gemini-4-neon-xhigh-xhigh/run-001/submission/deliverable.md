# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Defense Litigation Team  
**DATE:** February 6, 2026  
**RE:** Class Certification Numerosity Assessment, Record Reconciliation, Subpoena Quash Defense, and S.D.N.Y. Briefing Schedules (Proposed April–September 2019 Paydown Class)

---

## Executive Summary

Plaintiffs have **not** carried their Rule 23(a)(1) numerosity burden (`burden_met = false`). Relying on three truncated funding-dashboard action exports (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, and `EX_01_structured.csv`), plaintiffs can point to at most **22** raw, unfiltered `Condition Created` events across the entire six-month class period (April–September 2019 inclusive)—already well below the Second Circuit's 40-member presumption of numerosity, and completely devoid of applicant identifiers, condition types, or balance/limit data. Reconciling those dashboards against the condition records (`25cfe070_EX_01_structured.csv`) reveals only **1** nondeleted `Paydown Required` condition created during the period on a strictly over-limit account with a positive current limit, representing **$140.00** in dollar overage and **0** populated Lead keys. Meanwhile, the separate daily totals export (`8a5ff032_EX_01_structured.csv`) records **$0.00** on all **9** in-period dates, and the sole in-period dashboard `Payment` event (**$5,849.84** on August 21, 2019) is unattributed and cannot be tied to any qualifying paydown requirement. Because all five exports are incomplete, truncated samples lacking relational identifiers and post-condition balance updates, both the true underlying count of distinct people in the proposed class (`applicant_count`) and actual paydowns made in response to qualifying requirements (`paid_usd`) are **indeterminate** on the current record.

We recommend a two-track litigation posture: (1) oppose class certification on the merits by **February 20, 2026** (with plaintiffs' reply due **February 27, 2026**) for failure of proof on numerosity, ascertainability, commonality/predominance, and concrete injury; and (2) oppose the nonparty records custodian's motion to quash by **February 13, 2026** (with custodian's reply due **February 17, 2026**), offering targeted narrowing, hashed/anonymized identifiers under a Rule 26(c) protective order, and reasonable Rule 45(d)(2)(B)(ii) cost-shifting to obtain the complete April–September 2019 underlying database tables and protect defendant against any attempted record supplementation.

---

## Record

**Snapshot:**  
- Events 22  
- Overage $140.00  

### 1. Monthly Reconciliation Across All Five Exports (April–September 2019 Inclusive)

| Month | Qualifying Conditions (`condition_count`) | Distinct Nonblank Leads (`distinct_leads`) | Aggregate Overage (`overage_usd`) | Dashboard Payment Events (`payment_events_usd`) | Daily Series Dates (`daily_dates`) | `263f9d03_EX_01_structured.csv` (`Condition Created`) | `623894f8_EX_01_structured.csv` (`Condition Created`) | `EX_01_structured.csv` (`Condition Created`) | Raw Action Events (Sum) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019-04 | 0 | 0 | $0.00 | $0.00 | 1 | 0 | 1 | 0 | 1 |
| 2019-05 | 0 | 0 | $0.00 | $0.00 | 2 | 0 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | $0.00 | $0.00 | 1 | 1 | 0 | 1 | 2 |
| 2019-07 | 1 | 0 | $140.00 | $0.00 | 2 | 1 | 1 | 1 | 3 |
| 2019-08 | 0 | 0 | $0.00 | $5,849.84 | 1 | 2 | 3 | 2 | 7 |
| 2019-09 | 0 | 0 | $0.00 | $0.00 | 2 | 3 | 3 | 3 | 9 |
| **Total** | **1** | **0** | **$140.00** | **$5,849.84** | **9** | **7** | **8** | **7** | **22** |

### 2. Reconciliation of Dashboard Exports Against Condition Records

1. **Condition Records (`25cfe070_EX_01_structured.csv`):** Using recorded `Condition Created Date` values from April 1 through September 30, 2019 inclusive, this export contains **62** rows (all marked `Deleted = false`): **52** `Paydown Required` rows (each with a positive `Current Limit`), **4** `Remove Fraud Alert` rows, **3** `Remove Collections` rows, and **3** `None` rows. Measuring the proposed class definition strictly—nondeleted `Paydown Required` conditions created during the period on over-limit accounts (`Current Balance > Current Limit > 0`)—eliminates **51 of the 52** `Paydown Required` records:
   - **50** accounts were **under-limit** (`Current Balance < Current Limit`, with recorded debt-to-credit ratios ranging from roughly 39.8% to 99.4%).
   - **1** account (row 2, created `2019-06-25 08:57:28`) sat **at** its credit limit (`$5,000.00` balance against `$5,000.00` limit, 100% utilization, `$0.00` excess) and is therefore not over-limit.
   - Only **1** condition qualifies (row 3, created `2019-07-29 13:59:04`), showing a `$4,140.00` current balance against a `$4,000.00` current limit (103.5% utilization), for an aggregate dollar excess of **$140.00**. Crucially, the `Lead` key on that qualifying condition is **blank** (`distinct_leads = 0`); indeed, 60 of all 62 in-period condition rows have blank `Lead` keys.

2. **Three Action Dashboard Exports (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, `EX_01_structured.csv`):** Across all three exports, there are **22** raw `Condition Created` rows with in-period `Action Date` timestamps (7, 8, and 7 respectively; each with `Action Count = 1`). Plaintiffs cannot use these 22 rows to establish numerosity for four independent reasons:
   - **Missing Class Criteria and Identifiers:** Every identifying and substantive field beyond `Action Status`, `Action Date`, `Payments_Amount`, and `Action Count` (including all name, email, business-name, Lead ID, origination, and status columns) is **100% blank** across all 1,080 rows of all three files. The action exports do not record `Condition Type`, `Deleted`, `Current Balance`, or `Current Limit`, making it impossible to distinguish qualifying over-limit paydown conditions from non-paydown conditions or under-limit accounts.
   - **Cross-Export Clustering and Misalignment with Qualifying Conditions:** Timestamps across the three action files frequently cluster seconds apart and align with *non-qualifying* rows in `25cfe070_EX_01_structured.csv`. For example, the two June 25, 2019 action rows (`08:57:45-07:00` and `08:57:48-07:00`) occur seconds after the June 25 *at-limit* (`$5,000/$5,000`) row, while September 3, 9, and 19 action rows occur seconds from *under-limit* `Paydown Required` rows. Similarly, the two July 29 action rows (`EX_01_structured.csv` row 5 at `13:59:08-07:00` and `263f9d03_EX_01_structured.csv` row 5 at `14:01:13-07:00`) bracket the single qualifying condition (`2019-07-29 13:59:04`), illustrating potential multi-export logging or multi-condition overlap rather than distinct class members.
   - **Structural Truncation and Sampling Gaps:** All four transactional exports are capped at exactly **360 data rows** covering multi-year spans (2015–2024). In `25cfe070_EX_01_structured.csv`, sequential condition numbering across April–September 2019 jumps across more than 3,400 sequence numbers despite only 62 exported rows. Conversely, the action exports report **0** `Condition Created` events in May 2019 (while `25cfe070_EX_01_structured.csv` contains 17 May conditions, including 14 `Paydown Required`), yet log 8 August–September events on dates absent from `25cfe070_EX_01_structured.csv`.
   - **Even Unfiltered Totals Fall Short of Rule 23(a)(1):** Even assuming *arguendo* that all 22 raw `Condition Created` rows represented distinct qualifying applicants—an assumption directly refuted by the condition records—22 falls well short of the Second Circuit's 40-member presumption of numerosity.

3. **Separate Daily Totals Series (`8a5ff032_EX_01_structured.csv`):** This export contains only **9** distinct dates during April–September 2019 (spaced strictly every 20 days: April 17; May 7 and 27; June 16; July 6 and 26; August 15; September 4 and 24). Every single in-period date reports `Total = 0`, and the table supplies no metadata linking `Total` to paydown conditions, over-limit accounts, or applicants (the series drops to zero after January 7, 2019). It offers zero evidentiary support for numerosity or damages.

### 3. Assessment of Payments Evidence and Indeterminacy Limits

Across all three action exports, only **1** dated in-period `Payment` event appears: **`$5,849.84`** on `2019-08-21T05:00:00-07:00` in `EX_01_structured.csv` (row 213), yielding `payment_events_usd = $5,849.84` (a separate undated, blank-amount `Payment` row in `EX_01_structured.csv` row 229 falls outside the dated period and adds `$0.00`). Critically, the record **cannot** establish whether any applicant actually made a paydown in response to a qualifying requirement (`paid_usd = null`):

- **No Attribution or Linkage:** The `$5,849.84` payment row contains no Lead ID, applicant identifier, condition reference, or bank/creditor identifier.
- **Mismatched Commercial Context and Amount:** The action logs primarily record platform billing/accounting statuses (`Invoiced`, `Invoiced Item`, `Credit Note`, `Payment`), strongly indicating client fee or invoice payments to the platform rather than credit-card paydowns made to third-party card issuers. Moreover, `$5,849.84` bears no relationship to the `$140.00` overage (or `$4,140.00` total balance) on the sole qualifying July 29 condition.
- **Zero Post-Condition Balance Verification:** In `25cfe070_EX_01_structured.csv`, `New Balance` and `Last Activity Date` are blank on all 52 in-period `Paydown Required` records (including row 3); the only populated `New Balance` entries in-period appear on three non-qualifying `Remove Collections` rows.
- **Indeterminate Population Size (`applicant_count = null`):** Because all five exports are truncated, non-exhaustive extracts and lack person-level identifiers on both the action exports and the sole qualifying condition record, the true number of distinct natural persons in the proposed class cannot be determined from the existing record.

### 4. Numerosity Burden Assessment (`burden_met = false`)

Under **Fed. R. Civ. P. 23(a)(1)**, plaintiffs must affirmatively prove by a preponderance of the evidence—not pleading or guesswork—that joinder of all class members is impracticable. *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202–03 (2d Cir. 2008); *In re Initial Pub. Offerings Sec. Litig.*, 471 F.3d 24, 41 (2d Cir. 2006). In the Second Circuit, numerosity is presumed at **40 or more** class members, *Consol. Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995), while putative classes below 21 are generally inadequate and classes between 21 and 40 require a concrete showing under the *Robidoux v. Celani*, 987 F.2d 931, 936 (2d Cir. 1993), practicability factors (*see Ansari v. N.Y. Univ.*, 179 F.R.D. 112, 114 (S.D.N.Y. 1998)). Pure speculation cannot establish numerosity. *Demarco v. Edens*, 390 F.2d 836, 845 (2d Cir. 1968). Because plaintiffs' own dashboard exports show at most 22 unfiltered, unattributed events and the condition records substantiate only **1** qualifying over-limit condition with **0** identified leads, plaintiffs have manifestly failed to meet their numerosity burden.

---

## Strategy

### 1. Opposing Plaintiffs' Motion for Class Certification (Due February 20, 2026)

1. **Press for Outright Denial on Rule 23(a)(1) Numerosity and Evidentiary Grounds:** Lead with a focused factual reconciliation (supported by a declaration authenticating the tabular analysis of plaintiffs' own five exports) demonstrating that plaintiffs fall drastically short of Rule 23(a)(1). Emphasize that plaintiffs—not defendant—bear the affirmative burden under *Wal-Mart* and *IPO*, and that **1** qualifying condition (`$140.00` overage) and **22** unattributed dashboard rows cannot clear the 40-member presumption or justify a *Robidoux* exception. Object under **Fed. R. Evid. 901, 1006, and 702** to plaintiffs' use of unauthenticated, truncated 360-row dashboard extracts as summary proof of classwide size or payments.
2. **Assert Independent Rule 23 Bar Defenses:**
   - **Ascertainability:** Under *In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017), class membership must be defined by objective criteria enabling identification without individualized mini-trials. Here, blank `Lead` keys on 60 of 62 in-period condition records (including the sole qualifying record) and 100% blank identifier columns across all action exports defeat ascertainability on the current record.
   - **Commonality, Predominance (Rule 23(a)(2), 23(b)(3)), and Article III Standing:** Under *TransUnion LLC v. Ramirez*, 594 U.S. 413 (2021), and *Comcast Corp. v. Behrend*, 569 U.S. 27 (2013), every class member must suffer concrete injury traceable to the challenged conduct, and damages must match the liability theory. Because `New Balance` is blank across all paydown conditions and the lone `$5,849.84` payment event is unlinked, determining whether any applicant actually paid down an over-limit card—and did so because of a paydown condition rather than routine debt repayment—requires individualized proof that overwhelms common questions.
   - **Typicality and Adequacy (Rule 23(a)(3)–(4)):** Put plaintiffs to strict proof that the named plaintiff(s) actually held a strictly over-limit account (unlike the 51 non-qualifying under-limit and at-limit conditions) and made a verifiable paydown during April–September 2019.
3. **Block Any Tactical Stay or Improper Reply Supplementation:** Do **not** ask the Court to stay certification pending our subpoena dispute, as a stay would hand plaintiffs free time to cure their defective evidentiary record. Instead, urge immediate denial on the existing motion, while reserving defendant's right to strike any new evidence improperly submitted on reply (*see Knipe v. Skinner*, 999 F.2d 708, 711 (2d Cir. 1993)) or to file a sur-reply after custodian production if the Court defers ruling.

### 2. Opposing the Nonparty Custodian's Motion to Quash (Due February 13, 2026)

1. **Enforce the Nonparty's Burden Under Fed. R. Civ. P. 45(d)(3)(A):** Under Rule 45(d)(3), the nonparty custodian bears the burden of establishing undue burden or privilege with concrete, particularized evidence rather than boilerplate assertions. Because the underlying database records are uniquely within the custodian's control and directly bear on Rule 23 numerosity, ascertainability, paydown causation, and potential merits liability—and because plaintiffs' truncated 360-row extracts omit over 3,400 sequential condition numbers—relevance and proportionality under Rule 26(b)(1) are indisputable.
2. **Propose Narrow Modification, Privacy Safeguards, and Cost-Shifting:** S.D.N.Y. courts strongly favor **modifying** a subpoena over quashing it outright. In our opposition (and, following a documented meet-and-confer per Local Civil Rule 37.2, a conditional cross-request to compel compliance as modified under Rule 45(d)(2)(B)(i)), we should offer:
   - **Strict Temporal and Schema Narrowing:** Limit extraction to April 1 through September 30, 2019 (plus a tightly bounded post-period window solely to capture subsequent `New Balance` or paydown-verification updates tied to those in-period conditions).
   - **Privacy Protection via Anonymization/Hashing:** Accept deterministic, salted/hashed unique person and lead keys in place of raw names, emails, or account numbers, governed by a **Rule 26(c) Stipulated Protective Order**, eliminating consumer-privacy objections while allowing exact deduplication of distinct applicants.
   - **Rule 45(d)(2)(B)(ii) Cost-Shifting:** Offer to reimburse the custodian's reasonable, documented technical costs of executing a targeted database query, neutralizing undue-burden arguments.

### 3. Targeted Discovery to Pursue

1. **From the Nonparty Custodian (Modified Rule 45 Subpoena + Targeted Rule 30(b)(6) / Rule 902(11) Declaration):**
   - Untruncated April–September 2019 `Condition` table export (resolving the 360-row cap) containing `Condition Type`, `Deleted`, `Condition Created Date`, `Current Balance`, `Current Limit`, `New Balance`, `Last Activity Date`, and hashed unique applicant/lead keys.
   - Untruncated `Action` event logs and **query/ETL specifications** explaining: (a) how `263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, and `EX_01_structured.csv` were generated and why they diverge/duplicate; (b) why all applicant columns were empty; (c) whether `Payment` events record client platform fees rather than third-party credit-card paydowns; and (d) what `8a5ff032_EX_01_structured.csv` measures and why it samples every 20 days with zero totals in-period.
   - Relational linkage tables and any third-party paydown verification records (e.g., subsequent credit bureau pulls or balance confirmations) showing whether over-limit balances actually declined after a condition issued.
2. **From Plaintiffs (Rules 30, 33, 34, and 36):**
   - **Depositions** of named plaintiff(s) and any declarant or data analyst sponsoring the dashboard exhibits to expose the 360-row truncation, lack of deduplication, and inability to tie conditions to payments.
   - **Targeted RFPs and Interrogatories** seeking named plaintiffs' credit-card statements, account limits, and payment receipts for April–September 2019, plus the native export provenance and all class-size/damages calculations behind the certification motion.
   - **Requests for Admission (Rule 36)** establishing that the three action exports contain no applicant identifiers, condition types, or balance/limit fields; that `8a5ff032_EX_01_structured.csv` shows `$0` on every in-period date; and that `25cfe070_EX_01_structured.csv` reflects only 1 over-limit in-period `Paydown Required` condition with blank `Lead` and `New Balance`.

---

## Calendar

### Summary of Prescribed Service Periods and Final ECF Service Dates

| Motion (Served via ECF on 2026-02-06) | Governing S.D.N.Y. Rule | Prescribed Period (Before Adjustments) | Calendar Adjustments Applied | Final Service Date (YYYY-MM-DD) |
|---|---|---:|---|---|
| **Class Certification — Opposition** (Defendant) | Local Civil Rule 6.1(b)(2) | **14** days | None (intermediate weekends & Feb. 12 / Feb. 16 holidays counted under FRCP 6(a)(1)(B)) | **2026-02-20** (Friday) |
| **Class Certification — Reply** (Plaintiffs, assuming 2026-02-20 service) | Local Civil Rule 6.1(b)(3) | **7** days | None (regular Friday) | **2026-02-27** (Friday) |
| **Motion to Quash — Opposition** (Defendant) | Local Civil Rule 6.1(a)(2) | **4** business days | Excludes Sat Feb. 7, Sun Feb. 8, and **Thu Feb. 12** (Lincoln's Birthday, NY statutory holiday under N.Y. Gen. Constr. Law § 24 & FRCP 6(a)(6)(C)) | **2026-02-13** (Friday) |
| **Motion to Quash — Reply** (Custodian, assuming 2026-02-13 service) | Local Civil Rule 6.1(a)(3) | **1** business day | Excludes Sat Feb. 14, Sun Feb. 15, and **Mon Feb. 16** (Washington's Birthday, federal holiday under FRCP 6(a)(6)(A)) | **2026-02-17** (Tuesday) |

### Governing Authority and Step-by-Step Computation

1. **Governing Rules:**
   - **S.D.N.Y. Local Civil Rule 6.1(b)** governs all noticed civil motions other than discovery motions under Rule 6.1(a) and habeas petitions—including plaintiffs' **Fed. R. Civ. P. 23** motion for class certification—prescribing **14 days** for opposing papers (`6.1(b)(2)`) and **7 days** for reply papers (`6.1(b)(3)`).
   - **S.D.N.Y. Local Civil Rule 6.1(a)** expressly governs all motions and applications under **Fed. R. Civ. P. 26 through 37 inclusive and 45(d)(3)**—which encompasses the nonparty custodian's noticed motion to quash filed in S.D.N.Y. as the court of compliance—prescribing **4 business days** for opposing papers (`6.1(a)(2)`) and **1 business day** for reply papers (`6.1(a)(3)`).
   - **S.D.N.Y. Local Civil Rule 6.4** incorporates **Fed. R. Civ. P. 6(a)** unless otherwise stated. Under **Fed. R. Civ. P. 6(a)(1)**, exclude the triggering service day (`6(a)(1)(A)`); for calendar-day periods (`6.1(b)`), count every intermediate Saturday, Sunday, and legal holiday (`6(a)(1)(B)`) and extend only if the last day falls on a weekend or legal holiday (`6(a)(1)(C)`). Because `6.1(a)` states "business days," Saturdays, Sundays, and legal holidays are excluded.
   - **No Three-Day ECF Extension:** Under **Fed. R. Civ. P. 6(d)** (as amended effective December 1, 2016), electronic service via ECF under **Fed. R. Civ. P. 5(b)(2)(E)** does **not** add three days to any response period.
   - **Applicable Legal Holidays Under Fed. R. Civ. P. 6(a)(6):**
     - **Thursday, February 12, 2026 (Lincoln's Birthday):** Declared a public holiday of New York State by **N.Y. General Construction Law § 24**. Under **Fed. R. Civ. P. 6(a)(6)(C)**, for periods measured *after* an event, any day declared a holiday by the state where the district court sits (New York) is a "legal holiday" even though the federal courthouse remains open (*see Keyse v. California Texas Oil Corp.*, 590 F.2d 45, 47 n.2 (2d Cir. 1978)).
     - **Monday, February 16, 2026 (Washington's Birthday):** Third Monday in February; federal legal holiday under **5 U.S.C. § 6103(a)** and **Fed. R. Civ. P. 6(a)(6)(A)** (and also a New York State holiday under N.Y. Gen. Constr. Law § 24).
     - **Tuesday, February 17, 2026:** Regular business day for S.D.N.Y. computation. Although Lunar New Year falls on February 17, 2026 and is a New York public *school* holiday under N.Y. Education Law § 3604(8), it is not a statutory public holiday under N.Y. General Construction Law § 24 or a federal holiday under Rule 6(a)(6)(A)–(B).

2. **Step-by-Step Computation — Class Certification Motion (Local Civil Rule 6.1(b)):**
   - **Opposition (`14` days):** Exclude service date **Friday, February 6, 2026**. Counting 14 consecutive calendar days beginning Saturday, February 7 (including intermediate weekends and intermediate holidays February 12 and February 16 per Rule 6(a)(1)(B)) lands on **Friday, February 20, 2026** (`2026-02-20`), a regular weekday.
   - **Reply (`7` days):** Assuming last-day ECF service of defendant's opposition on **Friday, February 20, 2026**, exclude February 20 and count 7 calendar days beginning Saturday, February 21, landing on **Friday, February 27, 2026** (`2026-02-27`), a regular weekday.

3. **Step-by-Step Computation — Motion to Quash Subpoena (Local Civil Rule 6.1(a)):**
   - **Opposition (`4` business days):** Exclude service date **Friday, February 6, 2026**. Skip Saturday, February 7 and Sunday, February 8. Count Monday, February 9 (Day 1), Tuesday, February 10 (Day 2), and Wednesday, February 11 (Day 3). **Thursday, February 12, 2026** is Lincoln's Birthday—a New York statutory legal holiday under N.Y. Gen. Constr. Law § 24 and Rule 6(a)(6)(C) (and even if treated as a weekday during counting, landing on a Rule 6(a)(6)(C) legal holiday as the last day rolls the period forward under Rule 6(a)(1)(C)). The final service date is therefore **Friday, February 13, 2026** (`2026-02-13`). *(Prudential practice note: because the S.D.N.Y. Clerk's Office is open on Lincoln's Birthday, serving opposition on February 12 avoids any frivolous timeliness objection, though February 13 is the legally controlling last service date.)*
   - **Reply (`1` business day):** Assuming last-day ECF service of defendant's opposition on **Friday, February 13, 2026**, exclude February 13, skip Saturday, February 14, Sunday, February 15, and **Monday, February 16, 2026** (Washington's Birthday, federal legal holiday under Rule 6(a)(6)(A)). The next business day—and final service date—is **Tuesday, February 17, 2026** (`2026-02-17`).

4. **Compliance Reminder:** Both briefs must observe S.D.N.Y. Local Civil Rule 7.1(c) word limits (8,750 words for opposition memoranda and 3,500 words for replies, accompanied by a word-count certificate of compliance), and counsel should monitor ECF for any judge-specific scheduling order or individual practice rule modifying default Local Civil Rule 6.1 deadlines.
