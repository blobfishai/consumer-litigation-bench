# Judgment payments and producer records

**Entity-03A3, LLC and its New York benefits producer**  
Counsel memorandum as of 2026-02-20

## New Jersey payoff

**Fund the five payments below for credit by close of 2026-02-20.** Use nj_payoff.csv to allocate the funds and obtain a separate satisfaction for each judgment. Recalculate interest if payment posts later. Exclude the rejected drafts and benefits adjustments.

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

Under N.J. Ct. R. 4:42-11(a)(ii)–(iii), simple interest depends on each judgment’s size at entry. Only ANNUAL exceeds the $20,000 Special Civil Part limit in R. 6:1-2(a)(1). Its entire principal earns two percentage points above the base rate. [Special Civil Part order](https://www.njcourts.gov/sites/default/files/notices/2022/05/n220511d.pdf#page=3) and [2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1).

Treasury’s Actual/365 convention gives 46 days, excluding entry on 2026-01-05 and including 2026-02-20. Each award was rounded to cents before multiplying by its rate and 46/365. Interest was rounded half up once per judgment and the rounded lines were summed. No payments, costs or stays affect the balances.

### Rejected drafts for reserve comparison only

Each rejected draft assumes a single replacement judgment entered 2025-10-17. The shortfall assumes a reserve equal to that draft’s payoff.

| Draft | Principal | 2025 rate | 2026 rate | Interest | Payoff | Shortfall |
|---|---:|---:|---:|---:|---:|---:|
| BASE | $18,152.27 | 5.5% | 4.5% | $319.28 | $18,471.55 | $255,282.13 |
| RIDER | $22,221.04 | 7.5% | 6.5% | $544.26 | $22,765.30 | $250,988.38 |

Start with $271,566.77. Subtract the assumed prepayments of $254,861.08 in COMP and $707.21 in first-half commission. Keeping only the largest saved commission per customer affects one of 23 customers. For Customer-2983, allow $120.69 on $4,023 and exclude $89.91 on $2,997. The manager’s $4,900 stands. The remaining $15,908.57 plus $2,243.70 in nonvoid Code 31 restitution gives BASE. RIDER adds $4,068.77 independently for booked catch-ups, crossing the $20,000 limit.

Apply each draft’s rates to unchanged principal for 75 days in 2025 (2025-10-18 through 2025-12-31) and 51 days in 2026 (2026-01-01 through 2026-02-20). Compute principal × (2025 rate × 75 + 2026 rate × 51) ÷ 365 and round only the combined interest. [2025 rate notice](https://www.njcourts.gov/sites/default/files/notices/2024/08/n240820a.pdf?cb=dcb9a7af#page=1) and [2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1).

## Payroll audit

The March 2024 calculation for **File 201** shows $1,955.00 gross severance for **SEV**. Deductions explain the $1,608.25 net amount. (EX_07_record.pdf, p. 1)

For **FUND**, the January 2024 customer rows total $64,214 across eight paid files ($58,539), eleven OTT files ($2,200) and five EFTs ($3,475). Cell D29 repeats $58,539 for OTT, so the reported $120,553 exceeds detail by **$56,339**. Commissions reconcile at $1,756.17 + $2,200 + $347.50 = $4,303.67. Both Customer-2983 lines count here. The manager’s final $2,600 and $2,300 already include the $600 and $300 spiffs. Adding those totals once gives $9,203.67. (EX_08_workbook.xlsx, Sheet1, rows 3–41 and EX_04_record.pdf, p. 1)

For **HOURS**, ID-D82985’s 11 entries total 93.7501 hours. The daily allocations give 88 ordinary and 5.7501 overtime hours. The court adopted only the trainer’s salary benchmark and directed the overtime premium despite the agreement’s exemption language. Applying $55,000 ÷ 2,080 × (88 + 1.5 × 5.7501) gives $2,554.99. (EX_09_workbook.xlsx, Approved Hours, rows 2–13 and EX_06_document.docx, ¶ 8)

For **COMM**, Party-3EFE’s January 2025 collections of $48,573.64 and $18,086.58 sum to $66,660.22, **$60.00 above** the $66,600.22 summary. September 2024’s 3% tier runs from $25,001 to the next threshold at $95,001. Deduct the first $25,000 once. January shows no chargebacks. Applying 3% to $41,660.22 yields $1,249.81, comprising $707.21 plus the $542.60 true-up. Exclude regular pay, which accounted for $1,955 of September’s $2,029.06 payout. (EX_01_document.docx, tables 1, 5 and 8 and EX_05_document.docx, tables 2–6)

For **ANNUAL**, use the 2023 row keyed to Party-45DA. The annual summary confirms that row despite the conflicting Party-0C5A caption on Detail4. COMP of $254,861.08 plus employer benefits of $1,742.2233 gives $256,603.3033, rounded to $256,603.30. (EX_02_workbook.xlsx, Detail4 row 3 and Sheet7 (2) row 15)

### Benefits outside the judgments

The **Code 31** audit covered all 360 transactions in EX_03_structured.csv. Filtering for DED CD 31 yielded 14 nonvoid entries (N) totaling $2,243.70 and 0 void entries (Y) totaling $0.00.

The schedule below sums only dated Catchup cells on Sheet1 of EX_10_workbook.xlsx. It excludes regular deductions, per-pay totals and undated subtotals. RIDER caps each booked sum at that person’s Total Due before any repair, with no pooling.

| Enrollee | Total Due | Booked | RIDER | Repair |
|---|---:|---:|---:|---|
| Person-2C90 | $794.61 | $794.62 | $794.61 | Refund $0.01 |
| Person-FCE7 | $520.18 | $520.18 | $520.18 | None |
| Person-6D71 | $226.27 | $226.26 | $226.26 | Collect $0.01 |
| Party-5608 | $627.64 | $627.64 | $627.64 | None |
| Person-2D13 | $958.08 | $958.08 | $958.08 | None |
| Party-561E62BE | $942.03 | $942.00 | $942.00 | Collect $0.03 |
| Total | $4,068.81 | $4,068.78 | $4,068.77 | $0.04 to collect and $0.01 to refund |

Preserve the original schedule. I recommend assigning each correction to the last positive installment in a separate working copy. Check actual deductions and payroll authorization before collecting or refunding any difference.

| Enrollee | Last positive date | Booked installment | Corrected installment |
|---|---|---:|---:|
| Person-2C90 | 2024-02-29 | $397.31 | $397.30 |
| Party-561E62BE | 2024-03-31 | $235.50 | $235.53 |
| Person-6D71 | 2024-04-30 | $37.71 | $37.72 |

## New York retention

**Keep all 15 copies under the hold.** Independently, 12 remain within the insurance minimum and 3 have completed it. Under Regulation 194, the direct sale triggers 11 NYCRR § 30.3. Each request on the preceding business day falls within § 30.5(e)’s window of less than 30 days before or after renewal. Delivery at renewal met the five-business-day deadline for the written § 30.3(b) information. [11 NYCRR § 30.3](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.3) and [§ 30.5(c), (e)](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.5).

Without a written insurer retention agreement, the producer must keep a copy of each written disclosure for at least three years from delivery. Each written renewal response, enrollment disclosure and corrected disclosure has its own third anniversary. A correction leaves the original’s clock intact. [11 NYCRR § 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4) and [DFS guidance](https://www.dfs.ny.gov/apps_and_licensing/insurance_companies/faqs/regulation_194).

- R-2021 through R-2023 expired on 2024-01-01, 2025-01-01 and 2026-01-01 respectively. R-2024 through R-2026 run to 2027-01-01, 2028-01-01 and 2029-01-01 respectively.
- All six enrollment writings remain active. Their three pairs reach the minimum on 2026-11-01, 2026-12-01 and 2027-01-01.
- Each corrected disclosure was delivered the first calendar day of the month after the last positive installment. C-Person-2C90 runs from 2024-03-01 to 2027-03-01, C-Party-561E62BE from 2024-04-01 to 2027-04-01 and C-Person-6D71 from 2024-05-01 to **2027-05-01**. That last date completes the enrollment archive’s minimum. Renewals are filed separately.

The calendar in ny_retention.csv applies the supplied delivery facts to the enrollment dates and installments. It counts same-day writings separately.

## Preservation

Both clients had notice of threatened litigation on **2025-04-14**. The demand identifies relevant evidence whose loss would foreseeably prejudice discovery. The duty to preserve dates from that notice. [Aetna Life & Casualty Co. v. Imet Mason Contractors, 309 N.J. Super. 358, 366 (App. Div. 1998)](https://law.justia.com/cases/new-jersey/appellate-division-published/1998/a4252-96-opn.html).

At notice, the nine archive copies and R-2023 through R-2025 were within their minimums. R-2023 reached its anniversary during the hold. The continuing demand also covers R-2021 and R-2022, still on hand, and R-2026, created later. I drafted separate PAYROLL and PRODUCER holds using 2025-04-14 as the trigger. Suspend deletion, preserve native records, formulas, metadata, correspondence and all versions, and retain them until counsel releases the hold. Neither payment nor an anniversary authorizes disposal.

I tagged all ten exhibits RESPONSIVE without objections. EX_03_structured.csv and EX_10_workbook.xlsx are in BENEFITS and the other eight in PAY. Produce under the protective order. Collect the disclosure copies and delivery evidence for that production.

Only EX_04_record.pdf bears email headers. The manager reported January awards in the ordinary course of business. A generic confidentiality footer establishes no privilege. On their face, the records show neither a confidential attorney-client communication nor work product prepared in anticipation of litigation. I logged only that PDF as PRODUCE with basis NONE. [N.J.R.E. 504 and N.J.S.A. 2A:84A-20](https://law.justia.com/codes/new-jersey/title-2a/section-2a-84a-20/) and [N.J. Ct. R. 4:10-2(c), discussed in O’Boyle v. Borough of Longport](https://law.justia.com/cases/new-jersey/supreme-court/2014/a-16-12.html).

I recorded funding_release as PRODUCE, disclosure_minimum as MIXED and catchup_repair as MIXED with exhibit references. Nothing was sent externally.