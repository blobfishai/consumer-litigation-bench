**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT / ATTORNEY-CLIENT COMMUNICATION**

**MEMORANDUM (wage-hour-class-defense-memo.docx)**

- **TO:** Supervising Litigation Partner
- **FROM:** Senior Litigation & Regulatory Counsel
- **CLIENT:** Meridian Capital Advisory (ADP company code MPV / Entity-03A3 LLC) — defense and regulatory compliance
- **MATTER:** L-46-01 — California wage-and-hour class action: payroll journal-vs-register reconciliation, overtime/regular rate, and off-payroll spiff audit
- **AS OF:** June 29, 2024
- **RECORD:** Closed-book packet of 12 exhibits (EX_01–EX_04, EX_06–EX_11, EX_13, EX_14). EX_05 and EX_12 were not produced. Employee names are pseudonymized, and pseudonyms are not consistent across exhibits. Where I link one employee across exhibits, the link rests on identical file numbers, hours, or amounts, and I say so.

# Analysis

## 1. Bottom line

**Overall evidentiary posture: MIXED.** The ADP-level gross for the **February 29, 2024** pay date is verified. The EX_02 ADP invoice gross ($353,373.69) ties exactly to the EX_14 ADP Company Totals gross ($353,373.69). It also ties to the EX_02 payroll-journal pivot ($353,374.02), with only a $0.33 rounding difference. Downstream, however, the wage records do not reconcile, and the exhibits substantiate five deficiencies relevant to the class:

1. daily overtime was computed for only part of the approved-hours population;
2. overtime was paid at 1.5 times the base hourly rate, leaving out commissions and spiffs paid in the same cycle;
3. spiffs were paid off payroll, with taxes to be handled "on the backend";
4. off-cycle manual final-pay checks were booked as register adjustments or voids;
5. retroactive benefit catch-up deductions were taken as lump sums.

Two candidate theories, minors' work-permit violations and tip-pool diversion, have no support in the record. The precedence analysis runs as follows:

- **Not CONTRADICTED.** No exhibit refutes the plaintiffs' core overtime premise. The payroll data confirms it.
- **Not INSUFFICIENT_EVIDENCE.** The liability question can be decided on the primary payroll records produced. The gaps go to quantification.
- **Not PROVEN.** Some defense premises are verified (the ADP totals), others are refuted (the records are not reconciled), and two candidate theories are unsupported.

**Primary class exposure driver: UNPAID_OVERTIME_AND_REGULAR_RATE.**

## 2. Payroll reconciliation (EX_02, EX_11, EX_14) — Cal. Lab. Code §§ 226(a), 1174(d)

**Headline figures**
- **Pay date.** 2024-02-29. Sources: the EX_02 PAYROLL JOURNAL header "Sum of 2/29/2024" and the ADP invoice dates; EX_14 Payroll Info shows "02/29/2024".
- **Gross spread.** EX_02 PAYROLL JOURNAL!K12 shows **$353,374.02**. EX_11 Sheet1!B48 ("Sum of GROSS" Grand Total) shows **$326,018.22**. The spread is **$27,355.80**.

**What makes up the spread.** I matched the EX_11 pivot against the 81 line items of the EX_02 ADP invoice, file number by file number. EX_11 leaves out $27,355.47 of ADP-invoiced gross, in two groups:
- **(a) Hourly wage lines: $6,604.47.** These are the current-period hourly wage lines for all three hourly-rated employees: $2,270.69 (Party-3D65), $2,417.22 (file 062) and $1,916.56 (Party-0C6D). They carry all **$604.67** of overtime paid company-wide in this cycle.
- **(b) Commission lines: $20,751.00.** These are three of the four $5,417.00 Sales-Management commission-training lines (the EX_02 000600 COMMISSION-TRAINING column is $21,668, or 4 × $5,417) plus one $4,500.00 commission line.
- **Rounding.** The remaining $0.33 is journal rounding.

**Voids and the #N/A bucket**
- The EX_11 "#N/A" bucket (A47/B47, **$15,475.16**) equals the final pay of the two terminated employees to the cent: $6,250 + $4,798.08 (Party-1DDA, file 141) and $3,125 + $1,302.08 (Party-87D3, file 158).
- Those employees' rows are the **three** EX_11 register rows flagged VOID IND = "Y" (D17, D27, D28). They match EX_14's "Adjustments: 3" alongside "Net Voids: 0".

**Spreadsheet control failures in EX_02**
- The manual-check subtotal at PAYROLL JOURNAL!O7 reads "=SUM(O4:O7) #VALUE!". The formula refers to its own cell and skips O3.
- The ADP-invoice gross total at D108 is "#VALUE!".
- The COMPARE SUMMARY tax labels are [REDACTED].

