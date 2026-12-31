# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Defense Litigation Team  
**DATE:** February 6, 2026  
**RE:** Paydown Class Certification Opposition, Nonparty Motion to Quash Defense, Discovery Plan, and SDNY Briefing Calendar (Proposed Class Period: April–September 2019)

Plaintiffs have **not** carried their numerosity burden under Fed. R. Civ. P. 23(a)(1). Relying on fragmented funding dashboards, plaintiffs point to **22** raw `Condition Created` entries across three unreconciled action exports and a sparse daily-totals series that reports **$0** on every sampled date during April–September 2019. Reconciling those dashboards against the condition-level export (`25cfe070_EX_01_structured.csv`) reduces the entire six-month record to **1** qualifying nondeleted `Paydown Required` condition on an over-limit account with a positive credit limit—reflecting a single **$140.00** balance excess and **0** populated `Lead` keys. Both the true count of distinct applicants in the proposed class (`applicant_count`) and actual paydowns made in response to qualifying requirements (`paid_usd`) are **indeterminate** on the current record.

We recommend a coordinated two-track defense: (1) oppose the nonparty records custodian's motion to quash under Fed. R. Civ. P. 45(d)(3) by **2026-02-13** (reply due **2026-02-17**) while proposing a narrowly tailored, anonymized database extraction—preserving Fed. R. Evid. 1006 preclusion leverage if source data remain withheld; and (2) oppose plaintiffs' class certification motion under Fed. R. Civ. P. 23 by **2026-02-20** (reply due **2026-02-27**), attacking numerosity, ascertainability, predominance, and dashboard admissibility, while seeking outright denial or, strictly in the alternative, sequencing relief pending production of complete underlying records.

## Record

**Period Snapshot (April 1, 2019 – September 30, 2019 Inclusive):**

- Events 22 (raw `Condition Created` events across all three action exports by `Action Date`)
- Overage $140.00 (aggregate dollar excess across all qualifying over-limit `Paydown Required` conditions)
- Qualifying Conditions: 1 distinct qualifying condition (`25cfe070_EX_01_structured.csv`, row 3)
- Distinct Nonblank Leads on Qualifying Conditions: 0
- Payment Events Total (`Payments_Amount`): $5,849.84 (1 `Payment` event in `EX_01_structured.csv`, row 213)
- Daily Totals Series Dates Represented: 9 distinct dates (`8a5ff032_EX_01_structured.csv`, rows 49–57; all reporting `Total = 0`)
- Distinct Applicants in Proposed Class (`applicant_count`): Indeterminate (`null`)
- Actual Qualifying Paydowns (`paid_usd`): Indeterminate (`null`)
- Numerosity Burden Carried: No (`false`)

**Monthly Reconciliation Across All Five Exports (`support.csv`):**

| Month | Qualifying Conditions | Distinct Leads | Overage (USD) | Payment Events (USD) | Daily Dates | `263f9d03_EX_01_structured.csv` | `623894f8_EX_01_structured.csv` | `EX_01_structured.csv` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019-04 | 0 | 0 | $0.00 | $0.00 | 1 | 0 | 1 | 0 |
| 2019-05 | 0 | 0 | $0.00 | $0.00 | 2 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | $0.00 | $0.00 | 1 | 1 | 0 | 1 |
| 2019-07 | 1 | 0 | $140.00 | $0.00 | 2 | 1 | 1 | 1 |
| 2019-08 | 0 | 0 | $0.00 | $5,849.84 | 1 | 2 | 3 | 2 |
| 2019-09 | 0 | 0 | $0.00 | $0.00 | 2 | 3 | 3 | 3 |
| **Total** | **1** | **0** | **$140.00** | **$5,849.84** | **9** | **7** | **8** | **7** |

