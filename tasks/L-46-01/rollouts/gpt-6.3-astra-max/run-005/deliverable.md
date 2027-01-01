# Judgment payoffs and benefits records

**For Entity-03A3, LLC and its New York licensed benefits producer**  
**As of the close of 2026-02-20 • Internal review**

## New Jersey payoff

Treasury should remit **$273,753.68** for credit on 2026-02-20. Identify each judgment separately and obtain a satisfaction for each. If payment posts later, update the interest through that date. Exclude both rejected drafts and the benefits corrections from this payment.

Principal $271566.77  
Interest $2186.91  
Payoff $273753.68

| Account | Principal (USD) | Annual rate | Interest (USD) | Remit (USD) |
|---|---:|---:|---:|---:|
| SEV | 1,955.00 | 4.5% | 11.09 | 1,966.09 |
| FUND | 9,203.67 | 4.5% | 52.20 | 9,255.87 |
| HOURS | 2,554.99 | 4.5% | 14.49 | 2,569.48 |
| COMM | 1,249.81 | 4.5% | 7.09 | 1,256.90 |
| ANNUAL | 256,603.30 | 6.5% | 2,102.04 | 258,705.34 |

N.J. Ct. R. 4:42-11(a)(ii)–(iii) imposes simple interest at the applicable calendar-year rate. Test each judgment at entry against the $20,000 Special Civil Part limit in R. 6:1-2(a)(1). Above it, two additional percentage points apply to the entire judgment. Only ANNUAL exceeds the limit. [New Jersey Supreme Court order, effective 2022-07-01](https://www.njcourts.gov/sites/default/files/notices/2022/05/n220511d.pdf#page=5) and [2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1).

All five judgments remain unpaid with no special terms, stays, costs or credits. Treasury’s Actual/365 convention excludes entry on 2026-01-05 and includes the closing date, giving 46 days. Multiply each principal rounded to cents by its annual rate and 46/365. Round interest once per judgment, half up to cents, then sum the rounded lines in nj_payoff.csv.

### Finance reserve comparison

Each rejected draft assumes one replacement judgment entered on 2025-10-17. Apply 75 days from 2025-10-18 through 2025-12-31 and 51 days from 2026-01-01 through 2026-02-20. Compute interest as principal × (75 × 2025 rate + 51 × 2026 rate) ÷ 365 using decimal rates. Round once after both periods. [2025 rate notice](https://www.njcourts.gov/sites/default/files/notices/2024/08/n240820a.pdf?cb=dcb9a7af#page=1) and [2026 rate notice](https://www.njcourts.gov/sites/default/files/notices/2025/07/n250721b.pdf#page=1).

| Draft only | Principal (USD) | 2025 | 2026 | Interest (USD) | Payoff (USD) | Below live payoff (USD) |
|---|---:|---:|---:|---:|---:|---:|
| BASE | 18,152.27 | 5.5% | 4.5% | 319.28 | 18,471.55 | 255,282.13 |
| RIDER | 22,221.04 | 7.5% | 6.5% | 544.26 | 22,765.30 | 250,988.38 |

**BASE** starts at $271,566.77. Deduct Party-45DA’s $254,861.08 COMP and Party-3EFE’s $707.21 first-half commission as paid before entry. Customer-2983 was the sole repeat among 24 lines for 23 customers. Retain $120.69 on $4,023 and remove $89.91 on $2,997, leaving $4,213.76 of saved commissions. Both manager awards stand. Add $2,243.70 to restore all nonvoid Code 31 deductions.

**RIDER** adds $4,068.77 independently of Code 31. Cap each person’s booked installments at that person’s Total Due before adding the six reimbursements. The cap excludes one excess cent and leaves both shortfalls as booked. Crossing $20,000 raises the rate on the entire replacement judgment in both years. RIDER therefore costs $4,293.75 more than BASE, including $224.98 more interest.

## Payroll audit

**File 201 (SEV).** The March 2024 QuickCalc shows $1,955.00 gross severance. The $1,608.25 net reflects deductions that do not reduce the award (EX_07, p. 1).

**FUND.** The January 2024 lines support the full $4,303.67 saved-file commission (EX_08, Sheet1, rows 3–41).

| Saved files | Lines | Customer value (USD) | Commission (USD) |
|---|---:|---:|---:|
| Paid | 8 | 58,539.00 | 1,756.17 |
| OTT | 11 | 2,200.00 | 2,200.00 |
| EFT | 5 | 3,475.00 | 347.50 |
| Total | 24 | 64,214.00 | 4,303.67 |

D29 repeats the $58,539 paid subtotal. The eleven OTT lines total $2,200. D41 reports $120,553, overstating customer value by **$56,339.00** before any cap. F41 agrees with the commission detail. The manager’s final awards of $2,600 and $2,300 already include the $600 and $300 spiffs. The second annotation, 124% of $2,000, would give $2,480. The judgment uses the stated final totals, so FUND equals $4,303.67 + $4,900 = $9,203.67 (EX_04, p. 1).

**HOURS.** ID-D82985’s 11 daily entries total 93.7501 hours. Column E includes overtime. The booked split yields ($55,000 ÷ 2,080) × (88 ordinary + 1.5 × 5.7501 overtime) = $2,554.99 after rounding. The court adopted the salary benchmark and supplied the premium despite the agreement’s exemption language (EX_09, Approved Hours, rows 2–13, and EX_06, ¶8).

**COMM.** Party-3EFE’s January 2025 halves of $48,573.64 and $18,086.58 total $66,660.22, **$60.00 above** the $66,600.22 summary. Apply the September 2024 scale of 3% at this volume after one $25,000 monthly exclusion. With zero chargebacks, $41,660.22 × 3% yields $1,249.8066, rounded to $1,249.81. This equals $707.21 plus the $542.60 true-up. September’s $2,029.06 included $1,955 regular pay and $74.06 commission. COMM excludes regular pay (EX_01, tables 1, 5, 7–8, and EX_05, tables 2–6).

**ANNUAL.** The Detail4 caption names Party-0C5A. The underlying 2023 row identifies Party-45DA and shows $254,861.08 COMP plus $1,742.2233 benefits, totaling $256,603.3033. The 2023 column on Sheet7 (2) confirms that amount. Round once to $256,603.30 (EX_02, Detail4 rows 1–3 and Sheet7 (2) rows 14–15).

### Benefits outside the judgments

**Code 31.** Matching DED CD 31 across all 360 data rows in EX_03, rows 2–361, yielded 14 nonvoid transactions (N) totaling $2,243.70 and 0 void transactions totaling $0.00.

**Catchup.** The calculation uses only dated Catchup installments in EX_10, Sheet1, rows 1–30. It excludes regular deductions and undated totals. Each adjustment equals Total Due less booked installments. Apply it to the last positive installment as shown.

| Enrollee | Total Due | Booked | Adjustment | RIDER | Revised installment |
|---|---:|---:|---:|---:|---|
| Person-2C90 | 794.61 | 794.62 | −0.01 | 794.61 | 2024-02-29 at 397.30 |
| Person-FCE7 | 520.18 | 520.18 | 0.00 | 520.18 | Unchanged |
| Person-6D71 | 226.27 | 226.26 | +0.01 | 226.26 | 2024-04-30 at 37.72 |
| Party-5608 | 627.64 | 627.64 | 0.00 | 627.64 | Unchanged |
| Person-2D13 | 958.08 | 958.08 | 0.00 | 958.08 | Unchanged |
| Party-561E62BE | 942.03 | 942.00 | +0.03 | 942.00 | 2024-03-31 at 235.53 |
| Total | 4,068.81 | 4,068.78 | +0.03 | 4,068.77 | |

Keep the original schedule intact and record corrections separately. Verify actual withholdings and deduction authority. If payroll followed the schedule, collect $0.01 from Person-6D71 and $0.03 from Party-561E62BE, and refund $0.01 to Person-2C90. Do not net across individuals.

## New York retention

**Keep all 15 copies.** New York Insurance Regulation 194 applies to the licensed producer’s direct sales under 11 NYCRR §§ 30.3 and 30.5(c). Under 11 NYCRR § 30.4, the producer must keep each written compensation disclosure for **at least three years from delivery** because there is no written agreement for the insurer to retain copies. Each request came on the preceding business day, less than 30 days before renewal. Section 30.5(e) therefore required the § 30.3(b) details in a prominent writing within five business days. Delivery on renewal met that deadline. [NY DFS guidance](https://www.dfs.ny.gov/apps_and_licensing/insurance_companies/faqs/regulation_194), [§ 30.4](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.4) and [§ 30.5(e)](https://www.law.cornell.edu/regulations/new-york/11-NYCRR-30.5).

The insurance minimum still runs for **12** deliveries, comprising R-2024 through R-2026, all six enrollment disclosures and all three corrections. It has expired for **3** deliveries, R-2021 through R-2023. The schedule in ny_retention.csv uses the client’s delivery history and EX_10. It gives each original and correction its own calendar anniversary, even for same-day deliveries, without shifting to a workday. For each mismatch, the correction date is the first of the month after the last positive booked installment.

| Corrected copy | Last positive installment | Delivered | Minimum ends |
|---|---|---|---|
| C-Person-2C90 | 2024-02-29 | 2024-03-01 | 2027-03-01 |
| C-Party-561E62BE | 2024-03-31 | 2024-04-01 | 2027-04-01 |
| C-Person-6D71 | 2024-04-30 | 2024-05-01 | 2027-05-01 |

The enrollment archive’s last minimum ends **2027-05-01**. Separately filed R-2026 reaches its anniversary on 2029-01-01. Neither date authorizes destruction during the hold.

## Preservation

Both clients received notice on **2025-04-14**. The threatened litigation and specific demand made the relevance of these materials and the prejudice from their loss foreseeable. Preserve existing and later responsive records until counsel releases the hold. [ManorCare Health Services v. Osmose Wood Preserving, 336 N.J. Super. 218, 226 (App. Div. 2001)](https://law.justia.com/cases/new-jersey/appellate-division-published/2001/a0327-99-opn.html).

At notice, all nine archive copies and R-2023 through R-2025 were within the minimum. R-2021 and R-2022 had already expired but remained on hand. R-2023 expired during the hold. R-2026 entered the hold upon delivery. Collect the full disclosure series from the producer for production under the protective order. Preserve the related requests and delivery proofs. The ten exhibits do not include the individual disclosure copies.

The workspace contains separate hold drafts for PAYROLL covering pay, timekeeping and benefits systems, and PRODUCER covering agency records and both disclosure archives. Suspend deletion and preserve native files, versions, correspondence and metadata. Produce all ten exhibits under the protective order. I tagged all ten RESPONSIVE with no objections, eight in PAY and EX_03 and EX_10 in BENEFITS.

EX_04_record.pdf alone bears email transmission headers. The Fulfillment Manager reports routine awards. The confidentiality footer establishes neither confidential legal advice nor preparation for litigation. No exhibit shows a basis for withholding under N.J.R.E. 504 or N.J. Ct. R. 4:10-2(c). [N.J.S.A. 2A:84A-20](https://law.justia.com/codes/new-jersey/title-2a/section-2a-84a-20/) and [Paladino v. Auletto Enterprises, 459 N.J. Super. 365 (App. Div. 2019)](https://law.justia.com/cases/new-jersey/appellate-division-published/2019/a0232-18.html).

The sole log entry records PRODUCE with basis NONE. The tracker records funding_release as PRODUCE, disclosure_minimum as MIXED and catchup_repair as MIXED. These are internal decisions. No payment, notice or production was sent.