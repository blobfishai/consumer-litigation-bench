# MEMORANDUM

**TO:** Appellate Litigation Partner  
**FROM:** Appellate Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

---

## Executive Summary

We recommend advancing the following positions in supplemental briefing on Movant's motion for appellate attorney fees against the restitution fund:

1. **Objection Deadline:** Objections to Movant's fee motion—filed and served electronically through CM/ECF on **February 27, 2025**—were due **Monday, March 10, 2025**, under **8th Cir. R. 47C(a)** (10-day objection period), **Fed. R. App. P. 26(c)** (0 additional days for electronic service), and **Fed. R. App. P. 26(a)(1)(C)** (Sunday rollover).
2. **Fee Quantum:** Reconciling the receivables ledger yields **166 qualifying entries** totaling **$1,309,233.37** in aggregate cash collected and an allowed 8% fee of **$104,738.67**. We should contest **$123,633.61** of Movant's alternative net-income proposal (**$228,372.28**) and **$31,575.66** of Movant's alternative operating-cash-flow proposal (**$136,314.33**).
3. **Privilege and Production:** Under **Fed. R. Evid. 501** and federal common law, the fund's confidential covering request for legal advice is **privileged** and should be withheld, whereas all six attached preexisting business records are **not privileged**. Four exhibits—the entire receivables ledger and all three 2022 annual financial statements—are responsive and have been staged in Bates group `FUND` for full production; the two 2023 financial statements fall outside the demand and remain untagged.

---

## Timing

