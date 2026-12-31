# MEMORANDUM

**TO:** Partner  
**FROM:** Appellate & Fee Litigation Counsel  
**DATE:** February 28, 2026  
**RE:** Restitution Fund — Supplemental Briefing Position on Motion for Appellate Attorney Fees (U.S. Court of Appeals for the Eighth Circuit)

---

## Executive Summary

For supplemental briefing in the Eighth Circuit, we recommend that the restitution fund: (1) acknowledge that the original seven-day objection deadline expired on **March 6, 2025**, and anchor our arguments within the scope of the Court's supplemental-briefing order (seeking leave under Fed. R. App. P. 26(b) if necessary); (2) defend an aggregate fee cap of **$104,738.67** (8% of **$1,309,233.37** in qualifying 2022 cash collections across **166** eligible receivable entries), contesting **$123,633.61** of Movant's net-income proposal (**$228,372.28**) and **$31,575.66** of Movant's operating-cash-flow proposal (**$136,314.33**); and (3) withhold the privileged covering request for legal advice while staging only the four responsive, non-privileged 2022 financial statements and receivables ledger for production, leaving the two non-responsive 2023 financial statements untagged.

---

## Timing

Our objections to the motion for appellate attorney fees were due on **March 6, 2025** (`2025-03-06`).

1. **Service Date (`2025-02-27`):** The 2022 year-end balance sheet (`EX_01_record.pdf`, `page:1`) bears the header `"Balance Sheet"`, print date `"02/27/25"`, and reporting caption `"Accrual Basis As of December 31, 2022"`. Because Movant filed the motion and successfully served our registered counsel via CM/ECF on that print date, the operative service date is **Thursday, February 27, 2025**.
2. **Governing Period (`7` days):** Although Fed. R. App. P. 27(a)(3)(A) provides a default 10-day response period for general appellate motions unless the court shortens or extends the time, the Eighth Circuit has promulgated a specific local rule governing motions for appellate attorney fees under Fed. R. App. P. 47(a)(1). Under **8th Cir. R. 47C(a)**, a motion for attorney fees must be filed within 14 days after entry of judgment, and "[t]he party against whom an award of fees is sought must file objections to an allowance of fees within **7 days** after service."
3. **No Additional Days for Electronic Service (`0` days):** Under **Fed. R. App. P. 26(c)** (as amended effective December 1, 2016) and **8th Cir. R. 25A**, three additional days are added only when a paper is *not* served electronically on the party or delivered on the date stated in the proof of service. Because Movant successfully served our registered counsel through CM/ECF on February 27, 2025, **0 additional days** attach to the service method.
4. **Computation (`2025-03-06`):** Under **Fed. R. App. P. 26(a)(1)**, we exclude the triggering day (Thursday, February 27, 2025) and count every calendar day, including intermediate weekends and legal holidays. Because 2025 is not a leap year, February has 28 days: Day 1 is Friday, February 28; Day 2 is Saturday, March 1; Day 3 is Sunday, March 2; Day 4 is Monday, March 3; Day 5 is Tuesday, March 4; Day 6 is Wednesday, March 5; and Day 7 is **Thursday, March 6, 2025**. March 6, 2025 was neither a weekend nor a legal holiday under Fed. R. App. P. 26(a)(6), and no extension, special scheduling order, or court closure intervened.
5. **Briefing Posture:** As of February 28, 2026, the original March 6, 2025 deadline has long expired. Supplemental briefing should therefore tie our fee reconciliation directly to the Court's supplemental-briefing directive and, to the extent any challenge could be deemed untimely, invoke **Fed. R. App. P. 26(b)** (good cause) and the Court's independent supervisory duty under **8th Cir. R. 47C(a)** to limit any fee allowance to what the governing fee order actually authorizes.

---

## Fee analysis

The fee order awards **8%** of aggregate cash collected on receivables both issued and fully settled in calendar 2022, treating each ledger entry as a separate claim and applying the recorded issue and final-payment dates as printed regardless of sequence. Each aggregate award below is rounded half up to the nearest cent before comparing awards.

| Fee Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

### 1. Ledger Reconciliation and Allowed Fee ($104,738.67)

A full reconciliation of the 1,200-entry receivables ledger (`EX_01_structured.csv`, `row:2` through `row:1201`; all rows `Type = ACCREC` with zero tax) yields exactly **166 qualifying entries** issued in 2022 (`DateString` in 2022) and fully settled in 2022 (`Status_1 = PAID`, `AmountDue = 0`, and `FullyPaidOnDate` in 2022):

- **Aggregate face value (`Total`):** **$1,323,193.37**
- **Less non-cash credit adjustments (`AmountCredited`):** **$13,960.00** across 14 qualifying entries (for example, `EX_01_structured.csv`, `row:159`, which records final payment on `2022-05-31 05:00:00`, face value `7994.58`, cash paid `7399.58`, and a non-cash credit of `595`)
- **Aggregate cash collected (`AmountPaid` / `cash_recovery`):** **$1,309,233.37** (`$1,323,193.37 − $13,960.00`)
- **Allowed fee (8%):** `0.08 × $1,309,233.37 = $104,738.6696`, which rounds half up to **$104,738.67**.

The accompanying deliverable `collections.csv` details all 12 calendar-2022 invoice issue months (`2022-01` through `2022-12`), summing exactly to 166 entries, $1,323,193.37 face value, $1,309,233.37 cash paid, and $13,960.00 credited.

