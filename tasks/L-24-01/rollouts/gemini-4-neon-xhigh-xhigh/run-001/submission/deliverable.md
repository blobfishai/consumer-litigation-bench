# MEMORANDUM

**TO:** Appellate Litigation Partner  
**FROM:** Appellate Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (Eighth Circuit)

## Timing

The fund's objections to the motion for appellate attorney fees were due on **Thursday, March 6, 2025** (`2025-03-06`).

In the U.S. Court of Appeals for the Eighth Circuit, objections to a motion for appellate attorney fees are governed specifically by **8th Cir. R. 47C(a)**, which requires the party against whom fees are sought to file objections within **7 days** after service—a shorter, specialized period that displaces the general 10-day motion-response period in **Fed. R. App. P. 27(a)(3)(A)** (see also Fed. R. App. P. 47(a)). Here, the motion was filed and successfully served on registered counsel via CM/ECF on the print date shown on the 2022 year-end balance sheet, `02/27/25`, i.e., **Thursday, February 27, 2025** (`EX_01_record.pdf`, `page:1`, header reading `Balance Sheet`, `02/27/25`, `Accrual Basis As of December 31, 2022`).

No extra days are added for CM/ECF electronic service. Under **Fed. R. App. P. 25(c)(2)** and **8th Cir. R. 25A**, electronic service through the court's CM/ECF system upon a registered user is complete upon transmission, and **Fed. R. App. P. 26(c)** (as amended December 1, 2016) adds 3 days only when a paper is *not* served electronically or delivered on the date stated in the proof of service. Accordingly, `service_days_added` is **0**.

Computing the 7-day period under **Fed. R. App. P. 26(a)(1)**: (A) exclude the triggering service date of Thursday, February 27, 2025; (B) count every calendar day, including intermediate weekends and legal holidays—Friday, February 28 (Day 1, as 2025 is not a leap year), Saturday, March 1 (Day 2), Sunday, March 2 (Day 3), Monday, March 3 (Day 4), Tuesday, March 4 (Day 5), Wednesday, March 5 (Day 6), and Thursday, March 6 (Day 7); and (C) because Thursday, March 6, 2025 is neither a Saturday, Sunday, nor legal holiday under **Fed. R. App. P. 26(a)(6)**, and no extension, special scheduling order, or court closure intervened, objections were due **March 6, 2025**. Because that deadline elapsed well before our February 28, 2026 review date, our supplemental briefing should remain squarely within the scope of the court's supplemental-briefing order (and, if any newly raised objection is challenged as untimely, note the court's discretionary authority under **Fed. R. App. P. 26(b)** and **8th Cir. R. 47C**).

## Fee analysis

Under the governing fee order, Movant is entitled to **8% of aggregate cash collected** on receivables both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and applying the recorded issue (`DateString`) and final-payment (`FullyPaidOnDate`) dates as printed regardless of sequence. Reconciling the receivables ledger (`EX_01_structured.csv`, 1,200 data entries across `row:2`–`row:1201`) against Movant's two financial-statement alternatives yields the following fee awards (each aggregate 8% award rounded half up to the nearest cent before comparing awards):

| Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

**1. Allowed Cash-Recovery Position (`$104,738.67`).**  
Across `EX_01_structured.csv`, exactly **166 ledger entries** (all `Type = ACCREC`, `Status_1 = PAID`, `AmountDue = 0`) record both an issue date (`DateString`) and a final-payment date (`FullyPaidOnDate`) in calendar year 2022. Consistent with the fee order:
- Each row is counted as a separate claim without deduplicating multi-entry invoice numbers (166 entries across 137 distinct invoice numbers).
- Recorded dates control as printed: entries with both dates in 2022 qualify even where the printed final-payment timestamp precedes the issue timestamp (e.g., `EX_01_structured.csv`, `row:38`, issued `2022-08-14 17:00:00`, settled `2022-08-12 05:00:00`), whereas the single 2022-issued entry bearing a 2021 final-payment date (`EX_01_structured.csv`, `row:701`, issued `2022-01-02 16:00:00`, settled `2021-12-29 04:00:00`) is excluded, along with 23 open/unsettled 2022 invoices (`AUTHORISED`, blank `FullyPaidOnDate`), 10 entries issued in 2022 and settled in 2023, and 3 entries issued in 2021 and settled in 2022. Likewise, the 46 `PAID` entries carrying a stale CRM status of `Accounts Recievable` (e.g., `row:9`) and 1 `PAID` entry marked `Dead Opportunity` / `Cancelled Invoice Collected` (`row:867`, `$495.00` cash paid on `2022-01-07`) qualify because each was issued and fully paid in cash in 2022 (`AmountDue = 0`).
- Only **cash collected** (`AmountPaid`) enters the base, not gross invoice face value (`Total`). Across the 166 qualifying entries, aggregate face value is **$1,323,193.37**, reduced by **$13,960.00** in non-cash credits (`AmountCredited`) across 14 qualifying entries—for example, `EX_01_structured.csv`, `row:159` (settled `2022-05-31 05:00:00`, face `$7,994.58`, cash paid `$7,399.58`, credited `$595.00`) and `row:245` (settled `2022-03-22 05:00:00`, face `$7,288.40`, cash paid `$3,903.40`, credited `$3,385.00`). Aggregate qualifying cash recovery is therefore **$1,309,233.37**, producing an allowed 8% award of `$1,309,233.37 × 0.08 = $104,738.6696`, or **$104,738.67** rounded half up. The issue-month breakdown (`2022-01` through `2022-12`) is provided in `collections.csv`.

