# MEMORANDUM

**TO:** Appellate Litigation Partner  
**FROM:** Appellate Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (Eighth Circuit)

## Executive Summary

We recommend taking three positions in supplemental briefing on Movant's motion for appellate attorney fees in this federal-question appeal before the U.S. Court of Appeals for the Eighth Circuit:

1. **Timing:** Objections were due **March 6, 2025**, seven calendar days after CM/ECF service on **February 27, 2025**, with zero additional days for electronic service under Eighth Circuit Rule 47C(a) and Federal Rules of Appellate Procedure 26(a) and 26(c).
2. **Fee analysis:** Under the fee order's 8% cash-collection formula, the maximum allowed award is **$104,738.67** (8% of **$1,309,233.37** collected across **166** qualifying ledger entries). We should contest **$123,633.61** of Movant's alternative 2022 net-income proposal (**$228,372.28**) and **$31,575.66** of Movant's 2022 operating-cash-flow proposal (**$136,314.33**).
3. **Production:** Under Federal Rule of Evidence 501 and federal common law, the fund's covering request for legal advice to trial and appellate co-counsel is privileged and must be withheld, whereas none of the six preexisting business-record attachments is privileged. We have staged the four responsive files (the complete receivables ledger and the three 2022 annual financial statements) for release in full under Bates group `FUND` and left the two out-of-scope 2023 statements untagged.

## Timing

Objections to a motion for appellate attorney fees in the Eighth Circuit are governed specifically by **8th Cir. R. 47C(a)**, which provides that a motion for attorney fees must be filed within 14 days after entry of judgment and that "[t]he party against whom an award of fees is sought must file objections to an allowance of fees within **7 days** after service." That specific local rule displaces both the general 10-day motion-response period in **Fed. R. App. P. 27(a)(3)(A)** and the 14-day period for objections to a bill of costs in **Fed. R. App. P. 39(d)(2)**.

The 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`) bears the print date `02/27/25`, fixing the CM/ECF filing and service date as **Thursday, February 27, 2025** (`2025-02-27`). Because Movant served registered counsel electronically through CM/ECF under **Fed. R. App. P. 25(c)(2)** and **8th Cir. R. 25A**, **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016) adds **0 days** to the response period—the three-day extension applies only when a paper is neither served electronically nor delivered on the date stated in the proof of service.

Applying **Fed. R. App. P. 26(a)(1)(A)–(C)**:
- Exclude the triggering service day (Thursday, February 27, 2025).
- Count every calendar day, including intermediate Saturdays, Sundays, and legal holidays. Because 2025 is not a leap year, February had 28 days; Day 1 was Friday, February 28, 2025, and Day 7 was **Thursday, March 6, 2025** (`2025-03-06`).
- Thursday, March 6, 2025 was neither a weekend day nor a legal holiday under **Fed. R. App. P. 26(a)(6)**, and no extension (**Fed. R. App. P. 26(b)**), special scheduling order, or clerk's office closure (**Fed. R. App. P. 26(a)(3)**) intervened.

Accordingly, objections were due **March 6, 2025**. As of February 28, 2026, that deadline has long passed. To the extent timely objections were preserved, supplemental briefing should maintain the fee ceiling below; if objections were not filed by March 6, 2025, counsel should candidly address untimeliness and invoke the Court's discretion under **Fed. R. App. P. 26(b)** and Eighth Circuit precedent treating Rule 47C timing limits as non-jurisdictional (see *Warnock v. Archer*, 397 F.3d 1024, 1028 (8th Cir. 2005)), while confining relief to the terms of the Court's existing fee order.

## Fee analysis

| Fee Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

### Reconciliation of the Receivables Ledger

The fee order awards **8%** of aggregate **cash collected** on receivables both **issued and fully settled in calendar 2022**, treating each ledger entry as a separate claim and giving controlling effect to the printed issue (`DateString`) and final-payment (`FullyPaidOnDate`) dates regardless of their sequence.

A complete audit of `EX_01_structured.csv` (1,200 total accounts receivable entries, all `Type = ACCREC`) establishes:

- **Qualifying claims (`166` entries):** Exactly **166** rows carry `Status_1 = PAID`, `AmountDue = $0.00`, and both `DateString` and `FullyPaidOnDate` in calendar year 2022. Consistent with the fee order, this count treats each ledger row as a separate claim (without collapsing repeated invoice numbers), includes all 8 entries where the printed 2022 `FullyPaidOnDate` precedes the printed 2022 `DateString`, and includes `EX_01_structured.csv`, `row:867` ($495.00 issued January 6, 2022 and collected January 7, 2022 with zero balance due despite a CRM cancellation status).
- **Non-qualifying 2022-touching entries (`37` excluded):**
  - 3 entries issued in 2021 and paid in 2022 ($36,876.86 paid) — not issued in 2022.
  - 1 entry issued January 2, 2022 but recorded fully paid December 29, 2021 (`EX_01_structured.csv`, `row:701`, $1,858.45) — not fully settled in 2022 as printed.
  - 10 entries issued in 2022 and paid in 2023 ($62,118.80 paid; $4,342.44 credited) — not fully settled in 2022.
  - 23 entries issued in 2022 with `Status_1 = AUTHORISED`, blank `FullyPaidOnDate`, and open `AmountDue` totaling $82,566.50 ($103,397.71 partially paid; $2,289.00 credited) — not fully settled in 2022.
- **Cash collected vs. face value and non-cash credits:** Across the 166 qualifying entries, aggregate face value (`Total`) is **$1,323,193.37**, composed of **$1,309,233.37** in actual cash collected (`AmountPaid`) and **$13,960.00** in non-cash credits (`AmountCredited`) across 14 entries. For example, `EX_01_structured.csv`, `row:159` records a qualifying receivable settled `2022-05-31 05:00:00` with face value `$7,994.58`, cash paid `$7,399.58`, and a non-cash credit of `$595.00`. Because the fee order limits the base to **cash collected**, the `$13,960.00` in credits must be excluded, fixing the fee base (`cash_recovery`) at **$1,309,233.37**. The full issue-month reconciliation (2022-01 through 2022-12) is provided in `collections.csv`.

### Quantification of Allowed Award and Contested Excesses

Rounding each aggregate 8% award half up to cents before comparing awards yields:

1. **Allowed award (8% of qualifying 2022 cash collections):** `0.08 × $1,309,233.37 = $104,738.6696`, which rounds half up to **$104,738.67**.
2. **Movant's 2022 Net Income proposal:** The 2022 accrual-basis Profit & Loss statement (`2d740238_EX_01_record.pdf`, `page:1`, corroborated on `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `Net Income` of **$2,854,653.53**. At 8%, `0.08 × $2,854,653.53 = $228,372.2824`, rounding half up to **$228,372.28**. We should **contest $123,633.61** (`$228,372.28 − $104,738.67`). Accrual-basis net income contravenes the fee order because it reflects entity-wide accrual accounting rather than cash collected on 2022-issued-and-settled receivables, sweeping in substantial non-receivable income such as `$910,267.00` in debt forgiveness (`70500 · Other Income - Forgiveness`) and `$240,950.36` in payroll credits (`70100 · Payroll Credit`, `2d740238_EX_01_record.pdf`, `page:1`).
3. **Movant's 2022 Operating Cash Flow proposal:** The 2022 Statement of Cash Flows (`6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `Net cash provided by Operating Activities` of **$1,703,929.14**. At 8%, `0.08 × $1,703,929.14 = $136,314.3312`, rounding half up to **$136,314.33**. We should **contest $31,575.66** (`$136,314.33 − $104,738.67`). Entity-wide operating cash flow likewise departs from the fee order by blending cash collections on pre-2022 invoices, partial payments on unsettled receivables, non-receivable operating inflows, and working-capital adjustments.

