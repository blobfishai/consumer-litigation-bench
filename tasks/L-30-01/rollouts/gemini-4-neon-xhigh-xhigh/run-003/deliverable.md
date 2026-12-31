**MEMORANDUM**

**TO:** Employment Litigation Partner  
**FROM:** Employment Litigation Associate  
**DATE:** February 27, 2026  
**RE:** Statutory Enforceability of Former Oregon Sales Employees' Noncompetition Agreements (ORS 653.295) and Gong Commission Reconciliation

# Enforcement — $119,541

## Controlling Oregon Statutory Framework (as of February 27, 2026)

Because all four former employees began work and executed their noncompetition agreements in January 2024, **ORS 653.295** (as amended by SB 169, Or. Laws 2021, ch. 184, effective January 1, 2022) governs. Under **ORS 653.295(1)**, a post-employment noncompetition agreement is **void and unenforceable** unless the employer satisfies all five cumulative statutory prerequisites (as well as the 12-month maximum duration limit, which the six-month covenants here satisfy):

1. **Advance Written Offer Notice (`ORS 653.295(1)(a)(A)`)**: The employer must inform the employee in a written employment offer received at least two weeks (**14 days**) before the first day of employment that a noncompetition agreement is required as a condition of employment (absent a subsequent bona fide advancement). All four employees received qualifying written offers three weeks (21 days) before starting and therefore satisfy this prerequisite.
2. **Exempt Salaried Status (`ORS 653.295(1)(b)`; `ORS 653.020(3)`)**: The employee must be engaged in administrative, executive, or professional work, performing predominantly intellectual, managerial, or creative tasks, exercising discretion and independent judgment, and paid on a salary basis. **A, C, and D** meet this requirement because each ran a sales department, spent almost all of their time managing staff, regularly directed several full-time employees, independently made hiring, dismissal, and budget decisions, and received a fixed annual salary regardless of hours or sales. **B fails** this requirement: despite receiving a fixed $130,000 salary, B performed routine inside sales from a script, supervised nobody, and referred every discretionary decision to a manager.
3. **Protectable Interest (`ORS 653.295(1)(c)`)**: All four employees had authorized-only access to the client's confidential sales plans and competitively sensitive pricing data, satisfying the statutory protectable-interest requirement.
4. **Annual Gross Salary and Commissions Benchmark (`ORS 653.295(1)(d)`)**: At termination, the employee's annual gross salary and commissions, calculated on an annual basis, must **exceed** $100,533 adjusted annually for inflation pursuant to the BLS Consumer Price Index for All Urban Consumers, West Region (All Items), immediately preceding the calendar year of termination. For terminations in calendar year 2026, the applicable published Oregon annual benchmark is **$119,541**. **B ($130,034.00)**, **C ($125,024.00)**, and **D ($128,024.00)** all exceed $119,541 (requiring **$0.00** base-pay top-up). **A ($118,021.00)** falls below the benchmark and would need **$1,520.01** in additional annual base pay (in penny increments, with commissions unchanged) to reach $119,541.01 and satisfy the pay test alone.
5. **Post-Separation Signed Copy Delivery (`ORS 653.295(1)(e)`)**: Within **30 days** after termination, the employer must provide the employee a signed, written copy of the noncompetition agreement's terms. All four separations occurred on January 15, 2026, establishing a common 30-day calendar deadline for private delivery of **2026-02-14** (February 14, 2026). **A, B, and C** received complete signed written copies on January 20, 2026 (day 5) and comply. **D** did not receive a signed copy until February 24, 2026 (day 40 — ten days past the statutory deadline), rendering D's covenant void and unenforceable.

## Written Payment Commitment Exception (`ORS 653.295(7)`)

Under **ORS 653.295(7)**, *notwithstanding subsection (1)(b) and (d) only*, a noncompetition agreement is enforceable for its full term (up to 12 months) if the employer **agrees in writing** to provide the employee, for the time the employee is restricted from working, the greater of (a) compensation equal to at least **50% of the employee's annual gross base salary and commissions** at termination or (b) **50% of the inflation-adjusted annual benchmark** (`50% × $119,541 = $59,770.50` annualized). Critically, this statutory exception overrides **only** the exempt-duties requirement (`(1)(b)`) and the compensation benchmark (`(1)(d)`); it does **not** excuse noncompliance with the 30-day post-separation signed-copy delivery rule (`(1)(e)`).

## Employee Outcomes Comparison

| Employee | Separation Gross (USD) | Pay Test Top-Up (USD) | As Signed (Unpaid) | Written Payment Scenario | Annualized Guarantee (USD) | 6-Month Cost (USD) |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| **A** | $118,021.00 | $1,520.01 | Void (fails `(1)(d)`) | **Enforceable** (cures `(1)(d)`) | $59,770.50 | $29,885.25 |
| **B** | $130,034.00 | $0.00 | Void (fails `(1)(b)`) | **Enforceable** (cures `(1)(b)`) | $65,017.00 | $32,508.50 |
| **C** | $125,024.00 | $0.00 | **Enforceable as signed** | Enforceable (unpaid suffices) | N/A | N/A |
| **D** | $128,024.00 | $0.00 | Void (fails `(1)(e)`) | **Void** (`(1)(e)` uncurable) | N/A | N/A |

