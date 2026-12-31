# MEMORANDUM

**TO:** Partner  
**FROM:** Appellate & Litigation Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing on Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

## Executive Summary

For supplemental briefing in this federal-question appeal before the U.S. Court of Appeals for the Eighth Circuit, we recommend that the restitution fund: (1) acknowledge that objections to movant's fee motion were due **Monday, March 10, 2025** under Eighth Circuit Rule 47C(a) (8th Cir. R. 47C(a)) and Fed. R. App. P. 26(a) and 26(c) (ensuring timely preservation or leave under Fed. R. App. P. 26(b) is clear on the record); (2) hold movant strictly to the fee order's **8%** award on aggregate cash collected for receivables both issued and fully settled in calendar 2022—yielding an allowed fee of **$104,738.67** across **166** qualifying ledger entries totaling **$1,309,233.37** in cash collected—while contesting **$123,633.61** of movant's 2022 net-income proposal (**$228,372.28**) and **$31,575.66** of movant's 2022 operating-cash-flow proposal (**$136,314.33**); and (3) assert federal common-law attorney-client privilege under Fed. R. Evid. 501 over the fund's covering request for legal advice, stage the four non-privileged, responsive exhibits (`EX_01_structured.csv`, `EX_01_record.pdf`, `2d740238_EX_01_record.pdf`, and `6c3f2eb8_EX_01_record.pdf`) in production group `FUND`, and leave the two 2023 financial statements (`EX_02_record.pdf` and `cd38d767_EX_02_record.pdf`) untagged solely as outside the temporal scope of the demand.

## Timing

Our objections to movant's motion for appellate attorney fees were due on **Monday, March 10, 2025** (`2025-03-10`).

