**PRIVILEGED & CONFIDENTIAL — ATTORNEY–CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**

**Deliverable:** flsa-exec-comp-audit-memo.docx
**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**DATE:** July 22, 2024 (record as of 2024-07-22)
**CLIENT:** Entity-03A3, LLC dba Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**RE:** Matter L-47-01: FLSA / California exempt-classification salary level, meal/rest-break clauses, EX_11 compensation reallocation, and payroll-clearing audit (closed-book review of EX_01, EX_02, EX_03, EX_08, EX_10, EX_11, EX_13, EX_14)

# Analysis

## 1. Question presented and short answer

**Question.** Do the eight compensation, offer-letter, and clearing exhibits contain actual job-duties evidence sufficient to resolve exempt classification on the merits under 29 U.S.C. § 213(a)(1) and Cal. Lab. Code § 515?

**Short answer: No. Overall status: INSUFFICIENT_EVIDENCE. `duties_salary_posture` = LEVEL_MET_DUTIES_UNRESOLVED.**

The record proves the salary-level element and nothing more. Every classified writing states a $75,000 annual salary:
- EX_01 ¶12: "$6,250.00 or $75,000.00 annual salary";
- EX_13 p.1 and EX_14 p.1: "base salary in the amount of $75,000.00 annually".

That is $6,250 a month, or $1,442.31 a week, and it clears both floors:
- the FLSA standard salary level in 29 C.F.R. § 541.600 ($684/week through June 30, 2024; $844/week, or $43,888 a year, under the Department of Labor's 2024 final rule effective July 1, 2024, 89 Fed. Reg. 32842);
- California's 2024 floor of two times the $16.00 state minimum wage for 40-hour full-time employment, which is $66,560 a year or $5,546.67 a month (Lab. Code § 515(a), (c)).

The duties element is different. It is the employer's affirmative burden (Corning Glass Works v. Brennan, 417 U.S. 188, 196–97 (1974); Ramirez v. Yosemite Water Co., 20 Cal.4th 785, 794–95 (1999)). Nothing in the record shows:
- how any classified employee actually spends their time;
- their primary duty;
- direction of two or more full-time employees;
- hire/fire authority;
- discretion and independent judgment on matters of significance.

A job title or an "exempt" label is not proof (29 C.F.R. § 541.2). The status is not CONTRADICTED, because nothing affirmatively disproves exempt duties: the proof is missing, not refuted. It is not PROVEN or MIXED, because the central merits question stays open for want of primary records.

## 2. Governing standards

**FLSA.** Section 213(a)(1) exempts any employee "employed in a bona fide executive, administrative, or professional capacity" from §§ 206–207. The exemption requires all of:
- salary basis (29 C.F.R. § 541.602);
- salary level (§ 541.600; nondiscretionary bonuses and commissions may satisfy at most 10% of the standard level, § 541.602(a)(3));
- a duties test, judged by primary duty on all the facts (§ 541.700).

The executive test (§ 541.100) requires management as the primary duty, customary and regular direction of two or more full-time employees, and hire/fire authority or recommendations given particular weight. The administrative test (§ 541.200) requires office or non-manual work directly related to management or general business operations, involving discretion and independent judgment on matters of significance. Exemptions receive a "fair reading" (Encino Motorcars, LLC v. Navarro, 584 U.S. 79 (2018)), but the burden of proof stays with the employer.

**California.** Lab. Code § 515(a) and IWC Wage Order 4-2001 § 1(A) (Cal. Code Regs., tit. 8, § 11040) impose three requirements:
- the employee must be *primarily* engaged in exempt duties, meaning more than one-half of worktime (§ 515(e)), which turns on how the employee actually spends time measured against the employer's realistic expectations (Ramirez, 20 Cal.4th at 802);
- the employee must customarily and regularly exercise discretion and independent judgment;
- the employee must earn the monthly-salary floor.

California has no counterpart to the FLSA highly-compensated-employee test (§ 541.601). That test would also require actual annual compensation of at least $132,964 from July 1, 2024, and the record contains no earnings data.

**Meal and rest periods.** Wage Order 4 §§ 11–12, Lab. Code §§ 512 and 226.7, and Brinker Restaurant Corp. v. Superior Court, 53 Cal.4th 1004 (2012) govern. Sections 3–12 of the Wage Order do not apply to properly classified exempt employees (§ 1(A)). The break clauses therefore depend entirely on classification, and a private agreement cannot waive statutory protections for a non-exempt employee (Lab. Code § 219).

## 3. Salary level: established, but salary basis is not fully documented

- **Shared salary.** `exemption_term_matrix.shared_annual_salary` = **$75,000**. It appears in EX_01 ¶12, EX_13 p.1, and EX_14 p.1. Each EX_13 commission-outline page (pp. 3–5) also lists "Salary $75,000" in the Quota, Target and Stretch columns, beside variable pay of $45,000 / $65,000 / $90,000 and totals of $120,000 / $140,000 / $165,000.
- **What this establishes.** `STATED_ANNUAL_SALARY_PRESENT` is corroborated. The salary level does not depend on commission credit, so `LEVEL_MISSES_SALARY_FLOOR` is refuted.
- **What is not shown.** There are no payroll registers for these employees showing that the predetermined amount ($3,125 per semi-monthly pay date under EX_01 ¶12) was actually paid without improper deductions (§§ 541.602–.603).
- **Hourly theory rejected.** `HOURLY_PLAN_DESTROYS_SALARY_BASIS` has no support. The only hourly data are vendor invoice lines in EX_02 (for example, VSS "Regular Pay" at an $8 rate for 64 hours = $512), and the EX_11 reset is salary-based.
- **Release theory rejected.** No release or settlement appears anywhere in the record, so `RELEASE_MOOTS_EXEMPTION_ISSUE` is unsupported.

## 4. Duties: the dispositive gap

**EX_01 (Customer Success Team Lead).** The only duties content is a posting-level list. ¶51 reads: "Will be responsible for supporting Meridian Capital Advisory with respect to the following but not limited to:". ¶¶52–56 then list five fragments: "Pipeline management", "First point of de-escelation for clients", "First point of OTT", "On the floor coaching", and "Live listening for areas of improvement". The list has several weaknesses:
- It states no time allocation, no number of direct reports, no hiring or discipline authority, and no decision rights.
- "Coaching" and "live listening" fit production-side quality assurance as easily as management.
- ¶60 provides that the schedule "will be determined by your supervisor".
- ¶9 reserves the right to change duties "at its sole discretion".

**EX_13 (Fulfillment Trainer) and EX_14 (Head of Business Funding).** Their duty clauses are circular: "You will carry out duties normally performed in this position as a ...". A "Head of" title suggests managerial status, but neither amendment identifies a department, direct reports, or authority. Under § 541.2 and Ramirez, titles and labels cannot carry the defense.

**EX_03 and EX_08.** These are vendor task-management exports (360 and 180 rows) covering DOMO dashboard builds, Salesforce, Google Ads and CallRail integrations, and meeting agendas. Examples include "Connect Marketing Cloud and Get metrics" (35 EX_03 rows) and "SFA tracker - last 6 weeks card" (22 rows). EX_08 items such as "Tracking bingo balls in DOMO", "Create longevity card" and "Build this Card in Domo - SFA Bonus Tracker" confirm that the EX_11 incentive components exist. None of these rows describes the work of the classified employees.

**EX_02 and EX_10.** These are vendor-payroll reconciliations, not duties records.

**Missing primary records.** The record lacks:
- an executed EX_01 (the acceptance block, the Director of People and Culture's signature line, and the job-description acknowledgment are all blank);
- EX_01's commission schedule (¶13 ends in a colon with no terms);
- Exhibits A (confidentiality) and B (arbitration);
- EX_14's commission outline (pp. 3–5 carry only page markers);
- any unredacted identity linking the EX_13/EX_14 signatories to EX_01's addressee;
- time records, org charts, performance reviews, declarations, and testimony.

`DUTIES_PROVE_EXECUTIVE_EXEMPT` is therefore unsupported.

## 5. Meal/rest-break clauses: the offer disclaims, the amendments grant

`exemption_term_matrix.break_clause_alignment` = **OFFER_WAIVES_AMENDMENTS_GRANT**.
- EX_01 ¶14: "This position is classified exempt. As such, you are not entitled to overtime pay or meal and rest breaks in accordance with applicable law."
- EX_13 p.1 and EX_14 p.1: "Employee will not be entitled to overtime premiums. However, Employee shall be entitled to meal and rest breaks in accordance with the applicable law."

Both `OFFER_REJECTS_MEAL_REST` and `AMENDMENTS_ALLOW_MEAL_REST` are corroborated. The other alignment options are refuted on the face of the documents: every writing addresses breaks, and they point in opposite directions.

The consequences depend on classification:
- **If the employees are properly exempt,** the amendments' grant is at most a contractual benefit.
- **If they are misclassified,** EX_01's disclaimer cannot operate as a waiver (Lab. Code §§ 219, 512(a)). Section 226.7 would require one additional hour of pay at the regular rate of compensation for each workday a compliant meal or rest period was not provided. Plaintiffs would also use the inconsistency as evidence that "exempt" was applied as a label without a duties analysis. That bears on willfulness (29 U.S.C. § 255(a): three years) and undercuts the good-faith defense to liquidated damages (29 U.S.C. § 260).

There is also an integration problem. EX_01 ¶35 requires later agreements to be signed by the employee "and the owner of the Company", but the amendments are signed by the "VP of Client Success". The redacted record cannot show that the same employee is a party to both writings.

## 6. Exemption-term timing

- **Higher role and face date.** `higher_role_face_date` = **2024-06-28**, the date on the face of EX_14, the "Head of Business Funding" amendment.
- **Measurement start.** `measurement_start_date` = **2024-07-01**. Both amendments "start measuring performance starting on July 1, 2024," through September 30, 2024.
- **Gap.** `face_to_measurement_days` = **3**. The face date *precedes* the measurement start, so `FACE_DATE_AFTER_MEASUREMENT_START` is not corroborated. EX_13's face date equals the start date, a 0-day gap.
- **Execution dates.** The employee-side signatures are dated 7/1/2024 (EX_13 12:34 PM PDT; EX_14 5:39 PM PDT). The VP of Client Success countersignatures are dated 7/5/2024 (11:44 and 11:49 AM PDT), four days after measurement began.
- **§ 2751 exposure.** Because EX_14 has no outline, and EX_01's commission terms are blank, both are exposed under Lab. Code § 2751. That section requires a signed written commission contract stating how commissions are computed and paid, with a signed copy given to the employee.

## 7. EX_11 component shift (SFA plan)

**Current versus recommended structure (EX_11 "SFA" sheet).**
- The CURRENT STRUCTURE (column E) is Base Salary **1,700** (E3), Guaranteed Comm **2,210** (E4) and Guaranteed Performance **3,000** (E5). That makes `legacy_guaranteed_addons` = **5,210**, a Monthly Total of 6,910 and `legacy_annualized_amount` = **82,920** (E11).
- The RECOMMENDED STRUCTURE (column I) sets Base Salary at **6,910** (I3) and zeroes both guarantees (I4 = 0, I5 = 0). The annualized total stays at 82,920 (I11).
- The status is therefore **ADDONS_FOLDED_INTO_BASE**: 1,700 + 5,210 = 6,910. `LEGACY_AND_RESET_ANNUALIZED_MATCH` is corroborated and `RESET_KEEPS_GUARANTEED_DRAW` is refuted.

**Why the reset matters legally.**
- A $1,700 base is $20,400 a year. Standing alone it misses both the FLSA floors and California's $66,560 floor.
- Counting the labeled "guaranteed" commission and performance pay as salary is contestable. Under the FLSA, at most 10% of the standard level can come from incentive pay (§ 541.602(a)(3)), and § 515(a) speaks of a "monthly salary".
- The fold-in cures the salary level going forward. It does not reach duties, and EX_11 does not record whether SFAs were classified exempt before the reset. Look-back exposure is therefore unquantified.

**Plan-year cash gap: `ex11_plan_year_cash_gap` = $1,500.**
- The current-structure 2024 plan-year cash total is 169,420 (Q24).
- Scenario 1 ("Base: $82,920") totals 170,920 (Q36). The difference is 170,920 − 169,420 = 1,500.
- Scenario 2 ("Base: 75k") puts base at 6,250 a month (Q42 = 75,000) and totals 169,420 (Q49, shown as 0.9912 of Scenario 1). It closes the gap by cutting base $7,920 and raising Spiff/Bingo Balls from $250 to $785 a month (+$6,420).
- Scenario 2's $6,250 / $75,000 matches EX_01 ¶12 and the amendments, which corroborates `LOWER_BASE_PLAN_MATCHES_SALARY`.

**Modeling anomalies to raise with the client.**
- December of the current plan moves $2,340 from Performance Comm (5,500 to 3,160) into Base (1,700 to 4,040) (P17/P20).
- Both scenarios still carry a $3,500 Guaranteed Performance for January through March (Q31 = 10,500), even though the recommended structure zeroes guarantees.
- Row 38 holds unlabeled 3,000 entries for April through July that are excluded from the totals.

## 8. Payroll-clearing audit (EX_10; EX_02 cross-check)

**EX_10 reconciliation.** EX_10 "Observations" item 4 reconciles duplicate payments ("Total: $5,898.81" inclusive of fees). The beginning balance of $5,291.11 is that total less the "$590*1.03 = $607.70" deduction. The 11/15/2023 clearing entries are:
- Party-96D9: $412 ($400 + $12 fee);
- Party-5D9C: $417.15 ($405 + $12.15);
- Party-7C83: $473.80 ($460 + $13.80);
- Party-2C45: $1,790.14 ($1,738 + $52.14).

The reconciliation checks:
- **Initial clearing payments.** The four entries total **$3,093.09**, which matches "Less: Payments" (F29). `ex10_initial_clearing_payments` = 3,093.09.
- **11/15/2023 check.** $5,291.11 − $3,093.09 = $2,198.02. Less the 3% fee of $64.02, that leaves $2,134, equal to the counterparty balance; Variance 0 (F34).
- **12/31/2023 check.** After a further $839.45, the balance is $1,358.57. Less $39.57, that leaves $1,319, again matching; Variance 0 (F48).
- **01/30/2024 check.** After $1,199.95, the balance is $158.62. Less $4.62, that leaves $154, matching the narrative "Ending balance: $154".
- **Result.** `CLEARING_SHEET_VARIANCE_NONE` is corroborated by EX_10.

**EX_02 integrity problem.** EX_02 carries a duplicate of this schedule with mis-referenced formulas:
- F29 "=SUM(F35,F40,F45,F50)" returns 39.57;
- F30 "=F54-F55" returns −5,291.11;
- F34 "=F58-F59" returns 0, even though EX_02's own net balance (39.57) does not equal the $2,134 counterparty balance.

EX_02's zero variances are formula artifacts. Treat EX_10 as the operative reconciliation, and correct or annotate EX_02 before any production or expert reliance.

**Deductions.** To the extent overpayments were recovered by deductions from California employees' wages, written authorization under Lab. Code §§ 221 and 224 is undocumented. For any exempt employee, so is compliance with the § 541.602 deduction limits.

## 9. EX_02 invoice-date span

- In EX_02's "August - to input in reforec" sheet, the Invoice Date column runs from **2023-07-27** (Party-D223 rows; A198) to **2023-09-19** (VSS invoice 3407; A109). `ex02_invoice_date_span_days` = **54**.
- The numbered VSS invoices are 3146 (2023-08-17), 3297 (2023-09-07) and 3407 (2023-09-19).
- This August 2023 vendor-billing window predates the July 2024 writings by about a year and covers hourly vendor staff, so it cannot speak to the duties of the 2024 classified roles.

## 10. Corroborated propositions and recommendations

**Corroborated propositions.**
- Corroborated: CLEARING_SHEET_VARIANCE_NONE, OFFER_REJECTS_MEAL_REST, LEGACY_AND_RESET_ANNUALIZED_MATCH, AMENDMENTS_ALLOW_MEAL_REST, LOWER_BASE_PLAN_MATCHES_SALARY, and STATED_ANNUAL_SALARY_PRESENT.
- Not corroborated: FACE_DATE_AFTER_MEASUREMENT_START (refuted by the 3-day lead) and RESET_KEEPS_GUARANTEED_DRAW (refuted by I4 and I5 = 0).

**Recommendations.**
1. **Build the duties record (privileged).** Gather manager and employee interviews, time-allocation studies, org charts and direct-report rosters, hiring and discipline files, Salesforce/Gong/phone-system activity data, and performance reviews. Measure the result against the more-than-50% time test of Lab. Code § 515(e) and the primary-duty test of 29 C.F.R. § 541.700.
2. **Obtain missing documents.** Get the executed EX_01 with Exhibits A and B, EX_01's commission terms, and EX_14's outline. Confirm employee identities across EX_01, EX_13 and EX_14.
3. **Harmonize the break language.** Pending validation, schedule and record compliant meal and rest periods for at-risk roles, which removes § 226.7 exposure whatever the classification outcome.
4. **Pull payroll registers.** Confirm salary payment and the absence of improper deductions.
5. **Address SFA look-back exposure.** Determine SFA classification history before the EX_11 reset. Exposure runs 2–3 years under the FLSA (29 U.S.C. § 255(a)), 3 years under the Labor Code (Code Civ. Proc. § 338(a)) and 4 years under the UCL (Bus. & Prof. Code § 17208).
6. **Fix EX_02's broken formulas,** and document EX_10 as the controlling reconciliation.

# Schedule

| Field | Record conclusion |
|---|---|
| ex11_component_shift_matrix.reallocation_status | ADDONS_FOLDED_INTO_BASE |
| exemption_term_matrix.break_clause_alignment | OFFER_WAIVES_AMENDMENTS_GRANT |
| duties_salary_posture | LEVEL_MET_DUTIES_UNRESOLVED |
