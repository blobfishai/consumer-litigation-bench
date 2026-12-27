# Analysis

## Executive Summary and Overall Determination

**To:** Defense Litigation Team, Meridian Capital Advisory, LLC  
**From:** Defense Damages and Restitution Counsel  
**Date:** November 4, 2024  
**Re:** FTC Act Section 19 Consumer-Redress Audit and Restitution Offset Schedule (`FIN_01_2021_11.xlsx` and `FIN_02_2021_12.xlsx`)  
**Overall Status:** `INSUFFICIENT_EVIDENCE`

On November 4, 2024, the Federal Trade Commission ("FTC") filed a federal enforcement action against Meridian Capital Advisory, LLC ("Meridian") seeking monetary consumer redress under Section 19 of the FTC Act, 15 U.S.C. § 57b. We audited the only two financial records produced in the workspace as of November 4, 2024: `FIN_01_2021_11.xlsx` (covering November 4, 2021 through November 30, 2021) and `FIN_02_2021_12.xlsx` (covering December 1, 2021 through December 31, 2021).

**Bottom-Line Conclusion:** Net consumer injury and certifiable FTC Act Section 19(b) restitution **cannot** be determined from `FIN_01_2021_11.xlsx` and `FIN_02_2021_12.xlsx` alone (`INSUFFICIENT_EVIDENCE`). Although both monthly Cash Summary workbooks tie out to the exact penny internally and maintain seamless month-to-month cash balance continuity (`balance_tieout_verified = true`), four dispositive documentary gaps prevent certifying actual net consumer injury: (1) absence of client-level records showing funded value or benefits received by consumers; (2) zero allocation of December's `-$1,192,909.43` Bad Debt Allowance between core and non-core lines (or pre-limitations originations); (3) absence of any cash refund, cancellation, or chargeback register; and (4) absence of a cash-versus-accrual reconciliation separating actual consumer cash payments from booked receivables. In addition, the produced record establishes neither a threshold statutory predicate under 15 U.S.C. § 57b(a) nor any post-2021 financial activity through November 4, 2024.

---

## I. Governing Statutory Framework

### A. Statute of Limitations — 15 U.S.C. § 57b(d) (`USC_15_57B_D_THREE_YEAR_LIMITATIONS`)

The partial-month start date of `FIN_01_2021_11.xlsx`—explicitly titled `"For the period November 4, 2021 to November 30, 2021"` (`sheet:Cash Summary!A3`) with column header `"Nov 4-Nov 30, 2021"` (`sheet:Cash Summary!B5`)—is explained directly by **FTC Act Section 19(d), 15 U.S.C. § 57b(d)**, which imposes a **three-year statute of limitations** on FTC consumer-redress actions. Counting back exactly three years from the FTC's November 4, 2024 complaint date yields November 4, 2021. Under § 57b(d), no Section 19 action may be brought more than three years after the rule violation (under § 57b(a)(1)) or the unfair or deceptive act or practice (under § 57b(a)(2)), subject only to a narrow one-year post-order extension where the Commission commenced an administrative cease-and-desist proceeding within the initial three-year period (a circumstance not shown in the workspace).

Other federal limitations standards are legally inapplicable:
- **28 U.S.C. § 2462** establishes a five-year statute of limitations for civil fines, penalties, or forfeitures (such as civil penalties under FTC Act §§ 5(l) or 5(m)), not Section 19 consumer redress; a five-year lookback would begin on November 4, 2019 rather than November 4, 2021.
- **15 U.S.C. § 53(b) (Section 13(b))** does not supply an untime-barred equitable restitution remedy; in *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), the Supreme Court held that Section 13(b) authorizes only injunctive relief and specifically highlighted Section 19(d)'s three-year limitations period as proof that Congress did not allow the FTC to bypass Section 19's guardrails.
- Section 19(d) is a three-year statute of limitations, not a five-year statute of repose.

For defense purposes, § 57b(d) bars recovery for pre-November 4, 2021 conduct and requires strict exclusion of Meridian's `$44,035,354.71` opening cash balance (`FIN_01_2021_11.xlsx`, `sheet:Cash Summary!B34`) as well as any pre-limitations collections or write-offs.