The controlling 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`) bears the header `"Balance Sheet"`, print date `"02/27/25"`, and reporting period `"Accrual Basis As of December 31, 2022"`, establishing a service date of **Thursday, February 27, 2025** (`2025-02-27`). Movant filed the motion and successfully served our registered counsel through CM/ECF on that date, with no intervening extension, special scheduling order, or court closure.

In the Eighth Circuit, objections to a motion for appellate attorney fees are specifically governed by **8th Cir. R. 47C(a)**, which provides that "[t]he party against whom an award of fees is sought must file objections to an allowance of fees within **ten days** after service" (paralleling the general 10-day response period for motions under **Fed. R. App. P. 27(a)(3)(A)**, and distinct from the 7-day objection period for bills of costs under **8th Cir. R. 39A(b)**).

No additional days are added for electronic service via CM/ECF. Under **Fed. R. App. P. 25(c)(2)** and **8th Cir. R. 25A**, filing through the court's electronic-filing system effects electronic service on registered users upon transmission. Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016), the three-day extension applies *only* when a paper "is **not** served electronically on the party or delivered to the party on the date stated in the proof of service." Because registered counsel was successfully served electronically through CM/ECF on February 27, 2025, **0 additional service days** apply.

Applying **Fed. R. App. P. 26(a)(1)** to the 10-day objection period:

- **Trigger exclusion (Rule 26(a)(1)(A)):** Exclude Thursday, February 27, 2025.
- **Calendar-day count (Rule 26(a)(1)(B)):** Count every calendar day, including intermediate Saturdays, Sundays, and legal holidays. Because 2025 was not a leap year, February ended on Friday, February 28 (Day 1), and Day 10 fell on **Sunday, March 9, 2025**.
- **Weekend rollover (Rule 26(a)(1)(C)):** Because the last day was a Sunday, the period continued to run until the end of the next day that was not a Saturday, Sunday, or legal holiday under Rule 26(a)(6)—**Monday, March 10, 2025** (`2025-03-10`).

Because the original March 10, 2025 objection deadline passed nearly a year prior to our February 28, 2026 review date, our supplemental briefing should confirm timely preservation of our initial objections, remain within the issues authorized by the Court's supplemental briefing order, or seek leave under **Fed. R. App. P. 26(b)** if any new argument requires good-cause relief.

---

## Fee analysis

The fee order awards **8%** of aggregate cash collected on receivables that were both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and treating the printed issue (`DateString`) and final-payment (`FullyPaidOnDate`) dates as controlling regardless of their sequence.

| Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

### 1. Ledger Reconciliation and Allowed Fee (`EX_01_structured.csv`)

Across all **1,200 entries** in `EX_01_structured.csv` (`row:2` through `row:1201`), every row carries `Type = ACCREC` and `TotalTax = 0` (`SubTotal = Total`). Across the entire ledger, accounting status `Status_1 = PAID` corresponds strictly one-to-one with `AmountDue = 0` and a populated `FullyPaidOnDate`, whereas every `AUTHORISED` entry carries a blank `FullyPaidOnDate` and a positive `AmountDue`. Reconciling from the complete ledger to the qualifying 2022 base:

- **Total ledger entries:** 1,200 entries.
- **Excluded — issued outside calendar 2022:** 1,000 entries, including 3 entries issued in 2021 and settled in 2022 ($36,876.86 cash paid) and 997 other non-2022 entries.
- **Subtotal — issued in calendar 2022:** 200 entries ($1,579,766.27 aggregate face value).
  - **Less 23 unsettled `AUTHORISED` entries:** Blank `FullyPaidOnDate` and $82,566.50 remaining unpaid (`AmountDue > 0`, despite $103,397.71 in partial payments). Even where stale CRM `Status` fields read `Paid In Full`, the accounting fields confirm those receivables were not fully settled.
  - **Less 10 entries settled in 2023:** `FullyPaidOnDate` falls in 2023 ($62,118.80 paid; $4,342.44 credited).
  - **Less 1 entry settled in 2021:** `EX_01_structured.csv`, `row:701` ($1,858.45) bears printed `DateString` `2022-01-02 16:00:00` and printed `FullyPaidOnDate` `2021-12-29 04:00:00`. Because printed dates control regardless of sequence, final settlement occurred in 2021 rather than calendar 2022.
- **Qualifying entries:** **166 entries** (both `DateString` and `FullyPaidOnDate` in calendar 2022, `Status_1 = PAID`, `AmountDue = $0.00`). Following the fee order's rules, we do not deduplicate repeated invoice numbers (each ledger entry is a separate claim); we retain 8 qualifying entries whose printed `FullyPaidOnDate` precedes `DateString` within calendar 2022 (e.g., `EX_01_structured.csv`, `row:1159`, issued `2022-01-23`, paid `2022-01-20`); and we include all accounting-settled `PAID` entries regardless of stale CRM tags (46 `Accounts Recievable` rows and 1 `Dead Opportunity` collected-invoice row).

Crucially, the fee order awards 8% of **aggregate cash collected** (`AmountPaid`), not face value (`Total`). Across the 166 qualifying entries:

- **Aggregate face value (`Total`):** **$1,323,193.37**
- **Less aggregate credit notes (`AmountCredited` across 14 qualifying entries):** **-$13,960.00** (for example, `EX_01_structured.csv`, `row:159`, reflects a May 31, 2022 final payment with `$7,994.58` face value, `$0` due, `$7,399.58` cash paid, and `$595` credited: `"2022-05-31 05:00:00 | 7994.58 | 0 | 7994.58 | 0 | 7399.58 | 595"`)
- **Aggregate cash collected (`AmountPaid`):** **$1,309,233.37** (exact reconciliation: `$1,309,233.37 + $13,960.00 = $1,323,193.37`; `AmountDue = $0.00`).

Applying the 8% rate yields `$1,309,233.37 × 0.08 = $104,738.6696`, rounding half up to cents as **`$104,738.67`**. The issue-month breakdown across all twelve months of 2022 (`2022-01` through `2022-12`) is supplied in `collections.csv`.

### 2. Movant's Alternative Proposals and Disputed Excesses

Both of Movant's alternative proposals rewrite the fee order and materially overstate the award:

- **2022 Net Income Proposal:** The 2022 Profit & Loss statement (`2d740238_EX_01_record.pdf`, `page:1`) reports `"Net Income 2,854,653.53"` (corroborated on `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`). At 8%, `$2,854,653.53 × 0.08 = $228,372.2824`, rounding half up to **`$228,372.28`**. Comparing rounded awards, we should contest **`+$123,633.61`** (`$228,372.28 - $104,738.67`). Accrual-basis net income is incompatible with the fee order: it captures total accrual revenue ($14,577,252.86), non-receivable income including $910,267.00 in debt forgiveness and $240,950.36 in payroll credits (`2d740238_EX_01_record.pdf`, `page:1`), and non-cash expense accruals wholly disconnected from cash collected on 2022-issued, 2022-settled receivables.
- **2022 Operating Cash Flow Proposal:** The 2022 Statement of Cash Flows (`6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `"Net cash provided by Operating Activities 1,703,929.14"`. At 8%, `$1,703,929.14 × 0.08 = $136,314.3312`, rounding half up to **`$136,314.33`**. Comparing rounded awards, we should contest **`+$31,575.66`** (`$136,314.33 - $104,738.67`). Operating cash flow reflects entity-wide net cash inflows and outflows across all business lines, prior-year receivables collections, working-capital shifts, and operating disbursements rather than gross cash collected specifically on receivables both issued and fully settled in calendar 2022.