**Numerosity Burden Assessment:** Plaintiffs have clearly failed to carry their burden under Fed. R. Civ. P. 23(a)(1). Rule 23 "does not set forth a mere pleading standard"; plaintiffs must affirmatively demonstrate compliance with every Fed. R. Civ. P. 23 requirement by a preponderance of the evidence. *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008); *In re Initial Pub. Offerings Sec. Litig.*, 471 F.3d 24, 41 (2d Cir. 2006). In the Second Circuit, numerosity is presumed at 40 class members. *Consol. Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). Although plaintiffs need not establish an exact headcount, they must adduce concrete evidence supporting a reasonable estimate rather than speculation, and classes below 40 require an evidentiary showing of impracticability of joinder under the *Robidoux* factors (judicial economy, geographic dispersion, claimants' financial resources, ability to sue individually, and requests for prospective relief). *Robidoux v. Celani*, 987 F.2d 931, 935–36 (2d Cir. 1993); *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014); *Demarco v. Edens*, 390 F.2d 836, 845 (2d Cir. 1968). Even taken at face value, the funding dashboards record only **22** raw `Condition Created` entries across all three action exports combined—far below the 40-member presumption, with zero proof of distinct individuals or over-limit paydown requirements—and reconciled against the condition records they collapse to **1** qualifying condition (`$140.00` overage) and **0** identified leads.

**Dashboard-to-Condition Reconciliation and Evidentiary Limits:**

1. *Condition Export (`25cfe070_EX_01_structured.csv`):* Contains 360 rows overall (2018–2024) and **62** rows created from April 1 through September 30, 2019 (all nondeleted): 52 `Paydown Required` (all with positive recorded credit limits), 4 `Remove Fraud Alert`, 3 `Remove Collections`, and 3 `None`. Of the 52 in-period `Paydown Required` rows, **50** have balances strictly below their limits; **1** (row 2, created `2019-06-25 08:57:28`, balance `$5,000`, limit `$5,000`, 100% utilization, `$0.00` excess) is at limit rather than over-limit; and only **1** (row 3, created `2019-07-29 13:59:04`, balance `$4,140`, limit `$4,000`, ratio `103.5%`, nondeleted) qualifies, yielding `$140.00` in aggregate overage with a blank `Lead` field (`distinct_leads = 0`). Only 2 of all 52 in-period `Paydown Required` rows have populated `Lead` keys, and neither is over-limit.
2. *Action / Funding Dashboard Exports (`263f9d03_EX_01_structured.csv`, `623894f8_EX_01_structured.csv`, `EX_01_structured.csv`):* Each holds 360 rows mixing `Condition Created` entries with unrelated operational rows (`Credit Note`, `Business Day`, `Invoiced`, `Invoiced Item`, `Payment`, cost breakdowns, and projections). Across April–September 2019 they contain **7**, **8**, and **7** `Condition Created` rows respectively (**22** total). They cannot support certification because: (a) they omit condition type, balance, limit, over-limit status, and deletion status (whereas 51 of 52 in-period `Paydown Required` rows—98.1%—and 61 of 62 total in-period condition rows are non-qualifying); (b) every identity and metadata column is 100% blank across all 360 rows of all three exports, preventing deduplication to distinct applicants; (c) near-simultaneous timestamps across `EX_01_structured.csv` and `263f9d03_EX_01_structured.csv` (e.g., `2019-06-25T08:57:45-07:00` vs. `2019-06-25T08:57:48-07:00` flanking the at-limit `$5,000/$5,000` condition; and `2019-07-29T13:59:08-07:00` vs. `2019-07-29T14:01:13-07:00` flanking the sole qualifying condition) demonstrate cross-export duplication/overlap risk; and (d) all four 360-row exports are truncated/sampled extracts—May 2019 shows 17 conditions (14 `Paydown Required`) in `25cfe070_EX_01_structured.csv` versus **0** `Condition Created` events across all three dashboards, several August/September dashboard dates are missing from the condition export, and sequential Condition IDs span 3,462 numbers across April–September 2019 while exporting only 62 rows. Consequently, true `applicant_count` is indeterminate (`null`).
3. *Daily Totals Series (`8a5ff032_EX_01_structured.csv`):* Contains only 57 rows on a rigid 20-day interval from `2016-09-19` through `2019-10-14`—just **9** distinct dates in April–September 2019 (rows 49–57: 1 in April, 2 in May, 1 in June, 2 in July, 1 in August, 2 in September). Every row from `2019-01-27` onward—including all 9 in-period dates—reports `Total = 0`, with no metric definition, currency unit, or condition/applicant linkage.

**Payments Assessment:** Across all three action exports, using `Action Date` in April–September 2019 inclusive, there is exactly **1** `Payment` event: `EX_01_structured.csv`, row 213 (`2019-08-21T05:00:00-07:00`), reporting `Payments_Amount = $5,849.84` (`payment_events_usd = 5849.84`). (Another `Payment` row in `EX_01_structured.csv`, row 229, has a blank date and blank amount.) Actual paydowns made in response to qualifying requirements (`paid_usd`) are completely **indeterminate (`null`)** because: (1) row 213 lacks any applicant, lead, account, or condition key; (2) `$5,849.84` has no relationship to the sole qualifying condition's `$140.00` overage or `$4,140` balance; (3) surrounding `Invoiced`, `Invoiced Item`, and `Credit Note` entries indicate that `Payment` rows likely reflect client fee/invoice remittances rather than third-party card-issuer paydowns; and (4) in `25cfe070_EX_01_structured.csv`, `New Balance` is blank on all 52 in-period `Paydown Required` rows (populated with `0` only on `Remove Collections` rows), `Last Activity Date` is blank on all 360 rows, and `Indicates current balance` is `false` throughout.

## Strategy

**1. Opposing Plaintiffs' Class Certification Motion (Opposition Due 2026-02-20):**

- *Lead with Numerosity Failure (Fed. R. Civ. P. 23(a)(1)):* File a targeted opposition (within S.D.N.Y. Local Civil Rule 7.1(c)'s 8,750-word limit) supported by an analyst declaration and Fed. R. Evid. 1006 reconciliation chart (`support.csv`) demonstrating that 22 raw dashboard events fall far short of the 40-member presumption and collapse to 1 qualifying condition (`$140.00` overage, 0 leads) and `$0` across all 9 daily-series dates, with no *Robidoux* impracticability showing.
- *Exclude or Discount the Funding Dashboards:* Object under **Fed. R. Evid. 901** (no authentication or query provenance), **Fed. R. Evid. 801–803(6)** (unreliable, truncated 360-row extracts rather than regularly maintained business records), and **Fed. R. Evid. 1002 / 1006** (summaries/extracts are inadmissible unless the underlying source records are made available for examination and copying). Link directly to the custodian's motion to quash: plaintiffs cannot obtain certification on opaque extracts while the custodian withholds the source tables needed to verify them.
- *Attack Ascertainability, Commonality/Typicality/Adequacy, Predominance, Standing, and Damages:* Under *In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017), 100% blank dashboard identifiers and blank `Lead` keys on 50 of 52 in-period `Paydown Required` rows defeat objective ascertainability. Under **Fed. R. Civ. P. 23(a)(2)–(4)**, **Fed. R. Civ. P. 23(b)(3)**, *Comcast Corp. v. Behrend*, 569 U.S. 27, 35 (2013), and *TransUnion LLC v. Ramirez*, 594 U.S. 413, 431 (2021), whether any applicant was actually over-limit, received a paydown requirement, made an external card paydown (`paid_usd` unproven), and suffered concrete injury requires individualized proof.
- *Request Denial First; Sequencing Strictly in the Alternative:* Urge outright denial because plaintiffs chose to move on a defective record; strictly in the alternative, request abeyance or leave for supplemental opposition if underlying custodian records are ordered produced after `2026-02-20`.

**2. Opposing the Nonparty Custodian's Motion to Quash (Opposition Due 2026-02-13):**

- *Oppose Quashing and Propose Narrowed Modification:* Under **Fed. R. Civ. P. 45(d)(3)(A)–(C)** and **Fed. R. Civ. P. 26(b)(1)**, courts favor modifying a subpoena over outright quashing where the records are central to a pending motion. Demonstrate compelling relevance and substantial need: plaintiffs rely directly on the custodian's dashboards, yet the exports omit 3,400+ sequential Condition IDs, strip all applicant keys, omit `New Balance`, and fail to separate fees from card paydowns—making source access mandatory under **Fed. R. Evid. 1006**.
- *Preempt Undue Burden and Privacy Objections (Fed. R. Civ. P. 45(d)(1), 45(d)(3)(A)(iv)):* Meet and confer immediately before filing to propose a narrowly tailored database-query extraction strictly limited to **April 1 – September 30, 2019**: (i) uncapped nondeleted condition records with `Condition Type`, `Current Balance`, `Current Limit`, `New Balance`, timestamps, and consistent **pseudonymized/hashed** person or lead keys (enabling exact deduplication without raw PII); (ii) uncapped action logs, daily-totals queries, and schema documentation explaining the 360-row cap and 20-day stride; and (iii) billing/payment data dictionaries distinguishing client fee invoices from card-issuer paydowns. Offer a **Fed. R. Civ. P. 26(c)** protective order and reasonable **Fed. R. Civ. P. 45(d)(2)(B)(ii)** cost-sharing.
- *Preserve Preclusion Leverage:* Put the Court on notice that if the custodian succeeds in blocking source production, defendant will seek preclusion of plaintiffs' dashboard exhibits under **Fed. R. Evid. 1006** and **Fed. R. Civ. P. 37(c)(1)**.

**3. Affirmative Discovery Roadmap:**

1. *Complete Uncapped Source Tables & Provenance (Custodian):* Full April–September 2019 condition, action, daily-totals, and payment/billing tables with hashed person/lead/account keys, relational join keys, data dictionaries, and BI/SQL export definitions.
2. *Custodian Corporate Designee Deposition (Fed. R. Civ. P. 45 / 30(b)(6)):* Examine dashboard generation, cross-export timestamp offsets, blank `Lead`/`New Balance` fields, multi-condition accounts, and `Payment` definitions.
3. *Named-Plaintiff Discovery (Fed. R. Civ. P. 30, 33, 34):* Target credit reports, card statements, proof of actual over-limit card paydowns, communications, and adequacy/typicality.
4. *Declarant / Expert Discovery (Fed. R. Civ. P. 26(a)(2), 30):* Depose any witness or analyst sponsoring plaintiffs' dashboard calculations.

## Calendar

Both motions are noticed motions served by ECF in the Southern District of New York on **Friday, February 6, 2026**, assuming default practice, no contrary court order or judge's individual rule, and last-day ECF service throughout.

**Master Briefing Schedule:**

| Motion | Governing Rule | Event | Prescribed Period | Last Service Date | Day of Week |
|---|---|---|---:|---|---|
| Class Certification (Fed. R. Civ. P. 23) | S.D.N.Y. Local Civil Rule 6.1(b) | Moving Papers Served (ECF) | — | 2026-02-06 | Friday |
| Class Certification (Fed. R. Civ. P. 23) | S.D.N.Y. Local Civil Rule 6.1(b)(2) | Defendant's Opposition | 14 days | 2026-02-20 | Friday |
| Class Certification (Fed. R. Civ. P. 23) | S.D.N.Y. Local Civil Rule 6.1(b)(3) | Plaintiffs' Reply | 7 days | 2026-02-27 | Friday |
| Motion to Quash (Fed. R. Civ. P. 45(d)(3)) | S.D.N.Y. Local Civil Rule 6.1(a) | Moving Papers Served (ECF) | — | 2026-02-06 | Friday |
| Motion to Quash (Fed. R. Civ. P. 45(d)(3)) | S.D.N.Y. Local Civil Rule 6.1(a)(2) | Defendant's Opposition | 4 business days | 2026-02-13 | Friday |
| Motion to Quash (Fed. R. Civ. P. 45(d)(3)) | S.D.N.Y. Local Civil Rule 6.1(a)(3) | Nonparty Custodian's Reply | 1 business day | 2026-02-17 | Tuesday |

**Governing Authority:**

- **S.D.N.Y. Local Civil Rule 6.1(b)** governs general civil motions (including Fed. R. Civ. P. 23 class certification motions) and prescribes **14 days** for opposition (`certification_opposition_days = 14`) and **7 days** for reply (`certification_reply_days = 7`).
- **S.D.N.Y. Local Civil Rule 6.1(a)** governs motions under Fed. R. Civ. P. 26–37 and **45(d)(3)** (including a nonparty motion to quash filed in S.D.N.Y.) and prescribes **4 business days** for opposition (`quash_opposition_days = 4`) and **1 business day** for reply (`quash_reply_days = 1`).
- **S.D.N.Y. Local Civil Rule 6.4** incorporates **Fed. R. Civ. P. 6(a)** *"unless otherwise stated,"* preserving Local Civil Rule 6.1(a)'s business-day measurement while incorporating Fed. R. Civ. P. 6(a)(1)(A) (exclude trigger day), 6(a)(1)(B) (count intermediate weekends and legal holidays for calendar-day periods), 6(a)(1)(C) (roll forward if the last day is a weekend or legal holiday), and 6(a)(6) (definition of legal holiday).
- **Fed. R. Civ. P. 6(d)** (as amended December 1, 2016) & **Fed. R. Civ. P. 5(b)(2)(E):** Electronic service by ECF does **not** add 3 days to any response or reply deadline.
- **February 2026 Legal Holidays:** (1) **Thursday, February 12, 2026 (Lincoln's Birthday)** is expressly designated a New York State public holiday by **N.Y. Gen. Constr. Law § 24** and is therefore a **"legal holiday"** in S.D.N.Y. for forward-measured periods under **Fed. R. Civ. P. 6(a)(6)(C)** (*"for periods that are measured after an event, any other day declared a holiday by the state where the district court is located"*), even though the federal courthouse remains open; (2) **Monday, February 16, 2026 (Washington's Birthday, third Monday in February)** is a federal legal holiday under **5 U.S.C. § 6103(a)** and **Fed. R. Civ. P. 6(a)(6)(A)** (and New York public holiday under N.Y. Gen. Constr. Law § 24). Lunar New Year on Tuesday, February 17, 2026 is a New York public school holiday under N.Y. Education Law rather than a statewide public holiday under N.Y. Gen. Constr. Law § 24, so February 17 is a regular business day.

**Step-by-Step Computation:**

1. **Class Certification Opposition (`2026-02-20`):** Exclude trigger day Friday, February 6, 2026 (`Fed. R. Civ. P. 6(a)(1)(A)`). Count 14 calendar days including intermediate Saturdays, Sundays, and legal holidays (`Fed. R. Civ. P. 6(a)(1)(B)`—both February 12 and February 16 are intermediate and therefore counted). Day 14 is **Friday, February 20, 2026** (no end-date rollover).
2. **Class Certification Reply (`2026-02-27`):** From last-day ECF service of opposition on Friday, February 20, 2026 (no +3 days under `Fed. R. Civ. P. 6(d)`), exclude February 20 and count 7 calendar days (`Fed. R. Civ. P. 6(a)(1)(B)`). Day 7 is **Friday, February 27, 2026** (no end-date rollover).
3. **Motion to Quash Opposition (`2026-02-13`):** Exclude trigger day Friday, February 6, 2026 (`Fed. R. Civ. P. 6(a)(1)(A)`) and Saturday–Sunday, February 7–8 (weekends). Business Day 1 = Monday, February 9; Business Day 2 = Tuesday, February 10; Business Day 3 = Wednesday, February 11. **Thursday, February 12, 2026** (Lincoln's Birthday) is a New York statutory public holiday (`N.Y. Gen. Constr. Law § 24`) and therefore a legal holiday under `Fed. R. Civ. P. 6(a)(6)(C)`—excluded as a non-business day (and independently rolling forward under `Fed. R. Civ. P. 6(a)(1)(C)` as a last day). Business Day 4 is **Friday, February 13, 2026**. *(Practice note: because the S.D.N.Y. courthouse is open on February 12, counsel may file early on February 12 if ready, while calendaring February 13 as the statutory last service date.)*
4. **Motion to Quash Reply (`2026-02-17`):** From last-day ECF service of opposition on Friday, February 13, 2026 (no +3 days under `Fed. R. Civ. P. 6(d)`), exclude February 13 (trigger day), Saturday–Sunday, February 14–15 (weekends), and **Monday, February 16, 2026** (Washington's Birthday, federal legal holiday under `5 U.S.C. § 6103(a)` and `Fed. R. Civ. P. 6(a)(6)(A)`). Business Day 1 is **Tuesday, February 17, 2026**.

**Sequencing Takeaway:** Full briefing on the motion to quash closes on **Tuesday, February 17, 2026**—three days before our class certification opposition is due on **Friday, February 20, 2026**—giving us a narrow window to seek expedited relief on the subpoena or a short deferral of the certification schedule pending source-data production.