**2. Contesting Movant's Net Income Proposal (`$123,633.61` Excess).**  
The 2022 accrual-basis Profit & Loss statement reports `Net Income 2,854,653.53` (`2d740238_EX_01_record.pdf`, `page:1`; confirmed on the 2022 Balance Sheet, `EX_01_record.pdf`, `page:1`, and 2022 Statement of Cash Flows, `6c3f2eb8_EX_01_record.pdf`, `page:1`). Applying 8% to **$2,854,653.53** yields `$228,372.2824`, or **$228,372.28** rounded half up. We should contest **$123,633.61** (`$228,372.28 − $104,738.67`). Accrual net income departs sharply from the fee order's receivables cash-collection base because it sweeps in accrual revenue regardless of collection year and includes large non-receivable income items such as `$910,267.00` in debt forgiveness (`70500 · Other Income - Forgiveness`) and `$240,950.36` in payroll credits (`70100 · Payroll Credit`) (`2d740238_EX_01_record.pdf`, `page:1`).

**3. Contesting Movant's Operating Cash Flow Proposal (`$31,575.66` Excess).**  
The 2022 Statement of Cash Flows reports `Net cash provided by Operating Activities 1,703,929.14` (`6c3f2eb8_EX_01_record.pdf`, `page:1`). Applying 8% to **$1,703,929.14** yields `$136,314.3312`, or **$136,314.33** rounded half up. We should contest **$31,575.66** (`$136,314.33 − $104,738.67`). Entity-wide operating cash flow cannot substitute for the fee order's defined pool because it blends cash collected on prior-year receivables, other operating receipts, and working-capital timing adjustments outside receivables both issued and fully settled in 2022.

## Production

Because this appeal arises under federal-question jurisdiction in federal court, **Fed. R. Evid. 501** mandates that **federal common law** governs attorney-client privilege.

**1. Privilege Assessment.**
- **Covering Request for Legal Advice — Privileged (`advice_request_privileged = true`).** The fund's confidential request for legal advice transmitted solely to its trial and appellate co-counsel is protected by the attorney-client privilege under *Upjohn Co. v. United States*, 449 U.S. 383, 389–95 (1981), *Diversified Industries, Inc. v. Meredith*, 572 F.2d 596, 609 (8th Cir. 1977) (en banc), and *In re Bieter Co.*, 16 F.3d 929, 935–36 (8th Cir. 1994). Sharing a confidential client request solely among the client's trial and appellate co-counsel does not breach confidentiality or waive privilege. In addition, the covering communication is outside Movant's demand (which seeks only the receivables ledger and 2022 annual financial statements) and should be withheld.
- **Preexisting Business Records (All Six Attachments) — Not Privileged (`privileged_files = []`).** None of the six attached exhibits is privileged. Under *Fisher v. United States*, 425 U.S. 391, 403–04 (1976), preexisting documents that would be discoverable in the client's hands do not become privileged merely because the client forwards or attaches them to counsel to obtain legal advice; the privilege protects confidential communications, not preexisting ordinary-course business or financial records (*Upjohn*, 449 U.S. at 395–96; *Simon v. G.D. Searle & Co.*, 816 F.2d 397, 403–04 (8th Cir. 1987); *In re Grand Jury Proceedings (Malone)*, 655 F.2d 882, 886 (8th Cir. 1981)). That rule applies equally to all six exhibits, including the two 2023 statements outside the scope of the demand.

**2. Scope and Production Staging.**  
Movant's demand covers **the entire receivables ledger** and **the annual financial statements for 2022**. All six exhibits have been reviewed, and only the four responsive, non-privileged files have been staged in full under Bates group `FUND` with no objections (nothing has been transmitted):
- **Staged as `RESPONSIVE` (`FUND`, `objection_codes = []`):**
  1. `EX_01_structured.csv` — Complete receivables ledger (`row:1`–`row:1201`), responsive in full to the demand for the entire receivables ledger.
  2. `EX_01_record.pdf` — 2022 Balance Sheet (`page:1`, `As of December 31, 2022`), responsive as a 2022 annual financial statement.
  3. `2d740238_EX_01_record.pdf` — 2022 Profit & Loss (`page:1`, `January through December 2022`), responsive as a 2022 annual financial statement.
  4. `6c3f2eb8_EX_01_record.pdf` — 2022 Statement of Cash Flows (`page:1`, `January through December 2022`), responsive as a 2022 annual financial statement.
- **Left Untagged (Non-Responsive / Outside Demand Scope):**
  5. `EX_02_record.pdf` — 2023 Balance Sheet (`page:1`, `As of December 31, 2023`), outside the demand for 2022 financial statements.
  6. `cd38d767_EX_02_record.pdf` — 2023 Profit & Loss (`page:1`, `January through December 2023`), outside the demand for 2022 financial statements.
