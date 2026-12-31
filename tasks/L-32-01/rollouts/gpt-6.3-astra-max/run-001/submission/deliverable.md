# Paydown class certification and subpoena defense

**To the litigation partner · S.D.N.Y. · February 6, 2026**  
Privileged attorney work product

## Record

Events 22  
Overage $140.00

**Plaintiffs have not shown numerosity.** Only one condition qualifies. Its Lead field is blank. We cannot reliably estimate how many applicants received qualifying requirements or infer that joinder would be impracticable.

**Conditions.** We used dates as recorded, April 1 through September 30, 2019 inclusive. Of 62 distinct conditions by Condition Created Date, 52 were nondeleted Paydown Required entries with positive current limits. Fifty balances fell below the limit and one equaled it. Only the July 29 record shows a positive difference between Current Balance and Current Limit ($4,140.00 less $4,000.00). See `25cfe070_EX_01_structured.csv`, row 3. This yields **1 distinct Condition ID and 0 distinct nonblank Lead keys**. Even a populated Lead key need not identify a unique person. The blank field leaves the applicant count unknown. The current values may postdate creation, and the export establishes neither full coverage nor delivery to an applicant.

**Dashboard reconciliation.** We counted every Condition Created row by Action Date across the three exports. The monthly detail is in `support.csv`.

| Action export | Raw events | Example row |
|---|---:|---:|
| `263f9d03_EX_01_structured.csv` | 7 | 5 |
| `623894f8_EX_01_structured.csv` | 8 | 3 |
| `EX_01_structured.csv` | 7 | 5 |

All 22 Lead ID cells are blank. The dashboards omit Condition ID, condition type, deletion status, balances and limits. May has 14 paydown conditions and no creation events. On July 29 the first and third dashboards show 14:01:13 and 13:59:08, both at UTC−07:00. The condition shows 13:59:04 without an offset. Proximity cannot establish a match or a duplicate. One person could generate several events or conditions. Neither series supports extrapolation to people.

**Payments.** Summing Payments_Amount for Payment events by Action Date yields $5,849.84 across all three exports, entirely from August 21 (`EX_01_structured.csv`, row 213). Nothing connects it to a qualifying account, payer or demand. The separate `8a5ff032_EX_01_structured.csv` series covers just 9 of 183 dates, all with Total zero (e.g., row 55). It omits August 21. Its aggregate zeros cannot resolve individual payments or fill missing days. The $140.00 overage establishes no demand amount, payment or damages. **How much applicants paid in response remains unknown.** Membership turns on receiving a requirement, regardless of payment.

## Strategy

**Oppose certification.** Seek denial without prejudice. Plaintiffs must show by a preponderance of the evidence that the class is so numerous that joining all members would be impracticable. A supported estimate can suffice without names or an exact count. The Second Circuit presumes numerosity at 40 members and permits a smaller class on appropriate facts. [Fed. R. Civ. P. 23(a)(1)](https://www.law.cornell.edu/rules/frcp/rule_23) · [Robidoux v. Celani, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://openjurist.org/987/f2d/931) · [Consol. Rail, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/) · [Pa. Pub. Sch. Emps.’ Ret. Sys., 772 F.3d 111, 119–20 (2d Cir. 2014)](https://law.justia.com/cases/federal/appellate-courts/ca2/13-2095/13-2095-2014-10-31.html)

Even assuming small stakes deter suit, there is no evidence of geographic dispersion, limited means, barriers to joining or enough parallel litigation to make aggregation necessary. The fixed period excludes future entrants. Support denial with a declaration explaining the counts. Alternatively seek a short deferral for targeted discovery and supplemental briefing. Keep both schedules unless the court orders relief.

**Oppose the motion to quash.** Seek denial or modification preserving a limited production. Confirm S.D.N.Y. is the compliance court or received a proper transfer. Check time to comply, geographic limits, privilege and the custodian’s request for a discovery conference. Before any separate enforcement motion, request a conference by letter-motion and proceed if denied or unresolved. [Local Civil Rule 37.2](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=42) · [Fed. R. Civ. P. 45(c)–(f)](https://www.law.cornell.edu/rules/frcp/rule_45)

Source records can resolve membership and payment links missing from the dashboards. To show proportionality, identify gaps after seeking party copies and seek only the necessary fields from the custodian. Ask the custodian to substantiate burden with hours and costs. A timely showing of undue burden requires quashing or modification. Minimize burden through phased electronic production, reasonable time, privilege screening and coded records under a protective order. Any order compelling compliance over objection must protect the nonparty from significant expense. [Rule 26(b)–(c)](https://www.law.cornell.edu/rules/frcp/rule_26) and [45(d)(1)–(3)](https://www.law.cornell.edu/rules/frcp/rule_45) · [Moline v. Pecos River Talc, slip op. 3–4 (S.D.N.Y. Oct. 10, 2025)](https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1%3A2025mc00391/649218/16/)

**Discovery priorities**

1. Preserve source tables, queries and audit logs. Seek extraction filters, field definitions, time zones, coverage, duplicate handling and control totals. If plaintiffs offer summary evidence under Rule 1006, demand access to the underlying records. [Fed. R. Evid. 1006(b)](https://www.law.cornell.edu/rules/fre/rule_1006)
2. Obtain the complete six-month condition and action tables, historical balances and limits, deletion and waiver logs, notices and proof of delivery. Use stable coded links among events, conditions, accounts, applications, leads and people to resolve repeat applications and co-applicants.
3. For matched accounts, trace stated demands to receipts, ledger postings, allocations, reversals and satisfaction records, including linked follow-up entries. Obtain a custodian declaration on completeness and a focused [Rule 30(b)(6)](https://www.law.cornell.edu/rules/frcp/rule_30) deposition if gaps persist.

## Calendar

| Motion | Defense opposition | Movant’s reply |
|---|---|---|
| Quash under Rule 45(d)(3) | 7 days · Friday, 2026-02-13 | Custodian · 2 days · Tuesday, 2026-02-17 |
| Certification under Rule 23 | 14 days · Friday, 2026-02-20 | Plaintiffs · 7 days · Friday, 2026-02-27 |

For these noticed motions, Local Civil Rule 6.1(a) expressly covers Rule 45(d)(3). Rule 6.1(b) governs certification. File and serve via ECF before midnight Eastern on the dates above. [S.D.N.Y. Local Civil Rule 6.1(a)–(c)](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=28) · [ECF Rule 3.3](https://www.nysd.uscourts.gov/sites/default/files/pdf/ecf_rules/ECF%20Rules%20February%202%202026%20FINAL.pdf#page=7)

Exclude Friday, February 6, when both motions were served. Each reply period starts the day after the defense serves its opposition on the last permissible day. ECF service is complete upon filing. Rule 6(d)’s three extra days do not apply. Count intervening weekends and holidays. Roll a weekend or holiday endpoint to the next business day. The custodian’s second day is Sunday, February 15. Monday, February 16 is Washington’s Birthday (Presidents’ Day), extending the reply to Tuesday, February 17. [Fed. R. Civ. P. 5(b)(2)(E)](https://www.law.cornell.edu/rules/frcp/rule_5) · [Rule 6(a)(1), (4), (6) and (d)](https://www.law.cornell.edu/rules/frcp/rule_6) · [S.D.N.Y. holidays](https://www.nysd.uscourts.gov/about/holidays)