# Paydown class certification and subpoena defense

**Privileged and confidential · Attorney work product**  
Litigation partner · Southern District of New York · February 6, 2026

**Plaintiffs have not carried their numerosity burden.** Oppose certification and defend a narrowed subpoena. Our opposition to the motion to quash is due first, on February 13. The missing evidence is the link between a recorded condition and an applicant who received it.

## Record

Events 22

Overage $140.00

**One condition qualifies.** We used April 1 through September 30, 2019 inclusive, with dates as recorded. Filtering `25cfe070_EX_01_structured.csv` by Condition Created Date yields 62 distinct conditions. Of the 52 nondeleted Paydown Required conditions with positive current limits, 50 balances were below their limits and one equaled its limit. The sole qualifying Condition ID appears on July 29 at 13:59:04 (row 3). Its current balance of $4,140.00 exceeded its $4,000.00 current limit by $140.00.

The blank Lead field yields **0 distinct nonblank Lead keys**. The applicant count is unknown. A blank key cannot tell us how many people received the requirement. The export supplies neither proof of notice nor assurance of complete coverage. Current figures alone cannot establish the historical balance and limit at any notice date.

**The dashboards count activity.** We counted every Condition Created row by Action Date, retaining possible overlaps.

| Action export | Raw events | Example row and recorded time |
|---|---:|---|
| `263f9d03_EX_01_structured.csv` | 7 | 5 · July 29, 14:01:13 −07:00 |
| `623894f8_EX_01_structured.csv` | 8 | 10 · September 9, 16:05:49 −07:00 |
| `EX_01_structured.csv` | 7 | 5 · July 29, 13:59:08 −07:00 |

The 22 distinct timestamps span 14 dates. Both July 29 events could reflect the same requirement. Timing cannot resolve overlap, and one applicant could have multiple conditions. The rows lack usable applicant and condition keys, condition type, deletion status, balances and limits. May has 14 paydown conditions and zero creation events. August and September together have 16 events and zero qualifying conditions. See `support.csv` for all six months.

**Actual paydowns are unknown.** Filtering all three action exports by Action Date yields one Payment, on August 21. Its Payments_Amount of $5,849.84 is the entire period total (`EX_01_structured.csv`, row 213). No payer, account, allocation or settlement record ties it to the July requirement. Neither the $140.00 overage nor the Payment entry establishes the amount demanded, paid in response or lost. Receipt of a requirement defines membership regardless of payment.

The separate daily series (`8a5ff032_EX_01_structured.csv`, rows 49–57) covers only 9 of 183 dates. All nine Totals are zero. It includes August 15 (row 55) but omits August 21. With no definition tying Total to paydowns, these zeros cannot establish nonpayment or fill missing dates.

## Strategy

**Oppose certification under Fed. R. Civ. P. 23(a)(1).** Plaintiffs must show by a preponderance of the evidence that joinder of all members is impracticable. A supported estimate can suffice without names or an exact count. [*Teamsters Local 445 Freight Div. Pension Fund v. Bombardier Inc.*, 546 F.3d 196, 202 (2d Cir. 2008)](https://openjurist.org/546/f3d/196/teamsters-local-445-freight-division-pension-fund-v-bombardier-inc). [*Robidoux v. Celani*, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://openjurist.org/987/f2d/931).

The Second Circuit presumes numerosity at 40 members, but smaller classes can qualify. [*Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995)](https://openjurist.org/47/f3d/473). Even the unsupported assumption of one unique qualifying applicant per event yields only 22. Without proof of coverage, 22 is no ceiling either. Plaintiffs show neither a reliable estimate nor practical barriers to joinder such as dispersion, limited means or difficulty suing separately. The overage tells us little about individual litigation incentives. This fixed period presents no apparent future-member issue, and the record shows no multiplicity of suits that would make joinder inefficient.

Seek denial on this record with a declaration explaining the reconciliation. Alternatively, request limited discovery and supplemental briefing before decision. Ask plaintiffs to substantiate coverage and deduplication. If they offer the dashboards as substantive summaries, demand access to the source records under [Fed. R. Evid. 1006(a)–(b)](https://www.law.cornell.edu/rules/fre/rule_1006).

**Ask the court to deny wholesale quashing or modify the subpoena.** Verify S.D.N.Y. is the district of compliance or received a proper transfer. Check the custodian’s pre-motion conference request and follow the same procedure before moving to compel. A Rule 45 motion may be heard once the court denies the letter-motion requesting a conference or the conference fails to resolve the dispute. [Local Civil Rule 37.2](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=42).

Confer now and request itemized burden and cost evidence. Show relevance and proportionality under Rule 26(b)(1) by documenting gaps in party sources and limiting nonparty production to the missing records needed to test membership and payment attribution. On timely motion, Rule 45(d)(3)(A) requires quashing or modification for inadequate time, geographic overreach, protected matter absent waiver or exception, or undue burden. Allow reasonable time and comply with Rule 45(c)’s 100-mile limit. Offer phased electronic production and cost sharing. Exclude privileged material, request a log and seek a protective order limiting access to counsel and experts. If we move to compel after objection, give notice and ensure the order protects the nonparty from significant expense. [Fed. R. Civ. P. 26(b)(1), (b)(2)(C), (c) and 45(c)–(f)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=89).

1. **Test coverage and identity first.** Preserve the underlying records. Obtain six months of native condition and action records, extraction queries, filters, field definitions, audit histories and control totals. Request stable pseudonymous links among events, conditions, accounts, leads and applicants. Check repeat applications, historical balances and limits, deletions, notices and delivery logs before counting unique recipients.
2. **Trace payments only for verified matches.** Obtain posting, allocation, reversal and satisfaction records tied to each requirement, with notices or correspondence establishing purpose. Seek a custodian declaration on completeness and matching, followed if necessary by a limited Rule 30(b)(6) examination.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. With no contrary order or individual rule, [S.D.N.Y. Local Civil Rule 6.1(a)–(c), effective January 2, 2026](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=28) controls. Rule 6.1(a) expressly covers a Rule 45(d)(3) motion to quash. Rule 6.1(b) governs certification as an ordinary civil motion. Rule 6.1(c) calls for ECF. Each reply runs from last-day ECF service of our opposition.

| Motion | Defense opposition | Movant’s reply |
|---|---|---|
| Quash · Rule 45(d)(3) | 7 days · Fri 2026-02-13 | Custodian · 2 days · Tue 2026-02-17 |
| Certification · Rule 23 | 14 days · Fri 2026-02-20 | Plaintiffs · 7 days · Fri 2026-02-27 |

Under Rule 6(a), exclude each service day and count all calendar days, including weekends and holidays. Move a weekend or holiday deadline to the next business day. The custodian’s second day is Sunday, February 15. Monday, February 16 is Washington’s Birthday, so service is due Tuesday. [S.D.N.Y. holiday calendar](https://www.nysd.uscourts.gov/about/holidays). The other dates need no adjustment. ECF service is complete on filing under Rule 5(b)(2)(E). Rule 6(d)’s three extra days do not apply to electronic service. File before midnight Eastern time on each due date. [Fed. R. Civ. P. 5(b)(2)(E), 6(a)(1), (4)(A), (6)(A) and 6(d)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=31).