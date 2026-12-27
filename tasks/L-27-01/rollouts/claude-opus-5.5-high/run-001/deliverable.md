**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**MEMORANDUM — solvency-ability-to-pay-memo.docx**

**To:** Supervising Partner
**From:** Restructuring & Litigation Counsel to Meridian Capital Advisory, LLC
**Date:** July 31, 2024
**Re:** Balance-sheet insolvency under 11 U.S.C. § 101(32)(A) and FTC ability-to-pay / judgment-suspension exposure — audit of the nine-exhibit record (EX_01–EX_07, EX_10, EX_11)

# Analysis

## I. Question Presented and Bottom Line

On this nine-exhibit record alone, as of July 31, 2024, can counsel conclude that Meridian is balance-sheet insolvent under § 101(32)(A) or unable to pay a federal regulatory judgment? **No. Overall status: INSUFFICIENT_EVIDENCE.**

The packet proves operational distress. It shows a July 2024 payroll-reduction program (EX_01, EX_04) and a Q1 2022 fulfillment shortfall (EX_03, EX_05). It does not contain a balance sheet, a fair-valuation asset schedule, a liability or lien schedule, bank statements, tax returns, or sworn financial and insider-transfer disclosures. As a result, neither side of the statutory equation (debts versus property at fair valuation) can be measured, and none of the inputs to an FTC ability-to-pay review is present.

Nothing in the record flatly refutes insolvency, so the status is not CONTRADICTED. Nothing establishes it, so the status is not PROVEN. Because the central question is unresolved for want of dispositive primary records, INSUFFICIENT_EVIDENCE takes precedence over MIXED.

Counsel should make no representation to the FTC or any court, whether of insolvency, inability to pay, or solvency, until the records listed in Part VI are assembled and analyzed.

## II. Governing Standards

1. **Balance-sheet test.** Section 101(32)(A) treats an entity other than a partnership or municipality as insolvent when "the sum of such entity's debts is greater than all of such entity's property, at a fair valuation," excluding fraudulently transferred and exempt property.
   - "Debt" means liability on a "claim," and a "claim" includes contingent, unliquidated, unmatured, and disputed rights to payment. 11 U.S.C. §§ 101(5), 101(12).
   - Property is valued at fair, ordinarily going-concern, value unless the business is "on its deathbed." *In re Taxman Clothing Co.*, 905 F.2d 166, 170 (7th Cir. 1990).
   - Contingent liabilities are discounted by the probability that they mature. *In re Xonics Photochemical, Inc.*, 841 F.2d 198, 200 (7th Cir. 1988). Here that includes the prospective FTC claim itself, chargeback and refund exposure, and any accrued SoFi fees.
   - The test is applied as of a specific date, here July 31, 2024.
   - Subsection (A) governs whether Meridian is an LLC (EX_07) or a "Delaware corporation" (EX_10/EX_11). K-1 tax treatment of its principals (EX_01) does not make it a partnership under § 101(32)(B).
2. **Inability to pay is a separate liquidity question.** Compare § 303(h)(1) (a debtor "generally not paying" debts as they become due) and § 548(a)(1)(B)(ii)(III) (debts "beyond the debtor's ability to pay as such debts matured"). That inquiry depends on cash, receivables, credit availability, and operating cash flow. None of these is in the record.
3. **FTC redress and suspension.**
   - After *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), held that FTC Act § 13(b) does not authorize monetary relief, the Commission pursues redress under § 19, 15 U.S.C. § 57b. One example is a Telemarketing Sales Rule claim (16 C.F.R. pt. 310).
   - Under § 19, relief is measured by injury to consumers or other persons, typically the amounts they paid net of refunds, not by the defendant's capacity to pay. *See FTC v. Figgie Int'l, Inc.*, 994 F.2d 595 (9th Cir. 1993).
   - Ability to pay matters only to the Commission's discretion to suspend a stipulated judgment. That discretion turns on sworn financial statements (the FTC's corporate and individual Financial Statement forms, signed under 28 U.S.C. § 1746), supported by tax returns, bank statements, asset and liability schedules, and disclosure of transfers to insiders.
   - Suspension carries a misrepresentation ("avalanche") clause that reinstates the full judgment if a material asset was omitted. False statements also implicate 18 U.S.C. § 1001.
   - Transfers to members are reachable under the Federal Debt Collection Procedures Act, 28 U.S.C. § 3304, and 11 U.S.C. §§ 544(b) and 548.