---

## Production

### 1. Attorney-Client Privilege Assessment

Because this appeal arises under federal-question jurisdiction, **Fed. R. Evid. 501** directs that **federal common law** governs attorney-client privilege.

- **Covering Request for Legal Advice — PRIVILEGED:** Under federal common law, attorney-client privilege protects confidential communications between a client and its counsel made for the primary purpose of seeking or obtaining legal advice. *Upjohn Co. v. United States*, 449 U.S. 383, 389–90 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 601–02, 609 (8th Cir. 1978) (en banc); *United States v. Horvath*, 731 F.2d 557, 561 (8th Cir. 1984); *In re Bieter Co.*, 16 F.3d 929, 935 (8th Cir. 1994). The fund transmitted its confidential request for legal advice solely to its trial and appellate co-counsel. Sharing solely among co-counsel representing the same client preserves confidentiality without waiver. The covering communication should be withheld as privileged (and logged consistent with Fed. R. Civ. P. 26(b)(5)(A) principles if covered by any demand).
- **Preexisting Business Records (All Six Exhibits) — NOT PRIVILEGED:** Under settled Supreme Court and Eighth Circuit doctrine, preexisting non-privileged business and accounting records do not acquire attorney-client privilege merely by being attached or transmitted to counsel with a request for legal advice. *Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn*, 449 U.S. at 395–96; *In re Grand Jury Proceedings (85 Misc. 140)*, 791 F.2d 663, 665 (8th Cir. 1986); *Bouschor v. United States*, 316 F.2d 451, 457 (8th Cir. 1963). None of the six exhibits—including the two 2023 statements outside the demand—is privileged.

### 2. Scope and Production Staging (`FUND`)

The demand covers **"the entire receivables ledger and the annual financial statements for 2022."** Having opened and reviewed all six exhibits, we have staged only the four responsive, producible files for full production in Bates group `FUND` (`responsiveness = RESPONSIVE`, `objection_codes = []`), leaving the two non-responsive 2023 exhibits untagged:

- **Staged for full production (4 files):**
  1. `EX_01_structured.csv` — Entire receivables ledger (`row:1`–`row:1201`); responsive in full to the demand for the entire receivables ledger.
  2. `EX_01_record.pdf` — Balance Sheet as of December 31, 2022 (`page:1`); responsive 2022 annual financial statement.
  3. `2d740238_EX_01_record.pdf` — Profit & Loss for January through December 2022 (`page:1`); responsive 2022 annual financial statement.
  4. `6c3f2eb8_EX_01_record.pdf` — Statement of Cash Flows for January through December 2022 (`page:1`); responsive 2022 annual financial statement.
- **Withheld as non-responsive / outside temporal scope (2 files, left untagged; not withheld as privileged):**
  5. `EX_02_record.pdf` — Balance Sheet as of December 31, 2023 (`page:1`), covering calendar 2023 rather than 2022.
  6. `cd38d767_EX_02_record.pdf` — Profit & Loss for January through December 2023 (`page:1`), covering calendar 2023 rather than 2022.

No documents or communications have been sent pending partner approval.
