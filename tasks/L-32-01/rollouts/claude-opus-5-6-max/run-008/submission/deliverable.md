# Memorandum: Paydown Class Certification and Subpoena Motions

To: Supervising partner

From: Case team

Date: February 6, 2026

Privileged and confidential attorney work product

**Bottom line.** Plaintiffs have not carried their numerosity burden on this record. Their dashboards log 22 raw Condition Created events from April through September 2019. The condition records show one qualifying paydown requirement, on an account $140.00 over its limit, with no applicant identified. Neither the number of applicants nor the amount anyone paid in response can be determined.

I recommend opposing both motions. The quash opposition is due first, on Friday, February 13. The certification opposition is due Friday, February 20. Our position should be that plaintiffs' proof fails, not that the class is small or that nobody paid. The exports look like partial samples, and complete records could help plaintiffs.

## Record

**Snapshot, April through September 2019:** Events 22; Overage $140.00

**The dashboards and the condition records do not reconcile.** The three action exports log 7, 7 and 8 Condition Created events in the period. Each of those rows shows only a status, a timestamp and a count. None gives a condition number, account, balance, limit or applicant. For the same months the condition export holds 62 records. Of those, 52 are Paydown Required, and one of the 52 is on an over-limit account.

| Month (2019) | Dashboard events | All condition records | Paydown Required | Over limit |
|---|---|---|---|---|
| April | 1 | 9 | 6 | 0 |
| May | 0 | 17 | 14 | 0 |
| June | 2 | 14 | 14 | 0 |
| July | 3 | 14 | 11 | 1 |
| August | 7 | 4 | 3 | 0 |
| September | 9 | 4 | 4 | 0 |
| Total | 22 | 62 | 52 | 1 |

The two sources move in opposite directions. The condition export peaks in May, when the dashboards show nothing. The dashboards peak in September, when the export has four records. Only 6 of the 22 events fall within 30 seconds of a condition record, and without a shared key even those matches are inference. Monthly figures by export are in support.csv.

**One condition qualifies.** Only one nondeleted Paydown Required condition created in the period has a balance above a positive limit. It was created on July 29, 2019, with a $4,140 balance and a $4,000 limit (25cfe070_EX_01_structured.csv, row 3). Its Lead field is blank. It was last modified on August 15, 2019, so the recorded figures may not be the ones in place when the requirement was given. I excluded a June account at exactly 100% of its limit (row 2) because it is not over the limit.

**Numerosity is not shown.** Plaintiffs must prove by a preponderance of the evidence that the class is so numerous that joinder of all members is impracticable. Fed. R. Civ. P. 23(a)(1); *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008). Courts in this circuit presume numerosity at 40 members. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). Plaintiffs need not prove an exact count, *Robidoux v. Celani*, 987 F.2d 931, 935 (2d Cir. 1993), and fewer than 40 is not automatically fatal. But they must offer evidence of how many people are involved, and the dashboards count events, not people. Even if all 22 events were different class members, they would fall short of 40. Nothing shows that they are: an applicant with several accounts can generate several events. The exports also say nothing about the other joinder factors, such as geographic dispersion and ability to sue separately. See *Pa. Pub. Sch. Emps.' Ret. Sys. v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014).

**Payments cannot be tied to a requirement.** The dashboards show one dated Payment event in the period, for $5,849.84 on August 21, 2019 (EX_01_structured.csv, row 213). It names no applicant, account or purpose. It is larger than both the $140.00 excess and the full $4,140 balance, so it does not look like a simple paydown of the one qualifying account. The New Balance field is blank on every Paydown Required record. We can say that one payment event was logged. We cannot say who paid, why, or whether anyone paid down an account because of a qualifying requirement. That amount is unknown, which is different from zero.

**The exports look incomplete.** The daily totals series has nine dates in the period, 20 days apart. All are zero, none matches an event date, and nothing says what is being totaled, so the series proves nothing either way. Condition numbers in the period run across 3,462 positions, but the export holds only 62 records, which suggests that most were left out. Raw totals may also double count: an identical $7,781.31 payment dated May 19, 2017 appears four times across the action exports. These gaps undercut plaintiffs' proof, but they also keep us from proving a small class.

## Strategy

**Certification: oppose on failure of proof.** Lead with numerosity. Use a data analyst's declaration to show that the dashboards count events rather than people and that only one condition in these exports meets plaintiffs' own definition. Ask the Court to deny the motion or, in the alternative, to defer it until the underlying records are produced. Rule 23(c)(1)(A) calls for a decision at "an early practicable time," which leaves room to wait. If plaintiffs add data on reply, object and seek leave to file a sur-reply. Over-limit status, the requirement given and any payment all turn on individual account records, which may also support arguments on typicality and, for a Rule 23(b)(3) class, predominance.