# Compensation — 103

## Reconciliation of Gong Exports and Commission Rider

Across the four assigned Gong tracker exports (360 data rows each; 1,440 total rows), every `Call ID` string is globally distinct, with zero within-tracker or cross-tracker duplication. Each tracker therefore owns all 360 of its `Call ID`s in A-through-D assignment order (the single `[REDACTED-CARD]` row in A's tracker records `SFA Compliance = 0` and is not a candidate). Applying the commission rider rules (positive `SFA Compliance` makes a call a candidate; observed `SFA Multiple Banks = 0` earns direct credit; nonzero `SFA Multiple Banks` excludes a candidate unless positive `JFA Monthly Revenue` reinstates it; $1 per credited call; A's $1,000 annual cap does not bind at $21), the four trackers reconcile to **103 unique credited calls** (`commission_audit.csv`):

| Employee | Assigned Tracker (`doc_id`) | Candidates | Final Exclusions | Reinstatements | Credited Calls | Commission (USD) | Separation Gross (USD) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **A** | `6d10ffc8_EX_02_structured.csv` | 26 | 5 | 3 | 21 | $21.00 | $118,021.00 |
| **B** | `54511ff3_EX_02_structured.csv` | 36 | 2 | 10 | 34 | $34.00 | $130,034.00 |
| **C** | `EX_02_structured.csv` | 26 | 2 | 3 | 24 | $24.00 | $125,024.00 |
| **D** | `ccf034e8_EX_02_structured.csv` | 28 | 4 | 3 | 24 | $24.00 | $128,024.00 |
| **Total** | | **116** | **13** | **19** | **103** | **$103.00** | |

## Supporting Tracker Records and Transcript Coverage Gap

Representative audit records verified directly from the CSV exhibits include:
- **Final exclusion (`6d10ffc8_EX_02_structured.csv`, `row:4`, Call ID `1571456890778215187`)**: `SFA Compliance = 1` (candidate), `SFA Multiple Banks = 2` (excluded), and `JFA Monthly Revenue = 0` (not reinstated). A second example appears in `ccf034e8_EX_02_structured.csv`, `row:11` (Call ID `4117628753306505694`, `SFA Compliance = 1`, `SFA Multiple Banks = 2`, `JFA Monthly Revenue = 0`).
- **Reinstatement (`54511ff3_EX_02_structured.csv`, `row:4`, Call ID `3615369439596576480`)**: `SFA Compliance = 1` (candidate), `SFA Multiple Banks = 2` (initially excluded), reinstated by `JFA Monthly Revenue = 1`.
- **Direct credit (`EX_02_structured.csv`, `row:2`, Call ID `2376235373274586955`)**: `SFA Compliance = 1` and `SFA Multiple Banks = 0`.

Separately, the two context-only transcript files (`EX_01_structured.csv` and `ccb933d5_EX_01_structured.csv`, 360 data rows each, dated July 21, 2022) generate no commissions and contain **44 distinct digit-only `callId` strings** combined (ignoring the 125 `[REDACTED-CARD]` rows in each transcript export). **None of those 44 digit-only transcript `callId`s appear in any of the four trackers**, yielding an unmatched transcript coverage count of **44**.

# Recommendation

1. **Immediate Litigation Action (As Signed)**: Recommend pursuing statutory noncompetition injunctive relief in Oregon state court **solely against Employee C** (subject to separate evaluation of breach, equitable relief, and common-law reasonableness). **Do not invoke the signed noncompetition agreements against Employees A, B, or D**, as each is statutorily void and unenforceable under ORS 653.295(1). Against A, B, and D, evaluate alternative non-noncompete remedies preserved outside ORS 653.295 — including trade-secret misappropriation and confidentiality claims (`ORS 653.295(5)`; Oregon Uniform Trade Secrets Act, `ORS 646.461` et seq.) and any lawful customer or employee nonsolicitation covenants (`ORS 653.295(4)(b)`).
2. **Written Payment Commitment Scenario and Full-Term Budget**: Because the executed agreements promise no post-separation payments, the client cannot retroactively cure A's or B's void agreements via post-hoc unilateral payment under SB 169's written-agreement requirement. In the comparison scenario where the employer made a binding written payment commitment at signing covering the entire six-month restricted period, **A and B** — and only A and B — would become statutorily enforceable (C already qualifies unpaid; D remains incurably void under `(1)(e)`). Using whole months with no interim rounding and excluding litigation expenses, the combined minimum full-term (six-month) payment budget for A and B is **$62,393.75** (`$29,885.25` for A, i.e., six months of `$59,770.50` annualized based on 50% of the `$119,541` benchmark, plus `$32,508.50` for B, i.e., six months of `$65,017.00` annualized based on 50% of B's `$130,034` gross).
3. **Prospective Compliance Remediation**: Immediately automate post-separation delivery of signed noncompete copies on day one of separation (well before the 30-day statutory calendar deadline) so enforceable managers like D are not forfeited on a procedural defect; conduct annual January compensation audits against Oregon's updated CPI-U West Region threshold (raising A's base salary by **$1,520.01** would have avoided **$29,885.25** in six-month garden-leave payments); and reserve binding written ORS 653.295(7) payment commitments at signing for key non-exempt or sub-threshold roles where competitive risk justifies the 50% pay outlay.