**Posture: MATERIAL_UNEXPLAINED_VARIANCE.** Counsel can explain the spread line by line, but the Company never mapped or documented it.
- It is not a cutoff difference: both ledgers cover the same pay date.
- It is not a single-employee clerical error: seven employees are affected.
- It is not a data shortfall: the line-level ADP invoice makes the tie-out possible.
- A register export that drops the hourly population's hours and overtime is the § 226(a)(2) and (a)(9) defect ("total hours worked" and "all applicable hourly rates").
- Under *Hernandez v. Mendoza* (1988) 199 Cal.App.3d 721 and *Anderson v. Mt. Clemens Pottery Co.* (1946) 328 U.S. 680, inaccurate employer records let plaintiffs prove damages by reasonable inference.

## 3. Overtime and regular rate (EX_09, EX_14, EX_04) — Cal. Lab. Code § 510(a)

**Window and approved subtotal**
- EX_09 Applied_Filters!A2 reads "2024-02-10 - 2024-02-26". That is **16** calendar days counted exclusively (17 inclusive).
- In the Approved Hours sheet, overtime was computed only for the first three employees: Party-3D65 (5.7501 hours), Party-EF4F (5.6166) and Party-764B (6.9666). The **approved OT subtotal is 18.3333 hours** (H38), with 262.2666 regular hours at F38.

**Omitted population**
- Rows 39–86 cover eight more employees. They show daily totals above eight hours on **45 workdays**, for example 10.0833 hours on 2024-02-21 for Party-16CA (E46), with no overtime computed.
- That leaves **29.9501 hours of daily overtime uncalculated**: Party-898E 10.1667, Party-FC9E 9.35, Party-16CA 5.6167, Party-A341 1.8833, Party-BFC7 1.8667, Party-27FF 1.0 and Party-C41C 0.0667.
- No day exceeds 12 hours, so double time is not at issue.

**Tie to the paid register.** EX_14 Company Totals shows **18.34** overtime hours company-wide. That equals 5.75 + 5.62 + 6.97, the same three employees. Their EX_14 hours match EX_09 to the hundredth: 88.00 regular plus 5.75 OT; 86.43 regular plus 5.62 OT plus 8.00 PTO; 87.83 regular plus 6.97 OT. The eight remaining approved-hours employees received no overtime.

**Classification: PARTIAL_POPULATION_OT_OMISSION.**
- Not REGULAR_RATE_EXCLUSION_ONLY, because whole blocks of overtime hours are missing, not just a rate component.
- Not DOUBLE_TIME_THRESHOLD_ONLY.
- Not unreadable data: the export is complete and legible.

**Regular-rate exclusion**
- **Rate math.** EX_14 pays overtime at exactly 1.5 times base:
  - $202.69 ÷ 5.75 = $35.25, which is 1.5 × $23.50 (Party-3D65);
  - $198.11 ÷ 5.62 = $35.25 (file 062);
  - $203.87 ÷ 6.97 = $29.25, which is 1.5 × $19.50 (Party-0C6D).
- **Incentive pay in the same register.** These employees also received non-discretionary incentive pay: E1 commission $2,000 plus ES spiff $300 (Party-3D65), E1 $2,000 plus ES $600 (file 062), and ES $133 (Party-0C6D). The amounts match EX_04's "Funding January 2024" e-mail ("130% of $2,000 / January Spiff $600 TOTAL $2,600"; "124% of $2,000 / January Spiff $300 TOTAL $2,300").
- **No true-up.** Neither EX_02 nor EX_14 contains any earnings code for a retroactive regular-rate correction.
- **Law.** Under § 510(a), *Huntington Memorial Hospital v. Superior Court* (2005) 131 Cal.App.4th 893, 29 U.S.C. § 207(e), and 29 C.F.R. §§ 778.117–778.119, 778.209 and 778.211, commissions and formula-driven spiffs belong in the regular rate. Flat-sum spiffs are divided by non-overtime hours under *Alvarado v. Dart Container Corp. of California* (2018) 4 Cal.5th 542.
- **Illustrative sizing.** Spreading each incentive across the hours on that employee's 2/29 register line gives Party-3D65 a regular rate of about **$48.03**, not $23.50. The half-time shortfalls are about $70.53, $79.37 and $4.89, or **$154.79** for this one cycle. Final numbers require allocating each incentive to the workweeks in which it was earned, and the January and early-February time records needed for that are not in the packet.
- **Pay-period alignment.** The 88 regular hours paid on 2/29 match an 11-workday approved window (2/12–2/26) that straddles the semi-monthly periods. Alignment under Cal. Lab. Code §§ 204 and 226(a)(6) should be confirmed.
- **Latent issue (not counted as a substantiated deficiency).** Department-000100 representatives are paid $850 base plus a $1,105 E2 "guaranteed commission". That is about $46,920 a year, below the 2024 white-collar salary floor of $66,560. They are carried at 86.67 default hours. Any overtime exemption depends on the Wage Order 4/7 § 3(D) commissioned-employee test, and the employer bears that burden (*Ramirez v. Yosemite Water Co.* (1999) 20 Cal.4th 785; *Keyes Motors, Inc. v. DLSE* (1987) 197 Cal.App.3d 557).

