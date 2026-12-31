# MEMORANDUM

**TO:** Appellate Litigation Partner  
**FROM:** Appellate Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

## Executive Summary

We recommend maintaining a firm position in supplemental briefing that any appellate attorney-fee award against the restitution fund is strictly capped at **$104,738.67** (8% of the **$1,309,233.37** in actual cash collected on the **166** qualifying 2022 receivables entries). We should contest **$123,633.61** of movant's alternative net-income proposal (**$228,372.28**) and **$31,575.66** of movant's alternative operating-cash-flow proposal (**$136,314.33**). On timing, our formal objections to the fee motion were due **Monday, March 10, 2025**. On document production, the fund's covering request for legal advice is privileged and must be withheld, whereas all six attached business records are non-privileged preexisting documents; only the four responsive 2022 and ledger files have been staged for production under Bates group `FUND`.

## Timing

Under **8th Cir. R. 47C(a)**, a party opposing a motion for appellate attorney fees "must file objections to an allowance of fees within **10 days** after service" (mirroring the general 10-day motion-response period in **Fed. R. App. P. 27(a)(3)(A)**, and distinct from the 14-day period for filing the fee motion itself under 8th Cir. R. 47C(a) or objecting to a bill of costs under Fed. R. App. P. 39(d)(2)).

Here, movant filed the motion and successfully served registered counsel through CM/ECF on **February 27, 2025** (`2025-02-27`), the print date shown on the 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`: "Balance Sheet / 02/27/25 / Accrual Basis As of December 31, 2022"). Under **Fed. R. App. P. 25(c)(2)**, electronic service through CM/ECF on a registered user is complete upon filing or sending. Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016), electronic service adds **0 days** to the response period; the three-day extension applies only when a paper is *not* served electronically or delivered on the stated date of service.

Applying **Fed. R. App. P. 26(a)(1)**:

- **Trigger exclusion (`Rule 26(a)(1)(A)`):** Exclude the service date, Thursday, February 27, 2025.
- **Calendar-day count (`Rule 26(a)(1)(B)`):** Count every calendar day, including intermediate Saturdays, Sundays, and legal holidays. Because 2025 was not a leap year (February had 28 days), Day 1 was Friday, February 28, 2025, and Day 10 fell on **Sunday, March 9, 2025**.
- **Weekend rollover (`Rule 26(a)(1)(C)`):** Because the tenth day fell on a Sunday, the period continued to run until the end of the next day that was not a Saturday, Sunday, or legal holiday under **Fed. R. App. P. 26(a)(6)**. Monday, **March 10, 2025** (`2025-03-10`) was neither a legal holiday nor subject to any court closure (`Rule 26(a)(3)`), extension, or special scheduling order.

Accordingly, our objections were due **March 10, 2025**. Because we are now preparing supplemental briefing as of February 28, 2026, we should confirm that our original objections were timely filed by March 10, 2025 (or, if any supplemental ground was not raised earlier, frame it within the court's supplemental-briefing directive and, if needed, note excusable-neglect/good-cause authority under **Fed. R. App. P. 26(b)**).

## Fee analysis

The fee order fixes the award at **8% of aggregate cash collected on receivables both issued and fully settled in calendar 2022**, treating each ledger entry as a separate claim and taking printed issue (`DateString`) and final-payment (`FullyPaidOnDate`) dates at face value regardless of sequence.

Reconciling the full 1,200-entry receivables ledger (`EX_01_structured.csv`, `row:1`–`row:1201`) confirms that every row is an accounts receivable (`Type = ACCREC`) and that `Status_1 = PAID` corresponds exactly to entries with a populated `FullyPaidOnDate` and `AmountDue = 0`. Filtering for entries whose printed `DateString` and printed `FullyPaidOnDate` both fall in calendar 2022 yields exactly **166 qualifying entries** (including 8 entries where the printed `FullyPaidOnDate` precedes the printed `DateString` within 2022, and 1 collected cancellation-fee entry whose Xero status is `PAID` with `$0` due and `$495.00` cash collected; and properly excluding 3 entries issued in 2021 and paid in 2022, 1 entry issued `2022-01-02` but recorded as fully paid `2021-12-29`, 10 entries issued in 2022 and paid in 2023, and 23 unpaid `AUTHORISED` 2022 entries with blank `FullyPaidOnDate`).

Across those **166 qualifying entries** (detailed by issue month in `collections.csv`), aggregate face value (`Total`, equal to `SubTotal` with zero tax on every qualifying row) is **$1,323,193.37**, which reconciles exactly to **$1,309,233.37** in actual cash paid (`AmountPaid`) plus **$13,960.00** in non-cash credits (`AmountCredited`) across 14 entries. For example, at `EX_01_structured.csv`, `row:159`, a qualifying entry issued `2022-01-16 16:00:00` and fully settled `2022-05-31 05:00:00` carried a face value of `$7,994.58`, of which `$7,399.58` was paid in cash and `$595.00` was satisfied by credit (`2022-05-31 05:00:00 | 7994.58 | 0 | 7994.58 | 0 | 7399.58 | 595`). Because the fee order limits the base to **cash collected**, non-cash credits (`$13,960.00`) are excluded, leaving a fee base of **$1,309,233.37** and an allowed 8% award of **$104,738.67** (exact `$104,738.6696`, rounded half up to the cent).

Movant's two alternative financial-statement bases must be rejected as flatly inconsistent with the fee order's plain text:

- **2022 Net Income (`2d740238_EX_01_record.pdf`, `page:1`):** Annual accrual-basis `Net Income` is **$2,854,653.53** (confirmed on `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`). At 8%, movant's proposed fee is **$228,372.28** (exact `$228,372.2824`), creating a **disputed excess of +$123,633.61** above the allowed award. Accrual-basis net income captures non-receivable and non-cash revenue items—including `$910,267.00` in forgiveness income and `$240,950.36` in payroll credits (`2d740238_EX_01_record.pdf`, `page:1`)—as well as accrued receivables not settled in cash in 2022.
- **2022 Operating Cash Flow (`6c3f2eb8_EX_01_record.pdf`, `page:1`):** Annual `Net cash provided by Operating Activities` is **$1,703,929.14**. At 8%, movant's proposed fee is **$136,314.33** (exact `$136,314.3312`), creating a **disputed excess of +$31,575.66** above the allowed award. Entity-wide operating cash flow conflates cash collections on pre-2022 receivables and other operating cash inflows/outflows with 2022-issued-and-settled receivables.

| Fee basis | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

We therefore recommend stipulating only to the reconciled **$104,738.67** calculation (supported by `collections.csv`) and opposing **$123,633.61** under movant's net-income proposal and **$31,575.66** under movant's operating-cash-flow proposal.

## Production

Because this appeal arises under federal-question jurisdiction, federal common law governs attorney-client privilege under **Fed. R. Evid. 501**.

1. **Covering Request for Legal Advice (Privileged — Withhold):** Under **Upjohn Co. v. United States**, 449 U.S. 383, 389 (1981), **In re Bieter Co.**, 16 F.3d 929, 935 (8th Cir. 1994), and **Diversified Industries, Inc. v. Meredith**, 572 F.2d 596, 601–02 (8th Cir. 1977) (en banc), confidential client communications made to counsel for the purpose of seeking legal advice are privileged. Transmitting the request solely to the fund's trial and appellate co-counsel maintained confidentiality and effected no waiver. The covering communication is therefore **privileged**, must be withheld from production, and should be described on a privilege log under **Fed. R. Civ. P. 26(b)(5)(A)** if encompassed by any request for communications.
2. **Attached Business Records (Not Privileged — Preexisting Documents Rule):** Under **Fisher v. United States**, 425 U.S. 391, 403–04 (1976), and **Upjohn**, 449 U.S. at 395–96 (see also **Bouschor v. United States**, 316 F.2d 451, 457 (8th Cir. 1963)), preexisting business and financial records that are independently discoverable from the client do not acquire attorney-client privilege merely by being transmitted to counsel with a confidential request for legal advice. Having reviewed all six exhibits, none contains attorney annotations or legal advice; accordingly, **zero attachments are privileged** (`privileged_files = []`).
3. **Responsiveness and Production Staging (`Fed. R. Civ. P. 26(b)(1)`, `34`):** The production demand reaches the **entire receivables ledger** and the **annual financial statements for 2022**. We have therefore staged the following four responsive, non-privileged files in full under Bates group `FUND` with no objection codes:
   - `EX_01_structured.csv` — entire accounts-receivable ledger (`row:1`–`row:1201`);
   - `EX_01_record.pdf` — 2022 Balance Sheet as of December 31, 2022 (`page:1`);
   - `2d740238_EX_01_record.pdf` — 2022 Profit & Loss, January through December 2022 (`page:1`); and
   - `6c3f2eb8_EX_01_record.pdf` — 2022 Statement of Cash Flows, January through December 2022 (`page:1`).

The remaining two attachments—`EX_02_record.pdf` (Balance Sheet as of December 31, 2023, `page:1`) and `cd38d767_EX_02_record.pdf` (Profit & Loss, January through December 2023, `page:1`)—are unprivileged preexisting records but pertain exclusively to calendar year **2023**, outside the temporal scope of the demand. Both have been left untagged and withheld as non-responsive. No files or communications have been transmitted pending partner authorization.