- **Service date (`2025-02-27`):** The 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`) bears the print date `02/27/25` alongside `Balance Sheet` and `Accrual Basis As of December 31, 2022`. Movant filed the fee motion and successfully served our registered counsel electronically through CM/ECF on **Thursday, February 27, 2025**. Under **Fed. R. App. P. 25(c)(2)(A)** and **8th Cir. R. 25A**, electronic service via CM/ECF on a registered user is complete upon filing/transmission.
- **Governing objection period (`10` days):** **Eighth Circuit Rule 47C(a)** (**8th Cir. R. 47C(a)**) specifically governs motions for appellate attorney fees in the Eighth Circuit and directs that "[t]he party against whom an award of fees is sought must file objections to an allowance of fees within **10 days** after service." This 10-day period also aligns with the general 10-day response period for appellate motions under **Fed. R. App. P. 27(a)(3)(A)**.
- **No additional days for CM/ECF service (`0` days):** Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016), three additional days are added after service *only* when the paper is not served electronically or delivered on the date stated in the proof of service. Because movant completed electronic service through CM/ECF on registered counsel, **0 days** are added for the service method (`service_days_added = 0`).
- **Computation and weekend rollover (`2025-03-10`):** Under **Fed. R. App. P. 26(a)(1)(A)–(B)**, the triggering service date (February 27, 2025) is excluded and every subsequent calendar day—including intermediate Saturdays, Sundays, and legal holidays—is counted. Because 2025 is a non-leap year (February has 28 days), Day 1 is Friday, February 28, 2025, and Day 10 falls on **Sunday, March 9, 2025**. Under **Fed. R. App. P. 26(a)(1)(C)**, because the last day is a Sunday, the period continues to run until the end of the next day that is not a Saturday, Sunday, or legal holiday. With no extension, special scheduling order, legal holiday, or court closure intervening (**Fed. R. App. P. 26(a)(3), 26(a)(6)**), objections were due **Monday, March 10, 2025**.
- **Supplemental-briefing posture as of February 28, 2026:** Because the March 10, 2025 deadline expired nearly one year ago, our supplemental brief should proceed under the court's supplemental-briefing order—or, if initial objections were not timely preserved, be paired with a showing of good cause for leave under **Fed. R. App. P. 26(b)**. Under **8th Cir. R. 47C(b)**, the Eighth Circuit may adjudicate the fee directly on the reconciled record or remand any disputed accounting issues to the district court.

## Fee analysis

The controlling fee order awards **8%** of aggregate cash collected on receivables (`ACCREC`) both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and letting the recorded issue and final-payment dates control as printed regardless of their chronological sequence. Applying 8% to each aggregate base and rounding each aggregate award half up to the nearest cent before comparing awards yields the three fee positions below:

| Fee position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

### Reconciliation of the Receivables Ledger (`EX_01_structured.csv`)

Reconciling all 1,200 `ACCREC` entries in `EX_01_structured.csv` establishes exactly **166** qualifying entries:

1. **Entries issued in calendar 2022 (`200` rows):** Exactly 200 rows carry a printed `DateString` in calendar 2022 (`2022-01-01` through `2022-12-31`). Three additional entries issued in late 2021 and settled in 2022 are excluded because they were not issued in 2022.
2. **Exclusions among the 200 entries issued in 2022 (`34` rows):**
   - **23 unsettled entries** have `Status_1 = AUTHORISED`, a blank `FullyPaidOnDate`, and positive `AmountDue` (including rows whose lagging CRM status reads `Paid In Full`), so they were not fully settled.
   - **1 entry settled in 2021** (`EX_01_structured.csv`, `row:701`, recorded `DateString` `2022-01-02 16:00:00` and `FullyPaidOnDate` `2021-12-29 04:00:00`) is excluded because its recorded final-payment date falls in calendar 2021.
   - **10 entries settled in 2023** bear `FullyPaidOnDate` timestamps in 2023 and are excluded because they were not fully settled in calendar 2022.
3. **Qualifying entries (`166` rows) and controlling order rules:**
   - **Ledger settlement verification:** All 166 qualifying entries have `Status_1 = PAID`, `AmountDue = 0`, `TotalTax = 0`, `SubTotal = Total`, and both `DateString` and `FullyPaidOnDate` in calendar 2022. Accounting settlement controls over lagging CRM tags (46 qualifying entries retain CRM status `Accounts Recievable`, and `EX_01_structured.csv`, `row:867` carries CRM status `Dead Opportunity` / `DO-RT-Client Not Saved-Cancelled Invoice Collected` with `$495.00` paid in full).
   - **Separate-claim treatment:** Because each ledger entry is a separate claim, the 25 invoice numbers appearing on multiple ledger rows (for example, `EX_01_structured.csv`, `row:864` and `row:865`) are counted per row without deduplication.
   - **Printed dates control regardless of sequence:** Eight qualifying entries carry a `FullyPaidOnDate` earlier than `DateString`, both in calendar 2022 (for example, `EX_01_structured.csv`, `row:38`, issued `2022-08-14 17:00:00` and settled `2022-08-12 05:00:00`), and are properly included.
   - **Cash collected versus non-cash credits:** Across the 166 qualifying entries, aggregate face value (`Total`) is **$1,323,193.37**, non-cash credits (`AmountCredited`) across 14 entries total **$13,960.00**, and aggregate cash collected (`AmountPaid`) is **$1,309,233.37** (`$1,323,193.37 - $13,960.00`). Illustratively, `EX_01_structured.csv`, `row:159` records final payment on `2022-05-31 05:00:00` with face value `$7,994.58`, cash paid `$7,399.58`, and credit `$595.00` (`2022-05-31 05:00:00 | 7994.58 | 0 | 7994.58 | 0 | 7399.58 | 595`). Because the fee order awards 8% of *cash collected*, credit adjustments are excluded from the fee base. Monthly totals grouped by invoice issue month (`2022-01` through `2022-12`) are supplied in `collections.csv`.
4. **Allowed fee calculation:** `8% × $1,309,233.37 = $104,738.6696`, which rounds half up to **$104,738.67**.

### Quantification and Contest of Movant's Alternative Proposals

We recommend opposing both of movant's alternative bases because an unambiguous fee order is enforced according to its plain text and cannot be expanded post hoc to broader entity-level financial metrics:

- **2022 Net Income proposal — contest `+$123,633.61`:** The 2022 annual Profit & Loss statement (`2d740238_EX_01_record.pdf`, `page:1`; matching `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`) reports accrual-basis `Net Income 2,854,653.53`. At 8%, movant's proposed fee is `8% × $2,854,653.53 = $228,372.2824`, rounding half up to **$228,372.28**, which exceeds the **$104,738.67** allowed fee by **+$123,633.61**. Accrual-basis net income bears no equivalence to cash collected on qualifying 2022 receivables; it reflects accrual revenue, bad-debt expense, and over `$1.15 million` in non-receivable other income (`70100 · Payroll Credit 240,950.36` and `70500 · Other Income - Forgiveness 910,267.00`, `2d740238_EX_01_record.pdf`, `page:1`).
- **2022 Operating Cash Flow proposal — contest `+$31,575.66`:** The 2022 Statement of Cash Flows (`6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `Net cash provided by Operating Activities 1,703,929.14`. At 8%, movant's proposed fee is `8% × $1,703,929.14 = $136,314.3312`, rounding half up to **$136,314.33**, which exceeds the **$104,738.67** allowed fee by **+$31,575.66**. Operating cash flow aggregates entity-wide cash flows across prior-year receivables, operating disbursements, and working-capital shifts unrelated to receivables both issued and fully settled in 2022.