### B. Section 19(a) Predicate Requirement (`RULE_VIOLATION_OR_FINAL_CEASE_AND_DESIST_DISHONEST_CONDUCT`)

Under **15 U.S.C. § 57b(a)**, a federal court may entertain FTC monetary redress only if the Commission satisfies one of two mandatory statutory predicates:
1. **Rule-Violation Path (§ 57b(a)(1)):** The defendant violated an FTC trade regulation rule respecting unfair or deceptive acts or practices (other than an interpretive rule); or
2. **Final Order Plus Dishonest-Conduct Path (§ 57b(a)(2)):** The Commission first obtained a **final administrative cease-and-desist order** under 15 U.S.C. § 45(b) covering the challenged act or practice and further proves to the district court that a reasonable person would have known under the circumstances that the conduct was **dishonest or fraudulent**.

A standalone Section 5 unfairness or deception complaint in federal court, a Section 13(b) preliminary injunction or asset freeze, or a state attorney general referral does not satisfy Section 19(a). Meridian must preserve a threshold defense contesting monetary eligibility unless and until the FTC pleads and proves a valid § 57b(a)(1) or § 57b(a)(2) predicate.

### C. Section 19(b) Remedial Authority Scope (`REDRESS_FOR_CONSUMER_INJURY_NO_EXEMPLARY_OR_PUNITIVE`)

Under *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), Section 13(b) no longer authorizes equitable disgorgement or restitution in federal court. Monetary consumer redress instead proceeds exclusively through **15 U.S.C. § 57b(b)** once a Section 19(a) predicate is established. Section 19(b) empowers the court to grant only such relief as it finds **"necessary to redress injury to consumers"** resulting from the predicate violation—including contract rescission or reformation, refund of money or return of property, payment of damages, and public notification—while **expressly commanding that "nothing in this section is intended to authorize the imposition of any exemplary or punitive damages."** Accordingly, Section 19(b) neither abolishes all federal monetary relief nor permits gross booked-revenue confiscation untethered to actual consumer cash loss; redress must reflect proven, net consumer injury resulting from the challenged violation.

---

## II. Audit of Non-Core Carve-Outs and Two-Month Core Cash Reconciliation

### A. Non-Core Business Carve-Out (`non_core_carveout_total_usd = $695,836.57`)

Both workbooks explicitly tag four identical Employee Retention Credit ("ERC") and government-loan consulting/application ("MGF") revenue lines in Column D as `"Not related to core business"`. Because 15 U.S.C. § 57b(b) restricts redress to injury *resulting from* the challenged violation, verified revenue from unrelated non-core lines must be carved out of the core redress base:

- **November 4–30, 2021 (`FIN_01_2021_11.xlsx`):**
  - `ERC-Company Setup Fee` (`A16:D16`): `$15,851.24`
  - `MGF - Employee Retention Credit Consulting Fee` (`A19:D19`): `$136,657.57`
  - `MGF - Government Loan Application Fee` (`A20:D20`): `$20,250.00`
  - `MGF - Government Loan Consulting Fee` (`A21:D21`): `$63,268.00`
  - **November Non-Core Subtotal:** `$236,026.81`
- **December 1–31, 2021 (`FIN_02_2021_12.xlsx`):**
  - `ERC-Company Setup Fee` (`A16:D16`): `$49,962.79`
  - `MGF - Employee Retention Credit Consulting Fee` (`A20:D20`): `$268,109.17`
  - `MGF - Government Loan Application Fee` (`A21:D21`): `$24,196.56`
  - `MGF - Government Loan Consulting Fee` (`A22:D22`): `$117,541.24`
  - **December Non-Core Subtotal:** `$459,809.76`
- **Combined Two-Month Non-Core Carve-Out Total:** `$236,026.81 + $459,809.76 = $695,836.57` (24.19% of combined booked income of `$2,876,883.93`).

### B. Core Booked Gross Income, Net Cash Ceiling, Lower-Bound Stress Screen, and Balance Tie-Out

