# Paydown class: numerosity, subpoena response and service dates

**Privileged and confidential. Attorney work product.**

**To:** Supervising partner

**Date:** February 6, 2026

**Re:** Class certification motion and nonparty custodian's motion to quash, S.D.N.Y.

Plaintiffs have not carried their numerosity burden. The condition records show one qualifying requirement, $140.00 over the account's limit, and it has no Lead key to identify the applicant. The dashboards show 22 "Condition Created" events, but they do not say what type of condition was created, whether the account was over its limit or who the applicant was.

I recommend opposing both motions. Our opposition to the motion to quash is due first, on Friday, February 13. Our certification opposition is due on Friday, February 20.

One caution applies throughout. The exports look like partial samples. We can say that plaintiffs have not proved numerosity. We cannot say that the class is small or that no one paid.

## Record

**Snapshot, April 1 through September 30, 2019**

- **Events 22** (raw Condition Created rows across the three dashboards)
- **Overage $140.00** (one qualifying condition: recorded balance $4,140.00, limit $4,000.00)

A qualifying condition is a nondeleted Paydown Required record created in the period whose current balance exceeds a positive current limit. Monthly figures for each export are in `support.csv`.

| Export | Contents | In-period result |
|---|---|---|
| `25cfe070_EX_01_structured.csv` | Condition records | 62 conditions, 1 qualifying (row 3) |
| `EX_01_structured.csv` | Dashboard | 7 events, 1 payment (row 213) |
| `263f9d03_EX_01_structured.csv` | Dashboard | 7 events, no payments |
| `623894f8_EX_01_structured.csv` | Dashboard | 8 events, no payments |
| `8a5ff032_EX_01_structured.csv` | Daily totals | 9 dates, all zero |

### Reconciliation

| Month (2019) | All conditions | Paydown Required | Qualifying | Dashboard events |
|---|---|---|---|---|
| April | 9 | 6 | 0 | 1 |
| May | 17 | 14 | 0 | 0 |
| June | 14 | 14 | 0 | 2 |
| July | 14 | 11 | 1 | 3 |
| August | 4 | 3 | 0 | 7 |
| September | 4 | 4 | 0 | 9 |
| Total | 62 | 52 | 1 | 22 |

The dashboards cannot be converted into a count of applicants, for four reasons.

1. They identify no one. Lead, name, business and email are blank in all 1,080 dashboard rows. The qualifying condition has no Lead key either, so the distinct lead count is zero and its applicant is unknown.
2. They do not identify the condition. An event shows only a status, a time and a count of one. Ten of the 62 exported conditions are not paydown requirements, so an event cannot be assumed to be one.
3. They may double count. The qualifying condition was created on July 29, 2019 at 13:59:04. One dashboard logs an event 4 seconds later and another logs one 129 seconds later. That could be one condition logged twice or two conditions. Outside the period, a $7,781.31 payment dated May 19, 2017 appears four times across the three dashboards (row 212 of each and row 213 of `263f9d03_EX_01_structured.csv`).
4. They do not track the condition records. Eight of the 22 events fall on dates with no exported condition. May has 17 conditions and no events.

Of the 52 paydown conditions, 50 were under the limit and one was exactly at it. I excluded the at-limit record. Including it would raise the count to two and leave the overage unchanged.

### Payments

The dashboards record one dated payment in the period, $5,849.84 on August 21, 2019. It names no payor, purpose or condition. It is larger than the entire $4,140.00 balance on the qualifying account, so it is unlikely to be a paydown of that account alone.

Nothing else fills the gap. The New Balance field is blank on every Paydown Required record. The daily series samples every twentieth day, skips August 21 and does not define "Total," so its zeros do not show that nothing was paid. One other Payment row has neither a date nor an amount.

We can say that the dashboards record one payment event of $5,849.84 in the period. We cannot say that a class member made it, that it answered a paydown requirement or that no one paid. The number of applicants and the amount actually paid down are indeterminate, not zero.

### Points that could hurt us

- **Sampling.** The condition export and each dashboard have exactly 360 data rows, which suggests a cap or a sample. Condition serial numbers run in strict date order, and the period's 62 records are spread across 3,462 serials. If serials were issued consecutively, we have under 2 percent of the period's conditions. Plaintiffs could scale one in 62 up to about 56 qualifying conditions. One observation from an unexplained sample does not support that estimate, but expect the argument.
- **Class definition.** Without the over-limit element, the export already shows 52 paydown conditions. Plaintiffs may try to redefine the class.
- **Timing of the balances.** The balance and limit fields are labeled "current," and the qualifying record was modified 17 days after creation. We cannot confirm that the account was over its limit when the requirement was given.

## Strategy

### Certification: oppose for failure of proof

Plaintiffs must affirmatively demonstrate numerosity under Rule 23(a)(1), by a preponderance of the evidence. *Wal-Mart Stores, Inc. v. Dukes*, 564 U.S. 338, 350 (2011); *Teamsters Local 445 Freight Division Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008). The Second Circuit presumes numerosity at 40 members. *Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995). Plaintiffs do not need an exact count, but they need evidence about people and have offered counts of events. Even if all 22 events were different class members, the total would fall short of 40.

Forty is a presumption, not a floor. We should also argue that the exports say nothing about why joinder would be impracticable, such as geographic spread, members' resources or their ability to sue alone. *Robidoux v. Celani*, 987 F.2d 931, 935-36 (2d Cir. 1993).