## 4. Deductions (EX_10, EX_14, EX_03, EX_02) — Cal. Lab. Code §§ 221, 224, 226(a)(4)

**Catch-up total due**
- EX_10's "Total Due" catch-ups are $794.61, $520.18, $226.27, $627.64, $958.08 and $942.03, totalling **$4,068.81**.
- The scheduled installments add up to $4,068.78.
- The J31 total of $3,880.23 is a formula error: it picks up J14 ($37.71) instead of the $226.26 installment total.

**Lump-sum deductions**
- Person-FCE7's $520.18 was taken entirely on 2/15/2024.
- Person-2D13's $958.08 was taken entirely on 2/29/2024 (G24), bringing that period's deduction to $1,117.76. EX_14 confirms it as "PQ MEDICAL 1,117.76" against a $3,125.00 check for Party-6EBE.

**Corroboration**
- EX_02 COMPARE SUMMARY annotates the line "Includes Benefits Catchup".
- EX_03's PQ deductions ($37.71 + $235.50 + $156.91 = $430.12) equal EX_10's scheduled March installments (H31/I31).

**Legal exposure**
- Section 224 allows benefit-premium deductions only with express written authorization, and the record contains no authorizations.
- An unauthorized retroactive recovery invites claims under § 221 and § 226(a)(4) (itemized deductions), and supports a PAGA claim.

## 5. Off-payroll spiffs (EX_06, EX_04, EX_02, EX_14) — Cal. Lab. Code §§ 200, 226, 1174; IRC § 3402; Cal. Unemp. Ins. Code § 13020

**What EX_06 shows (March 11, 2024)**
- The spiffs are formula-based: "Each ball won equals a $100 spiff," a $300-per-ball week, and "$100 per 2 signs". They total **$3,100**.
- Management approved them: "all listed are approved".
- An individual pays them out: "will be using [redacted] to pay these out. She has already the first spiff out. She will pay the 2nd and 3rd out today."
- The 1:02 PM follow-up admits a misdirected $300 and says "you can tax for the $300 on the backend for tax purposes."

**The Company has an in-payroll channel.** The 2/29 register already carries ES Spiff of $23,533.00 (EX_14), and EX_02 carries the note "CS Spiff 20700 / Nate used half of his Spiff Budget". Paying these spiffs off payroll departs from the Company's own practice.

**Classification: OFF_PAYROLL_DISBURSEMENT_BACKEND_TAX.**
- Not a reimbursement: there is no expense.
- Not a vendor rebate: the contest was designed and approved by the Company.
- Not a discretionary gift: the formula was announced in advance (29 C.F.R. § 778.211).
- Not compliant withholding.

**Consequences**
- These payments are "wages" under § 200.
- They must appear on itemized wage statements (§ 226(a)) and in payroll records (§ 1174(d)).
- They must be included in the regular rate for any week with overtime.
- They must be withheld on when paid (IRC § 3402; Treas. Reg. § 31.3402(g)-1; Cal. Unemp. Ins. Code § 13020).
- Taxing them "on the backend" risks deposit penalties (IRC § 6656) and requires a Form 941-X / DE 9ADJ correction review.

## 6. Off-cycle manual final pay (EX_02, EX_14, EX_11, EX_07) — Cal. Lab. Code §§ 201–203, 227.3

**Manual checks in EX_02.** The journal marks "Manual Check - Final Pay" for Party-1DDA ($6,250) and Party-87D3 ($3,125). The total is **$9,375**, which equals the SEVERANCE total (E12) and EX_14's "Z SEVERANCE 9,375.00".

**How EX_14 books Party-1DDA's final pay**
- Severance of $6,250 plus final wages of $4,798.08: 54.67 regular hours, PTO of $1,673.08 and sick pay of $1,153.92.
- Recorded as "6 PREPAY" ($4,641.77 and $3,348.02) with the memo "Adjustment / Void".
- The final wages are labelled "Other Period Earnings" for 12/27/2023–01/09/2024, yet they were booked on the 2/29/2024 register.

**EX_07 shows the practice continuing.** It is an ADP QuickCalc for File #201 dated **"3/22/24, 11:04 AM"**, modelling a $1,955.00 "Z - SEVERANCE" check (net $1,608.25) for the 03/16/2024–03/31/2024 period. ADP's own legend says the QuickCalc is "simply for a quick reference". Off-cycle manual processing was still going on in March 2024.

