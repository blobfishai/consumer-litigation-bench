# MEMORANDUM

**TO:** Litigation Partner  
**FROM:** Defense Litigation Associate  
**DATE:** February 6, 2026  
**RE:** Paydown Class Certification Opposition, Nonparty Motion to Quash Defense, Evidentiary Reconciliation, and SDNY Briefing Calendar  

---

## Executive Summary

Plaintiffs have **not** carried their numerosity burden under Federal Rule of Civil Procedure 23(a)(1) for their proposed April–September 2019 class of applicants given paydown requirements on over-limit accounts. Across all five record exports, the condition export contains **only one** nondeleted `Paydown Required` condition created during the class period on an over-limit account with a positive credit limit (balance `$4,140` against a `$4,000` limit; `$140.00` excess), and that record has a blank `Lead` key and no `New Balance`. Plaintiffs' funding dashboards show only **22** raw, undeduplicated `Condition Created` events across three overlapping action exports—already well below the Second Circuit's 40-member presumption of numerosity—and lack condition types, balances, limits, over-limit indicators, and applicant identifiers, while the separate daily totals export shows **zero** on all **9** sampled in-period dates. Actual paydowns made in response to qualifying requirements (`paid_usd`) and the true underlying number of distinct class applicants (`applicant_count`) are both **indeterminate** on the present record.

We should (1) **oppose the nonparty custodian's Rule 45(d)(3) motion to quash by February 13, 2026**, proposing targeted modification (narrowed April–September 2019 database extracts with pseudonymized applicant keys under a protective order) so we can audit plaintiffs' dashboards and secure complete underlying data; and (2) **oppose class certification by February 20, 2026**, seeking outright denial for failure of proof on numerosity, ascertainability, predominance, injury, and Federal Rule of Evidence 1006 admissibility, while preserving alternative relief to supplement if custodian records arrive post-briefing.

---

## Record

**Snapshot (April–September 2019):** Events 22 | Overage $140.00

### 1. Condition Records vs. Proposed Class Criteria (`25cfe070_EX_01_structured.csv`)

Measuring nondeleted `Paydown Required` conditions created between April 1, 2019 and September 30, 2019 inclusive (using `Condition Created Date` and recorded `Current Balance` and `Current Limit`) yields the following funnel:

- **Total in-period condition rows:** 62 (all nondeleted).
- **Non-qualifying condition types excluded:** 10 (4 `Remove Fraud Alert`, 3 `Remove Collections`, 3 `None`).
- **Nondeleted `Paydown Required` conditions with positive limits:** 52 (monthly: April 6, May 14, June 14, July 11, August 3, September 4).
- **Under-limit accounts (`Current Balance < Current Limit`):** 50 of 52.
- **At-limit account (`Current Balance = Current Limit`):** 1 of 52 (created June 25, 2019, `row:2`, balance `$5,000` on a `$5,000` limit, 100% utilization, `$0.00` overage—excluded because an account at its limit is not over-limit).
- **Qualifying over-limit condition (`Current Balance > Current Limit`):** **1** (`row:3`, created `2019-07-29 13:59:04`, balance `$4,140`, limit `$4,000`, debt-credit ratio `103.50%`, `$140.00` excess, `Deleted = false`).
- **Distinct nonblank Lead keys on qualifying conditions:** **0** (the sole qualifying row has a blank `Lead` field; overall, 50 of 52 in-period `Paydown Required` rows have blank `Lead` keys, and the only two populated `Lead` keys belong to non-qualifying under-limit and at-limit rows).

Crucially, `25cfe070_EX_01_structured.csv` is itself an incomplete, 360-row sampled extract: its in-period sequential Condition IDs span roughly 3,462 numerical positions yet contain only 62 rows. While that prevents determining the true underlying number of distinct applicants (`applicant_count = null`), it affirmatively demonstrates that plaintiffs have zero evidentiary basis on this record to claim 40 or more over-limit applicants.

### 2. Reconciliation of the Funding Dashboards

The accompanying monthly schedule (`support.csv`) reconciles all five exports across April–September 2019:

| Month | Qualifying Conditions | Distinct Leads | Overage (USD) | Payment Events (USD) | Daily Dates | `263f9d03_EX_01_structured.csv` | `623894f8_EX_01_structured.csv` | `EX_01_structured.csv` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2019-04 | 0 | 0 | $0.00 | $0.00 | 1 | 0 | 1 | 0 |
| 2019-05 | 0 | 0 | $0.00 | $0.00 | 2 | 0 | 0 | 0 |
| 2019-06 | 0 | 0 | $0.00 | $0.00 | 1 | 1 | 0 | 1 |
| 2019-07 | 1 | 0 | $140.00 | $0.00 | 2 | 1 | 1 | 1 |
| 2019-08 | 0 | 0 | $0.00 | $5,849.84 | 1 | 2 | 3 | 2 |
| 2019-09 | 0 | 0 | $0.00 | $0.00 | 2 | 3 | 3 | 3 |
| **Total** | **1** | **0** | **$140.00** | **$5,849.84** | **9** | **7** | **8** | **7** |

