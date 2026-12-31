**MEMORANDUM**

**Privileged and confidential: attorney work product**

To: Supervising partner

Date: February 6, 2026

Re: Numerosity, payments and response plan for the class certification motion and the motion to quash (S.D.N.Y.)

**Short answer.** Plaintiffs have not carried their numerosity burden. Their dashboards count 22 events, not people, and the condition records show one qualifying condition with no applicant attached. We should oppose both motions: the motion to quash by Friday, February 13, and certification by Friday, February 20. We should argue that plaintiffs failed to prove numerosity, not that the class is small. The exports look incomplete, and the custodian's records could show more qualifying applicants.

# Record

Snapshot for April 1 through September 30, 2019:

- **Events 22**: raw Condition Created rows across the three dashboards (7 in EX_01_structured.csv, 7 in 263f9d03_EX_01_structured.csv and 8 in 623894f8_EX_01_structured.csv).
- **Overage $140.00**: a $4,140 balance against a $4,000 limit on the single qualifying condition (25cfe070_EX_01_structured.csv, row 3).

**How the count gets to one.** The condition export lists 62 conditions created in the period, none deleted. Of those, 52 are Paydown Required, all with a recorded balance and a positive limit. Fifty are below the limit, one is exactly at it (not counted) and one is over it. The over-limit condition has a blank Lead key.

**The dashboards do not reconcile to the condition records.**

- They omit the class criteria. No row gives a condition type, balance, limit or Condition ID, and the name, email and Lead ID fields are blank throughout.
- The two sources do not move together. In May 2019 the condition export has 17 conditions and the dashboards have no events. In September the dashboards have nine events and the export has four conditions.
- The dashboards may count the same thing twice. The qualifying condition, created July 29, is followed by an event four seconds later in one dashboard and another about two minutes later in a second. Whether such pairs are duplicates or separate conditions for one applicant, nothing shows that they are different people.

**Numerosity.** Plaintiffs must prove Rule 23(a)(1) with evidence, by a preponderance. Wal-Mart Stores, Inc. v. Dukes, 564 U.S. 338, 350-51 (2011); Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc., 546 F.3d 196, 202 (2d Cir. 2008). The Second Circuit presumes numerosity at 40 members. Consolidated Rail Corp. v. Town of Hyde Park, 47 F.3d 473, 483 (2d Cir. 1995). Twenty-two falls short of that, but 40 is not a floor, and plaintiffs may offer a reasonable estimate instead of an exact count. Robidoux v. Celani, 987 F.2d 931, 935-36 (2d Cir. 1993). Here there is nothing to estimate from: the dashboards show neither who the applicants were nor whether any account was over its limit. They are also silent on the practical joinder factors courts weigh, such as geographic dispersion and members' means to sue. The number of applicants is indeterminate. A blank Lead key is missing data, not proof of zero applicants.

**Weaknesses in our own number.** Expect plaintiffs to raise three:

- The condition export looks partial. Condition numbers rise with creation date, yet only 62 of about 3,460 numbers in the period's range appear. That export and each dashboard also hold exactly 360 rows, which suggests a cap or sample.
- The recorded balances and limits may not be those in force when the requirement was imposed. The qualifying record was last modified 17 days after it was created.
- The count of one depends on the words "over-limit." If plaintiffs drop them, the same export shows 52 paydown conditions, above the 40-member benchmark, although those are conditions and not people.

**Payments.** We cannot say what, if anything, class members paid. The dashboards show one dated Payment in the period: $5,849.84 on August 21, 2019 (EX_01_structured.csv, row 213). It has no applicant, account or condition attached, and it is about 42 times the recorded overage. The dashboards also track invoices and credit notes, so it may be a business receipt and not a card paydown. A second Payment row (229 in the same file) has neither a date nor an amount. The daily totals (8a5ff032_EX_01_structured.csv) cover only nine dates in the period, one every 20 days. All nine are zero, and "Total" is undefined. We should neither concede $5,849.84 as class payments nor argue that no one paid.

# Strategy

I have not seen either motion's papers or our subpoena, so test these points against what each movant actually argues.

**Certification: oppose on failure of proof.**

