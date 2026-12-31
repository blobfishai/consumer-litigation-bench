**To:** Employment litigation partner

**Date:** February 27, 2026

**Re:** Oregon sales departures: which noncompetes satisfy ORS 653.295

Only C's noncompete can be invoked as signed. If the employer had committed in writing at signing to pay A and B during the restricted period, theirs would qualify too, at a minimum cost of $62,393.75 for the full six months. D's fails either way, because the signed copy reached D ten days late and a payment commitment does not cure that.

This memo covers statutory eligibility only. "Eligible" means the covenant satisfies ORS 653.295. It does not address breach, equitable relief or common-law reasonableness.

# Enforcement — $119,541

ORS 653.295 makes a noncompete signed on or after January 1, 2022 void and unenforceable unless it meets five conditions:

- **Notice, subsection (1)(a).** The employee received a written offer at least two weeks (14 days) before the first day of work saying the noncompete was a condition of employment.
- **Exempt role, subsection (1)(b).** The employee fits ORS 653.020(3): a salaried executive, administrative or professional employee whose work is mainly managerial, intellectual or creative and who exercises independent judgment.
- **Protectable interest, subsection (1)(c).** The employee had access to trade secrets or to competitively sensitive information such as sales plans.
- **Pay, subsection (1)(d).** Annual gross salary and commissions at termination exceed an inflation-adjusted benchmark. The published figure for 2026 terminations is $119,541 (see the cite-check note at the end).
- **Signed copy, subsection (1)(e).** The employer provided a signed, written copy of the terms within 30 days after termination.

Subsection (2) also caps the term at 12 months. All four agreements run six months, all four offers arrived three weeks before the start date, and all four employees had access to confidential sales plans and pricing data. The other three conditions decide the outcome.

| Employee | Exempt role | Gross pay at separation | Signed copy received | As signed | With payment promised at signing |
| --- | --- | ---: | --- | --- | --- |
| A | Yes | $118,021 | January 20 | Not eligible | Eligible |
| B | No | $130,034 | January 20 | Not eligible | Eligible |
| C | Yes | $125,024 | January 20 | Eligible | Eligible, payment not needed |
| D | Yes | $128,024 | February 24 | Not eligible | Not eligible |

- **A** ran a sales department and is exempt, but A's pay falls short. Pay must exceed the benchmark, so A needed another $1,520.01 in annual base salary. A would have cleared the 2025 benchmark of $116,427, but the year of termination controls.
- **B** earns enough, but scripted inside sales with nobody to supervise and no independent decisions is not exempt work.
- **C** meets every condition.
- **D** meets every condition except the signed copy, which was due February 14, 2026 and arrived February 24. The due date was a Saturday, but D's copy would be late even if the deadline moved to the next business day, February 17.

**What a payment commitment would do.** Under ORS 653.295(6), an employer's written agreement to pay the employee during the restricted period takes the place of the exempt-role and pay conditions, and nothing else. That cures A's pay shortfall and B's non-exempt role, but not D's late copy. The payment must be at least half the employee's annual gross base salary and commissions, or half the benchmark, whichever is greater.

| Employee | Half of own pay | Half of benchmark | Annualized guarantee | Six months |
| --- | ---: | ---: | ---: | ---: |
| A | $59,010.50 | $59,770.50 | $59,770.50 | $29,885.25 |
| B | $65,017.00 | $59,770.50 | $65,017.00 | $32,508.50 |
| **Total** | | | **$124,787.50** | **$62,393.75** |

# Compensation — 103

The rider credits 103 distinct calls at one dollar each. A call is a candidate if its SFA Compliance reading is positive. A candidate earns credit if SFA Multiple Banks is zero, or if positive JFA Monthly Revenue reinstates it. As instructed, every tracker call counts regardless of export date. The same counts are in commission_audit.csv.

| Employee | Assigned tracker | Candidates | Final exclusions | Reinstated | Credited |
| --- | --- | ---: | ---: | ---: | ---: |
| A | 6d10ffc8_EX_02_structured.csv | 26 | 5 | 3 | 21 |
| B | 54511ff3_EX_02_structured.csv | 36 | 2 | 10 | 34 |
| C | EX_02_structured.csv | 26 | 2 | 3 | 24 |
| D | ccf034e8_EX_02_structured.csv | 28 | 4 | 3 | 24 |
| **Total** | | **116** | **13** | **19** | **103** |

Two rows in A's tracker show the rule at work. Call 1571456890778215187 (row 4) has a Multiple Banks reading of 2 and zero revenue, so it is excluded. Call 5660207667408016990 (row 31) has the same Multiple Banks reading but a revenue reading of 1, so it is reinstated. No call ID repeats within a tracker or appears in more than one, so there were no duplicates to resolve.

The commissions do not change who is eligible. B, C and D exceed the benchmark on base salary alone, and A would fall short even at the $1,000 commission cap. Commissions affect the payment budget only through B's guarantee, which they raise by $17 a year.

**Transcript coverage, for payroll.** None of the transcript record has a corresponding tracker entry. The two transcript files contain 44 distinct digit-only call IDs, and none of the 44 appears in any of the four trackers. The files' batch dates run from August 2020 to July 2022, before any of the four started work. Another 250 of the 720 transcript rows show a redaction marker in place of a call ID and are not part of the 44.

# Recommendation

Pursue a noncompete claim against C only, and leave A, B and D out of it. C's restriction ends July 15, 2026, so your separate review of breach, equitable relief and reasonableness should start with C now.

The full-term budget for the payment scenario is **$62,393.75**: $29,885.25 for A and $32,508.50 for B. C needs no payment, and paying D would accomplish nothing under the statute. The budget prices a commitment made at signing, which these agreements do not contain. ORS 653.295(6) does not say when the employer must agree in writing, so the client should not offer A or B payment now on the assumption that it would revive their covenants. That question needs research first.

**Next action.** Ask the client for C's proof file: the written offer and the date C received it, the signed agreement, proof of the January 20 delivery, payroll records, and evidence of C's management duties and access to sales plans and pricing data.

**Cite-check before filing.** The file contained no legal sources, so the statute and the benchmark figures are stated from my own knowledge and have not been checked against a source. Confirm the current text of ORS 653.295 and the 2026 figure published by the Oregon Bureau of Labor and Industries. C stays eligible as long as that figure is below $125,024. A's result, A's shortfall and the budget are more sensitive to it. The 2025 noncompete legislation I am aware of, SB 951, concerns medical licensees and does not reach these employees.