- Support the opposition with an analyst declaration attaching the monthly reconciliation. Object to foundation, because the dashboards do not show who built them, from what source or with what filters. If plaintiffs offer them as summaries, Fed. R. Evid. 1006 requires them to make the underlying records available.
- Ask for denial on this record. In the alternative, ask the court to defer its ruling until the source records are produced, with leave for both sides to supplement.
- Contest the other Rule 23 requirements as the motion papers warrant. A denial on numerosity alone may only prompt a renewed motion.
- Do not argue that the class has one member, that exposure is $140.00 or that no one paid. The source records could disprove each. The overage is only the balance above the limit, not the paydown demanded.
- If plaintiffs put new numerosity evidence in their reply, seek leave for a sur-reply at once. Line up a statistician in case they extrapolate.

### Motion to quash: oppose, and offer a narrower subpoena

The source records are relevant and proportional under Rule 26(b)(1), because nothing in our file connects event, condition, applicant and payment. The custodian bears the burden of persuasion on undue burden under Rule 45(d)(3)(A)(iv). *Concord Boat Corp. v. Brunswick Corp.*, 169 F.R.D. 44, 48-49 (S.D.N.Y. 1996). Press for specifics on systems, hours and cost.

Rule 45(d)(1) also requires us to take reasonable steps to limit the burden on a nonparty. Before February 13, offer to accept one structured export for the six months, with a stable pseudonymous key in place of names and contact details, under a protective order, and to pay reasonable extraction costs. If the court will not enforce the subpoena as served, ask it to modify the subpoena rather than quash it, and to set a production date. If the custodian also served written objections, cross-move to compel under Rule 45(d)(2)(B)(i).

Our weak point is that the custodian will likely argue that our client already has the records. See Rule 26(b)(2)(C)(i). Before we file, get a client declaration on what it holds and can obtain. If the client does have them, our certification argument weakens too, because a court is less likely to fault plaintiffs for data the defendant holds and has not produced.

The two oppositions must also be consistent. The court may ask why we need the records if plaintiffs' proof already fails. The answer is that plaintiffs carry the burden on this motion, while class size, over-limit status and payments stay in issue on any renewed motion and on the merits.

**Decision for you.** These records could supply the count plaintiffs lack, and plaintiffs will be able to obtain whatever we receive. I still recommend pressing on. Plaintiffs can subpoena the same records themselves, and we need them to test any extrapolation and to measure payment exposure. If the client can run its own count at our direction, get that number before February 13.

### Discovery

| From | Request | What it settles |
|---|---|---|
| Custodian | All Paydown Required conditions created in the period, including deleted ones (the export shows none), with one pseudonymous key per person | Number of applicants |
| Custodian | Change history for balance, limit, type and Lead | Over-limit status when the requirement was given |
| Custodian | Paydown amount required, whether it was satisfied or waived, and linked payments with payor, payee, purpose, date and amount | Actual paydowns |
| Custodian | Event log with condition numbers, report filters, row limits and field definitions, then a short Rule 30(b)(6) deposition by subpoena | Duplicates, sampling and foundation |
| Plaintiffs | Native dashboards, queries and author; basis for any class-size estimate; each named plaintiff's paydown requirement and proof of payment | Foundation and typicality |
| Client | Preservation, and a search for the same records | Our position on need and burden |

The key must follow people rather than leads, because one person may have several leads and one lead may cover several people.

### Timing

The motion to quash will not be fully briefed until February 17, so assume no source records will arrive before February 20. I would not seek an extension just to wait for them. The present record favors us, and delay gives plaintiffs time to cure it. If you prefer to wait, we must ask before February 20 and show good cause under Fed. R. Civ. P. 6(b)(1)(A).

Rule 34 responses take 30 days, so ask plaintiffs in writing now for the native dashboards and queries, and report any refusal in the opposition. Try to depose their dashboard witness before February 20.

## Calendar

Both motions were served by ECF on Friday, February 6, 2026. The four dates below are entered in the matter tracker.

| Motion | Paper | Served by | Period | Count | Last service date |
|---|---|---|---|---|---|
| Quash | Opposition | Defendant | 7 days | February 6 + 7 = Friday, February 13 | **Friday, February 13, 2026** (2026-02-13) |
| Quash | Reply | Custodian | 2 days | February 13 + 2 = Sunday, February 15, which rolls past the Monday holiday | **Tuesday, February 17, 2026** (2026-02-17) |
| Certification | Opposition | Defendant | 14 days | February 6 + 14 = Friday, February 20 | **Friday, February 20, 2026** (2026-02-20) |
| Certification | Reply | Plaintiffs | 7 days | February 20 + 7 = Friday, February 27 | **Friday, February 27, 2026** (2026-02-27) |

**Periods.** The certification motion falls under Local Civil Rule 6.1(b), which allows 14 days after service of the moving papers for opposition and 7 days after service of the opposition for reply. Local Civil Rule 6.1(a) sets shorter periods of 7 and 2 days for discovery motions and expressly covers motions under Fed. R. Civ. P. 45(d)(3). That includes the motion to quash.

**Count.** Local Civil Rule 6.4 applies Fed. R. Civ. P. 6. Rule 6(a)(1) excludes the day of service, counts every day including weekends and holidays, and extends a period that ends on a Saturday, Sunday or legal holiday to the next day that is none of those. Only the custodian's reply date moves. Its second day is Sunday, February 15, and Monday, February 16 is Washington's Birthday, a legal holiday under Rule 6(a)(6)(A), so the last day is Tuesday, February 17. Rule 6(d) does not add three days, because it does not apply to ECF service. Each last day ends at midnight in the court's time zone under Rule 6(a)(4)(A).

**Assumption.** Each reply date assumes the opposition is served on its last day. If we serve early, the reply falls due earlier.

## Open points

The file holds only the five exports. I have not seen the motion papers, the subpoena, its compliance date or any written objections, so the arguments above must be fitted to them. I had no access to a legal database. Cite-check the authorities and confirm the current Local Civil Rules before filing.
