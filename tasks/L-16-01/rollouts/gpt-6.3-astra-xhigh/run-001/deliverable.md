# Analysis

**Meridian Capital Advisory · L-16-01 · 2024-06-29**

**To** Senior Litigation & Regulatory Counsel  
**From** Outside Defense and Regulatory Counsel  
**Re** Advisor training, sales incentives and FTC Act § 5 exposure

**Assessment — MIXED.** Meridian should acknowledge the written rewards for obtaining signatures and the defects in its tracking sheet. The deck ties all three weekly places to signed contracts. The ledger shows a 56-ball discrepancy over two weeks, but the record never connects those balls to the contest or a consumer statement. The written evidence supports an incentive to close sales. It leaves both deception and individual knowledge unresolved.

## What the contest rewarded

The September challenge pairs advisors and bases overall results on points (EX_04, slides 1–3). Slide 4 awards five points per signed contract. Weekly team rank by signed contracts alone earns 15, 10 and 5 more points for first through third, or **30 podium points**. Leading in PAs earns a 10-point bonus and leading in CR conversions earns another 10. Those bonuses can affect overall standings without changing the contract ranking. Slides 3 and 5 list month-end team awards of $200 and $100, **$300 before splitting**. The $100 and $50 per-person amounts describe the same awards. The deck specifies lunch and cash and identifies no watch.

The weekly contract leader earns lunch, with announcement the following Monday morning (EX_04, slides 5, 11). EX_02, Tracking!A2:B23, shows 18 Monday–Saturday sessions from **2023-08-07 through 2023-08-26**. Applying that rule to the final Saturday yields **2023-08-28**. This is a calendar calculation only. The deck says September and lists ten people in five pairs (slides 1, 6–10). Tracking!C1:K1 contains nine surrogate headers. No crosswalk ties the groups together or converts balls into signed contracts. The packet does not verify any announcement, winner or payment.

## Independent reconciliation of EX_02

I used DuckDB to sum the nine advisor columns C–K across dated rows only, excluding the Bonus Ball field in L, summaries in M and all subtotal rows. A second calculation by advisor confirmed 54 numeric entries per week. For the stated figures I separately added the nine individual TOTAL BALLS entries in each of rows 17 and 25.

- **Week 1.** Tracking!C2:K7 sums to **47**, agreeing with C8:K8. The separate row 9 has only eight numeric advisor entries and a blank K9. M9 reports 23.
- **Week 2.** C10:K15 sums to **65**. C17:K17 contains 3, 2, 1, 8, 4, 1, 6, 2 and 3, totaling **30**. Daily less stated is **+35**.
- **Week 3.** C18:K23 sums to **44**. C25:K25 contains 3, 1, 3, 8, 0, 1, 1, 3 and 3, totaling **23**. Daily less stated is **+21**.

Weeks 2 and 3 yield **109 − 53 = +56**. All daily rows sum to 156. Party-693D (F1) accounts for **28** (7 + 11 + 10) and Party-D171 (J1) for **17** (2 + 9 + 6).

The weekly formulas and the summary cells fail separately. C16 reads `=SUM(C11:C16)`, omitting opening row 10 and including itself. C24 reads `=SUM(C20:C25)`, omitting rows 18–19 and including itself and the stated balls row. Both patterns extend through K and return `#VALUE!`. M17 instead sums C18:K18, the next opening day, returning 5. M25 sums C27:K27 beyond the populated block, returning 0. Neither summary measures its own row. No supplied rule explains how daily activity translates into stated balls. The omitted days account for 7 and 17 daily units respectively, short of the 35 and 21 differences. The errors undermine reliance on the workbook but do not establish manipulation, withheld awards or loss.

## Training evidence and regulatory judgment

EX_01 (¶¶6, 12–13) instructs staff to put the client’s phone number in the invitation’s Location field and request permission to view the senior advisor’s calendar. Access depends on acceptance. EX_06 (¶¶2, 4–13) directs staff to select the 2018 limited power of attorney template in a notarization workflow. These instructions establish a process. They do not establish any client’s assent, execution or completed notarization.

EX_07, Sheet1!A5, A32, A45, A52 and A60, lists a manual, Salesforce, Five9, error prevention and computer role play. No readable agenda entry identifies a threshold pull. Surrogate labels cannot supply that content. EX_01 ¶8 leaves the invitation body to the sender. EX_02, Guide!A1:B3, supplies references and a redacted passcode. None of the five exhibits provides a full advisor script, competing script texts, playable recording or admission transcript. Counsel cannot resolve the alleged script conflict or attribute an admission.

Under FTC Act § 5(a)(1), 15 U.S.C. § 45(a)(1), the deception inquiry asks whether a representation, omission or practice is likely to mislead a reasonable consumer in context on a matter likely to affect choice or conduct. The full net impression controls. Subjective intent is unnecessary for basic deception. The rewards and daily scorekeeping (EX_04, slides 4, 11) give a regulator evidence of pressure to close. The scope of delegated authority could affect a customer’s decision to sign. No consumer exchange here shows an advisor misstating or concealing that scope, and nothing links a template selection to a scored contract. Routine scheduling and template instructions also fit ordinary administration.

For individual exposure, identify who directly participated in the challenged practice or had authority to control it. Scorekeeping alone supplies no such link. For a theory requiring scienter, the packet discloses no warning, approval of a false statement or instruction to persist that would support actual knowledge, reckless indifference to truth or conscious avoidance of a high probability of fraud.

**Recommended next steps.** Preserve native workbook versions and scoring instructions before correcting formulas in a copy. Seek the roster crosswalk and award records, then match dated scripts, recordings and disclosures to executed authorizations and supervisory reviews. Prioritize what customers heard before signing and who knew of any discrepancy.

# Schedule

| Field | Record conclusion |
|---|---|
| contest_span_and_podium_audit.second_week_total_formula | SKIPS_OPENING_DAY_SELF_SUM |
| podium_metric_posture | CONTRACT_RANK_SETS_PODIUM |