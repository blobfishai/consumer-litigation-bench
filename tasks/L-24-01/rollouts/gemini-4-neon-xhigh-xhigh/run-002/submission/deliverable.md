# MEMORANDUM

**TO:** Appellate Litigation Partner  
**FROM:** Appellate Counsel for Restitution Fund  
**DATE:** February 28, 2026  
**RE:** Supplemental Briefing Position — Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

## Executive Summary

For supplemental briefing in this federal-question appeal before the Eighth Circuit, the restitution fund should take three positions: (1) objections to movant's motion for appellate attorney fees were due **Monday, March 10, 2025** under Eighth Circuit Rule 47C(a) and Federal Rules of Appellate Procedure 26(a) and 26(c), with **0 days** added for CM/ECF service; (2) the fee order limits any award to **$104,738.67** (8% of **$1,309,233.37** aggregate cash collected across **166** qualifying 2022 receivables entries), requiring us to contest **$123,633.61** of movant's net-income proposal (**$228,372.28**) and **$31,575.66** of movant's operating-cash-flow proposal (**$136,314.33**); and (3) under federal common law (Fed. R. Evid. 501), the fund's confidential covering request for legal advice to trial and appellate co-counsel is privileged and must be withheld, whereas none of the six preexisting business-record attachments are privileged—four responsive 2022/ledger exhibits are staged for full release (`FUND`), and the two 2023 financial statements are withheld as outside the demand.

## Timing

The 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`) bears the print date **`02/27/25`** (`Balance Sheet / 02/27/25 / Accrual Basis As of December 31, 2022`), establishing a service date of **Thursday, February 27, 2025 (`2025-02-27`)**.

Under **8th Cir. R. 47C(a)**, which specifically governs motions for appellate attorney fees in the Eighth Circuit, "[t]he party against whom an award of fees is sought must file objections to an allowance of fees within **10 days** after service" (consistent with the 10-day motion-response period in **Fed. R. App. P. 27(a)(3)(A)**, and distinct from the 14-day period to file the fee motion itself under 8th Cir. R. 47C(a) or to object to a bill of costs under Fed. R. App. P. 39(d)(2)).

No additional days are added for the method of service. Movant filed the motion and successfully served our registered counsel through CM/ECF on February 27, 2025, completing electronic service upon transmission under **Fed. R. App. P. 25(c)(2)(A)** and **8th Cir. R. 25A**. Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016), three additional days are added *only* when a paper is *not* served electronically or delivered on the stated service date. Accordingly, **`service_days_added` is 0**.

Computing the 10-day period under **Fed. R. App. P. 26(a)(1)**:
- Exclude the triggering service date of Thursday, February 27, 2025 (**Fed. R. App. P. 26(a)(1)(A)**).
- Count every calendar day, including intermediate Saturdays, Sundays, and legal holidays (**Fed. R. App. P. 26(a)(1)(B)**). Because 2025 is not a leap year, February has 28 days: Day 1 is Friday, February 28, 2025, and Day 10 falls on **Sunday, March 9, 2025**.
- Because the last day is a Sunday, **Fed. R. App. P. 26(a)(1)(C)** extends the period to the end of the next day that is not a Saturday, Sunday, or legal holiday under **Fed. R. App. P. 26(a)(6)**. Monday, March 10, 2025 was not a federal or Missouri state holiday, and no extension, special scheduling order, or court closure intervened.

Our objections were therefore due **Monday, March 10, 2025 (`2025-03-10`)**. As of February 28, 2026, our supplemental briefing should anchor to this deadline (confirming timely preservation of objections or, if needed, noting that 8th Cir. R. 47C deadlines are non-jurisdictional and subject to the court's discretion under Fed. R. App. P. 26(b) and *Little Rock Sch. Dist. v. Arkansas*, 127 F.3d 693, 696–97 (8th Cir. 1997)).

## Fee analysis

The fee order awards **8%** of aggregate cash collected on receivables both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and giving effect to the printed issue (`DateString`) and final-payment (`FullyPaidOnDate`) dates regardless of their chronological sequence.

Reconciling the complete receivables ledger (`EX_01_structured.csv`, 1,200 `ACCREC` entries) yields **166 qualifying entries** (across 137 distinct invoice numbers, as repeated invoice numbers represent separate ledger claims with distinct line amounts). Across the entire ledger, `Status_1 = PAID` corresponds exactly to `AmountDue = 0` and a populated `FullyPaidOnDate`, and `Total = AmountPaid + AmountCredited + AmountDue` holds on every row. Filtering for entries with both `DateString` and `FullyPaidOnDate` in calendar 2022 produces:
- **Qualifying entries included (166):** Aggregate face value (`Total`) of **$1,323,193.37**, aggregate non-cash credits (`AmountCredited`) of **$13,960.00** across 14 entries, and aggregate cash collected (`AmountPaid`) of **$1,309,233.37** (itemized by invoice issue month in `collections.csv`). These 166 entries properly include 8 entries whose recorded final-payment date precedes their recorded issue date within calendar 2022 (controlling as printed) and 1 entry carrying a CRM "Dead Opportunity" tag whose accounting status is `PAID` with $495.00 collected (`Cancelled Invoice Collected`).
- **Adjacent 2022 entries excluded (37):** 3 entries issued in 2021 and paid in 2022; 1 entry issued `2022-01-02` with a printed final-payment date of `2021-12-29` (`EX_01_structured.csv`, `row:701`, excluded because its recorded settlement falls in 2021); 23 `AUTHORISED` entries issued in 2022 with nonzero `AmountDue` and blank `FullyPaidOnDate` (not fully settled, regardless of CRM text); and 10 entries issued in 2022 and settled in 2023.
- **Exclusion of non-cash credits:** Because the fee order measures 8% of *cash collected*, non-cash credits ($13,960.00) must be excluded from the base. For example, in `EX_01_structured.csv`, `row:159`, a qualifying entry with a $7,994.58 face total and final payment on `2022-05-31 05:00:00` reflects **$7,399.58** in cash paid and a **$595.00** credit (`2022-05-31 05:00:00 | 7994.58 | 0 | 7994.58 | 0 | 7399.58 | 595`).

Applying the 8% rate to each base and rounding each aggregate award half up to the nearest cent before comparing yields the following awards:

| Fee position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

Specifically:
1. **Allowed fee (`$104,738.67`):** 8% of **$1,309,233.37** cash recovery equals `$104,738.6696`, which rounds half up to **$104,738.67**.
2. **Movant's 2022 Net Income proposal (`$228,372.28`; contest `+$123,633.61`):** The 2022 Profit & Loss statement (`2d740238_EX_01_record.pdf`, `page:1`, corroborated on `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `Net Income 2,854,653.53`. Eight percent of **$2,854,653.53** equals `$228,372.2824`, rounding to **$228,372.28**. The fund must contest the **$123,633.61** excess (`$228,372.28 - $104,738.67`). Accrual-basis net income conflicts with the fee order's cash-collected receivables metric because it sweeps in $14.58 million in total accrual revenue, non-cash expenses, and $1.24 million in non-operating other income (including $910,267.00 in debt forgiveness and $240,950.36 in payroll credits).
3. **Movant's 2022 Operating Cash Flow proposal (`$136,314.33`; contest `+$31,575.66`):** The 2022 Statement of Cash Flows (`6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `Net cash provided by Operating Activities 1,703,929.14`. Eight percent of **$1,703,929.14** equals `$136,314.3312`, rounding to **$136,314.33**. The fund must contest the **$31,575.66** excess (`$136,314.33 - $104,738.67`). Enterprise operating cash flow reflects all operating receipts and disbursements—including working-capital swings and collections on receivables outside calendar 2022—rather than cash collected strictly on receivables both issued and fully settled in 2022.