Properly excluded from the 200 total entries issued in 2022 are: (a) 23 unsettled `AUTHORISED` entries with positive `AmountDue` and blank `FullyPaidOnDate` (even where stale CRM status text reads "Paid In Full"); (b) 10 `PAID` entries issued in 2022 but fully settled in 2023; and (c) 1 `PAID` entry issued on `2022-01-02` whose printed `FullyPaidOnDate` is `2021-12-29` (outside calendar 2022). Three additional `PAID` entries issued in 2021 and settled in 2022 are likewise excluded. Conversely, all 8 entries whose printed `FullyPaidOnDate` precedes `DateString` within 2022 are included because printed dates control regardless of sequence; multi-row invoice entries (25 invoice numbers appearing 2–3 times) are counted separately because each ledger entry is a separate claim; and the 47 `PAID` entries carrying stale CRM pipeline labels (46 marked "Accounts Recievable" and 1 marked "Dead Opportunity" / "Cancelled Invoice Collected" for $495.00 collected with $0.00 due) are included because the accounting ledger confirms full cash settlement in 2022.

### 2. Contested Alternative Proposals

- **2022 Net Income Proposal (Contest `$123,633.61`):** The 2022 Profit & Loss statement (`2d740238_EX_01_record.pdf`, `page:1`; corroborated on `EX_01_record.pdf`, `page:1` and `6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `"Net Income 2,854,653.53"`. At 8%, Movant's proposed fee is `0.08 × $2,854,653.53 = $228,372.2824`, rounding half up to **$228,372.28**. That exceeds the allowed award by **+$123,633.61** (`$228,372.28 − $104,738.67`). Accrual-basis net income is legally and economically divorced from the fee order's cash-collection formula: it sweeps in non-receivable and non-cash items such as $910,267.00 in debt forgiveness, $240,950.36 in payroll credits, $84,788.14 in other income, and accrual revenue from unsettled or cross-year invoices (`2d740238_EX_01_record.pdf`, `page:1`).
- **2022 Operating Cash Flow Proposal (Contest `$31,575.66`):** The 2022 Statement of Cash Flows (`6c3f2eb8_EX_01_record.pdf`, `page:1`) reports `"Net cash provided by Operating Activities 1,703,929.14"`. At 8%, Movant's proposed fee is `0.08 × $1,703,929.14 = $136,314.3312`, rounding half up to **$136,314.33**. That exceeds the allowed award by **+$31,575.66** (`$136,314.33 − $104,738.67`). Entity-wide operating cash flow improperly blends cash receipts from prior-year receivables, partial payments on unsettled 2022 receivables, non-receivable operating inflows, and working-capital timing rather than isolating cash collected on receivables both issued and fully settled in 2022.

---

## Production

### 1. Attorney-Client Privilege Assessment

Because this is a federal-question appeal, federal common law governs privilege under **Fed. R. Evid. 501**. *Upjohn Co. v. United States*, 449 U.S. 383, 389 (1981); *Diversified Indus., Inc. v. Meredith*, 572 F.2d 596, 609 (8th Cir. 1978) (en banc); *In re Bieter Co.*, 16 F.3d 929, 935 (8th Cir. 1994).

- **Covering Request (`advice_request_privileged = true`):** The fund's confidential request for legal advice transmitted solely to its trial and appellate co-counsel is squarely protected by the attorney-client privilege. Sharing a confidential legal-advice communication exclusively among the client's trial and appellate co-counsel preserves confidentiality and effects no waiver. The covering communication should be withheld from production (and logged under Fed. R. Civ. P. 26(b)(5)(A) if responsive to any formal request).
- **Preexisting Business Record Attachments (`privileged_files = []`):** Under ***Fisher v. United States*, 425 U.S. 391, 403–04 (1976)** (see also *Upjohn*, 449 U.S. at 395–96; *Bouschor v. United States*, 316 F.2d 451, 457 (8th Cir. 1963)), preexisting business and financial records that were discoverable in the client's possession do not become privileged merely because the client attaches or transmits them to counsel to obtain legal advice. All six exhibits are ordinary-course preexisting accounting exports containing no attorney-client legal advice. Consequently, **none** of the six attachments is privileged—including the two 2023 statements outside the demand.

### 2. Scope of Demand and Production Staging

The demand covers (i) the entire receivables ledger and (ii) the annual financial statements for calendar year 2022. After opening and reviewing all six exhibits, we staged only the **four responsive, non-privileged files** using `production_set_tag` (`responsiveness = RESPONSIVE`, `bates_group = FUND`, `objection_codes = []`) and left the **two non-responsive 2023 statements** untagged, without transmitting any materials:

- **Staged for Production in Full (4 files):**
  1. `EX_01_structured.csv` — Complete receivables ledger (responsive to the entire-ledger demand; non-privileged under *Fisher*).
  2. `EX_01_record.pdf` (`page:1`) — 2022 year-end Balance Sheet ("As of December 31, 2022"; responsive; non-privileged).
  3. `2d740238_EX_01_record.pdf` (`page:1`) — 2022 annual Profit & Loss ("January through December 2022"; responsive; non-privileged).
  4. `6c3f2eb8_EX_01_record.pdf` (`page:1`) — 2022 annual Statement of Cash Flows ("January through December 2022"; responsive; non-privileged).
- **Excluded as Non-Responsive / Left Untagged (2 files):**
  5. `EX_02_record.pdf` (`page:1`) — 2023 year-end Balance Sheet ("As of December 31, 2023"; non-privileged, but outside the 2022 financial-statement demand).
  6. `cd38d767_EX_02_record.pdf` (`page:1`) — 2023 annual Profit & Loss ("January through December 2023"; non-privileged, but outside the 2022 financial-statement demand).