**Motion to quash: oppose, and offer a narrower subpoena.** The custodian must establish a ground for relief under Rule 45(d)(3), *Jones v. Hirschfeld*, 219 F.R.D. 71, 74-75 (S.D.N.Y. 2003), and should be held to specifics on any claim of burden. Our showing is relevance and proportionality under Rule 26(b)(1): these are the only records identified so far that can link an event to a condition, an applicant and a payment. Offer to limit production to Paydown Required conditions created from April through September 2019, with their linked events and their linked payments whenever made. Offer coded applicant keys, a protective order and payment of reasonable export costs. Ask the Court to modify the subpoena rather than quash it. If the custodian served timely objections, cross-move to compel under Rule 45(d)(2)(B)(i). Call the custodian's counsel now, because an agreed export could moot the motion.

**Discovery to pursue, in priority order:**

1. Custodian, conditions: every Paydown Required condition created in the period, including deleted records, with coded applicant and account keys, creation and modification times, and the history of each balance and limit. This lets us count people and test whether each account was over its limit when the requirement was given.
2. Custodian, dashboards: the event log with condition keys, the rule that triggers a Condition Created event, the export filters and deduplication rules, and the meaning of the daily total.
3. Custodian, payments: the payment ledger with payer, purpose and condition keys, including payments after September 2019, plus statements or clearance records showing balances after payment.
4. Custodian, foundation: a deposition on how the exports were made and whether they are complete (Rule 30(b)(6) if the custodian is an entity), and a certification under Fed. R. Evid. 902(11) and (13).
5. Plaintiffs: document requests and depositions (Local Civil Rule 33.3 limits early interrogatories) on who built the dashboards, the class count they claim, and each named plaintiff's account, requirement and payment.
6. Our client: preserve and collect its own condition and payment records now. The custodian may argue that we can get this data from our client, so we need to know what it holds before February 13.

**Main risk.** Complete records may supply the count plaintiffs lack. If plaintiffs drop the over-limit term, even this extract has 52 paydown conditions, which would pass 40 if each belonged to a different applicant; only two carry a Lead key. If the custodian argues burden by saying thousands of files are involved, plaintiffs will quote that as numerosity evidence. I would still pursue the records. Plaintiffs can subpoena them too, and we need them to answer any payment claim. Neither brief should say that the class has one member or that no one paid.

**Before filing.** I reviewed only the five exports, not the motion papers, the subpoena or any objections. Confirm that plaintiffs received notice before the subpoena was served (Rule 45(a)(4)), that the place of compliance is in this District and within the 100-mile limit (Rule 45(c)(2)(A)), and that the motion was timely (Rule 45(d)(3)(A)). I had no research database, so cite-check the cases and confirm the current text of the Local Rules.

## Calendar

Both motions were served by ECF on Friday, February 6, 2026. The schedule assumes that each side serves by ECF on its last day and that no order or individual rule says otherwise. All four dates are entered in the matter tracker.

| Motion | Paper | Served by | Period | Raw last day | Last service date |
|---|---|---|---|---|---|
| Quash | Opposition | Defendant | 7 days from February 6 | Friday, February 13 | 2026-02-13 (Friday) |
| Quash | Reply | Custodian | 2 days from February 13 | Sunday, February 15 | 2026-02-17 (Tuesday) |
| Certification | Opposition | Defendant | 14 days from February 6 | Friday, February 20 | 2026-02-20 (Friday) |
| Certification | Reply | Plaintiffs | 7 days from February 20 | Friday, February 27 | 2026-02-27 (Friday) |

**Authority.** Local Civil Rule 6.1(a) covers motions under Rules 26 through 37 and Rule 45(d)(3), so it governs the motion to quash: 7 days to oppose and 2 to reply. Local Civil Rule 6.1(b) covers other civil motions, including certification: 14 days to oppose and 7 to reply.

**Computation.** Under Fed. R. Civ. P. 6(a)(1) and Local Civil Rule 6.4, exclude the day of service, count every day after it, and carry a last day that falls on a weekend or legal holiday to the next day that is neither. Only the quash reply moves. February 15 is a Sunday, and Monday, February 16 is Washington's Birthday (Presidents' Day), a legal holiday under Rule 6(a)(6). That reply is therefore due Tuesday, February 17. Lincoln's Birthday, a New York holiday on February 12, falls mid-period and changes nothing. ECF service adds no time, because the three extra days in Rule 6(d) do not apply to electronic service.

**Practical points.** Each reply period runs from actual service of the opposition, so serving early moves the reply date up. The quash motion will be fully briefed on February 17, three days before our certification opposition is due. Ask for a prompt ruling, but prepare the certification opposition on the assumption that we will not have the records.