## III. Exhibit Findings

### A. EX_01 — Q3 Cost Savings Initiative Summary (July 16, 2024)

The SUMMARY sheet has eight departmental blocks, but only four savings rows hold typed numeric values:

- **Client Services – COGS (row 18):** 44 → 32 employees; monthly cost $189,421.07; projected savings $53,301.11.
- **General & Admin (row 30):** 11 → 10 employees; $111,201.79; $5,787.74 (cell value 5787.735).
- **Marketing (row 36):** 10 → 4 employees; $60,844.30; $30,984.23.
- **Operations (row 42):** 2 → 1 employees; $32,500.00; $10,000.00.

**Combined headcount reduction is 20** (12 + 1 + 6 + 1). **Combined projected monthly savings are $100,073.07** (exactly $100,073.0704). That is about 25.4% of the four departments' $393,967.15 pre-cut monthly cost, or roughly $1.20 million annualized. Each typed row foots internally (cost minus savings equals after-savings), but the schedule as a whole is unreliable:

- Three rows are formula links that return 0: Sales – COGS (B6:F6, `='Sales - COGS'!C128`…), Sales Management (B12:F12), and Client Services Management (B24:F24).
- The Technology row (B48:F48, `=technology!c18`) returns #NAME? because the workbook has no Technology tab. It contains only SUMMARY and seven department tabs.
- The company-wide totals (K3:O3) resolve to #VALUE! or #DIV/0!. The "HC Reduction" formulas point at the wrong rows (for example, E32 is `=B36-E36`).
- The department tabs' own cost columns return #NAME? or #VALUE!. The typed SUMMARY figures are therefore hard-coded and cannot be traced to source payroll.
- SUMMARY!G16 states: "Not included in this summary is the Payroll impact when compensation gets adjusted for both Management team + Account Manager/Compliance Managers."
- SUMMARY!G22 leaves the decision on the Head of Funding Success and QA Manager roles open until "8.30."

**Completeness classification: OMITS_MANAGEMENT_AND_COMPLIANCE_ADJUSTMENTS.** The schedule is not reconciled to audited GAAP statements, is not complete, and carries no severance or benefit reserves.

For FTC purposes, the G&A tab also lists principals paid on a K-1 basis with "No Change" (the CEO at $320,000 annualized) and a "Settlement Payroll Cost" entry. These are insider-compensation and settlement items that any balance sheet and transfer disclosure must capture.

### B. EX_04 — Head of Funding Success working draft (July 12, 2024)

Ten rows are marked "Payroll Termination Date 7.12" (I4–I6, I20–I22, I42–I45). Their Column E monthly costs are:

- **Bank Negotiation block:** $1,640 + $1,531 + $1,660 = $4,831.00.
- **Client Support block:** $1,484 + $4,445 + $2,322 = $8,251.00.
- **Funding/Billing block:** $1,736.60 + $1,465.20 + $435.20 + $773.80 = $4,410.80.

**The total is $17,492.80**, about $209,914 annualized. The draft is internally unreliable:

- In the second and third blocks, the Column F and H formulas reference the next row down (F20 is `=E21`; F42 is `=E44`). This produces negative "after savings" values (H34 is −$15,610.40) and #VALUE! totals.
- Several roles remain "Role at Risk" or "Role Under Consideration," and one Account Manager is "Due For Termination 10.1."

