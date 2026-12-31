**MEMORANDUM**

**TO:** Employment Litigation Partner  
**FROM:** Litigation Associate  
**DATE:** February 27, 2026  
**RE:** Statutory Eligibility of Oregon Noncompetition Agreements (Employees A–D) and Gong Commission Reconciliation

# Enforcement — $119,541

## Controlling Oregon Law (as of February 27, 2026)

Under **ORS 653.295** (as amended by SB 169, effective January 1, 2022), a noncompetition agreement between an employer and an employee is **void and unenforceable** unless the employer satisfies every statutory prerequisite of **ORS 653.295(1)(a)–(e)** and the restriction does not exceed **12 months** from termination (**ORS 653.295(3)**):

1. **Advance Written Offer Notice — ORS 653.295(1)(a)(A):** The employer must notify the employee in a written employment offer received at least **two weeks (14 days)** before the first day of employment that a noncompetition agreement is a condition of employment (unless executed upon a subsequent bona fide advancement under subsection (1)(a)(B)). All four employees received compliant written offers three weeks (21 days) before starting in January 2024 and signed at hire.
2. **Exempt Status — ORS 653.295(1)(b):** The employee must be an exempt executive, administrative, or professional employee described in **ORS 653.020(3)** (performing predominantly intellectual, managerial, or creative tasks; exercising discretion and independent judgment; and paid on a salary basis). Employees **A, C, and D** satisfy this element as salaried sales department managers who spent nearly all their time directing multiple full-time employees and making independent hiring, dismissal, and budget decisions. Employee **B** fails this element despite salaried pay because B performed routine scripted inside sales, supervised nobody, and referred every discretionary decision to a manager.
3. **Protectable Interest — ORS 653.295(1)(c)(B):** All four employees satisfy this element through restricted access to confidential sales plans and competitively sensitive pricing data.
4. **Annual Compensation Threshold — ORS 653.295(1)(d):** At separation, the employee's annual gross salary and commissions must **exceed** $100,533 adjusted annually for inflation under the BLS Consumer Price Index for All Urban Consumers, West Region (All Items) for the calendar year immediately preceding termination. For 2026 terminations, the published Oregon Bureau of Labor and Industries (BOLI) benchmark is **$119,541**, meaning gross compensation must be at least **$119,541.01**. Employees **B ($130,034.00)**, **C ($125,024.00)**, and **D ($128,024.00)** satisfy this test (top-up required: **$0.00**). Employee **A ($118,021.00)** falls short and would require an additional **$1,520.01** in annual base pay (holding $21.00 in commissions constant) to exceed the threshold.
5. **Post-Separation Signed Copy — ORS 653.295(1)(e):** Within **30 days** after termination, the employer must provide the employee a signed, written copy of the noncompetition agreement terms. Measuring 30 calendar days after the common January 15, 2026 termination date yields a private-delivery deadline of **2026-02-14** (Saturday). Because private employer-to-employee delivery is not governed by the court/procedural rollover statutes (ORS 174.120; ORCP 10) or public-office filing rules (ORS 174.125), and Saturday is not an Oregon legal holiday under ORS 187.010, no weekend or Presidents' Day extension applies. Employees **A, B, and C** received timely copies on January 20, 2026. Employee **D** did not receive a copy until February 24, 2026—40 days after separation—missing the statutory deadline (and untimely even under a next-business-day rollover to February 17, 2026).
6. **Duration — ORS 653.295(3):** The six-month restriction satisfies the 12-month statutory cap for all four employees.

## Written Payment Commitment ("Garden Leave") Scenario — ORS 653.295(7)

Under **ORS 653.295(7)**, a noncompetition agreement is enforceable for up to 12 months **notwithstanding subsections (1)(b) and (1)(d)** if the employer agrees in writing to pay the employee during the restricted period the greater of: (a) **50% of the employee's annual gross base salary and commissions** at termination, or (b) **50% of the CPI-adjusted annual benchmark** (**$59,770.50** annualized for 2026). Crucially, ORS 653.295(7) does **not** excuse noncompliance with subsection **(1)(e)** (the 30-day post-separation copy requirement).

| Employee | Annual Gross | Top-Up Needed | Signed Agreement Outcome | Written Pay Scenario Outcome | Annualized Guarantee | 6-Month Cost |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| A | $118,021.00 | $1,520.01 | Void — fails (1)(d) | Enforceable under ORS 653.295(7) | $59,770.50 | $29,885.25 |
| B | $130,034.00 | $0.00 | Void — fails (1)(b) | Enforceable under ORS 653.295(7) | $65,017.00 | $32,508.50 |
| C | $125,024.00 | $0.00 | **Enforceable as signed** | Enforceable as signed (no payment required) | N/A | $0.00 |
| D | $128,024.00 | $0.00 | Void — fails (1)(e) | **Void (neither scenario)** — (1)(e) uncurable | N/A | N/A |

- **Enforceable as signed (`unpaid`):** **Employee C** only.
- **Enforceable solely with binding written payment commitment (`guarantee_usd`):** **Employee A** (50% of the $119,541 benchmark = **$59,770.50** annualized, exceeding 50% of A's $118,021 gross = $59,010.50) and **Employee B** (50% of B's $130,034 gross = **$65,017.00** annualized, exceeding 50% of the benchmark).
- **Enforceable under neither scenario (`neither`):** **Employee D**, whose missed February 14, 2026 signed-copy deadline renders the noncompete permanently void regardless of payment.

