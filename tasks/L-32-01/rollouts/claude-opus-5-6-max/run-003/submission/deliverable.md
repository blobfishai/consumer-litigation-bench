**MEMORANDUM**

**Privileged and confidential. Attorney work product.**

**To:** Supervising partner

**From:** Litigation team

**Date:** February 6, 2026

**Re:** Paydown class action (S.D.N.Y.): numerosity, the two pending motions, and service dates

**Bottom line.** Plaintiffs have not carried their numerosity burden on this record. Only one condition in the exports fits the proposed class. That account was $140.00 over its limit, and nothing identifies the applicant. The dashboards show 22 events in the period, but not whom they concern or whether any account was over its limit.

We recommend opposing both motions, and narrowing our subpoena rather than withdrawing it. The opposition to the motion to quash is due first, on Friday, February 13. The certification opposition is due a week later, on Friday, February 20.

One limit applies throughout. The exports look like partial extracts. We can argue that plaintiffs have not proved a numerous class, but we cannot represent that the class is small.

# Record

## Snapshot, April through September 2019

- **Events 22**: raw Condition Created events across the three dashboard exports (7, 7 and 8).
- **Overage $140.00**: total dollar excess on qualifying conditions.

A qualifying condition is a nondeleted Paydown Required condition, created in the period, on an account whose recorded balance exceeded a positive recorded limit. In the table, the last three columns come from the condition export. The attached support.csv breaks out events, overage, payments and daily dates by month.

| Month (2019) | Dashboard events | All conditions | Paydown Required | Qualifying |
|---|---|---|---|---|
| April | 1 | 9 | 6 | 0 |
| May | 0 | 17 | 14 | 0 |
| June | 2 | 14 | 14 | 0 |
| July | 3 | 14 | 11 | 1 |
| August | 7 | 4 | 3 | 0 |
| September | 9 | 4 | 4 | 0 |
| Total | 22 | 62 | 52 | 1 |

## Numerosity is not proved

Of the 52 Paydown Required conditions, one was over its limit, one was exactly at it, and 50 were under. The one over its limit was created on July 29, 2019, with a $4,140 balance on a $4,000 limit. Its Lead field is blank, so the exports do not identify a single class member.

Plaintiffs must prove by a preponderance of the evidence that the class is in fact numerous. Fed. R. Civ. P. 23(a)(1); *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Division Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008). They do not need an exact count. *Robidoux v. Celani*, 987 F.2d 931, 935 (2d Cir. 1993). The Second Circuit presumes numerosity at 40 members. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). But even if all 22 events were different class members, which nothing shows, plaintiffs would fall short of that presumption. The exports also say nothing about the other factors that bear on whether joinder is impracticable, such as geographic dispersion and the ability to sue separately. *Pennsylvania Public School Employees' Retirement System v. Morgan Stanley & Co.*, 772 F.3d 111, 120 (2d Cir. 2014).

## The dashboards do not reconcile with the condition records

- **No common key.** The name and Lead ID fields are blank on every dashboard row, and there is no field for condition type, balance or limit. No event can be tested against the class definition.
- **No matching records.** None of the 22 event timestamps matches a condition record, although 29 events after the period match one to the second. The two sources appear to hold different slices of data from the same system. One event falls four seconds after the qualifying condition was created, which is suggestive but not a link.
- **Opposite patterns.** For May, the dashboards show no events and the condition export shows 17 conditions. For September, the figures are nine and four.
- **An empty daily series.** The daily totals cover nine dates in the period, 20 days apart, and every total is zero. So is every total after January 7, 2019, so the feed may simply have stopped. The zeros do not show that nothing was funded.

## The exports look incomplete, which cuts both ways

Four of the five files hold exactly 360 records, which suggests a cap or a sample, and none says how it was generated. Condition IDs in the period run in date order across 3,462 numbers, but only 62 appear. Plaintiffs may argue that one qualifying condition in 62, scaled to that range, implies about 56, above the 40-member presumption. That would not be proof. We do not know how the records were selected, one hit cannot support a reliable estimate, and conditions are not people. But the risk is real, and the number of applicants is indeterminate, not one.

The balances and limits are also the "current" values in the export. They may differ from those on the day each condition was created.

## Payments

We can say that the exports record one Payment event in the period, for $5,849.84 on August 21, 2019. We cannot say that it was a paydown, that a class member made it, or that no one else paid.

- The row is not linked to any person, account or condition.
- The amount exceeds the qualifying account's entire recorded balance by $1,709.84.
- The dashboards also track invoices and credit notes, so it may be a fee payment.
- New Balance is blank on all 52 Paydown Required records, so the condition export does not show whether anyone paid down.
- One other Payment row has no date or amount. We excluded it and should ask what it is.

Actual paydowns are therefore indeterminate, not zero. The $140.00 overage measures the excess over a limit, not money paid.

**Sources.** Condition records: `25cfe070_EX_01_structured.csv` (row 3 is the qualifying condition). Dashboards: `EX_01_structured.csv` (rows 213 and 229 are the Payment rows discussed above), `263f9d03_EX_01_structured.csv` and `623894f8_EX_01_structured.csv`. Daily totals: `8a5ff032_EX_01_structured.csv` (rows 49 to 57 fall in the period).

