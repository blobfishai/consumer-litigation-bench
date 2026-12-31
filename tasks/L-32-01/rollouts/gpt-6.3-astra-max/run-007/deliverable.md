# Paydown class certification and subpoena defense

**Attorney work product · To the litigation partner · S.D.N.Y. · February 6, 2026**

## Record

**Events 22 · Overage $140.00**

**Plaintiffs have not shown numerosity.** Only one condition qualifies. The five exports establish neither how many distinct applicants received a qualifying requirement nor how much anyone paid in response.

**Condition records.** Filtering `25cfe070_EX_01_structured.csv` by Condition Created Date as recorded, April 1 through September 30, 2019 inclusive, yields 62 distinct Condition IDs. Of 52 nondeleted Paydown Required conditions with positive Current Limits, 50 balances were below limit and one equaled its $5,000 limit (row 2). Only the July 29 condition exceeded its limit (row 3). Its $4,140 Current Balance less its $4,000 Current Limit gives $140.00. The Lead is blank, yielding **zero distinct nonblank Lead keys**. That gap supports neither a finding of zero applicants nor a ceiling of one. Creation alone cannot prove notice, the balance when notice reached an applicant or the amount demanded.

**Dashboard reconciliation.** Counting raw Condition Created rows by Action Date as recorded, without time conversion or deduplication, yields 22 events across 14 dates.

| Action export | Events | Illustrative entry as recorded |
|---|---:|---|
| `263f9d03_EX_01_structured.csv` | 7 | July 29, 14:01:13 −07:00 (row 5) |
| `623894f8_EX_01_structured.csv` | 8 | September 3, 07:00:58 −07:00 (row 9) |
| `EX_01_structured.csv` | 7 | July 29, 13:59:08 −07:00 (row 5) |

The two July 29 events could both reflect the 13:59:04 condition. Yet the September 3 event falls just 23 seconds from a below-limit condition on the displayed clocks ($2,780 against $6,000 at 07:00:35, row 6). Condition timestamps lack UTC offsets. The dashboards omit Condition ID, type, deletion status, balance and limit. All 22 events have blank Lead IDs. Timing cannot establish a match, a duplicate or a unique applicant. May shows 14 Paydown Required records and no creation events. September shows nine events and no qualifying condition. Completeness is unproven.

**Payments.** Only one Payment has an in-period Action Date. The August 21 event shows $5,849.84 in `Payments_Amount` (`EX_01_structured.csv`, row 213). It lacks a Lead ID, account allocation and stated purpose. The separate `8a5ff032_EX_01_structured.csv` covers just 9 of 183 dates. All nine entries show zero in the Total column. The only August observation is August 15 (row 55), leaving August 21 unobserved. The series does not define Total or establish zeros for missing days. Payment on the qualifying account remains unknown. Using either the $140.00 excess or the $5,849.84 event as damages would be speculative. Membership turns on receiving the requirement, regardless of payment.

## Strategy

