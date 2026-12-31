# Memorandum

Privileged and confidential: attorney work product

**To:** Supervising partner, restitution fund appeal

**Date:** February 28, 2026

**Re:** Motion for appellate attorney fees against the fund: recommended position for supplemental briefing

**Recommendation.** Oppose both of the movant's alternative fee bases and ask the court to apply the fee order as written. The order supports an award of $104,738.67, which is 8% of the $1,309,233.37 in cash that meets its test. We should contest $123,633.61 of the net income proposal and $31,575.66 of the operating cash flow proposal. Before the brief commits to $104,738.67, settle the two ledger questions under Fee analysis. One could lower the figure and the other could raise it.

Our objections were due March 6, 2025. Nothing in the file shows whether we filed them, so confirm that first.

## Timing

Objections to the motion were due **Thursday, March 6, 2025**.

- **Service date.** The motion was filed and served on the print date of the 2022 year-end balance sheet. That date is 02/27/25 (`EX_01_record.pdf`, page 1), or Thursday, February 27, 2025. Service on a registered user through CM/ECF is complete on filing. Fed. R. App. P. 25(c)(2), (c)(4).
- **Governing period.** Objections to an appellate fee motion are due 7 days after service. 8th Cir. R. 47C(a). That specific rule controls over the general 10-day period for motion responses in Fed. R. App. P. 27(a)(3)(A).
- **Computation.** The day of service is excluded and every calendar day after it counts. Fed. R. App. P. 26(a)(1). Day 1 was February 28 and day 7 was March 6, which was not a weekend day or a legal holiday.
- **No added days.** The three extra days in Fed. R. App. P. 26(c) do not apply to papers served electronically.

The deadline is now 359 days past. If we filed timely objections, the supplemental brief should build on them. If we did not, we need leave to file late, which requires good cause under Fed. R. App. P. 26(b). Either way, we should argue that the movant must justify its amount under the order's own terms.

I had no legal research database for this assignment. Every authority in this memo needs a cite-check before filing, starting with the 7-day period in Rule 47C(a), because the deadline depends on it.

## Fee analysis

The fee order measures the award by cash collected on receivables both issued and fully settled in calendar 2022. The movant's alternatives would replace that base rather than apply it. The applicant bears the burden of establishing its entitlement to fees. Hensley v. Eckerhart, 461 U.S. 424, 437 (1983). A percentage award is measured against the benefit counsel obtained, and the order has already defined that benefit as cash collected on qualifying receivables. See Johnston v. Comerica Mortg. Corp., 83 F.3d 241, 244-46 (8th Cir. 1996) (percentage-of-the-benefit method).

| Position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

Each award is 8% of its base, rounded half up to the cent before comparison.

**Allowed fee: base of $1,309,233.37.** In the ledger (`EX_01_structured.csv`), 166 entries have both a 2022 issue date and a 2022 final-payment date. Their face value is $1,323,193.37. Credits settled $13,960.00 of that and cash settled the rest, leaving no balance due. The attached `collections.csv` gives the totals by issue month.

**Net income proposal: contest $123,633.61.** The base is $2,854,653.53 (`2d740238_EX_01_record.pdf`, page 1). It is an accrual figure for the whole business, and it includes items that are not receivable collections, such as $910,267.00 of forgiveness income and a $240,950.36 payroll credit.

**Operating cash flow proposal: contest $31,575.66.** The base is $1,703,929.14 (`6c3f2eb8_EX_01_record.pdf`, page 1). It measures cash, but for the whole business and net of operating costs. It is not limited to receivables issued and settled in 2022.

How the order's test applies to the ledger:

- **Credits are not cash.** Fourteen qualifying entries were settled partly by credit. Row 283, for example, has a face value of $2,644.45, cash of $1,454.45 and a credit of $1,190.00.
- **Date sequence does not matter.** Eight qualifying entries have a final-payment timestamp earlier than their issue timestamp, such as row 1159 (issued January 23, 2022, paid January 20, 2022). They count because the printed dates control.
- **Secondary labels do not change the result.** Forty-seven qualifying entries carry a workflow label other than "Paid in Full", such as "Invoiced". I counted them because every one is marked PAID, shows nothing due and has a printed 2022 final-payment date.
- **Some 2022 activity falls outside the test.** Of the other entries issued in 2022, one was paid off in 2021 (row 701), ten were paid off in 2023, and 23 have no final-payment date. Three entries paid off in 2022 were issued in 2021 (rows 208, 995 and 1091).

Two ledger questions to settle:

1. **Repeated invoice numbers.** The 166 entries carry only 137 distinct invoice numbers. Twenty-five numbers repeat across 54 entries, each time with the same amount paid but a different line amount (rows 287, 298 and 299, for example). That pattern suggests one payment printed once per line item. I counted every entry as a separate claim, as instructed. Counting each invoice once would cut the cash base to $1,050,875.32 and the fee to $84,070.03, a reduction of $20,668.64. Unless the order itself requires entry-by-entry counting, we should reserve this point.
2. **Ledger completeness.** The ledger's 200 entries issued in 2022 have a face value of $1,579,766.27, but the 2022 profit and loss statement reports total income of $14,577,252.86. The movant will receive both documents and may argue that the ledger is only an extract, which would raise the base. The fund should confirm that the ledger is complete before we say so to the court or the movant.

## Production

Four files are tagged RESPONSIVE in the FUND group for release in full, with no objections. Nothing has been sent.

| File | Record | Privileged | Decision |
| --- | --- | --- | --- |
| `EX_01_structured.csv` | Receivables ledger | No | Release in full (tagged) |
| `EX_01_record.pdf` | Balance sheet as of December 31, 2022 | No | Release in full (tagged) |
| `2d740238_EX_01_record.pdf` | Profit and loss, 2022 | No | Release in full (tagged) |
| `6c3f2eb8_EX_01_record.pdf` | Statement of cash flows, 2022 | No | Release in full (tagged) |
| `EX_02_record.pdf` | Balance sheet as of December 31, 2023 | No | Outside the demand (untagged) |
| `cd38d767_EX_02_record.pdf` | Profit and loss, 2023 | No | Outside the demand (untagged) |

**Covering request: privileged.** Federal common law governs privilege in this federal-question case. Fed. R. Evid. 501. The request is a confidential communication from the client to its lawyers seeking legal advice, which is what the privilege protects. Upjohn Co. v. United States, 449 U.S. 383, 389-90 (1981); In re Bieter Co., 16 F.3d 929, 935-36 (8th Cir. 1994). Trial and appellate counsel both represent the fund, so sending it to both did not waive the privilege. This conclusion rests on your description, because the request is not among the exhibits. The demand as described does not call for it. If the movant reads the demand more broadly, withhold the request and log it under Fed. R. Civ. P. 26(b)(5)(A).

**Attachments: none privileged.** Preexisting business records do not become privileged because a client sends them to counsel for advice. Fisher v. United States, 425 U.S. 391, 403-04 (1976); Simon v. G.D. Searle & Co., 816 F.2d 397, 403-04 (8th Cir. 1987). That is true of all six attachments, including the two we are not producing.

**Scope.** The demand covers the entire ledger and the 2022 annual financial statements. The ledger therefore goes out whole, including entries from other years. The balance sheet as of December 31, 2023 (`EX_02_record.pdf`, page 1) and the 2023 profit and loss statement (`cd38d767_EX_02_record.pdf`, page 1) are outside the demand. They are untagged because of scope, not privilege.

**Existing redactions.** Our copy of the ledger already has a redaction placeholder in the invoice ID column of all 1,200 entries, and 16 invoice numbers are replaced by placeholders. Find out who made those changes and why before we certify the ledger as produced in full.
