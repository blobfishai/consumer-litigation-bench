# MEMORANDUM

**TO:** Partner  
**FROM:** Appellate Litigation Team  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

## Executive Summary

We recommend that the restitution fund maintain in supplemental briefing that the fee order strictly caps Movant's appellate attorney-fee award at **$104,738.67** (8% of **$1,309,233.37** in aggregate cash collected across **166** qualifying receivables entries issued and fully settled in calendar 2022). We should contest **$123,633.61** of Movant's alternative 2022 net-income proposal (**$228,372.28**) and **$31,575.66** of Movant's alternative 2022 operating-cash-flow proposal (**$136,314.33**). Our original objections under 8th Cir. R. 47C(a) were due **March 6, 2025** (7 calendar days after CM/ECF service on February 27, 2025, with 0 days added for electronic service). Finally, the fund's covering request for legal advice to trial and appellate co-counsel is privileged under federal common law (Fed. R. Evid. 501), whereas none of the six attached preexisting business records is privileged (*Fisher v. United States*); we have staged only the four responsive 2022 financial statements and receivables ledger for production under Bates group `FUND` and left the two non-responsive 2023 statements untagged.

## Timing

Under **8th Cir. R. 47C(a)**, the party against whom an award of appellate attorney fees is sought must file objections to an allowance of fees within **7 days** after service of the motion. This specific Eighth Circuit local rule displaces both the general 10-day response period for motions under **Fed. R. App. P. 27(a)(3)(A)** and the 14-day period for objections to a bill of costs under **Fed. R. App. P. 39(d)(2)**.

The print date on the 2022 year-end balance sheet establishes a CM/ECF filing and service date of **February 27, 2025** (`EX_01_record.pdf`, `page:1`, showing `"Balance Sheet"`, `"02/27/25"`, and `"Accrual Basis As of December 31, 2022"`). Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016), **Fed. R. App. P. 25(c)(2)**, and **8th Cir. R. 25A**, electronic service on registered counsel through CM/ECF adds **0 days** to the response period (the former three-day rule no longer applies to electronic service).

Applying **Fed. R. App. P. 26(a)(1)(A)–(C)**, we exclude the trigger date of Thursday, February 27, 2025, and count every calendar day including intermediate weekends and legal holidays. Because 2025 is a non-leap year (February 2025 had 28 days), Day 1 was Friday, February 28, 2025, and Day 7 fell on **Thursday, March 6, 2025** (`2025-03-06`). March 6, 2025 was neither a weekend nor a legal holiday, and no extension, special scheduling order, or court closure intervened, so no rollover occurred. Because the original objection deadline passed well before February 28, 2026, our supplemental briefing should remain tightly anchored to the terms of the Court's supplemental briefing order and enforce the unambiguous text of the existing fee order (and invoke good cause / excusable neglect under **Fed. R. App. P. 26(b)** only if Movant raises any timeliness challenge to new points).

## Fee analysis

| Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

### Reconciliation of the Receivables Ledger

The fee order awards 8% of aggregate cash collected (`AmountPaid`) on receivables both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and letting the printed issue date (`DateString`) and final-payment date (`FullyPaidOnDate`) control regardless of sequence. Reconciling all 1,200 data entries in `EX_01_structured.csv` (`row:2`–`row:1201`; column headers at `row:1`):

- **Qualifying entries (166 claims):** Exactly **166** ledger rows carry both a 2022 `DateString` and a 2022 `FullyPaidOnDate`. All 166 have accounting status `Status_1 = PAID` and `AmountDue = 0`. Consistent with the controlling-date instruction, this count retains 8 entries whose printed final-payment timestamp precedes the printed issue timestamp within 2022 (e.g., `EX_01_structured.csv`, `row:1159`, issued `2022-01-23` and fully paid `2022-01-20`) and 1 fully paid entry reflecting a cancelled CRM opportunity whose invoice was nevertheless collected (`EX_01_structured.csv`, `row:867`, `$495.00` paid on `2022-01-07`).
- **Excluded 2022-adjacent entries (37 claims):** Of the remaining 34 entries issued in 2022, 23 are unsettled `AUTHORISED` entries with positive balances due and blank `FullyPaidOnDate`, 10 were fully settled in calendar 2023, and 1 entry was recorded as fully paid in 2021 (`EX_01_structured.csv`, `row:701`, issued `2022-01-02`, fully paid `2021-12-29`). Three additional entries issued in 2021 and fully paid in 2022 fail the 2022 issuance requirement.
- **Cash collected vs. face value and credits:** Across the 166 qualifying claims (detailed by issue month in `collections.csv`), aggregate invoice face value (`Total`) is **$1,323,193.37**, aggregate credit notes applied (`AmountCredited`, spanning 14 qualifying entries) total **$13,960.00**, and aggregate cash collected (`AmountPaid`) is **$1,309,233.37** (`$1,323,193.37 − $13,960.00`). For example, `EX_01_structured.csv`, `row:159` reflects a qualifying 2022 claim settled on `2022-05-31 05:00:00` with face value `$7,994.58`, cash paid `$7,399.58`, and credit applied `$595.00`. Because the fee order awards 8% of **cash collected**, non-cash credits are excluded from the fee base.
- **Allowed award:** `$1,309,233.37 × 0.08 = $104,738.6696`, which rounds half up to cents to **$104,738.67**.