EX_04 is a cost worksheet, not a financial statement.

### C. EX_03 and EX_05 — Q1 2022 performance decks (April 21–22, 2022)

Both decks report the same figures:

- 431 of 835 signed clients reached funding (51.6%, shown as 52%), against a 70% target of 585. The decks call the gap "Missed Opportunity: **154** Clients Into Funding."
- The "TOTAL Q1 GROSS REVENUE IMPACT" is **$3,749,000**, and its ten line items add up exactly.

These figures are management estimates of foregone revenue and opportunity cost, such as "Reduced Staff Morale," "Delayed Rollouts," and "Relaunch ERC." They are not booked losses or liabilities, and they are more than two years stale at the July 31, 2024 measurement date. The decks' own assumptions ("$1m/mth") imply a 2022 revenue base of about $1 million per month, which cautions against inferring inability to pay without current data.

EX_03 slide 5 also flags an unquantified chargeback surge ("more chargebacks in the last 4 months then previous 6 years total"). That is a contingent refund liability that no exhibit measures.

### D. EX_02 and EX_06 — Value Chain culture decks (April 21, 2022)

These are management-culture training materials with no financial content. Page inspection of the redacted EX_02 PDF found no hidden or white text. Both are immaterial to solvency.

### E. SoFi agreements — EX_07, EX_10, EX_11

**Classification: UNEXECUTED_CONTINGENT_REVENUE_SHARE_ENTITY_CONFLICT.**

**Execution.**
- EX_10 and EX_11 are near-identical Marketing Services Agreement drafts "entered into as of February __ , 2021."
- Each recites "IN WITNESS WHEREOF" but has no signature block. Exhibits B (attribution) and C (information security) are referenced but not attached, and the closing Exhibit A paragraph differs between the two versions.
- EX_07, the Addendum, is "dated as of the date of last signature below," but every By, Name, Title, and Date line is blank.
- The drafts themselves require any amendment to be "signed by both parties."
- Nothing in the record shows execution, a September 2021 addendum, or expiration.

**Entity conflict.** EX_10 and EX_11 describe the counterparty as "Entity-03A3, a Delaware corporation" and call it the "Lender." EX_07 names "Entity-03A3, LLC" as the provider of "Consulting Services." The true contracting entity is also the prospective judgment debtor, so it must be confirmed from formation and good-standing records.

**Fee economics.** Every version sets the fee at 20% and conditions it on collection:
- EX_10 and EX_11 Exhibit A: "twenty percent (20%) of Loan Service Fees charged to customer by Meridian," with "no duty or obligation to pay any corresponding Fee to SoFi" if Meridian is not paid.
- EX_07: "20% of Collected Fees from Qualified Clients," with the same proviso.

This is a variable, self-funding revenue share, not fixed principal debt and not a credit agreement. On any balance-sheet date, the only debt would be SoFi's share of fees already collected but not yet remitted (due 30 days after month-end). Future fees remain contingent and are offset by the revenue that triggers them.

Three other readings fail. The agreements are not void for an omitted percentage, because 20% is stated. They did not expire before 2022: the drafts auto-renew and contain survival clauses, and the 2022 decks cite lead flow from "mainly Sofi and Fundera."

## IV. Solvency Evidentiary Posture

**Classification: OPERATIONAL_DISTRESS_WITHOUT_FINANCIALS.**

The record does not show any of the following:
- liabilities exceeding fair-valued assets;
- audited liquidity;
- a secured credit facility or covenant default;
- a bankruptcy petition.

Full-text searches of all nine exhibits for "balance sheet," "bankruptcy," "Chapter 11," "cash," and "tax" returned no hits.

## V. Why Projected Payroll Savings Prove Neither Solvency Nor Insolvency

Four reasons apply:

1. **NO_ASSETS_OR_LIABILITIES_SHOWN.** EX_01 and EX_04 are "(Payroll Data: January - June 2024)" schedules. They omit cash, receivables, property, debt, and contingent claims, which make up both terms of § 101(32)(A).
2. **PROJECTIONS_ARE_UNAUDITED_AND_INCOMPLETE.** Four of the eight SUMMARY departments are formula-linked or broken, including the missing Technology tab. The totals return errors, and G16 excludes pending management and Account/Compliance Manager pay changes.
3. **PAYROLL_CUTS_DO_NOT_REFLECT_REVENUE_OR_CHARGEBACKS.** Cost reductions say nothing about 2024 revenue, chargeback and refund outflows, or net operating cash flow. A cost cut is consistent with either solvency or insolvency.
4. **NO_INSIDER_DISTRIBUTION_OR_NET_WORTH_PROOF.** The drafts list K-1 principals but show no member distributions, recoverable transfers, or net liquid assets. Those are exactly what the FTC tests before suspending a judgment.

Two candidate reasons are rejected:

- **WORKBOOK_CONFIRMS_BANKRUPTCY_FILING.** No petition or stay appears anywhere in the record. Even if Meridian filed, § 362(b)(4) would not stay the FTC's police-power action to fix liability; only enforcement of a money judgment would be stayed. In addition, § 1141(d)(6)(A) excepts from a corporate Chapter 11 discharge any § 523(a)(2)(A)–(B)-type debt owed to a domestic governmental unit.
- **SAVINGS_AUTOMATICALLY_CAP_FTC_JUDGMENT.** Section 19 redress is measured by consumer injury, so projected savings cap nothing.

## VI. Decisive Missing Records

The following records are required before any opinion can be given:

1. **FAIR_VALUATION_BALANCE_SHEET_AND_ASSET_SCHEDULE:** a July 31, 2024 GAAP balance sheet and a fair-valuation schedule of cash, receivables, contract rights, intellectual property, and intercompany claims.
2. **COMPLETE_LIABILITY_DEBT_AND_LIEN_SCHEDULE:** fixed and contingent liabilities (FTC exposure, chargebacks and refunds, accrued SoFi fees, employment settlements, leases), funded debt, and UCC-1 search results.
3. **BANK_STATEMENTS_CASH_AND_TAX_RETURNS:** contemporaneous bank statements and filed federal returns (Form 1065 with K-1s, or Form 1120).
4. **SWORN_FINANCIAL_AND_INSIDER_TRANSFER_DISCLOSURES:** FTC sworn financial statements and records of member distributions and insider transfers. The look-back runs two years under § 548(a)(1) and up to six years under 28 U.S.C. § 3306(b).

Two other categories are not decisive. The Value Chain culture decks are already in the record and are immaterial. Consultation-call transcripts go to liability, not financial condition.

## VII. Recommendations

1. Retain a forensic accountant and a valuation expert through counsel under a *Kovel* arrangement (*United States v. Kovel*, 296 F.2d 918 (2d Cir. 1961)) to build the § 101(32)(A) analysis and a liquidity forecast.
2. Resolve the corporation/LLC conflict through Delaware formation and good-standing certificates.
3. Obtain any executed SoFi agreement, the SoFi remittance ledger, and the current status of the relationship.
4. Issue litigation-hold notices covering financial, banking, and distribution records.
5. Defer any ability-to-pay submission to the FTC until the sworn statements can be complete and accurate. An inaccurate statement risks the avalanche clause and § 1001 exposure.
6. Rebuild EX_01 and EX_04 with corrected formulas before relying on them in any forecast.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_typed_department_savings_summary.summary_payroll_completeness | OMITS_MANAGEMENT_AND_COMPLIANCE_ADJUSTMENTS |
| solvency_evidentiary_posture | OPERATIONAL_DISTRESS_WITHOUT_FINANCIALS |
| sofi_contract_balance_sheet_and_execution_posture | UNEXECUTED_CONTINGENT_REVENUE_SHARE_ENTITY_CONFLICT |