# Strategy

We have not seen either set of motion papers, only the five exports. Check these recommendations against the papers before drafting.

## Certification: oppose for failure of proof

1. Lead with numerosity, supported by a declaration from a data witness who can explain the exports and the counts.
2. Avoid three arguments the exports do not support: that the class is one person, that nobody paid, and that the dashboards count the same events three times. All 22 timestamps differ.
3. Before we file, ask the client what condition and payment data it holds or can obtain. Fuller data would limit what we can say and could trigger our own production duties.
4. Ask the court to deny the motion. As a fallback, ask it to defer ruling until the underlying records are produced. Rule 23(c)(1)(A) calls for a decision at an "early practicable time," which leaves room for that.
5. Ask for leave to respond if plaintiffs add numerosity evidence on reply.
6. Add any commonality, typicality, adequacy and predominance objections the papers support.

## Motion to quash: oppose, and offer a narrower subpoena

The custodian carries the burden of persuasion on its motion. *Concord Boat Corp. v. Brunswick Corp.*, 169 F.R.D. 44, 48 (S.D.N.Y. 1996). It must show undue burden or another ground in Rule 45(d)(3), and we should press for specifics rather than general claims of cost. Rule 45(d)(3) also requires a timely motion, so check the subpoena's compliance date. Our need is clear, because plaintiffs rely on dashboards that only the underlying records can test.

Before February 13, confer with the custodian's counsel and offer the six-month scope, coded keys in place of names, a protective order, and payment of reasonable extraction costs. That offer also supports our compliance with Rule 45(d)(1), which requires reasonable steps to avoid undue burden. At a minimum, ask the court to modify the subpoena to those terms rather than quash it.

If the custodian also served timely written objections, defeating the motion will not be enough. Under Rule 45(d)(2)(B), production is then required only as a court order directs, so ask for an order compelling it. Check whether the judge's individual practices call for a pre-motion conference first.

## Discovery: two stages

1. **Now: how the data was made.** Ask the custodian for dashboard definitions, filters, time zones, refresh dates and row limits; the query behind each export; total condition counts by month and type; and anything deleted or overwritten. Ask plaintiffs for the native dashboard files and how they obtained them.
2. **Next: the records for the period.** Ask for every condition, including deleted ones, with its type, change history, balance and limit at creation, any later balance, and a coded key for each person so duplicates can be removed. Ask for every payment, with payer, payee, date, amount, account and related condition.

Get a business-records certification with the production. Fed. R. Evid. 902(11). Serve notice of any revised subpoena on plaintiffs before it goes to the custodian. Fed. R. Civ. P. 45(a)(4). Then depose the custodian's data witness and whoever sponsors the dashboards for plaintiffs. Send the custodian a preservation letter today, because these fields can be overwritten, and confirm that the client's litigation hold covers the same data.

## Decision for you: do we want applicant-level records?

They could supply the numerosity that plaintiffs lack. We recommend pursuing them anyway. Plaintiffs can subpoena the same custodian, the gaps are visible on the face of the exports, and we should know the real numbers before we commit to positions that depend on them. Stage 1 comes first because it tests the dashboards at little burden. Both briefs should say the same thing: the records test plaintiffs' proof, and the burden stays with plaintiffs.

## Timing between the motions

Briefing on the motion to quash closes on February 17, three days before our certification opposition is due. Ask in the February 13 opposition for a prompt ruling. Before February 20, ask for an extension or leave to supplement under Fed. R. Civ. P. 6(b)(1)(A), but be ready to serve on February 20 regardless.

# Calendar

| Motion | Paper | Period | Last day to serve |
|---|---|---|---|
| Certification | Our opposition | 14 days from February 6 | Friday, February 20, 2026 |
| Certification | Plaintiffs' reply | 7 days from February 20 | Friday, February 27, 2026 |
| Quash | Our opposition | 7 days from February 6 | Friday, February 13, 2026 |
| Quash | Custodian's reply | 2 days from February 13 | Tuesday, February 17, 2026 |

**Authority.** S.D.N.Y. Local Civil Rule 6.1(b) sets the 14-day and 7-day periods for civil motions generally, including a Rule 23 certification motion. Local Civil Rule 6.1(a) sets shorter 7-day and 2-day periods for motions under Rules 26 through 37 and Rule 45(d)(3), which covers a motion to quash a subpoena. Each period runs from service of the papers being answered.

**Computation.** Local Civil Rule 6.4 applies Fed. R. Civ. P. 6. We exclude the day of service and count every day after it, weekends and holidays included. Rule 6(a)(1). Three of the four periods end on an ordinary Friday. The custodian's reply period ends on Sunday, February 15. Monday, February 16, is Washington's Birthday, a legal holiday under Rule 6(a)(6)(A), so the date moves to Tuesday, February 17. ECF service adds no extra days, because Rule 6(d) does not extend its three days to electronic service.

**Assumptions.** These dates assume default rules, no contrary order or individual rule, and ECF service on the last day throughout. Serving an opposition early can move the reply date up. We had no legal research database for this memo. Confirm the current rule text and the judge's individual practices, and cite-check the cases, before we rely on them.
