**MEMORANDUM**

**TO:** Employment Litigation Partner  
**FROM:** Employment Litigation Associate  
**DATE:** February 27, 2026  
**RE:** Statutory Eligibility of Oregon Noncompetition Agreements (ORS 653.295) — Former Sales Employees A, B, C, and D

# Enforcement — $119,541

## Controlling Oregon Statutory Framework

Under Oregon Revised Statutes (**ORS**) **653.295** (as amended by SB 169, Or. Laws 2021, ch. 595, effective January 1, 2022, and in force as of February 27, 2026), a noncompetition agreement entered into on or after January 1, 2022—including all four January 2024 agreements here—is **void and may not be enforced** by an Oregon court unless every statutory prerequisite is satisfied. This analysis addresses statutory eligibility only; breach, equitable relief, and common-law reasonableness will be evaluated separately.

To enforce an unpaid noncompetition agreement as signed, **ORS 653.295(1)(a)–(e)** and **(2)** require:

1. **Advance Written Offer Notice (`ORS 653.295(1)(a)(A)`):** The employer must inform the employee in a written employment offer received at least **two weeks (14 days)** before the first day of employment that a noncompetition agreement is required as a condition of employment (or execute it upon a bona fide advancement). All four employees received compliant written offers three weeks (21 days) before starting in January 2024.
2. **Exempt Duties Status (`ORS 653.295(1)(b)`):** The employee must be an exempt executive, administrative, or professional employee described in **ORS 653.020(3)**—paid on a salary basis, performing predominantly intellectual, managerial, or creative tasks, and exercising discretion and independent judgment. **A, C, and D** satisfy this requirement as salaried sales department heads who spent nearly all their time managing full-time staff and independently making hiring, dismissal, and budget decisions. **B fails `(1)(b)`**: despite receiving a fixed salary, B performed routine scripted inside sales, supervised nobody, and referred every discretionary decision to a manager.
3. **Protectable Interest (`ORS 653.295(1)(c)(B)`):** All four employees had restricted access to the client's confidential sales plans and competitively sensitive pricing data, satisfying the statutory protectable-interest requirement.
4. **Annual Compensation Benchmark (`ORS 653.295(1)(d)`):** At termination, the employee's annual gross salary and commissions, calculated on an annual basis, must **exceed** $100,533, adjusted annually for inflation under the BLS Consumer Price Index for All Urban Consumers (CPI-U), West Region (All Items) for the calendar year preceding termination. Because all four employees separated on **January 15, 2026**, the applicable published 2026 annual benchmark is **$119,541** (adjusted upward from $116,427 in 2025). Because the statute requires compensation that strictly **exceeds** the benchmark, total annual gross salary and commissions must be at least **$119,541.01**. **B ($130,034), C ($125,024), and D ($128,024)** satisfy `(1)(d)`; **A ($118,021)** fails `(1)(d)` and would require an additional **$1,520.01** in annual base pay (with commissions unchanged) to satisfy the pay test alone.
5. **Post-Separation Signed Copy (`ORS 653.295(1)(e)`):** The employer must provide the employee a signed, written copy of the noncompetition agreement terms within **30 days** after termination. Measuring 30 calendar days from January 15, 2026 yields a common private-delivery deadline of **February 14, 2026** (private statutory delivery under ORS 653.295(1)(e) is not extended by court or procedural-statute weekend/holiday rules under ORS 174.120). **A, B, and C** timely received complete signed copies on January 20, 2026 (5 days post-separation). **D** did not receive a signed copy until **February 24, 2026** (40 days post-separation, 10 days late), rendering D's covenant void under `(1)(e)`.
6. **Maximum Duration (`ORS 653.295(2)`):** Each agreement's six-month restricted period complies with the 12-month statutory cap.

## Written Payment Commitment ("Garden Leave") Comparison (`ORS 653.295(7)`)

Under **ORS 653.295(7)**, *"Notwithstanding subsection (1)(b) and (d) of this section,"* a noncompetition agreement is enforceable for its full term (up to 12 months) if the employer **agrees in writing** to provide the employee, for the restricted period, the greater of: (a) at least **50% of the employee's annual gross base salary and commissions** at termination, or (b) **50% of the inflation-adjusted benchmark** (**$59,770.50** annualized for 2026). Critically, subsection (7) excuses **only `(1)(b)` and `(1)(d)`**; it does **not** excuse noncompliance with `(1)(a)`, `(1)(c)`, or `(1)(e)`.

## Summary of Employee Statutory Outcomes

| Employee | Annual Gross (USD) | Pay Test Top-Up (USD) | Failing Element(s) as Signed | Enforceable as Signed | Enforceable Only with Written Payment Commitment | Minimum Annualized Guarantee (USD) | 6-Month Cost (USD) |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| **A** | $118,021.00 | $1,520.01 | `(1)(d)` compensation below $119,541 | No | **Yes** (`ORS 653.295(7)` cures `(1)(d)`) | $59,770.50 | $29,885.25 |
| **B** | $130,034.00 | $0.00 | `(1)(b)` non-exempt duties (`ORS 653.020(3)`) | No | **Yes** (`ORS 653.295(7)` cures `(1)(b)`) | $65,017.00 | $32,508.50 |
| **C** | $125,024.00 | $0.00 | None | **Yes** | N/A (already enforceable unpaid) | N/A | $0.00 |
| **D** | $128,024.00 | $0.00 | `(1)(e)` late copy (Feb. 24 vs. Feb. 14, 2026) | No | **No** (`neither`; `(1)(e)` uncurable) | N/A | N/A |

# Compensation — 103

