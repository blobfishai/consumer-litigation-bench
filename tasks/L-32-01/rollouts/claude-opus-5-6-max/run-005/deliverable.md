# Memorandum

**Privileged and confidential: attorney work product**

**To:** Supervising partner

**From:** Case team

**Date:** February 6, 2026

**Re:** Class certification motion and records custodian's motion to quash (S.D.N.Y.)

## Bottom line

Plaintiffs have not carried their numerosity burden on this record. Their dashboards show 22 "Condition Created" events, but nothing ties those events to applicants, over-limit accounts or paydown requirements. The condition records show one qualifying condition, $140.00 over its limit, with a blank Lead field.

We recommend three steps:

1. Oppose the motion to quash by Friday, February 13, and offer a narrower subpoena.
2. Oppose certification by Friday, February 20, for failure of proof.
3. Ask now for more time on certification, because the subpoenaed records are unlikely to arrive before February 20.

The exports look incomplete, so we should argue that plaintiffs have not proved numerosity, not that the class has one member.

## Record

Snapshot, April 1 through September 30, 2019:

- Events 22
- Overage $140.00

| Month | Events | Paydown conditions | Qualifying | Overage | Payment events | Daily dates |
|:--------|-------:|----------:|---------:|---------:|----------:|-------:|
| 2019-04 | 1 | 6 | 0 | $0.00 | $0.00 | 1 |
| 2019-05 | 0 | 14 | 0 | $0.00 | $0.00 | 2 |
| 2019-06 | 2 | 14 | 0 | $0.00 | $0.00 | 1 |
| 2019-07 | 3 | 11 | 1 | $140.00 | $0.00 | 2 |
| 2019-08 | 7 | 3 | 0 | $0.00 | $5,849.84 | 1 |
| 2019-09 | 9 | 4 | 0 | $0.00 | $0.00 | 2 |
| Total | 22 | 52 | 1 | $140.00 | $5,849.84 | 9 |

A condition qualifies if it is a nondeleted Paydown Required condition, created in the period, on an account whose recorded balance exceeds a positive recorded limit.

**Dashboards.** The three action exports contribute 7, 7 and 8 events. Each event row shows only a status, a timestamp and a count of one. The Lead, name, email and business-name fields are blank throughout, and there is no field for condition type, balance or limit. No in-period timestamp repeats, but three pairs fall 3 to 32 seconds apart in different exports and may be repeat activity on one file. An event is not a proxy for an applicant.

**Condition records.** The condition export has 62 conditions for the period. Of these, 52 are Paydown Required, and none is marked deleted. Fifty are below their limits, one is exactly at its limit, and one is over: created July 29, 2019, with a $4,140 balance on a $4,000 limit. Counting the at-limit account would add one condition and one Lead key but no dollars, and would not change our conclusion.

**Reconciliation.** The two sources do not track each other. May has 14 paydown conditions and no events; September has 4 conditions and 9 events. Only 6 of the 22 events fall within a minute of any exported condition. One comes four seconds after the qualifying condition, but without a shared key that is not a match.

**Payments.** The dashboards show one dated Payment event in the period: $5,849.84 on August 21, 2019. It identifies no payor, applicant or condition. It also exceeds the qualifying account's entire balance, so it is unlikely to be that paydown. Another Payment row has no date or amount. The daily series reads zero on all 9 of its in-period dates, but it covers only every twentieth day and skips August 21. No Paydown Required record shows a post-paydown balance. We can say the record contains one unlinked payment event. We cannot say class members paid that amount, or that they paid nothing. The number of applicants and the amount actually paid down are both indeterminate.

**Limits that cut against us.** The condition export appears to be partial. Most dashboard events have no exported condition near them, and the 62 in-period records are spread across a range of 3,462 Condition ID numbers. Scaling one qualifying condition across that range gives roughly 56. That is not evidence, because it rests on a single observation and unknown sampling, but it means complete records could change the answer. The balances and limits are also "current" values. The qualifying record was last modified 17 days after it was created, so its status when the paydown was required is unproven.

**Sources.** Conditions: 25cfe070_EX_01_structured.csv (qualifying condition at row 3, at-limit condition at row 2). Action exports: EX_01_structured.csv (dated Payment at row 213, undated Payment at row 229), 263f9d03_EX_01_structured.csv and 623894f8_EX_01_structured.csv. Daily series: 8a5ff032_EX_01_structured.csv. Monthly counts by export are in support.csv.

## Strategy

**Certification: oppose.** Plaintiffs must prove by a preponderance that joinder of all members is impracticable. Fed. R. Civ. P. 23(a)(1); *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350-51 (2011); *Teamsters Local 445 Freight Division Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008). We would argue, in order:

1. Dashboard events count system activity, not people or over-limit accounts.
2. Even if every event were a different class member, 22 is below the 40 at which the Second Circuit presumes numerosity. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995).
3. The only account-level evidence shows one qualifying condition and no identifiable applicant.
4. Nothing links payments to requirements, which undercuts common proof of injury. Plaintiffs must also show that the named plaintiffs themselves had qualifying conditions.