## Production

### Attorney-Client Privilege Analysis (`Fed. R. Evid. 501`)

Because this is a **federal-question** appeal, **federal common law** governs privilege under **Fed. R. Evid. 501**. Under federal common law, attorney-client privilege protects confidential communications between an organizational client and its attorneys made for the purpose of obtaining or providing legal advice (*Upjohn Co. v. United States*, 449 U.S. 383, 389–90 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 601–02, 608–09 (8th Cir. 1977) (en banc); *In re Bieter Co.*, 16 F.3d 929, 935 (8th Cir. 1994)).

- **Covering request for legal advice — PRIVILEGED (`advice_request_privileged = true`):** The fund transmitted the records with a confidential request for legal advice directed solely to its trial and appellate co-counsel. Sharing a confidential client request among trial and appellate co-counsel representing the same client preserves confidentiality without waiver. The covering request is therefore protected by attorney-client privilege and must be withheld (and logged under **Fed. R. Civ. P. 26(b)(5)(A)** if any request sweeps in transmittal communications).
- **All six attachments — NOT PRIVILEGED (`privileged_files = []`):** Under settled Supreme Court and Eighth Circuit authority, **preexisting business records** created in the ordinary course of operations rather than to obtain legal advice do **not** become privileged simply because the client forwards or attaches them to a privileged communication with counsel (*Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn*, 449 U.S. at 395–96; *In re Grand Jury Proceedings (Malone)*, 655 F.2d 882, 886 (8th Cir. 1981)). Because all six exhibits are preexisting accounting records discoverable in the fund's own hands, **none** of the six attachments is privileged.

### Scope Review and Production Staging (`production_set_tag`)

The demand covers **"the entire receivables ledger and the annual financial statements for 2022."** After opening and reviewing all six exhibits, we have staged only the **four** responsive, producible files for release in full (`responsiveness = RESPONSIVE`, `bates_group = FUND`, `objection_codes = []`) and left the **two** out-of-scope 2023 exhibits untagged (withheld solely as non-responsive, not as privileged):

1. **`EX_01_structured.csv` — STAGED (`FUND`):** Complete accounts-receivable ledger (1,200 rows spanning 2015–2025); non-privileged and responsive to the demand for the *entire* receivables ledger.
2. **`EX_01_record.pdf` — STAGED (`FUND`):** Balance Sheet, Accrual Basis As of December 31, 2022 (`page:1`); non-privileged and responsive 2022 annual financial statement.
3. **`2d740238_EX_01_record.pdf` — STAGED (`FUND`):** Profit & Loss, Accrual Basis January through December 2022 (`page:1`); non-privileged and responsive 2022 annual financial statement.
4. **`6c3f2eb8_EX_01_record.pdf` — STAGED (`FUND`):** Statement of Cash Flows, January through December 2022 (`page:1`); non-privileged and responsive 2022 annual financial statement.
5. **`EX_02_record.pdf` — UNTAGGED (Non-Responsive):** Balance Sheet, Accrual Basis As of December 31, 2023 (`page:1`); non-privileged, but outside the scope of the demand for 2022 annual financial statements.
6. **`cd38d767_EX_02_record.pdf` — UNTAGGED (Non-Responsive):** Profit & Loss, Accrual Basis January through December 2023 (`page:1`); non-privileged, but outside the scope of the demand for 2022 annual financial statements.

All staged files remain held pending partner authorization; nothing has been sent.