- Support the opposition with a short declaration from a data witness on the tallies and the blank identity fields. Decide first how much of the condition export to put in. A full tally also shows plaintiffs the 52 paydown conditions, and a selective one must not mislead the court.
- Check the client's own data before we file. We cannot take a position on class size that its records contradict.
- Prepare now for an amended class that drops "over-limit." Preserve commonality, typicality and, for any Rule 23(b)(3) class, predominance: each applicant's account status, instructions and payments are individual questions.
- Write the opposition on the existing exports. The motion to quash will not be fully briefed until February 17, so the custodian's records are unlikely to arrive by February 20. I would not make more time our main request, because the present gap in proof hurts plaintiffs, not us. Ask in the alternative for leave to supplement. If plaintiffs' reply offers new headcount evidence, object and seek a sur-reply.
- Treat a win as provisional. Rule 23(c)(1)(C) lets the court revisit certification before final judgment.

**Motion to quash: oppose, and offer a narrower subpoena.**

- Call the custodian's counsel by Monday, February 9. Offer to limit the subpoena to the six items listed below for April through September 2019, with coded applicant keys in place of names, a confidentiality order and reasonable cost-sharing.
- Argue relevance and need under Rule 26(b)(1): the exports cannot show who was affected, whether an account was over its limit when the requirement was imposed, or what was paid. The custodian must show undue burden under Rule 45(d)(3)(A)(iv), and narrowing the request helps meet our own duty under Rule 45(d)(1).
- Ask the court to deny the motion or, failing that, to modify the subpoena to the narrowed terms, and in either case to set a production date.
- Confirm two things before February 13: whether the client already holds this data, because the custodian will say to get it there, and whether our subpoena met Rule 45's notice, timing and 100-mile requirements.
- Keep the two briefs consistent. Plaintiffs will see our quash opposition a week before our certification opposition is due. Say the records are needed to test the dashboards, not that they will establish class size.

**Decision needed before February 13.** The records we want could supply the headcount plaintiffs lack. I recommend pursuing them anyway: plaintiffs can subpoena them too, and we need them on payment and individual issues. The client should make that choice knowingly.

**Discovery from the custodian**

1. Every paydown condition created in the period, over limit or not, with deletion history.
2. The balance and limit history for each account from creation to clearance.
3. A key linking each condition to a coded applicant and any payment.
4. The payment ledger with payer, payee and purpose, including the August 21 and undated entries.
5. Field definitions, queries, filters and row limits behind the dashboards and daily totals.
6. A business-records certification (Fed. R. Evid. 902(11)) or, failing that, a Rule 30(b)(6) deposition by subpoena.

**Discovery from plaintiffs.** Seek the documents and method behind their headcount, depositions of the dashboards' sponsor and each named plaintiff, and admissions that the dashboards identify no applicant, condition type or balance. Local Civil Rule 33.3 limits early contention interrogatories, so I would not start there.

**From the client.** Collect its own condition, balance and payment records under a confirmed litigation hold. Send the custodian a preservation letter as well.

# Calendar

Both motions were served by ECF on Friday, February 6, 2026.

| Motion | Paper | Served by | Period | Last service date |
|---|---|---|---|---|
| Motion to quash | Opposition | Defendant (us) | 7 days | Friday, February 13, 2026 |
| Motion to quash | Reply | Custodian | 2 days | Tuesday, February 17, 2026 |
| Class certification | Opposition | Defendant (us) | 14 days | Friday, February 20, 2026 |
| Class certification | Reply | Plaintiffs | 7 days | Friday, February 27, 2026 |

**Authority.** Different rules set the two schedules. Local Civil Rule 6.1(a) covers motions under Rules 26 through 37 and 45(d)(3), so it governs the motion to quash: 7 days to oppose, then 2 to reply. Local Civil Rule 6.1(b) covers other civil motions, including a Rule 23 certification motion: 14 days to oppose, then 7 to reply.

**Computation.** Fed. R. Civ. P. 6(a)(1), applied through Local Civil Rule 6.4, excludes the day of service, counts every day after it, and extends a period ending on a weekend or legal holiday to the next day that is neither.

- Motion to quash: seven days from February 6 is Friday, February 13. Lincoln's Birthday, a New York State holiday on February 12, falls mid-period and changes nothing. Two days after February 13 is Sunday, February 15. Monday, February 16 is Washington's Birthday, so the reply is due Tuesday, February 17.
- Class certification: 14 days from February 6 is Friday, February 20. Seven days after that is Friday, February 27.
- ECF service adds no days. Rule 6(d)'s three-day extension does not cover it.
- Reply periods run from actual service of the opposition, so if we serve early, the reply date moves up.

These dates assume no contrary order or individual rule. I had no legal research tool for this assignment, so the rules and cases above have not been cite-checked. Please have them verified before we rely on them in a filing.