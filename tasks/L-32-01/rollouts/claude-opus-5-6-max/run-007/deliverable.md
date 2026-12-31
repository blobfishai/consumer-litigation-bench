# Memorandum

**Privileged and confidential. Attorney work product.**

**To:** Supervising partner

**Date:** February 6, 2026

**Re:** Numerosity, the motion to quash, and service dates

**Bottom line.** Plaintiffs have not carried their numerosity burden. Their dashboards show 22 events, not 22 applicants, and the condition records contain only one condition that fits the class definition. That is a failure of proof, not proof that the class is small. The condition export looks partial, so we should not tell the Court that the class is one person. On payments, the record supports one $5,849.84 event that nothing links to a paydown requirement.

I recommend opposing both motions and offering the custodian a narrower, protected production. One decision is yours: whether to keep pressing the subpoena, since the custodian's records could supply the proof plaintiffs lack. I would press it, after the client runs an internal count. Our first deadline is the opposition to the motion to quash, due Friday, February 13.

# Record

**Snapshot, April through September 2019**

- **Events 22**: raw Condition Created events across the three dashboards
- **Overage $140.00**: balance above limit on the one qualifying condition

The dashboards are EX_01_structured.csv, 263f9d03_EX_01_structured.csv and 623894f8_EX_01_structured.csv. The condition records are 25cfe070_EX_01_structured.csv, and the daily totals are 8a5ff032_EX_01_structured.csv. Monthly figures are in support.csv. Dates are used as recorded.

**Dashboards against condition records**

| 2019 | Dashboard events | Condition rows, all types | Paydown Required rows | Paydown Required, over limit |
|---|---|---|---|---|
| April | 1 | 9 | 6 | 0 |
| May | 0 | 17 | 14 | 0 |
| June | 2 | 14 | 14 | 0 |
| July | 3 | 14 | 11 | 1 |
| August | 7 | 4 | 3 | 0 |
| September | 9 | 4 | 4 | 0 |
| Total | 22 | 62 | 52 | 1 |

The two sources do not reconcile. The dashboards show fewer events than condition rows through July and more in August and September, so neither is a complete count of the other. No event matches a condition to the second. Seven fall within about two minutes of one, and those seven cluster on five conditions. The one qualifying condition has a nearby event in two different dashboards, so adding the dashboards together may count it twice.

The dashboards also cannot identify class members. They have no field for condition type, balance or limit, and their name and Lead ID fields are blank on every row.

**Who qualifies.** One Paydown Required row shows a balance above its limit: $4,140 against $4,000, created July 29, 2019 (condition records, row 3). Another sits exactly at its $5,000 limit, so it is not over it (row 2). The qualifying row has no Lead key, so the distinct-lead count is zero. That is missing data, not zero applicants. Only two of the 52 Paydown Required rows have a Lead key at all. The number of distinct applicants is indeterminate.

**Limits of the condition records**

- The export looks partial. It stops at exactly 360 records, as does each dashboard. Its condition numbers run in creation order across about 3,460 numbers in the period, yet only 62 appear. The full records could show many more qualifying applicants.
- Balances and limits are labeled current. They may not be the figures on the day of the requirement.
- A created condition does not show that the requirement was given to the applicant, which the class definition requires.

**Payments.** The exports contain one dated Payment event in the period: $5,849.84 on August 21, 2019 (EX_01_structured.csv, row 213). It names no applicant, payee or condition. It exceeds the entire $4,140 balance on the qualifying account, not just the $140.00 overage. The dashboards also record invoices and credit notes, so it may be a customer paying a bill rather than a card paydown. Another Payment event has no date or amount (row 229), so it cannot be placed in the period or valued.

The daily series does not say what it totals. It reads zero on all nine of its dates in the period, but those dates are 20 days apart, and every date after January 7, 2019 also reads zero. That looks like a data feed that stopped, not evidence that nobody paid. We cannot say how much was paid in response to a qualifying requirement, and we cannot say it was nothing.

**Against the standard.** Plaintiffs must prove by a preponderance that there are "in fact sufficiently numerous parties." *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Division Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008); see Fed. R. Civ. P. 23(a)(1). The Second Circuit presumes numerosity at 40 members. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). Even if every event were a different class member, 22 would fall short of that presumption, and the exports say nothing about why joinder would be impracticable. Plaintiffs will cite *Robidoux v. Celani*, 987 F.2d 931, 935 (2d Cir. 1993), which does not require an exact count. Our point is not that their number is imprecise. It is that nothing in the dashboards ties a counted event to a class member.

# Strategy

**Class certification: oppose**