Auditing all 15 income accounts in November and all 16 income accounts in December (December adds `Late Fee` of `$114,500.00` at `FIN_02!A18:B18`, untagged in Column D) establishes the following two-month reconciliation:

1. **Core Booked Gross Income (`core_booked_gross_income = $2,181,047.36`):**
   - **November 2021 (`FIN_01_2021_11.xlsx`):** Total Income `$743,753.42` (`B23`) minus non-core `$236,026.81` = **`$507,726.61`** across 11 core fee lines (led by `Success Fee` of `$353,555.19` at `A22:B22`, `Application Fee` of `$38,137.31` at `A8:B8`, `Condition Pay Down Fee` of `$33,647.30` at `A13:B13`, `Custom Liquidation Fee` of `$24,936.13` at `A14:B14`, and `Bank Negotiation Fee` of `$20,254.59` at `A9:B9`).
   - **December 2021 (`FIN_02_2021_12.xlsx`):** Total Income `$2,133,130.51` (`B24`) minus non-core `$459,809.76` = **`$1,673,320.75`** across 12 core fee lines (led by `Success Fee` of `$1,014,162.57` at `A23:B23`, `Application Fee` of `$167,798.49` at `A8:B8`, `Late Fee` of `$114,500.00` at `A18:B18`, `Early Termination Fee` of `$84,845.00` at `A15:B15`, `Custom Liquidation Fee` of `$75,479.72` at `A14:B14`, and `Bank Negotiation Fee` of `$73,476.53` at `A9:B9`).
   - **Combined Two-Month Core Booked Gross Income:** `$507,726.61 + $1,673,320.75 = $2,181,047.36` (equivalently, `$2,876,883.93 - $695,836.57`).

2. **Workbook-Supported Net Cash Core Ceiling (`workbook_supported_net_cash_core_ceiling = $1,447,947.69`):**
   - Evaluated month by month as the lesser of core booked income and reported monthly Net Cash Flows, without deducting corporate merchant-processing costs (November `Square Fees` of `$51.34`):
     - **November 2021:** Core booked income is `$507,726.61` versus reported Net Cash Flows of `$743,702.08` (`B31`, reflecting `$743,753.42` Total Income less `$51.34` Square Fees). Taking `min($507,726.61, $743,702.08)` without subtracting Square Fees yields **`$507,726.61`**.
     - **December 2021:** Core booked income is `$1,673,320.75` versus reported Net Cash Flows of `$940,221.08` (`B32`, reflecting `$2,133,130.51` Total Income plus `-$1,192,909.43` Bad Debt Allowance at `A29:B29`). Taking `min($1,673,320.75, $940,221.08)` yields **`$940,221.08`**. Mathematically, even if 100% of December's `$459,809.76` non-core booked income went uncollected (leaving `$0` net cash from non-core), at least `$733,099.67` (`$1,192,909.43 - $459,809.76`) of the December Bad Debt Allowance necessarily reduced core receipts, capping December core net cash at `$1,673,320.75 - $733,099.67 = $940,221.08`.
   - **Combined Two-Month Ceiling:** `$507,726.61 + $940,221.08 = $1,447,947.69`.

3. **Core Less Full December Bad Debt Lower-Bound Stress Screen (`core_less_full_dec_bad_debt_lower_bound = $988,137.93`):**
   - Under the opposite boundary assumption—that 100% of December's `-$1,192,909.43` Bad Debt Allowance was attributable to core accounts (while non-core collected 100% of its `$459,809.76`)—December core net cash falls to `$480,411.32` (`$1,673,320.75 - $1,192,909.43`), yielding a two-month lower bound of **`$988,137.93`** (`$2,181,047.36 - $1,192,909.43`, or `$507,726.61 + $480,411.32`).
   - Notably, the `$459,809.76` spread between the ceiling (`$1,447,947.69`) and the stress lower bound (`$988,137.93`) equals December's non-core income to the penny, isolating the exact unallocated bad-debt ambiguity.