**Seek denial of certification without prejudice.** Plaintiffs must prove by a preponderance of the evidence that joining all members would be impracticable. Ask the court to test the underlying data rigorously. [Fed. R. Civ. P. 23(a)(1)](https://www.law.cornell.edu/rules/frcp/rule_23), [Teamsters v. Bombardier, 546 F.3d 196, 202 (2d Cir. 2008)](https://law.justia.com/cases/federal/appellate-courts/ca2/06-3794/06-3794-cv_opn-2011-03-27.html).

A supported estimate can suffice without an exact roster. The Second Circuit generally presumes numerosity at 40 members. Smaller classes can qualify on particular facts. [Robidoux v. Celani, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://law.justia.com/cases/federal/appellate-courts/F2/987/931/240674/), [Consol. Rail v. Town of Hyde Park, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/).

Even assigning each event to a different qualifying applicant would yield only 22. A person could have several accounts or conditions. An estimate based on events would be as speculative as the purchaser count inferred from shares sold in [Demarco v. Edens, 390 F.2d 836, 845 (2d Cir. 1968)](https://openjurist.org/390/f2d/836/demarco-v-b-edens-grandinetti-f-k). There is no evidence of geographic dispersion, financial obstacles to individual suits or enough duplicative litigation to make joinder impracticable.

Submit an analyst declaration explaining `support.csv` and the exclusions. If the court defers decision, seek expedited discovery and leave to supplement. Brief both motions on time absent a contrary order.

**Oppose the motion to quash and propose modification.** Show relevance and proportionality by identifying the links needed to test class size and payment attribution, then limiting the subpoena to records unavailable from the parties. Ask the custodian to substantiate undue burden with hours and costs and to log any privilege claims. [Rule 26(b)(1), (2)(C)](https://www.law.cornell.edu/rules/frcp/rule_26), [Athalonz v. Under Armour, 2024 WL 1555685, at *3 (S.D.N.Y. Apr. 10, 2024)](https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1%3A2024mc00047/614467/32/).

Confirm timeliness and SDNY’s authority as the compliance court or proper transferee. Check that the custodian’s letter-motion for a premotion conference was denied or that a conference left the dispute unresolved. Follow the same procedure before moving to compel. [Local Civil Rule 37.2](https://www.nysd.uscourts.gov/sites/default/files/local_rules/past_editions/Local%20Rules%20Archive/2026-01-02%20-%20Joint%20EDNY%20SDNY%20Local%20Rules/Joint%20EDNY%20SDNY%20Local%20Rules.pdf#page=42).

On timely motion, the compliance court must quash or modify for undue burden, inadequate time, geographic overreach or compelled disclosure of privileged or protected matter absent waiver or exception. Confer now to minimize nonparty expense. Offer phased electronic production, reasonable time, coded records under a protective order and cost sharing. If necessary, seek an order compelling limited production on notice. Any such order over objection must protect the nonparty from significant compliance expense. [Rule 45(c), (d)(1)–(3), (e)(2), (f)](https://www.law.cornell.edu/rules/frcp/rule_45), [Rule 26(c)](https://www.law.cornell.edu/rules/frcp/rule_26).

**Targeted discovery**

1. Preserve native files and audit logs. Check our systems and seek plaintiffs’ dashboard queries, filters, data definitions and counting method under [Rule 34](https://www.law.cornell.edu/rules/frcp/rule_34). Start nonparty discovery with a sample of otherwise unavailable records.
2. Obtain the complete April–September condition history, deletion flags, dated balances and limits, notices and proof of delivery. Request a crosswalk linking events, conditions, accounts, leads and applications to stable, pseudonymous person keys. Resolve repeat and joint applicants before counting.
3. Trace qualifying requirements through disposition using linked ledgers, receipts, posting dates, purpose codes, allocations, reversals and satisfaction records. Authenticate by custodian declaration or focused [Rule 30(b)(6)](https://www.law.cornell.edu/rules/frcp/rule_30) testimony on coverage, time zones and duplication.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. Under [SDNY Local Civil Rule 6.1(a)–(c)](https://www.nysd.uscourts.gov/sites/default/files/local_rules/past_editions/Local%20Rules%20Archive/2026-01-02%20-%20Joint%20EDNY%20SDNY%20Local%20Rules/Joint%20EDNY%20SDNY%20Local%20Rules.pdf#page=28), Rule 45(d)(3) motions follow the expedited schedule in subsection (a) and Rule 23 motions follow the general schedule in subsection (b). Each reply runs from service of our opposition on its last day.

| Motion | Defense opposition | Movant’s reply |
|---|---|---|
| Quash · 6.1(a) | 7 days · Fri 2026-02-13 | Custodian · 2 days · Tue 2026-02-17 |
| Certification · 6.1(b) | 14 days · Fri 2026-02-20 | Plaintiffs · 7 days · Fri 2026-02-27 |

Exclude each service day, count all calendar days and extend a weekend or legal holiday endpoint to the next business day. For the quash reply, Saturday, February 14 counts as day one and Sunday, February 15 as day two. Monday, February 16 is Washington’s Birthday, so service is due Tuesday, February 17. No other date shifts. [Rule 6(a)(1), (5)–(6)](https://www.law.cornell.edu/rules/frcp/rule_6), [2026 federal holidays](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/).

ECF service is complete upon successful filing. Rule 6(d)’s three-day extension does not apply to Rule 5(b)(2)(E) electronic service. File before midnight Eastern on each due date. [Rule 5(b)(2)(E)](https://www.law.cornell.edu/rules/frcp/rule_5), [Rule 6(a)(4)(A), (d)](https://www.law.cornell.edu/rules/frcp/rule_6), [SDNY ECF Rule 3.3](https://nysd.uscourts.gov/sites/default/files/pdf/ecf_rules/ECF%20Rules%20February%202%202026%20FINAL%20v2.pdf#page=7).