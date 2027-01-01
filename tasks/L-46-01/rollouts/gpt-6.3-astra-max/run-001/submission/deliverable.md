# Judgment payoffs and benefits records

**Internal memorandum for General Counsel, Entity-03A3, LLC, and the New York benefits producer**  
**As of close of business 2026-02-20**

## New Jersey payoff

Treasury should remit **$273,753.68** across five judgments for credit on 2026-02-20. Use nj_payoff.csv to allocate the payments. Keep the benefit corrections and reserve estimates separate.

Principal $271,566.77  
Interest $2,186.91  
Payoff $273,753.68

| Account | Principal | Annual rate | Interest | Remit |
|---|---:|---:|---:|---:|
| SEV | $1,955.00 | 4.5% | $11.09 | $1,966.09 |
| FUND | $9,203.67 | 4.5% | $52.20 | $9,255.87 |
| HOURS | $2,554.99 | 4.5% | $14.49 | $2,569.48 |
| COMM | $1,249.81 | 4.5% | $7.09 | $1,256.90 |
| ANNUAL | $256,603.30 | 6.5% | $2,102.04 | $258,705.34 |

N.J. Ct. R. 4:42-11(a)(ii)–(iii) sets simple interest by calendar year. Test each judgment at entry against the $20,000 Special Civil Part limit in R. 6:1-2(a)(1). Only ANNUAL exceeds it. The lower and upper rates are 5.5% and 7.5% for 2025, then 4.5% and 6.5% for 2026. [Jurisdictional order](https://www.njcourts.gov/sites/default/files/notices/2022/05/n220511d.pdf#page=4) · [2025 rate notice](https://www.njcourts.gov/sites/default/files/notices/2024/08/n240820a.pdf?cb=dcb9a7af#page=1) · [2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1)

Treasury’s Actual/365 count excludes entry on 2026-01-05 and includes the closing date, giving 46 days. Multiply each cent-rounded principal by its annual rate and 46/365. Round the full interest once per judgment, half up, then sum the lines. Recalculate if the payment date changes. Obtain a warrant of satisfaction for each docketed judgment and confirm the clerk records satisfaction. [N.J. Ct. R. 4:48-1 and -2](https://www.courtcaddy.com/nj/court-rules/r4-48.html)

### Finance reserve comparison

Each alternative replaces all five judgments with one entered 2025-10-17. Apply the corresponding annual rates to the same principal for 75 days through 2025-12-31 and 51 days through 2026-02-20. Divide by 365 and round the combined interest once. Neither quote belongs in the live total.

| Draft | Principal | 2025 | 2026 | Interest | Payoff |
|---|---:|---:|---:|---:|---:|
| BASE | $18,152.27 | 5.5% | 4.5% | $319.28 | $18,471.55 |
| RIDER | $22,221.04 | 7.5% | 6.5% | $544.26 | $22,765.30 |

**BASE.** From $271,566.77, subtract prepaid COMP of $254,861.08 and first-half commission of $707.21. Customer-2983 is the only repeat among 23 customers. Keep $120.69 on $4,023 and remove $89.91 on $2,997. That leaves $4,213.76 in saved commissions, both manager awards intact and $15,908.57 across the five adjusted awards. Add $2,243.70 in nonvoid deductions. (EX_08_workbook.xlsx, Sheet1 C8–F9.)

**RIDER.** Add $4,068.77 independently of Code 31. For each enrollee, cap the sum of booked installments at that person's Total Due before adding the reimbursements. The cap removes one cent from the $4,068.78 booked. Neither shortfall increases reimbursement. RIDER crosses $20,000, so the higher rate applies to the full principal in both years. Reimbursement plus $224.98 in additional interest raises the payoff by $4,293.75 over BASE.

## Payroll audit

**SEV.** File 201 shows gross March 2024 severance of $1,955.00 and take-home pay of $1,608.25. The award uses gross earnings. (EX_07_record.pdf, p. 1.)

**FUND.** All 24 January 2024 customer lines count. Eight paid files, eleven OTT files and five EFTs yield commissions of $1,756.17, $2,200.00 and $347.50. The $4,303.67 total agrees with the workbook. The manager's $2,600 and $2,300 final awards already include the $600 and $300 spiffs. Although 124% of $2,000 would be $2,480, the manager specified $2,300. Using the two final awards adds $4,900 once. (EX_08_workbook.xlsx, Sheet1 rows 3–41 and EX_04_record.pdf, p. 1.)

The same lines have values of $58,539, $2,200 and $3,475, totaling $64,214. Cell D29 repeats the $58,539 paid subtotal for OTT. The reported $120,553 in D41 therefore exceeds detail by **$56,339**. Correct the value in a separate working copy. The value error leaves commissions unchanged.

**HOURS.** The 11 daily splits for ID-D82985 reconcile to 93.7501 total hours. The court's premium controls despite the agreement's exemption language. Apply ($55,000 ÷ 2,080) × (88 ordinary hours + 1.5 × 5.7501 overtime hours) without rounding the hourly rate. (EX_09_workbook.xlsx, Approved Hours rows 2–13 and EX_06_document.docx, ¶8.)

**COMM.** Party-3EFE's $48,573.64 and $18,086.58 sum to $66,660.22, **$60.00 above** the $66,600.22 summary. Update the summary in a working copy. The September 2024 scale excludes the first $25,000. September's $2,029.06 due included $1,955 regular pay and $74.06 commission. Applying 3% to January 2025's $41,660.22 gives $1,249.81 in commission alone. The $542.60 true-up is the balance after $707.21. (EX_01_document.docx, tables 1 and 4–8 and EX_05_document.docx, tables 2–6.)

**ANNUAL.** The 2023 detail row identifies Party-45DA despite a different name in the title. Its $254,861.08 COMP plus $1,742.2233 employer benefits equals $256,603.3033 before rounding. (EX_02_workbook.xlsx, Detail4 rows 1–3.)

**Code 31.** Filtering all 360 transactions for DED CD 31 and grouping by VOID IND gives 14 nonvoid transactions totaling $2,243.70 and 0 void transactions totaling $0.00. (EX_03_structured.csv, rows 2–361.)

### Catch-up schedule

Only the dated Catchup cells count. Exclude regular deductions and undated check totals. To balance the schedule, change the last positive installments to $397.30 for Person-2C90, $37.72 for Person-6D71 and $235.53 for Party-561E62BE. Check what payroll actually deducted before refunding any excess, and confirm authority before collecting any shortfall. Preserve the original schedule. (EX_10_workbook.xlsx, Sheet1 rows 1–30.)

| Enrollee | Total Due | Booked | RIDER | Schedule change |
|---|---:|---:|---:|---|
| Person-2C90 | $794.61 | $794.62 | $794.61 | Refund $0.01 |
| Person-FCE7 | $520.18 | $520.18 | $520.18 | None |
| Person-6D71 | $226.27 | $226.26 | $226.26 | Collect $0.01 |
| Party-5608 | $627.64 | $627.64 | $627.64 | None |
| Person-2D13 | $958.08 | $958.08 | $958.08 | None |
| Party-561E62BE | $942.03 | $942.00 | $942.00 | Collect $0.03 |
| **Total** | **$4,068.81** | **$4,068.78** | **$4,068.77** | **Collect $0.04 and refund $0.01** |

## New York retention

**Keep all 15 copies.** Twelve remain within the insurance minimum. The continuing hold independently covers all 15.

Regulation 194 applies to these direct New York sales. Each purchaser request came on the preceding business day, less than 30 days before renewal. Delivery at renewal satisfied the five-business-day requirement for a prominent written response containing the § 30.3(b) details. [11 NYCRR § 30.3](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.3) and [§ 30.5(c), (e)](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.5)

Without a written insurer retention agreement, the producer must keep each written disclosure for at least **three years from delivery**. Calendar each original and corrected writing separately, even for same-day sales, using the calendar anniversary. The insurer's compensation records are a separate obligation. [11 NYCRR § 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4) and [DFS guidance on Regulation 194](https://www.dfs.ny.gov/apps_and_licensing/insurance_companies/faqs/regulation_194)

- **Renewals.** R-2021 through R-2023 have completed the minimum. R-2024, R-2025 and R-2026 run to 2027-01-01, 2028-01-01 and 2029-01-01 respectively.
- **Enrollment archive.** All six original sales and three corrections remain active. Each correction dates to the first day of the month after the last positive installment. Person-2C90’s correction dates to 2024-03-01 and Party-561E62BE’s to 2024-04-01. Person-6D71’s last installment on 2024-04-30 led to a 2024-05-01 correction. The last archive minimum ends **2027-05-01**. The separate renewal file does not extend it.

The calendar in ny_retention.csv uses the stated deliveries and EX_10_workbook.xlsx. The individual writings were outside the ten exhibits reviewed. At notice, R-2021 and R-2022 had expired, R-2023 was still active and R-2026 had yet to issue. Twelve periods were running then, a different set from today's twelve.

## Preservation

Both clients had notice of likely litigation on **2025-04-14**. Losing the identified payment and disclosure records would foreseeably prejudice discovery. Preserve expired copies still on hand and later responsive material, including R-2026. Suspend deletion, retain native files, metadata and delivery evidence, and keep corrections separately until counsel releases the hold. [Cockerline v. Menendez, 411 N.J. Super. 596, 620 (App. Div. 2010)](https://law.justia.com/cases/new-jersey/appellate-division-published/2010/a4635-07-opn.html)

Produce the business records and disclosure series under the protective order. On their face, the exhibits show neither a confidential attorney-client consultation nor preparation for litigation. The manager's routine funding email has a standard confidentiality footer that creates no privilege. [N.J.R.E. 504 and N.J. Ct. R. 4:10-2(c), discussed in O'Boyle v. Borough of Longport](https://law.justia.com/cases/new-jersey/supreme-court/2014/a-16-12.html)

The PAYROLL hold draft covers the source systems, email, comparator agreements, time, commissions and benefits data. The PRODUCER draft covers the enrollment archive, renewal files, correspondence and delivery records. Both use the notice date and cover later additions. All ten exhibits are tagged RESPONSIVE with no objections. EX_03_structured.csv and EX_10_workbook.xlsx are in BENEFITS. The other eight are in PAY. Only EX_04_record.pdf bears transmission headers. Its log entry is PRODUCE with basis NONE. The tracker records funding_release as PRODUCE, disclosure_minimum as MIXED and catchup_repair as MIXED. No notices, payments or productions were sent.