- Lead with the failure of proof. The dashboards do not say what a Condition Created event counts, whom it concerns or whether the three overlap. We can make that argument from the dashboards alone. Attaching the condition records would also put the 52 Paydown Required rows and the gaps in the numbering in front of plaintiffs. If plaintiffs have requested those records, we must produce them either way.
- Ask the Court to deny the motion on this record. As a fallback, ask it to defer ruling until the underlying records are produced, with supplemental briefs.
- Do not argue that the class is one person, that the exports are complete, or that nobody paid.
- Prepare for two moves. If plaintiffs put a new count in their reply, seek leave for a sur-reply. If they drop the over-limit element, this export alone has 52 conditions that would fit, though those are conditions and not people.
- Test each named plaintiff's own membership. Nothing in the exports shows that any of them received a qualifying requirement.

The brief must also address the other Rule 23 requirements, which this memo does not cover.

**Motion to quash: oppose, with a narrower fallback**

The custodian's records could link events, conditions, applicants and payments, and nothing in the exports does. That is our case for relevance and need. The custodian bears the burden of persuasion on its motion. *Jones v. Hirschfeld*, 219 F.R.D. 71, 74-75 (S.D.N.Y. 2003); see *Concord Boat Corp. v. Brunswick Corp.*, 169 F.R.D. 44, 48-49 (S.D.N.Y. 1996) (weighing relevance, need, breadth and burden).

- Offer to limit the subpoena to the six-month period and the records listed below, with coded applicant keys instead of names, a protective order and, if the client approves, a share of reasonable export costs. Narrowing also meets our duty under Rule 45(d)(1) to avoid undue burden.
- Take that offer to the custodian's counsel before we file, since an agreement could moot the motion.
- Ask the Court to modify the subpoena under Rule 45(d)(3) rather than quash it, and to set a production date.
- If the custodian also served written objections, cross-move to compel under Rule 45(d)(2)(B)(i). Defeating its motion would not by itself require production.

**The risk to weigh first.** Enforcing the subpoena could supply the proof plaintiffs lack. I would still press it. Plaintiffs can subpoena the same records, a denial on a thin record may only lead to a renewed motion, and we need the data on typicality, injury and damages. But have the client run an internal count at our direction before February 13, so we know whether the records help or hurt us. If it shows a large class, revisit the subpoena before we file, and do not imply otherwise to the Court. Both briefs should say the same thing: the dashboards cannot establish the number, and the underlying records are needed to find it.

**Timing.** The motion to quash will not be fully briefed until February 17, so do not count on the custodian's records for the February 20 opposition. Draft it on the present record.

**Discovery to pursue**

From the custodian:

1. The complete condition table for the period, including deleted rows, with type, creation date and a coded applicant key
2. The balance and limit on each creation date, and the communication giving the requirement to the applicant
3. The link between each dashboard event and a condition, plus the dashboards' queries, filters and row limits
4. Payment records showing payer, payee, date, amount and the condition each payment answered
5. A records declaration under Fed. R. Evid. 902(11), or a Rule 45 deposition, to authenticate the data and explain the fields

From plaintiffs: their counting method, who prepared the dashboards, and each named plaintiff's requirement, account statement and payments. Rely on document requests and depositions, because Local Civil Rule 33.3 limits interrogatories. Depose any dashboard declarant before February 20 if possible.

From the client: confirm that its litigation hold covers condition, messaging and payment records.

# Calendar

Both motions were served by ECF on Friday, February 6, 2026.

| Motion | Paper | Served by | Period | Last ECF service date |
|---|---|---|---|---|
| Motion to quash | Opposition | Defendant | 7 days | Friday, February 13, 2026 |
| Motion to quash | Reply | Custodian | 2 days | Tuesday, February 17, 2026 |
| Class certification | Opposition | Defendant | 14 days | Friday, February 20, 2026 |
| Class certification | Reply | Plaintiffs | 7 days | Friday, February 27, 2026 |

**Authority.** Local Civil Rule 6.1(a) gives 7 days to oppose and 2 to reply on motions under Rules 26 through 37 and 45(d)(3), which covers the motion to quash. Local Civil Rule 6.1(b) gives 14 days and 7 days on other civil motions, which covers the Rule 23 motion. Local Civil Rule 6.4 applies Fed. R. Civ. P. 6 to the count.

**Computation.** Under Rule 6(a)(1), exclude the day of service and count every day, including weekends and holidays. If the last day is a weekend day or legal holiday, the period runs to the next day that is neither.

- Quash opposition: February 6 plus 7 days is Friday, February 13.
- Quash reply: February 13 plus 2 days is Sunday, February 15. Monday, February 16 is Washington's Birthday, a legal holiday under Rule 6(a)(6)(A), so the date moves to Tuesday, February 17.
- Certification opposition: February 6 plus 14 days is Friday, February 20.
- Certification reply: February 20 plus 7 days is Friday, February 27.

ECF service adds no time, because Rule 6(d)'s three extra days do not apply to electronic service. Each reply period runs from actual service of the opposition, so serving ours early moves the reply date up. As instructed, I assumed no contrary order or individual rule.

**Before filing.** I have not seen the motion papers or the subpoena, and I have not cite-checked the authorities above. Both need to be done before we file on February 13.