### Contesting Movant's Alternative Proposals

1. **2022 Net Income (`$2,854,653.53`):** The 2022 Profit & Loss statement reports `Net Income 2,854,653.53` (`2d740238_EX_01_record.pdf`, `page:1`, corroborated by `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`). Applying 8% yields `$2,854,653.53 × 0.08 = $228,372.2824`, rounding half up to **$228,372.28**. We should contest the **$123,633.61** excess (`$228,372.28 − $104,738.67`). Accrual-basis net income departs sharply from the fee order because it captures uncollected accrual revenue, entity-level expenses, and non-receivable other income—including `$910,267.00` in forgiveness income and `$240,950.36` in payroll credits (`2d740238_EX_01_record.pdf`, `page:1`).
2. **2022 Operating Cash Flow (`$1,703,929.14`):** The 2022 Statement of Cash Flows reports `Net cash provided by Operating Activities 1,703,929.14` (`6c3f2eb8_EX_01_record.pdf`, `page:1`). Applying 8% yields `$1,703,929.14 × 0.08 = $136,314.3312`, rounding half up to **$136,314.33**. We should contest the **$31,575.66** excess (`$136,314.33 − $104,738.67`). Operating cash flow sweeps in non-qualifying cash receipts (such as collections on prior-year invoices, partial payments on unsettled receivables, and other operating inflows/outflows) rather than limiting the base to cash collected on receivables both issued and fully settled in calendar 2022.

## Production

### Attorney-Client Privilege Assessment

Because this appeal arises under federal-question jurisdiction, federal common law governs attorney-client privilege under **Fed. R. Evid. 501**. Under federal common law, the privilege protects confidential communications between a client and its counsel made for the primary purpose of seeking or rendering legal advice (*Upjohn Co. v. United States*, 449 U.S. 383, 389 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 609 (8th Cir. 1977) (en banc)).

- **Covering request for legal advice (Privileged):** The fund's covering communication requesting legal advice was sent confidentially and solely to its trial and appellate co-counsel. Sharing a confidential legal-advice request across co-counsel representing the same client preserves confidentiality and does not waive privilege. The covering request (described in the assignment instructions only and not among the six record exhibits) is therefore privileged and should be withheld.
- **Preexisting business records (Not privileged):** Under ***Fisher v. United States*, 425 U.S. 391, 403–04 (1976)** (see also *Upjohn*, 449 U.S. at 395–96; *In re Grand Jury Proceedings (85 Misc. 140)*, 791 F.2d 663, 665 (8th Cir. 1986)), preexisting, non-privileged business and accounting records do not acquire attorney-client privilege merely because a client transmits or attaches them to counsel to obtain legal advice. Because all six exhibits are preexisting accounting records (five QuickBooks financial statements and one receivables ledger), **none** of the attachments is privileged (`privileged_files = []`), including the two 2023 financial statements outside the demand.

### Demand Scope and Production Staging

The demand covers the entire receivables ledger and the annual financial statements for calendar 2022. After reviewing all six exhibits, we staged the four responsive, non-privileged files in full via `production_set_tag` (`responsiveness = RESPONSIVE`, `bates_group = FUND`, `objection_codes = []`):

1. `EX_01_structured.csv` — entire receivables ledger (`row:1`–`row:1201`);
2. `EX_01_record.pdf` — 2022 year-end Balance Sheet as of December 31, 2022 (`page:1`);
3. `2d740238_EX_01_record.pdf` — 2022 annual Profit & Loss, January through December 2022 (`page:1`);
4. `6c3f2eb8_EX_01_record.pdf` — 2022 annual Statement of Cash Flows, January through December 2022 (`page:1`).

We left the remaining two exhibits untagged and excluded from production solely because they are **non-responsive** (outside the 2022 temporal scope of the demand), not because of privilege:

- `EX_02_record.pdf` — Balance Sheet as of December 31, 2023 (`page:1`, single-period 2023 reporting);
- `cd38d767_EX_02_record.pdf` — Profit & Loss, January through December 2023 (`page:1`, single-period 2023 reporting).

No documents or communications have been transmitted.