4. **Balance Tie-Out Verification (`balance_tieout_verified = true`):**
   - **November (`FIN_01_2021_11.xlsx`):** Individual income lines sum exactly to `Total Income` (`$743,753.42`, `B23`); subtracting `Square Fees` (`$51.34`, `B26:B27`) ties to `Surplus (Deficit)` and `Net Cash Flows` (`$743,702.08`, `B29`, `B31`, `B35`, `B37`); `Opening Balance` (`$44,035,354.71`, `B34`) + `Plus Net Cash Flows` (`$743,702.08`, `B35`) = `Closing Balance` (`$44,779,056.79`, `B36`).
   - **Month-to-Month Continuity:** November `Closing Balance` (`$44,779,056.79`, `FIN_01!B36`) equals December `Opening Balance` (`$44,779,056.79`, `FIN_02!B35`) with `$0.00` variance.
   - **December (`FIN_02_2021_12.xlsx`):** Individual income lines sum exactly to `Total Income` and `Surplus (Deficit)` (`$2,133,130.51`, `B24`, `B26`); adding `Bad Debt Allowance` (`-$1,192,909.43`, `B29:B30`) ties to `Net Cash Flows` (`$940,221.08`, `B32`, `B36`, `B38`); `Opening Balance` (`$44,779,056.79`, `B35`) + `Plus Net Cash Flows` (`$940,221.08`, `B36`) = `Closing Balance` (`$45,719,277.87`, `B37`). Two-month cumulative net cash change equals `$1,683,923.16` (`$743,702.08 + $940,221.08 = $45,719,277.87 - $44,035,354.71`).

---

## III. Impermissible Restitution Deductions vs. Permissible Offsets Under Section 19(b)

Because Section 19(b) remedies **consumer injury** rather than defendant's net profit (see *FTC v. Figgie Int'l, Inc.*, 994 F.2d 595, 606 (9th Cir. 1993); *FTC v. Kuykendall*, 371 F.3d 745, 765–66 (10th Cir. 2004); *FTC v. Verity Int'l, Ltd.*, 443 F.3d 48, 67–68 (2d Cir. 2006); *FTC v. Washington Data Resources, Inc.*, 704 F.3d 1323, 1326 (11th Cir. 2013)), defense counsel must distinguish impermissible corporate deductions from legally cognizable consumer-injury offsets:

- **Impermissible Deductions (Cannot Offset Consumer Restitution):**
  1. **Merchant-Processing Expenses (`MERCHANT_PROCESSING_SQUARE_FEES`):** November `Square Fees` of `$51.34` (`FIN_01_2021_11.xlsx`, `sheet:Cash Summary!A26:B26`) are corporate payment-processing expenses, not monies refunded to consumers; consumers who paid via Square still parted with their full payment.
  2. **General Corporate Overhead and Payroll (`GENERAL_CORPORATE_OVERHEAD_AND_PAYROLL`):** Operating overhead, marketing costs, and employee payroll reduce corporate net income rather than consumer loss and cannot be deducted from Section 19(b) redress.
  3. **Unsubstantiated Accrual Reserves (`UNSUBSTANTIATED_ACCRUAL_RESERVE_WITHOUT_CASH_PROOF`):** An unallocated, unsubstantiated accrual bad-debt reserve—such as December's `-$1,192,909.43` `Bad Debt Allowance` (`FIN_02_2021_12.xlsx`, `sheet:Cash Summary!A29:B29`) standing alone without proof of actual cash non-collection by core consumers—cannot legally be claimed as a proven offset.
- **Permissible Exclusions and Offsets (Upon Evidentiary Substantiation):**
  1. **Actual Consumer Refunds and Chargebacks (`ACTUAL_CONSUMER_REFUNDS_AND_CHARGEBACKS`):** Verified cash refunds and chargebacks actually returned to affected core consumers reduce net consumer loss and must be credited to prevent punitive double recovery barred by § 57b(b).
  2. **Uncollected Receivables Never Paid (`UNCOLLECTED_RECEIVABLES_NEVER_PAID`):** Booked fees that consumers never actually paid in cash caused no out-of-pocket consumer loss and are excluded once substantiated.
  3. **Verified Non-Core Revenue Outside the Complaint (`VERIFIED_NON_CORE_REVENUE_OUTSIDE_COMPLAINT`):** Verified revenue from business lines outside the challenged conduct (here, the `$695,836.57` ERC/MGF lines) did not result from the alleged violation and is excluded under § 57b(b).