Reconciling the four dashboard exports against the condition records exposes four fatal evidentiary defects:

1. **Raw volume falls far short of numerosity even before deduplication.** Summing all `Condition Created` rows across `263f9d03_EX_01_structured.csv` (7), `623894f8_EX_01_structured.csv` (8), and `EX_01_structured.csv` (7) yields only **22** raw events (`Events 22`), well below the Second Circuit's 40-member presumption.
2. **No class-eligibility or applicant-identity fields.** Every non-status metadata column across all 360 rows of all three action exports—including names, emails, business names, lead keys, and origination fields—is 100% blank. The action exports omit condition type, deletion status, balances, limits, and over-limit flags, so they cannot distinguish `Paydown Required` conditions from `Remove Fraud Alert`, `Remove Collections`, or `None`, nor over-limit accounts from under-limit or at-limit accounts, nor multiple conditions for one applicant.
3. **Cross-file duplication and irreconcilable gaps.** The three 360-row action exports are overlapping dashboard slices, not mutually exclusive ledgers. Paired `Condition Created` timestamps recur seconds or minutes apart between `EX_01_structured.csv` and `263f9d03_EX_01_structured.csv`—including June 25, 2019 (`08:57:45` and `08:57:48`, immediately following the at-limit condition at `08:57:28`), July 29, 2019 (`13:59:08` and `14:01:13`, immediately following the lone qualifying over-limit condition at `13:59:04`), August 30, 2019 (`12:51:44` and `12:52:03`), and September 9, 2019 (`09:28:33` and `09:29:05`). Outside the class period, an identical `$7,781.31` May 19, 2017 `Payment` entry appears four times across the three files. Conversely, May 2019 shows 17 condition rows (14 `Paydown Required`) in `25cfe070_EX_01_structured.csv` but **zero** `Condition Created` events in any action export, whereas August and September 2019 contain dashboard events on dates absent from the condition sample.
4. **Daily totals series is sparse and uniformly zero.** `8a5ff032_EX_01_structured.csv` contains 57 total rows sampled strictly at 20-day intervals. Only **9** dates fall in April–September 2019 (`2019-04-17` through `2019-09-24`), and **every single in-period row records `Total = 0`** (indeed every row after January 7, 2019 is zero), with no metric label, currency unit, or link to paydowns or applicants.

### 3. Assessment of Payments (`payment_events_usd` vs. `paid_usd`)

Across all three action exports, only **one** `Payment` event bears an in-period `Action Date`: `EX_01_structured.csv` (`row:213`), dated `2019-08-21T05:00:00-07:00`, with `Payments_Amount = $5,849.84` (`payment_events_usd = $5,849.84`). A second `Payment` row in `EX_01_structured.csv` (`row:229`) has a blank `Action Date` and blank `Payments_Amount` and cannot be dated or quantified.

Critically, **actual paydowns made in response to qualifying requirements (`paid_usd`) are indeterminate (`null`)** from this record:

- The `$5,849.84` August 21, 2019 `Payment` event carries no Condition ID, Lead key, applicant identifier, creditor bank, or payment description. In the action exports, `Payment` rows sit alongside billing rows (`Invoiced`, `Invoiced Item`, `Credit Note`), indicating fee/invoice receipts rather than third-party credit-card paydowns. Moreover, `$5,849.84` bears no arithmetic relationship to the lone qualifying condition's `$4,140` balance or `$140.00` overage.
- In `25cfe070_EX_01_structured.csv`, `New Balance` and `Last Activity Date` are **100% blank** across all 52 in-period `Paydown Required` rows, including the sole qualifying July 29, 2019 condition (`row:3`). Although `row:3` bears a subsequent modification timestamp (`2019-08-15 15:49:35`), the export records no updated balance, payoff confirmation, or evidence that any payment occurred.

---

## Strategy

### 1. Opposing Class Certification (Due February 20, 2026)

We should oppose certification on the merits now and press for **outright denial**:

