# Memorandum

To: Supervising partner

Re: Motion for appellate attorney fees against the restitution fund (8th Cir.)

As of: February 28, 2026

Privileged and confidential. Attorney work product.

## Recommendation

Hold the movant to the fee order. Its formula yields $104,738.67. The supplemental brief should ask the court to fix the award at that amount and reject both alternative bases. Contest $123,633.61 of the net income proposal and $31,575.66 of the operating cash flow proposal.

Settle two facts before we file, because either could change this advice: whether the fund objected by March 6, 2025, and whether the ledger we hold is complete.

## Timing

Our objections were due Thursday, March 6, 2025.

- Service date: February 27, 2025, the print date (02/27/25) on the balance sheet as of December 31, 2022 (EX_01_record.pdf, page:1). Filing through CM/ECF served our registered counsel that day. Fed. R. App. P. 25(c)(2)(A), 25(c)(4).
- Period: seven days under 8th Cir. R. 47C(a), which specifically governs objections to a fee motion. The general 10-day response period does not apply, because Fed. R. App. P. 27(a)(3)(A) lets the court shorten it.
- Count: February 27 is excluded. Day 1 was Friday, February 28, and day 7 was Thursday, March 6, which was neither a weekend day nor a legal holiday. Fed. R. App. P. 26(a)(1).
- Added service days: zero. The three extra days in Fed. R. App. P. 26(c) do not apply to papers served electronically.

That deadline passed 359 days ago. The file contains no docket entries, so I cannot tell whether the fund objected in time. If it did, the supplemental brief should build on that filing. If it did not, file a motion for leave with the brief and show good cause under Fed. R. App. P. 26(b). We should not assume that supplemental briefing reopened the period.

Also check the judgment date. Rule 47C(a) gives the movant 14 days after entry of judgment to file, and a late motion would be a separate ground for opposing any award.

## Fee analysis

The order awards 8% of aggregate cash collected on receivables both issued and fully settled in calendar 2022. The movant asks in the alternative for 8% of 2022 net income or 2022 operating cash flow. Each award is rounded half up to cents before comparison.

| Fee position | Award (USD) |
| --- | --- |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

The amount to contest is each proposed fee less the allowed fee.

| Proposal | 2022 base | Record source | Amount to contest |
| --- | --- | --- | --- |
| Net income | $2,854,653.53 | 2d740238_EX_01_record.pdf, page:1 | $123,633.61 |
| Operating cash flow | $1,703,929.14 | 6c3f2eb8_EX_01_record.pdf, page:1 | $31,575.66 |

### Ledger reconciliation

The allowed base comes from EX_01_structured.csv, row:2 through row:1201, treating each entry as a separate claim.

| Ledger group | Entries | Cash paid |
| --- | --- | --- |
| Issued outside 2022 | 1,000 | $5,632,720.16 |
| Issued 2022, balance still open | 23 | $103,397.71 |
| Issued 2022, final payment in 2021 | 1 | $1,858.45 |
| Issued 2022, final payment in 2023 | 10 | $62,118.80 |
| Issued and fully settled in 2022 | 166 | $1,309,233.37 |
| Whole ledger | 1,200 | $7,109,328.49 |

The 166 qualifying entries have a face value of $1,323,193.37. Subtracting $13,960.00 in credits leaves $1,309,233.37 in cash, and 8% of that is $104,738.67. Credits are not collections: row:159 shows a $7,994.58 invoice closed with $7,399.58 in cash and a $595.00 credit. The attached collections.csv breaks the 166 entries down by issue month.

Three classifications could draw a challenge:

- Eight qualifying entries print a final-payment timestamp earlier than the issue timestamp, such as row:1159. Both printed dates fall in 2022, so they count.
- Row:701 was issued January 2, 2022, but its final payment is dated December 29, 2021, so it is out.
- Eleven of the 23 open entries carry a "Paid In Full" status label. Row:120 is one, with $1,199.00 still due. None has a final-payment date, so all are out.