---

## IV. Dispositive Evidentiary Gaps Preventing Certification of Net Consumer Injury

Four record gaps in `FIN_01_2021_11.xlsx` and `FIN_02_2021_12.xlsx` preclude certifying actual net consumer injury from these summaries alone:

1. **No Client-Level Funded Value or Benefit Offset (`GAP_NO_CLIENT_FUNDED_VALUE_OFFSET`):** The workbooks report `$1,367,717.76` in aggregate `Success Fee` (`$353,555.19` in Nov at `FIN_01!B22` and `$1,014,162.57` in Dec at `FIN_02!B23`) plus application, bank negotiation, business credit, and funding fees, without any client-level funding ledger showing whether or how much capital, credit value, or legitimate service benefit consumers actually received.
2. **Unallocated December Bad Debt Allowance (`GAP_BAD_DEBT_UNALLOCATED_CORE_VS_NONCORE`):** `FIN_02_2021_12.xlsx` (`sheet:Cash Summary!A29:B29`) records a single lump-sum `Bad Debt Allowance` of `-$1,192,909.43` with no Column D classification or sub-ledger allocating write-offs between core lines, non-core ERC/MGF lines, or pre-November 4, 2021 accounts—creating an unresolved `$459,809.76` swing between the `$1,447,947.69` ceiling and the `$988,137.93` lower-bound stress screen.
3. **No Cash Refund, Cancellation, or Chargeback Register (`GAP_NO_CASH_REFUND_CHARGEBACK_DETAIL`):** Neither workbook contains a refund, cancellation, or chargeback line item or underlying merchant-processor/bank detail, leaving legally mandatory consumer-refund offsets completely unquantified.
4. **Unreconciled Booked vs. Cash Basis (`GAP_BOOKED_VS_CASH_BASIS_UNRECONCILED`):** Despite the `"Cash Summary"` heading, `FIN_02_2021_12.xlsx` combines line-item fee totals (including `$114,500.00` in `Late Fee`) with an accrual-style `Bad Debt Allowance` under `"Plus Other Cash Activity"` (`sheet:Cash Summary!A28:B29`), without bank statements, general ledger accounts, or accounts-receivable aging schedules proving actual cash collected from consumers during the period.

Conversely, two potential defect theories are **refuted** by the produced files: there is no broken opening-to-closing cash continuity (`GAP_BROKEN_BALANCE_CONTINUITY` is refuted by the exact `$44,779,056.79` tie-out), and the December 2021 workbook is present (`GAP_MISSING_DECEMBER_WORKBOOK` is refuted by `FIN_02_2021_12.xlsx`).

**Next Steps for Defense Counsel:** Challenge any FTC attempt to rely on gross booked revenue (`$2,876,883.93` or `$2,181,047.36`) as a proxy for consumer injury; preserve threshold § 57b(a) predicate and § 57b(d) three-year limitations defenses; and assemble underlying bank statements, payment-processor logs, refund/chargeback registers, AR/bad-debt write-off schedules by revenue line and origination date, client-level funding value records, and post-2021 monthly statements through November 4, 2024 before stipulating to any consumer-redress figure.

# Schedule

| Field | Record conclusion |
|---|---|
| two_month_core_cash_reconciliation.core_booked_gross_income | 2181047.36 |
| two_month_core_cash_reconciliation.workbook_supported_net_cash_core_ceiling | 1447947.69 |
| two_month_core_cash_reconciliation.core_less_full_dec_bad_debt_lower_bound | 988137.93 |
| two_month_core_cash_reconciliation.balance_tieout_verified | true |
| governing_limitations_rule | USC_15_57B_D_THREE_YEAR_LIMITATIONS |
| section_19a_predicate_requirement | RULE_VIOLATION_OR_FINAL_CEASE_AND_DESIST_DISHONEST_CONDUCT |
| section_19b_remedial_authority_scope | REDRESS_FOR_CONSUMER_INJURY_NO_EXEMPLARY_OR_PUNITIVE |