## Production

Because this appeal arises under federal-question jurisdiction, **federal common law** governs attorney-client privilege under **Fed. R. Evid. 501**.

**Privilege Assessment.** Under federal common law, attorney-client privilege protects confidential communications between a client and its counsel made for the purpose of seeking or obtaining legal advice. *Upjohn Co. v. United States*, 449 U.S. 383, 389 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 601–02, 609 (8th Cir. 1978) (en banc); *United States v. Hatcher*, 323 F.3d 666, 674 (8th Cir. 2003). The fund's **covering request for legal advice** was sent confidentially and solely to its trial and appellate co-counsel; sharing exclusively among a client's own co-counsel preserves confidentiality and does not waive privilege. Accordingly, the covering communication is **privileged** (`advice_request_privileged = true`) and must be withheld (and described on a privilege log if responsive to a formal discovery request under Fed. R. Civ. P. 26(b)(5)(A)).

By contrast, **none of the six attachments are privileged** (`privileged_files = []`). Under ***Fisher v. United States*, 425 U.S. 391, 403–04 (1976)**, preexisting documents that would have been producible from the client before transfer to counsel do not become privileged merely because the client attaches them to a confidential request for legal advice. See also *Upjohn*, 449 U.S. at 395–96; *United States v. Horvath*, 731 F.2d 557, 561–62 (8th Cir. 1984); *In re Grand Jury Proceedings (85 Misc. 140)*, 791 F.2d 663, 665 (8th Cir. 1986). Inspection of all six exhibits confirms that each is an ordinary-course preexisting accounting record devoid of legal advice or attorney commentary.

**Scope and Production Staging.** The demand covers only the **entire receivables ledger** and the **annual financial statements for 2022**. Although repository metadata lists `2024-06-15` for three PDFs, reviewing the opened documents establishes exact reporting periods:
- **Staged for full release (`RESPONSIVE`, `bates_group: FUND`, `objection_codes: []`; not transmitted):**
  1. `EX_01_structured.csv` — complete receivables ledger (directly responsive).
  2. `EX_01_record.pdf` (`page:1`) — Balance Sheet as of December 31, 2022 (responsive 2022 financial statement).
  3. `2d740238_EX_01_record.pdf` (`page:1`) — Profit & Loss for January through December 2022 (responsive 2022 financial statement).
  4. `6c3f2eb8_EX_01_record.pdf` (`page:1`) — Statement of Cash Flows for January through December 2022 (responsive 2022 financial statement).
- **Withheld as non-responsive / outside scope (left untagged):**
  5. `EX_02_record.pdf` (`page:1`) — Balance Sheet as of December 31, 2023 (reports 2023 balances only; outside the 2022 demand).
  6. `cd38d767_EX_02_record.pdf` (`page:1`) — Profit & Loss for January through December 2023 (reports 2023 results only; outside the 2022 demand).
