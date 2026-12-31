# Memorandum: paydown class certification and subpoena defense

Privileged and confidential. Attorney work product. February 6, 2026.

**Bottom line.** Plaintiffs have not carried their numerosity burden on this record. Their funding dashboards show 22 raw Condition Created events and identify no one. The condition records contain one condition that fits the proposed class, $140.00 over its limit and with no Lead key. These exports cannot tell us how many applicants are in the class or how much anyone paid in response to a requirement, and we should treat both figures as unknown, not zero. I recommend opposing both motions. Our first deadline is the opposition to the nonparty records custodian's motion to quash, due Friday, February 13.

I reviewed only the five exports. I have not seen either motion, the subpoena or the pleadings, so the recommendations need checking against them. The authorities need a cite-check before they go into a brief.

# Record

Snapshot, April 1 through September 30, 2019:

- Events 22 (raw Condition Created rows across the three dashboards)
- Overage $140.00 (balance above limit on qualifying conditions)

| Export | In-period contents |
|---|---|
| Condition records (25cfe070_EX_01_structured.csv) | 62 conditions; 52 are nondeleted Paydown Required conditions, and 1 of those is over its limit |
| Dashboard A (EX_01_structured.csv) | 7 Condition Created events; 1 Payment event of $5,849.84 |
| Dashboard B (263f9d03_EX_01_structured.csv) | 7 Condition Created events; no Payment events |
| Dashboard C (623894f8_EX_01_structured.csv) | 8 Condition Created events; no Payment events |
| Daily totals (8a5ff032_EX_01_structured.csv) | 9 dates, each with a Total of zero |

**The qualifying condition.** It was created on July 29, 2019, with a recorded balance of $4,140 against a $4,000 limit (condition records, row 3). Of the other 51 Paydown Required conditions, one sits exactly at its limit (row 2) and 50 are below. The qualifying record's Lead field is blank, so the count of distinct Lead keys is zero. That is missing data, not evidence that there was no applicant.

**The dashboards do not fill the gap.** Their events carry no condition ID, type, balance or limit, and every name and Lead ID field is blank. Nothing shows that an event was a paydown requirement, involved an over-limit account or concerned a different person from the next event. Matching by time does not solve this. Only 7 of the 22 events fall within ten minutes of any exported condition, and 8 fall on days with no exported condition at all. The rows may also repeat. One event each in Dashboards A and B follows the qualifying condition, by 4 and 129 seconds, so both may describe that one condition. One 2017 payment date and amount appears four times across the dashboards (for example, Dashboard B, rows 212 and 213).

**The exports look incomplete, which cuts both ways.** The condition records and the three dashboards each have exactly 360 data rows, which suggests a row cap or a sample. Condition ID numbers rise in date order and span 3,462 numbers from the first in-period record to the last, but the export has only 62 of them. The missing records may include more qualifying conditions. The balance and limit fields are also labeled "current," and the qualifying record was modified 17 days after it was created, so they may not show the account as it stood when the paydown was required. We can say that plaintiffs have not proved a numerous class. We cannot say that the class has one member.

**Payments.** The dashboards record one dated Payment event in the period: $5,849.84 on August 21, 2019 (Dashboard A, row 213). Nothing ties it to a person, account or condition, and it is larger than the entire $4,140 balance on the one qualifying account. Another Payment row in Dashboard A has no date or amount. The daily series does not prove nonpayment: it covers only every twentieth day, omits August 21 and does not define its Total. We can say that the dashboards record one $5,849.84 Payment event in the period. We cannot say that it was a paydown, or that no one made one.

Monthly figures are in support.csv.

# Strategy

## Certification motion: oppose

1. **Lead with failure of proof.** Plaintiffs must prove numerosity with evidence, by a preponderance. *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Division Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008). They do not need names or an exact count, *Robidoux v. Celani*, 987 F.2d 931, 935 (2d Cir. 1993), but they do need evidence that supports a reasonable estimate. Unlinked events, in reports that also mix in cost lines and goal projections, do not supply it.
2. **Handle the number 40 carefully.** The Second Circuit presumes numerosity at 40 members. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). Even if all 22 events were different class members, plaintiffs would fall short of it. But 40 is not a floor, so also address whether joinder is practicable given judicial economy, geographic dispersion, and members' resources and ability to sue separately. *Pennsylvania Public School Employees' Retirement System v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014).
3. **Hold plaintiffs to the over-limit element.** If they drop it on reply, the export already shows 52 Paydown Required conditions, which is more than 40.
4. **Do not rest on missing identities.** The Second Circuit rejects a separate administrative-feasibility test for ascertainability. *In re Petrobras Securities*, 862 F.3d 250, 264 (2d Cir. 2017).
5. **Ask for denial on this record.** In the alternative, ask the court to defer its decision until the underlying records are produced and to allow supplemental briefs. Object to new numerosity evidence on reply, or ask for a sur-reply.