Plaintiffs will likely cite *Robidoux v. Celani*, 987 F.2d 931, 935-36 (2d Cir. 1993), which does not require an exact count and allows smaller classes where joinder is impracticable. Our answer is that an estimate still needs evidence of over-limit accounts. Support the brief with an analyst's declaration attaching the monthly schedule. A denial can be revisited before final judgment under Rule 23(c)(1)(C), so prepare for a renewed motion.

**Motion to quash: oppose, but narrow.** As movant, the custodian bears the burden of showing undue burden or another Rule 45(d)(3) ground. *Concord Boat Corp. v. Brunswick Corp.*, 169 F.R.D. 44, 48 (S.D.N.Y. 1996). The records are relevant under Rule 26(b)(1) because plaintiffs rely on extracts that cannot be tested without them. Breadth is our exposure: Rule 45(d)(1) requires us to take reasonable steps to avoid undue burden.

- By February 10, offer a subpoena limited to April through September 2019, named fields and coded applicant keys in place of names, with a protective order, a reasonable return date and cost-sharing if production is expensive.
- If that fails, make the same proposal in the opposition and ask the Court to modify rather than quash. If the custodian also served written objections, cross-move under Rule 45(d)(2)(B)(i) to compel compliance as narrowed.
- If the Court quashes, fall back on a custodian declaration and party discovery.
- Confirm that the subpoena calls for compliance in this District, because Rule 45(d)(3) sends the motion to the court where compliance is required.

**Decision for you.** Full production could supply the proof plaintiffs lack. We still recommend pursuing it, because plaintiffs can subpoena the same records and we need linked data to contest payment. Before February 13, have the client check its own data. If its count approaches 40, we should put more weight on typicality, predominance and individual proof of payment.

**Discovery to pursue, in order:**

1. The custodian's complete condition table for the period: type, status, deletion flag, creation date, balance and limit at creation, change history and a coded applicant key.
2. A crosswalk linking applicants, conditions, dashboard events and payments, with a data dictionary.
3. Payment detail, including the undated entry: payor, payee, purpose and related condition.
4. The queries, filters and record counts behind each export, including why the daily series covers only every twentieth day.
5. A custodian deposition or a Fed. R. Evid. 902(11) certification covering those points.
6. From plaintiffs: the named plaintiffs' account statements, paydown communications and proof of payment; the basis for any class-size estimate; and a deposition of whoever sponsors the dashboards. Local Civil Rule 33.3 limits early interrogatories, so lead with document requests.

Send the custodian and plaintiffs preservation letters now covering the source tables, audit logs and dashboard queries.

**Timing and consistency.** The quash opposition is due a week before the certification opposition, so draft them together. The first should say we need the records to test plaintiffs' evidence, without suggesting that the records would prove a class. The motion to quash will not be fully briefed until February 17, three days before our certification opposition is due. Ask plaintiffs on Monday, February 9, to stipulate to a date tied to the custodian's production. If they refuse, file a letter-motion by February 13. A pending request does not move the deadline, so be ready to serve on February 20.

## Calendar

| Paper | Served by | Rule period | Period ends | Last service date |
|:--------------------|:----------------|:---------|:-----------------|:-----------------|
| Quash opposition | Defendant | 7 days | Friday, February 13 | February 13, 2026 |
| Quash reply | Records custodian | 2 days | Sunday, February 15 | February 17, 2026 |
| Certification opposition | Defendant | 14 days | Friday, February 20 | February 20, 2026 |
| Certification reply | Plaintiffs | 7 days | Friday, February 27 | February 27, 2026 |

**Authority.** Local Civil Rule 6.1(a) covers motions under Rules 26 through 37 and Rule 45(d)(3): 7 days to oppose and 2 to reply. Local Civil Rule 6.1(b) covers other civil motions, including certification under Rule 23: 14 days to oppose and 7 to reply.

**Computation.** Local Civil Rule 6.4 applies Fed. R. Civ. P. 6. Exclude the day of service, count every calendar day, and roll forward if the last day is a Saturday, Sunday or legal holiday. Both motions were served Friday, February 6. The custodian's reply period ends Sunday, February 15. Monday, February 16 is Washington's Birthday, so the reply is due Tuesday, February 17. Lincoln's Birthday, February 12, is a New York holiday but is not the last day of any period, so it changes nothing. ECF service adds no days under Rule 6(d).

**Assumptions.** Reply dates run from last-day ECF service of our oppositions; if we serve early, they may move up. The schedule assumes no contrary order or individual rule. All four dates are in the matter tracker.

**Before filing.** We have reviewed the five exports but not the papers on either motion, so this assessment assumes plaintiffs offer nothing else on class size. The authorities were cited without database access; cite-check them, including the current Local Civil Rules, before filing.