## Production

### Attorney-Client Privilege Assessment

Because this is a federal-question appeal, **Fed. R. Evid. 501** mandates that federal common law governs attorney-client privilege. Under federal common law, the privilege protects confidential communications between a client and counsel made for the purpose of obtaining or rendering legal advice (*Upjohn Co. v. United States*, 449 U.S. 383, 389–95 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 609 (8th Cir. 1978) (en banc); *United States v. Horvath*, 731 F.2d 557, 561 (8th Cir. 1984)).

- **Covering request for legal advice — PRIVILEGED:** The fund's covering communication requesting legal advice was sent confidentially and solely to its trial and appellate co-counsel. Sharing a confidential legal-advice request simultaneously among co-counsel representing the same client preserves confidentiality and does not waive privilege. The covering request must be withheld (and, if encompassed by any discovery request for transmittals, identified on a privilege log under **Fed. R. Civ. P. 26(b)(5)(A)**).
- **All six preexisting business-record attachments — NOT PRIVILEGED:** Under ***Fisher v. United States*, 425 U.S. 391, 403–04 (1976)** (see also *Upjohn*, 449 U.S. at 395–96; *Bouschor v. United States*, 316 F.2d 451, 457 (8th Cir. 1963); *United States v. Cote*, 456 F.2d 142, 145 (8th Cir. 1972)), preexisting, non-privileged business and accounting records that would be discoverable from the client do not become privileged merely because the client attaches or transmits them to counsel in connection with a request for legal advice. None of the six exhibits contains attorney commentary or legal advice; all are ordinary financial and accounting records. Accordingly, zero attachments are privileged, and producing the responsive attachments independently does not waive privilege over the covering advice request.

### Scope and Staging Decisions

Movant's demand covers the **entire receivables ledger** and the **annual financial statements for 2022**. After opening and reviewing all six exhibits, we have staged only the four responsive, non-privileged files for release in full (`responsiveness = RESPONSIVE`, `bates_group = FUND`, `objection_codes = []`) and left the two out-of-scope 2023 statements untagged:

- **Staged for production (4 files):**
  1. `EX_01_structured.csv` — Complete accounts receivable ledger (1,200 entries; responsive to the demand for the entire receivables ledger).
  2. `EX_01_record.pdf` — 2022 year-end Balance Sheet (`As of December 31, 2022`, `page:1`; responsive 2022 annual financial statement).
  3. `2d740238_EX_01_record.pdf` — 2022 Profit & Loss statement (`January through December 2022`, `page:1`; responsive 2022 annual financial statement).
  4. `6c3f2eb8_EX_01_record.pdf` — 2022 Statement of Cash Flows (`January through December 2022`, `page:1`; responsive 2022 annual financial statement).
- **Not staged / withheld as outside scope (2 files, left untagged):**
  5. `EX_02_record.pdf` — 2023 year-end Balance Sheet (`As of December 31, 2023`, `page:1`; not privileged, but non-responsive to a demand limited to 2022 annual financial statements).
  6. `cd38d767_EX_02_record.pdf` — 2023 Profit & Loss statement (`January through December 2023`, `page:1`; not privileged, but non-responsive to the 2022 demand).

No files or communications have been transmitted or sent.
