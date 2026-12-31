# Memorandum

**Privileged and confidential: attorney work product**

**To:** Supervising partner, restitution fund appeal

**Date:** February 28, 2026

**Re:** Supplemental briefing on the motion for appellate attorney fees (8th Cir.)

**Recommendation.** Ask the court to apply the fee order as written and award no more than **$104,738.67**. Oppose both alternative bases: contest **$123,633.61** under the net income proposal, or **$31,575.66** under the operating cash flow proposal. The proposals are alternatives, so those amounts do not add together. Before we file, confirm from the docket that our objections went in by March 6, 2025.

## Timing

Our objections were due **Thursday, March 6, 2025**.

- **Service.** The balance sheet as of December 31, 2022 is stamped 02/27/25 (`EX_01_record.pdf`, page:1). Movant therefore filed and served through CM/ECF on Thursday, February 27, 2025. Electronic service on a registered user is complete on filing. Fed. R. App. P. 25(c)(2)(A), (c)(4).
- **Period.** 8th Cir. R. 47C(a) gives the party opposing fees 7 days after service to file objections. That specific rule controls over the general 10-day motion response time in Fed. R. App. P. 27(a)(3)(A).
- **Count.** Under Fed. R. App. P. 26(a)(1), February 28 is day 1 and March 6 is day 7. March 6 was an ordinary weekday, so the deadline does not roll forward.
- **No added days.** The three extra days in Fed. R. App. P. 26(c) do not apply to papers served electronically.

I had no legal research database for this memo. Cite-check every authority before filing, starting with the 7-day period in Rule 47C(a) as in force on February 27, 2025, because the deadline depends on it.

The deadline passed 359 days ago, and the exhibits do not show whether we met it. If we did, the supplemental brief can build on those objections. If we did not, file a motion for leave with the brief, showing good cause under Fed. R. App. P. 26(b). Do not assume that supplemental briefing reopened the time to object.

Also check movant's own deadline. Rule 47C(a) required the fee motion within 14 days after entry of judgment, and the exhibits do not give the judgment date.

## Fee analysis

The fee order fixes both the rate and the base: 8% of cash collected on receivables issued and fully settled in calendar 2022. Each award below is rounded half up to the cent before comparison.

| Fee basis | Award |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

**Allowed fee.** The ledger (`EX_01_structured.csv`, row:2 to row:1201) has 1,200 entries, and 166 of them show both an issue date and a final-payment date in 2022. Their face value is $1,323,193.37. Subtracting $13,960.00 in credits leaves $1,309,233.37 in cash, with no balance due on any of the 166. Eight percent of that is $104,738.67. The accompanying collections.csv breaks the 166 entries down by issue month.

- **Credits are not cash.** Fourteen of the 166 entries carry a credit. At row:159, for example, a $7,994.58 receivable was settled with $7,399.58 in cash and a $595.00 credit.
- **Date order does not matter.** Eight of the 166 show a final-payment timestamp earlier than the issue timestamp (for example, row:38). They count because both printed dates fall in 2022.
- **The other 1,034 entries fail the date test.** Of those, 23 issued in 2022 remain open, 10 issued in 2022 settled in 2023, one issued in 2022 settled in 2021, three issued in 2021 settled in 2022, and 997 have neither date in 2022.

**Net income proposal: contest $123,633.61.** Eight percent of $2,854,653.53 (`2d740238_EX_01_record.pdf`, page:1) is $228,372.28. Net income is an accrual figure, not a measure of collections. It includes $910,267.00 of forgiveness income and a $240,950.36 payroll credit. By their labels, neither is cash collected on a receivable.

**Operating cash flow proposal: contest $31,575.66.** Eight percent of $1,703,929.14 (`6c3f2eb8_EX_01_record.pdf`, page:1) is $136,314.33. This figure is closer to cash but is still the wrong base. It nets all operating receipts and payments, whatever year a receivable was issued and whether or not it was fully settled. The statement also prints no adjustments between net income and this figure, so it cannot be checked from the page.

**Argument.** Lead with the text of the fee order. Substituting a different base would rewrite the order rather than apply it. Movant bears the burden of establishing entitlement to its fee. *Hensley v. Eckerhart*, 461 U.S. 424, 437 (1983). If the court believes the base needs fact-finding, 8th Cir. R. 47C(b) allows remand to the district court for that purpose.

**Resolve two points before the brief accepts any number.**

1. **Repeated invoice numbers.** As instructed, I counted each ledger entry as a separate claim. However, 25 invoice numbers account for 54 of the 166 entries, and the repeats show identical issue and payment dates, face amounts and cash with different line amounts. Counting each number once would reduce the cash to $1,050,875.32 and the fee to $84,070.03, which is $20,668.64 less. Confirm what supports separate treatment before we accept $104,738.67.
2. **Cash mismatch.** The cash flow statement shows year-end cash of $2,057,543.51 (`6c3f2eb8_EX_01_record.pdf`, page:1), but the balance sheet shows total current assets of only $1,139,068.06 on the same date (`EX_01_record.pdf`, page:1). Get the fund's explanation before we rely on either statement, because movant will receive both.

The fee order and the motion are not among the six exhibits. I took their terms from your instructions.

## Production

Federal common law governs privilege in this federal-question case. Fed. R. Evid. 501; *In re Bieter Co.*, 16 F.3d 929, 935 (8th Cir. 1994).

**Covering request: privileged, so withhold it.** It is a confidential client communication seeking legal advice. Sending it to both trial and appellate co-counsel does not waive the privilege, because both represent the fund. It falls outside the demand, so no log entry is due now. If the demand is read more broadly, log it under Fed. R. Civ. P. 26(b)(5)(A). I worked from a description only, so review the document before we assert the privilege.

**Attachments: none is privileged.** All six files are preexisting business records, and sending them to counsel did not make them privileged. *Fisher v. United States*, 425 U.S. 391, 403–04 (1976); *Upjohn Co. v. United States*, 449 U.S. 383, 395–96 (1981); *Simon v. G.D. Searle & Co.*, 816 F.2d 397, 403–04 (8th Cir. 1987).

**Scope.** The demand covers the entire receivables ledger, not only its 2022 entries, and the annual financial statements for 2022.

| File | Record | Privileged | Decision |
| --- | --- | --- | --- |
| `EX_01_structured.csv` | Receivables ledger, all years | No | Produce in full |
| `EX_01_record.pdf` | Balance sheet as of December 31, 2022 | No | Produce in full |
| `2d740238_EX_01_record.pdf` | Profit and loss, 2022 | No | Produce in full |
| `6c3f2eb8_EX_01_record.pdf` | Statement of cash flows, 2022 | No | Produce in full |
| `EX_02_record.pdf` | Balance sheet as of December 31, 2023 | No | Hold back: outside the demand |
| `cd38d767_EX_02_record.pdf` | Profit and loss, 2023 | No | Hold back: outside the demand |

The first four files are tagged RESPONSIVE in group FUND with no objection codes. The two 2023 statements are untagged because they are out of scope, not because they are privileged. Nothing has been sent.

Produce the four files as ordinary business records, without the covering request or anything showing they went to counsel. In our copy of the ledger, the InvoiceID field is masked in all 1,200 entries and 16 invoice numbers are masked. If the fund's original is not masked, explain the masking or produce the original.