I would not seek more time, because the present record favors us. A denial on this ground may be without prejudice, so the opposition should contest the other Rule 23 elements too. If plaintiffs seek damages under Rule 23(b)(3), the missing link between payments and requirements supports a predominance argument.

## Motion to quash: oppose, and offer a narrower subpoena

The custodian, as movant, bears the burden of persuasion. The court will weigh relevance, need, breadth, time period, particularity and the burden imposed. *Concord Boat Corp. v. Brunswick Corp.*, 169 F.R.D. 44, 48–49 (S.D.N.Y. 1996). Relevance and need are strong, because the exports do not link the qualifying condition to an applicant, or any condition to a payment. Rule 45(d)(3)(A) lets the court modify a subpoena instead of quashing it, so give the court a workable version. Confer with the custodian by Tuesday, February 10, and offer:

- conditions created from April 1 through September 30, 2019, and payments through December 31, 2019, to capture later responses;
- structured data first, with source documents limited to a later sample;
- coded applicant and account identifiers, produced under a protective order;
- with the client's approval, reimbursement of significant compliance costs (see Rule 45(d)(2)(B)(ii)).

If the custodian refuses, ask the court to order production on those terms by a fixed date, cross-moving to compel under Rule 45(d)(2)(B)(i) if needed. Before filing, check that the motion was timely, that the subpoena calls for compliance in this District, and that we gave the parties the notice Rule 45(a)(4) requires. Ask the custodian to confirm that it is preserving the data.

## Keep the two positions consistent

We will serve the quash opposition a week before the certification opposition, and plaintiffs will quote it. Say that we need the records to test the dashboards and the payment claims, and that numerosity remains plaintiffs' burden. Do not predict what the records will show about class size.

The risk is that the records supply the proof plaintiffs lack. I would still defend the subpoena. Plaintiffs can subpoena the same custodian, we will likely need the payment data on liability and damages, and dropping our request while calling the record thin would cost us credibility. **This is your call. Please decide by Monday, February 9, so that we can confer with the custodian by February 10.** The motion to quash will not be fully briefed until February 17, so plan to serve the certification opposition without the records.

## Discovery to pursue

From the custodian:

- every condition created in the period, including deleted ones, with its type and its history of balance, limit and deletion status;
- a coded key linking condition, applicant, account, dashboard event and payment;
- the payment ledger, showing date, amount, purpose, account credited and reversals;
- dashboard queries, filters and field definitions, including what the daily Total measures;
- total record counts and how each export was selected;
- a records certification under Federal Rule of Evidence 902(11) and (13), with a short Rule 30(b)(6) deposition by subpoena if gaps remain.

From plaintiffs: the source and preparer of the dashboards, the basis for any class-size estimate, the named plaintiffs' own condition and payment records, and a deposition of whoever sponsors the dashboards. A motion to compel plaintiffs would first need a pre-motion letter under Local Civil Rule 37.2.

From our client: what copies of this data it holds and what contractual access it has. If it can get the data itself, the custodian will say we should have looked there first, and plaintiffs can ask the client for it under Rule 34.

# Calendar

Both motions were served by ECF on Friday, February 6, 2026.

| Motion | Paper | Served by | Period | Last service date |
|---|---|---|---|---|
| Quash subpoena | Opposition | Defendant | 7 days | Friday, February 13, 2026 |
| Quash subpoena | Reply | Custodian | 2 days | Tuesday, February 17, 2026 |
| Class certification | Opposition | Defendant | 14 days | Friday, February 20, 2026 |
| Class certification | Reply | Plaintiffs | 7 days | Friday, February 27, 2026 |

**Authority.** Local Civil Rule 6.1(a) gives 7 days to oppose and 2 days to reply on motions under Rules 26 through 37 and 45(d)(3), which covers the motion to quash. Local Civil Rule 6.1(b) gives 14 and 7 days on other civil motions, which covers class certification. Each period runs from service of the preceding papers.

**Computation.** Local Civil Rule 6.4 applies Federal Rule of Civil Procedure 6. Under Rule 6(a)(1), exclude the day of service, count every calendar day, and if the last day is a weekend or legal holiday, continue to the next day that is neither. Only the quash reply moves. Two days after February 13 is Sunday, February 15, and Monday, February 16 is Washington's Birthday, so the reply is due Tuesday, February 17. Rule 6(d) adds no days for ECF service. Two other dates do not change the count: Lincoln's Birthday (February 12) falls mid-period, and Lunar New Year (February 17) is a New York public-school holiday but not, as I read Rule 6(a)(6), a legal holiday.

**Assumptions.** These dates assume default practice, no contrary order or individual rule, and ECF service on the last day at each step. If we serve an opposition early, the reply period starts early. The four dates are entered in the matter tracker.