# Compensation — 103

We reconciled all six Gong exports under the client commission rider for the commission year January 16, 2025 through January 15, 2026 (`commission_audit.csv` attached). Across the four assigned trackers (360 rows each; 1,440 total rows), every `Call ID` is distinct within and across portfolios, leaving zero cross-tracker overlaps. (Row 60 of `6d10ffc8_EX_02_structured.csv` carries the marker `[REDACTED-CARD]` with zero readings and is not a candidate.)

Applying the rider rules—positive `SFA Compliance` makes a call a candidate; observed `0` in `SFA Multiple Banks` earns direct credit; all other candidates are excluded unless positive `JFA Monthly Revenue` reinstates them; blanks carry no reading—yields **116 candidates**, **13 final exclusions**, **19 reinstatements**, and **103 unique credited calls** across all four portfolios:

| Employee | Owning Tracker (`doc_id`) | Candidates | Final Exclusions | Reinstatements | Credited Calls | Commission ($1/call) | Annual Base | Annual Gross |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | `6d10ffc8_EX_02_structured.csv` | 26 | 5 | 3 | 21 | $21.00 | $118,000.00 | $118,021.00 |
| B | `54511ff3_EX_02_structured.csv` | 36 | 2 | 10 | 34 | $34.00 | $130,000.00 | $130,034.00 |
| C | `EX_02_structured.csv` | 26 | 2 | 3 | 24 | $24.00 | $125,000.00 | $125,024.00 |
| D | `ccf034e8_EX_02_structured.csv` | 28 | 4 | 3 | 24 | $24.00 | $128,000.00 | $128,024.00 |
| **Total** | | **116** | **13** | **19** | **103** | **$103.00** | | |

Employee A's $1,000 commission cap is not reached ($21 earned). Representative tracker records supporting these classifications include:
- **Final exclusion (`6d10ffc8_EX_02_structured.csv`, `row:4`, Call ID `1571456890778215187`):** `SFA Compliance = 1`, `SFA Multiple Banks = 2`, `JFA Monthly Revenue = 0` (excluded without reinstatement).
- **Reinstatement (`54511ff3_EX_02_structured.csv`, `row:4`, Call ID `3615369439596576480`):** `SFA Compliance = 1`, `SFA Multiple Banks = 2`, `JFA Monthly Revenue = 1` (reinstated for credit).
- **Direct credit (`EX_02_structured.csv`, `row:2`, Call ID `2376235373274586955`):** `SFA Compliance = 1`, `SFA Multiple Banks = 0` (credited directly).
- **Final exclusion (`ccf034e8_EX_02_structured.csv`, `row:11`, Call ID `4117628753306505694`):** `SFA Compliance = 1`, `SFA Multiple Banks = 2`, `JFA Monthly Revenue = 0` (excluded without reinstatement).

**Transcript Coverage Gap:** Across the two context-only transcript files (`EX_01_structured.csv` and `ccb933d5_EX_01_structured.csv`, 720 rows combined), there are **44** distinct digit-only `callId` strings (excluding the `[REDACTED-CARD]` redaction marker). **All 44** digit-only transcript `callId` strings appear in none of the four assigned trackers (`unmatched_transcript_count = 44`), reflecting that the 2022 transcript exports have no overlapping call records with the 2024 tracker exports.

# Recommendation

1. **Immediate Litigation Posture (As Signed):** Recommend pursuing noncompete injunction evaluation **exclusively against Employee C**, the sole employee whose agreement satisfies ORS 653.295 as signed (restricted period runs through July 15, 2026). Advise the client **not** to seek noncompetition enforcement against **A, B, or D** under the signed agreements, which are statutorily void and unenforceable. For A, B, and D, pivot immediately to alternative protections expressly preserved by **ORS 653.295(2)** and **(4)**—specifically Oregon Uniform Trade Secrets Act claims (ORS 646.461 et seq.), confidentiality covenants protecting pricing and sales plans, and any lawful nonsolicitation agreements—and send targeted preservation and cease-and-desist notices tailored to confidential information rather than void noncompetes.
2. **Full-Term Written Payment Commitment Budget:** In the comparative scenario where the client had executed binding written ORS 653.295(7) payment commitments at signing covering the full six-month term, statutory enforceability would have expanded to cover **Employees A and B** (but still not D) at a combined six-month minimum budget of **$62,393.75** (`$29,885.25` for A + `$32,508.50` for B, calculated on whole months as `6/12` of each annualized guarantee with no interim rounding, excluding litigation expenses). Because ORS 653.295(7) requires a written agreement to pay, the client cannot unilaterally revive A's or B's void agreements post-separation.
3. **Recommended Next Actions for Prospective Compliance:** Before filing against C, complete our separate review of breach, equitable factors, and common-law reasonableness for C's six-month Oregon restriction. Concurrently, audit the client's active Oregon sales workforce: (a) adjust base pay for exempt managers near the annual BOLI threshold (a **$1,520.01** raise for A would have avoided a **$29,885.25** six-month garden-leave outlay); (b) incorporate written ORS 653.295(7) payment-election clauses at signing for critical non-exempt or sub-threshold roles; and (c) automate same-week delivery and receipt-logging of signed noncompete copies upon every termination to prevent avoidable ORS 653.295(1)(e) forfeitures like Employee D's.