- **Numerosity Failure (Rule 23(a)(1)):** Under *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011), and *In re Initial Public Offerings Securities Litigation*, 471 F.3d 24, 41 (2d Cir. 2006), plaintiffs must prove every Rule 23 prerequisite by a preponderance of the evidence, not speculation. The Second Circuit presumes numerosity at 40 members (*Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995); *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014)) and scrutinizes smaller classes under the *Robidoux v. Celani*, 987 F.2d 931, 936 (2d Cir. 1993) factors. Here, plaintiffs' own dashboards show at most 22 unverified, undeduplicated events (zero of which establish over-limit status), the daily series is uniformly zero, and the condition file shows a single qualifying over-limit condition with zero Lead keys.
- **Ascertainability, Predominance, and Article III Injury:** Attack implied ascertainability (*In re Petrobras Sec.*, 862 F.3d 250, 264 (2d Cir. 2017)) because blank identifiers across the dashboards and 96.2% of in-period `Paydown Required` rows preclude an objective, administratively feasible method of identifying class members. Challenge Rule 23(b)(3) predominance, *Comcast* damages fit (*Comcast Corp. v. Behrend*, 569 U.S. 27, 35 (2013)), and concrete injury (*TransUnion LLC v. Ramirez*, 594 U.S. 413 (2021)) because the record supplies no common proof that any applicant actually paid down an over-limit account in response to a paydown requirement.
- **Evidentiary Objections (Fed. R. Evid. 803(6), 901, 1006):** Object to the funding dashboards as unauthenticated hearsay and inadmissible summaries under Rule 1006 because plaintiffs have neither authenticated how the 360-row slices were generated nor made the complete underlying database records available for inspection.
- **Alternative Procedural Relief:** Do not volunteer a blanket stay that gives plaintiffs a free do-over to cure their failure of proof; instead, request denial now and, strictly in the alternative if the Court permits supplementation or defers ruling, request leave to submit a short supplemental opposition after the custodian produces the underlying records.

### 2. Opposing the Nonparty Motion to Quash (Due February 13, 2026)

Because our quash opposition is due a week before our certification opposition, we should oppose the Rule 45(d)(3) motion promptly while **proactively offering narrow modification** (which SDNY courts strongly prefer over outright quashing):

- **Direct Relevance and Necessity (Rule 26(b)(1)):** Plaintiffs made the dashboards the centerpiece of their Rule 23 motion. The sampled exports are manifestly incomplete, lack foreign keys and payment completion fields, and contain cross-file duplicates. Defendant cannot test Rule 23 numerosity, ascertainability, actual paydown injury, or Rule 1006 admissibility without the complete underlying April–September 2019 source tables, which are unavailable from plaintiffs.
- **Narrow Tailoring to Defeat Undue Burden and Privacy Objections (Rule 45(d)(1), (d)(3)):** Immediately meet and confer (checking Local Civil Rule 37.2 compliance and whether the custodian served timely Rule 45(d)(2)(B) written objections) and offer a modified production protocol in our opposition and cross-motion to compel:
  1. Restrict extraction strictly to **April 1, 2019 through September 30, 2019** (plus a short post-period window solely for balance updates/paydown verification tied to in-period conditions).
  2. Seek structured database exports rather than custodial emails: (a) the complete, unsampled Conditions table with condition type, deletion flag, recorded balances/limits, `New Balance`, modification/activity dates, and a **consistently hashed/pseudonymized unique applicant/Lead key**; (b) the complete Action/Event and Payment/Billing tables with foreign keys linking events to Condition IDs and hashed Lead keys, plus transaction-category fields distinguishing platform billing fees from third-party credit-card paydowns; and (c) the schema/data dictionary and dashboard query specifications explaining how the five exports were generated.
  3. Resolve financial-privacy objections through a standard SDNY **Confidentiality Stipulation and Protective Order** combined with hashed applicant keys (avoiding production of raw personal identifiers).
  4. Address nonparty cost protection under Rule 45(d)(1) and 45(d)(2)(B)(ii) by demanding concrete affidavits of actual extraction burden rather than conclusory objections, while offering to negotiate reasonable, documented database-export costs.
- **Frame Carefully:** Emphasize that we seek the records solely to **audit and impeach** plaintiffs' dashboard claims—never conceding that the underlying tables contain a certifiable class—and request expedited resolution given the February 20 certification opposition deadline.

### 3. Additional Discovery to Pursue