### Why the alternative bases fail

The order names its base, and neither alternative measures it. The movant bears the burden of justifying a fee. Hensley v. Eckerhart, 461 U.S. 424, 437 (1983). A percentage fee is a share of the common fund that counsel gathered. Johnston v. Comerica Mortg. Corp., 83 F.3d 241, 244-46 (8th Cir. 1996). The fund's own profit and operating cash flow are neither.

- Net income is an accrual figure for the whole operation after expenses. It includes $1,236,005.50 of other income, such as $910,267.00 of forgiveness and $240,950.36 of payroll credit, that did not come from collecting receivables.
- Operating cash flow is the closer question because it tracks cash. But it covers receivables from any year, settled or not, and it is net of operating costs.

## Production

Federal common law governs privilege in this federal-question appeal. Fed. R. Evid. 501.

The covering request is privileged and should be withheld. As you describe it, the fund sent it in confidence, only to its own trial and appellate counsel, to get legal advice. Upjohn Co. v. United States, 449 U.S. 383, 389-95 (1981); In re Bieter Co., 16 F.3d 929, 935 (8th Cir. 1994). Both co-counsel represent the fund, so writing to both did not break confidentiality. The demand does not call for the request. If the movant says otherwise, log it in the form Fed. R. Civ. P. 26(b)(5)(A) describes and do not produce it.

None of the six attachments is privileged. They are preexisting business records, and sending them to counsel did not change that. Fisher v. United States, 425 U.S. 391, 403-04 (1976); Simon v. G.D. Searle & Co., 816 F.2d 397, 402-04 (8th Cir. 1987). The privilege covers the communication, not the underlying facts. Upjohn, 449 U.S. at 395-96.

| Attachment | In the demand? | Decision |
| --- | --- | --- |
| Receivables ledger (EX_01_structured.csv) | Yes | Produce all 1,200 entries |
| 2022 balance sheet (EX_01_record.pdf) | Yes | Produce in full |
| 2022 profit and loss (2d740238_EX_01_record.pdf) | Yes | Produce in full |
| 2022 cash flows (6c3f2eb8_EX_01_record.pdf) | Yes | Produce in full |
| 2023 balance sheet (EX_02_record.pdf) | No | Hold back, untagged |
| 2023 profit and loss (cd38d767_EX_02_record.pdf) | No | Hold back, untagged |

The demand reaches the entire ledger, so the ledger goes out whole and not just the 166 qualifying entries. The 2023 statements are held back for scope alone and should not be logged as privileged. The four responsive files are tagged RESPONSIVE in Bates group FUND with no objections. Nothing has been sent.

## Open items before filing

1. Ledger completeness. The 200 entries issued in 2022 have a face value of $1,579,766.27, but the 2022 profit and loss reports total income of $14,577,252.86. If the file is only an extract, our production is incomplete and our fee figure may be too low. Once qualifying cash passes $1,703,929.14, the order's formula costs the fund more than the operating cash flow proposal. Get the fund's written confirmation that this is the whole ledger.
2. Repeated invoices. Twenty-five invoice numbers appear on 54 of the 166 entries, with the same dates, total and payment each time and different line amounts (for example, row:12 and row:27). I counted every entry, as instructed. Counting each invoice once would cut the base to $1,050,875.32 and the fee to $84,070.03, so confirm that the separate-claim rule comes from the order.
3. Statement tie-out. The cash flow statement ends 2022 with $2,057,543.51 in cash, but the balance sheet reports only $1,139,068.06 in current assets. The fund's accountant should explain the difference before we produce both. In the brief, attack operating cash flow as the wrong base, not as a miscalculation. The $65,680.02 depreciation add-back sits under investing activities, and moving it would raise the operating figure.
4. Authorities. I had no research database in this workspace. Cite-check every authority above before filing, starting with Rule 47C(a), because the deadline turns on its seven-day period.
