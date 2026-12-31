# Memorandum: appellate attorney fees sought from the restitution fund

**Privileged and confidential: attorney work product**

**To:** Supervising partner

**As of:** February 28, 2026

**Re:** Supplemental briefing, U.S. Court of Appeals for the Eighth Circuit

**Recommendation.** Hold the movant to the fee order's own formula, which yields **$104,738.67**, and oppose everything above it. Contest **$123,633.61** of the net income proposal and **$31,575.66** of the operating cash flow proposal. The proposals are alternatives, so do not add those amounts together. Our objections were due **March 6, 2025**.

**What I could not verify.** The workspace docket is empty, so I do not know whether our objections were filed. The fee order and the motion are not in the file either; I took their terms from your instructions. I had no legal research database, so every authority below needs a cite-check before filing, starting with 8th Cir. R. 47C(a), which sets the deadline. Three points about the client's records also need confirming; they are at the end of the fee analysis.

## Timing

Objections were due **Thursday, March 6, 2025**, 7 days after service, with no days added for the method of service.

- **Service.** The 2022 year-end balance sheet carries the print date 02/27/25 (EX_01_record.pdf, page:1). On your instructions, the motion was filed and served on our registered counsel through CM/ECF that day, February 27, 2025. Service through the court's system is complete on filing. Fed. R. App. P. 25(c)(2), (c)(4).
- **Period.** Objections to a fee motion are due within 7 days after service unless the court extends the time. 8th Cir. R. 47C(a). That specific rule controls over the general 10-day period for motion responses, which itself lets the court shorten the time. Fed. R. App. P. 27(a)(3)(A).
- **Count.** The day of service is excluded and every later day counts. Day 7 was a Thursday and not a legal holiday, so the period did not roll forward. Fed. R. App. P. 26(a)(1).
- **No added days.** The 3-day extension in Fed. R. App. P. 26(c) does not apply to electronic service.

That was nearly a year ago, so check the docket now. If objections were filed by March 6, 2025, the supplemental brief can build on them. If not, file a motion with the brief asking to object out of time for good cause. Fed. R. App. P. 26(b). A supplemental briefing order does not reopen the deadline unless it says so. Objections filed from March 7 through March 10, 2025 in reliance on the general 10-day period would also be late.

Check the movant's timing as well. Rule 47C(a) requires the fee motion within 14 days after entry of judgment, so a February 27, 2025 motion was timely only if judgment was entered on or after February 13, 2025. The file does not show the judgment date.

## Fee analysis

The order awards 8% of cash collected on receivables both issued and fully settled in calendar 2022. The movant's alternatives keep the percentage and swap in a larger base. Each award is rounded half up to the cent before comparison.

| Position | Award |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

- **Allowed fee.** 8% of $1,309,233.37. Of the ledger's 1,200 entries (EX_01_structured.csv), 166 qualify. Their face value is $1,323,193.37, settled by $1,309,233.37 in cash and $13,960.00 in credits. Credits are not cash collected, so they stay out of the base. For example, row:1136 shows a $4,071.26 receivable settled with $3,883.92 in cash and a $187.34 credit.
- **Net income.** 8% of $2,854,653.53 (2d740238_EX_01_record.pdf, page:1). The excess to contest is $228,372.28 − $104,738.67 = **$123,633.61**.
- **Operating cash flow.** 8% of $1,703,929.14 (6c3f2eb8_EX_01_record.pdf, page:1). The excess to contest is $136,314.33 − $104,738.67 = **$31,575.66**.

**Ledger reconciliation.** I applied the printed dates as recorded. Eight qualifying entries show a payment timestamp before the issue timestamp, such as row:1070 (issued April 3, paid April 1, 2022). They count because both dates fall in 2022. These entries do not qualify:

- 1 issued in 2022 but paid on December 29, 2021, with $1,858.45 in cash (row:701).
- 3 issued in 2021 and paid in 2022, with $36,876.86 in cash (row:208, row:995 and row:1091).
- 10 issued in 2022 and paid in 2023, with $62,118.80 in cash.
- 23 issued in 2022 with no final-payment date, with $103,397.71 in partial payments.

The attached collections.csv breaks the 166 entries down by issue month.

**Argument.**