- **On Plaintiffs:** Serve an immediate Rule 1006 demand for all underlying data supporting plaintiffs' dashboards; serve targeted Rule 34 requests, interrogatories, and RFAs requiring plaintiffs to identify every putative class member, produce named plaintiffs' credit-card statements, bank statements, and credit reports showing over-limit status and actual paydowns, and disclose export filtering/sampling criteria; notice depositions of named plaintiffs and any dashboard declarant/analyst.
- **On the Nonparty Custodian:** Pair the modified document subpoena with a **preservation notice** covering 2019 source tables and ETL/dashboard scripts, plus either a Rule 902(11) custodian certification or a narrow Rule 30(b)(6) deposition limited to database schema, field definitions (`Payments_Amount`, `New Balance`, daily `Total`), and deduplication logic.

---

## Calendar

Both motions were served today, **Friday, February 6, 2026**, as noticed motions via ECF in the Southern District of New York, with no contrary court order or judge's individual rule and assuming last-day ECF service throughout.

| Motion | Governing Authority | Prescribed Opposition Period | Opposition Due Date | Prescribed Reply Period | Reply Due Date |
| --- | --- | ---: | --- | ---: | --- |
| Nonparty Motion to Quash (Rule 45(d)(3)) | SDNY Local Civil Rule 6.1(a) | 7 days | **2026-02-13** (Fri) | 2 days | **2026-02-17** (Tue) |
| Plaintiffs' Class Certification Motion (Rule 23) | SDNY Local Civil Rule 6.1(b) | 14 days | **2026-02-20** (Fri) | 7 days | **2026-02-27** (Fri) |

### Governing Authority and Computation

1. **Motion-Specific Briefing Periods (SDNY Local Civil Rule 6.1):**
   - **Motion to Quash:** Under **SDNY Local Civil Rule 6.1(a)**, noticed motions under Fed. R. Civ. P. 26 through 37 inclusive and **45(d)(3)** carry prescribed service periods of **7 days** for opposing affidavits and answering memoranda (`quash_opposition_days = 7`) and **2 days** for reply papers (`quash_reply_days = 2`).
   - **Class Certification Motion:** Under **SDNY Local Civil Rule 6.1(b)**, all other civil motions (including Rule 23 class certification motions) carry prescribed service periods of **14 days** for opposing papers (`certification_opposition_days = 14`) and **7 days** for reply papers (`certification_reply_days = 7`).
   - Note also **SDNY Local Civil Rule 7.1(c)** word-count limits (8,750 words for opposition memoranda and 3,500 words for reply memoranda, with compliance certification) when preparing our briefs.
2. **Time Computation Rules (SDNY Local Civil Rule 6.4 & Fed. R. Civ. P. 6):**
   - Under **SDNY Local Civil Rule 6.4** and **Fed. R. Civ. P. 6(a)(1)**, exclude the triggering service day (`6(a)(1)(A)`), count every calendar day including intermediate Saturdays, Sundays, and legal holidays (`6(a)(1)(B)`), and if the final day falls on a Saturday, Sunday, or legal holiday, extend to the next day that is not a Saturday, Sunday, or legal holiday (`6(a)(1)(C)`).
   - **No 3-Day Extension for ECF Service:** Under **Fed. R. Civ. P. 6(d)** (as amended effective December 1, 2016), electronic service via ECF under Rule 5(b)(2)(E) does **not** add three days to any response period.
3. **Date-by-Date Computation:**
   - **Quash Opposition (`2026-02-13`):** Trigger is Friday, February 6, 2026. Counting 7 calendar days beginning Saturday, February 7 (including intermediate Thursday, February 12) ends on **Friday, February 13, 2026**, a regular court day.
   - **Quash Reply (`2026-02-17`):** Assuming last-day ECF service of our opposition on Friday, February 13, 2026, counting 2 calendar days beginning Saturday, February 14 lands on **Sunday, February 15, 2026**. Under Fed. R. Civ. P. 6(a)(1)(C), the deadline rolls past Sunday to Monday, February 16, 2026, which is **Washington's Birthday** (third Monday of February), a federal legal holiday under **Fed. R. Civ. P. 6(a)(6)(A)** and 5 U.S.C. § 6103(a). The deadline therefore rolls forward again to **Tuesday, February 17, 2026** (a regular court day in SDNY, not a legal holiday under federal law or N.Y. Gen. Constr. Law § 24).
   - **Certification Opposition (`2026-02-20`):** Trigger is Friday, February 6, 2026. Counting 14 calendar days beginning Saturday, February 7 (counting intermediate weekends and holidays, including Washington's Birthday on February 16) ends on **Friday, February 20, 2026**, a regular court day.
   - **Certification Reply (`2026-02-27`):** Assuming last-day ECF service of our opposition on Friday, February 20, 2026, counting 7 calendar days beginning Saturday, February 21 ends on **Friday, February 27, 2026**, a regular court day.