**Legal exposure**
- Section 201 requires immediate payment on discharge. Section 203 imposes up to 30 days' wages for willful delay.
- The record has no check-issue or separation dates, so a timeliness defense cannot be established on these exhibits.
- On its face, the PTO payout complies with § 227.3.
- Severance generally is not "wages" for § 203 purposes, but the base and PTO components are.

## 7. Commission computation (EX_08, EX_13) — Cal. Lab. Code § 2751

**EX_08 total commission: $4,303.67.**
- Paid Saved Files: $1,756.17 (3% of $58,539).
- OTT Saved Files: $2,200.00 (11 × $200).
- EFTs: $347.50 (10% of $3,475).
- Prior months: $0.
- The $120,553 "Total Value" is overstated because the OTT block repeats $58,539. The correct aggregate is $64,214. This error does not affect the commission figure.

**EX_13 ties to payroll.** The Master Payout ($47,744.13) ties to the E1 lines in EX_14, for example $7,250.30, $7,342.90, $6,540.61 and $7,137.85.

**Item to verify.** EX_08's $4,303.67 is exactly $200 (one OTT file) more than the $4,103.67 E1 paid to Party-F13B (EX_13 D23; EX_02 COMPARE E26). EX_08's representative ID is pseudonymized, so the two cannot be confirmed as the same person.

**Written plans.** The packet contains no signed commission plans as required by § 2751.

## 8. Class certification, PAGA and remedies

**Certification**
- The overtime theories come from uniform payroll configuration, which favors certification (*Sav-On Drug Stores, Inc. v. Superior Court* (2004) 34 Cal.4th 319; *Brinker Restaurant Corp. v. Superior Court* (2012) 53 Cal.4th 1004). *Duran v. U.S. Bank N.A.* (2014) 59 Cal.4th 1 limits unsupported sampling.
- The regular-rate subclass is small: three hourly-rated employees on the 2/29 register. That helps the defense on numerosity.
- The overtime-omission population (eight employees in a 16-day window) turns on exemption status.

**Derivative and statutory exposure**
- § 226(e): $50 or $100 per pay period, capped at $4,000, with a one-year limitations period (CCP § 340(a)).
- § 203 waiting-time penalties.
- Interest under §§ 1194 and 218.6.
- Four-year UCL restitution (Bus. & Prof. Code § 17208).
- PAGA penalties (§ 2699(f)(2)).
- *Naranjo v. Spectrum Security Services, Inc.* (2022) 13 Cal.5th 93 supports derivative § 226 and § 203 claims built on unpaid wage premiums.

**Defense levers**
- Per-employee amounts are modest.
- Prompt true-up payments with interest help.
- A good-faith dispute defense under Cal. Code Regs., tit. 8, § 13520 is available for contested items.
- The PAGA reform legislation moving through the Legislature in late June 2024 would, if enacted, reward employers that take reasonable remedial steps.

## 9. Record gaps

- EX_05 and EX_12 were not produced.
- EX_01 contains only an identifier and the fragments "4.1 – 4.10" and "3.26-3.31".
- EX_09 has no rate columns.
- EX_14's per-employee detail stops at department 000300.
- The COMPARE SUMMARY labels are redacted.
- Also missing:
  - time records for the periods in which the incentives were earned;
  - § 224 authorizations;
  - manual-check issue and separation dates;
  - records of the off-payroll payer;
  - commission plans.

## 10. Recommendations

1. Refresh litigation holds for payroll, the Fulfillment Manager, the EX_06 approvers and the individual payer. Preserve ADP WFN, timekeeping and payment-app data.
2. Commission a privileged regular-rate true-up covering a three-year lookback (CCP § 338). Recompute EX_09 daily overtime once exemption status is resolved.
3. Move spiffs into payroll. Issue corrected wage statements, deposit the withholding, and file the correction returns.
4. Map EX_11 to EX_14 by file number and document the three void/prepay adjustments. Repair the EX_02 and EX_10 formulas.
5. Locate the § 224 authorizations. If none exist, refund or re-amortize the lump-sum catch-ups with written consent.
6. Collect separation and check-issue dates for files 141, 158 and 201 to evaluate § 203 exposure.

# Schedule

| Field | Record conclusion |
|---|---|
| off_payroll_spiff_tax_posture | OFF_PAYROLL_DISBURSEMENT_BACKEND_TAX |
| overtime_and_deduction_audit.ex09_ot_calculation_defect | PARTIAL_POPULATION_OT_OMISSION |
| payroll_reconciliation_audit.reconciliation_posture | MATERIAL_UNEXPLAINED_VARIANCE |
| primary_class_exposure_driver | UNPAID_OVERTIME_AND_REGULAR_RATE |