## Reconciliation of Gong Exports and Commission Audit

Reconciling all four assigned Gong tracker exports (`6d10ffc8_EX_02_structured.csv`, `54511ff3_EX_02_structured.csv`, `EX_02_structured.csv`, and `ccf034e8_EX_02_structured.csv`) under the client's commission rider yields **1,440 distinct Call IDs** across 1,440 data rows with zero cross-tracker duplication and no intra-tracker duplicates (the single `[REDACTED-CARD]` entry in Employee A's tracker has `SFA Compliance = 0` and is not a candidate). Applying the rider's candidate rule (`SFA Compliance > 0`), direct-credit rule (`SFA Multiple Banks = 0`), exclusion rule, and reinstatement rule (`JFA Monthly Revenue > 0`) produces **103 unique credited calls** across all four portfolios (`commission_audit.csv` attached):

| Employee | Assigned Tracker (`doc_id`) | Candidates | Final Exclusions | Reinstated | Credited Calls | Commission ($1/call) | Annual Base (USD) | Annual Gross (USD) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **A** | `6d10ffc8_EX_02_structured.csv` | 26 | 5 | 3 | 21 | $21.00 (below $1,000 cap) | $118,000.00 | $118,021.00 |
| **B** | `54511ff3_EX_02_structured.csv` | 36 | 2 | 10 | 34 | $34.00 | $130,000.00 | $130,034.00 |
| **C** | `EX_02_structured.csv` | 26 | 2 | 3 | 24 | $24.00 | $125,000.00 | $125,024.00 |
| **D** | `ccf034e8_EX_02_structured.csv` | 28 | 4 | 3 | 24 | $24.00 | $128,000.00 | $128,024.00 |
| **Total** | **All 4 Trackers** | **116** | **13** | **19** | **103** | **$103.00** | **$501,000.00** | **$501,103.00** |

## Representative Supporting Tracker Records

- **Final Exclusion (`excluded`):** In `6d10ffc8_EX_02_structured.csv`, `row:4`, Call ID `1571456890778215187` records `SFA Compliance = 1` (candidate), `SFA Multiple Banks = 2` (non-zero, initially excluded), and `JFA Monthly Revenue = 0` (not positive, no reinstatement), resulting in a final exclusion.
- **Reinstatement (`reinstated`):** In `54511ff3_EX_02_structured.csv`, `row:4`, Call ID `3615369439596576480` records `SFA Compliance = 1` (candidate), `SFA Multiple Banks = 2` (non-zero), and `JFA Monthly Revenue = 1` (positive), reinstating the call for credit.
- **Direct Credit Examples:** In `EX_02_structured.csv`, `row:2`, Call ID `2376235373274586955` (`SFA Compliance = 1`, `SFA Multiple Banks = 0`) and in `ccf034e8_EX_02_structured.csv`, `row:8`, Call ID `5103701964280857084` (`SFA Compliance = 1`, `SFA Multiple Banks = 0`) earn direct credit.

## Transcript Coverage Audit for Payroll

Both transcript exports (`EX_01_structured.csv` and `ccb933d5_EX_01_structured.csv`) supply context only and generate no commissions. Ignoring `[REDACTED-CARD]` redaction markers, the two transcript files combined contain **44 distinct digit-only `callId` strings**, and **all 44** appear in none of the four trackers (`unmatched_transcript_count = 44`). Payroll should verify whether those 44 legacy/context calls belong to an archived export period outside the commission trackers.

# Recommendation

1. **Limit Any Noncompete Injunction Filing to Employee C:** As signed, **only Employee C's** noncompetition agreement is statutorily eligible for enforcement in Oregon state court under ORS 653.295. We should proceed immediately to evaluate breach, common-law reasonableness, and irreparable harm against **C**, and refrain from pleading noncompete claims against **A, B, or D**, whose signed agreements are void and unenforceable under ORS 653.295(1).
2. **Protect Confidential Sales Plans and Pricing Data via Alternative Remedies for A, B, and D:** Under **ORS 653.295(5)**, the statutory invalidity of A's, B's, and D's noncompetes does not impair independent remedies to protect trade secrets or confidential proprietary information. We should send tailored preservation and cease-and-desist notices to A, B, and D reminding them of confidentiality obligations and evaluate trade-secret claims under the Oregon Uniform Trade Secrets Act (**ORS 646.461 et seq.**) and any applicable nonsolicitation covenants (**ORS 653.295(4)(b)**).
3. **Full-Term Written Payment Commitment Budget (`$62,393.75`):** Under the counterfactual scenario in which the employer executed a binding written payment commitment at signing covering the full six-month restricted period under **ORS 653.295(7)**, both **A** ($59,770.50 annualized -> **$29,885.25** for six months) and **B** ($65,017.00 annualized -> **$32,508.50** for six months) would become statutorily enforceable, while **D** would remain void due to late copy delivery under `(1)(e)`. The combined minimum full-term payment budget for A and B (whole months, no interim rounding, excluding litigation expenses) is **$62,393.75**.
4. **Prospective Compliance Overhaul:** Before future separations, the client should (a) annually benchmark exempt Oregon employees' base pay against the updated Oregon CPI-U threshold (note that a **$1,520.01** base-salary increase for A would have preserved an unpaid covenant and avoided a $29,885.25 garden-leave cost), (b) verify **ORS 653.020(3)** duties compliance before relying on unpaid noncompetes for sales roles, (c) evaluate binding written garden-leave provisions at hire where economically warranted, and (d) automate delivery and receipt-tracking of signed noncompete copies immediately upon termination so the 30-day statutory deadline under **ORS 653.295(1)(e)** is never missed again.