1. The order's terms control. A court order whose plain terms apply is given effect as written. Travelers Indem. Co. v. Bailey, 557 U.S. 137, 150–51 (2009). This order ties the fee to cash from a defined set of receivables, and neither alternative measures that.
2. The movant needs separate authority for a larger fee. Each side bears its own fees unless a statute or contract provides otherwise. Baker Botts L.L.P. v. ASARCO LLC, 576 U.S. 121, 126 (2015). A common-fund theory would not help, because a percentage fee there is a share of the fund recovered, not of the payor's earnings. Boeing Co. v. Van Gemert, 444 U.S. 472, 478 (1980); Johnston v. Comerica Mortg. Corp., 83 F.3d 241, 244–46 (8th Cir. 1996).
3. Both alternatives measure the whole business. Net income is an accrual figure that includes $910,267.00 of forgiveness income and $240,950.36 of payroll credits (2d740238_EX_01_record.pdf, page:1). Operating cash flow is not limited to 2022 receivables either.

If the court finds the order's base unclear, suggest that it remand that question under 8th Cir. R. 47C(b) instead of adopting either alternative.

**Confirm three points before filing.**

1. **Repeated invoices could lower the fee.** As instructed, I counted each ledger entry as a separate claim. But 25 invoice numbers account for 54 of the 166 entries, and the repeats show the same dates and the same amount paid against a different line item. For example, row:961, row:962 and row:972 each show $10,961.61 paid. The ledger may be listing one payment two or three times. Counting each invoice once gives 137 invoices, $1,050,875.32 in cash and a fee of $84,070.03, which is $20,668.64 less. If the order itself treats each entry as a claim, nothing changes. If that is our working assumption, preserve the lower figure before conceding the higher one.
2. **Missing entries could raise it.** The ledger looks like an extract. Its 2022-issued entries total $1,579,766.27 at face value, against $14,577,252.86 of total income on the 2022 profit and loss statement. The 2022 invoice numbers span more than 2,800 values, yet only 164 invoices appear. The movant will see this once it has both files. Get the client's written confirmation that the ledger is complete before we give the court a collections figure or serve the production.
3. **The cash flow statement does not reconcile.** It shows $2,057,543.51 in year-end cash (6c3f2eb8_EX_01_record.pdf, page:1), more than the $1,238,223.44 of total assets on the balance sheet for the same date (EX_01_record.pdf, page:1). It also does not itemize the $1,150,724.39 drop from net income to operating cash flow. That is another reason to reject operating cash flow as a base, but have the client's accountant explain the mismatch before we rely on it.

## Production

Federal common law governs privilege in this federal-question case. Fed. R. Evid. 501, 1101(c).

**Covering request: privileged.** It is a confidential request for legal advice from the client to its own lawyers. Sending it to both trial and appellate co-counsel waives nothing, because both represent the fund. Upjohn Co. v. United States, 449 U.S. 383, 389–90 (1981); In re Bieter Co., 16 F.3d 929, 935–36 (8th Cir. 1994). It is also outside the demand, so withhold it. I assessed it from your description, because it is not in the workspace.

**Attachments: none privileged.** Business records that already existed do not become privileged when the client sends them to counsel. Fisher v. United States, 425 U.S. 391, 403–04 (1976); see Simon v. G.D. Searle & Co., 816 F.2d 397, 403 (8th Cir. 1987). That is true of all six files, including the two 2023 statements.

**Scope.** The demand covers the entire receivables ledger and the annual financial statements for 2022.

| File | Record | Decision |
| --- | --- | --- |
| EX_01_structured.csv | Receivables ledger, all years | Produce in full |
| EX_01_record.pdf | Balance sheet, December 31, 2022 | Produce in full |
| 2d740238_EX_01_record.pdf | Profit and loss, 2022 | Produce in full |
| 6c3f2eb8_EX_01_record.pdf | Cash flows, 2022 | Produce in full |
| EX_02_record.pdf | Balance sheet, December 31, 2023 | Outside the demand, not tagged |
| cd38d767_EX_02_record.pdf | Profit and loss, 2023 | Outside the demand, not tagged |

I tagged the four responsive files RESPONSIVE in group FUND with no objections. The 2023 statements are held back on scope alone, so do not claim privilege over them. Produce the files without the covering request.

The ledger reached us with some identifiers already replaced by placeholders. I made no redactions. Ask the client for an explanation, because the demand covers the entire ledger. Nothing has been sent.