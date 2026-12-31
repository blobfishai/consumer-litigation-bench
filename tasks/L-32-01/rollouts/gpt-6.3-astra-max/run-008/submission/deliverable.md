# Paydown class certification and subpoena defense

**Attorney work product for the litigation partner** · S.D.N.Y. · February 6, 2026

**Plaintiffs have not carried their numerosity burden.** Oppose certification on this record. Oppose the custodian’s request to quash in full and offer a narrower production. The subpoena opposition comes first, on February 13.

## Record

**Events 22** · **Overage $140.00**

The reconciliation uses April 1 through September 30, 2019, inclusive, with dates and times as recorded.

| Measure | Apr | May | Jun | Jul | Aug | Sep | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Condition Created events | 1 | 0 | 2 | 3 | 7 | 9 | 22 |
| Nondeleted Paydown Required conditions | 6 | 14 | 14 | 11 | 3 | 4 | 52 |
| Qualifying over-limit conditions | 0 | 0 | 0 | 1 | 0 | 0 | 1 |

**Conditions.** Of 62 records by Condition Created Date in `25cfe070_EX_01_structured.csv`, 52 were nondeleted Paydown Required conditions with positive current limits. Fifty balances fell below the limit and one equaled it. Only July 29 (row 3) qualified, with a $4,140.00 current balance against a $4,000.00 limit. That yields **one distinct Condition ID and zero distinct nonblank Lead keys**. The blank Lead leaves the applicant count unknown. The current figures alone cannot establish the balance at notice or whether anyone received a requirement.

**Dashboards.** Counting raw Condition Created rows by Action Date yields 7 in `263f9d03_EX_01_structured.csv`, 8 in `623894f8_EX_01_structured.csv` and 7 in `EX_01_structured.csv`. May has 14 paydown conditions but no events. September has nine events against four conditions. The reports lack condition IDs, type, deletion status, balances and limits. All in-period Lead IDs are blank. On July 29, row 5 in the first and third dashboards shows 14:01:13 and 13:59:08 respectively, near the condition’s recorded 13:59:04. Timing cannot prove linkage or duplication. Reports may overlap, and one applicant may have multiple conditions. Coverage is unverified, so the event counts support no reliable estimate of distinct applicants.

**Payments.** The sole Payment by Action Date is **$5,849.84** on August 21 (`EX_01_structured.csv`, row 213). That amount cannot be linked to the July condition, its account or a settled paydown. The condition’s New Balance is blank. The separate daily series (`8a5ff032_EX_01_structured.csv`, rows 49–57) shows zero on just **nine distinct dates** out of 183 and omits August 21. Those zeros cannot establish nonpayment. The $140.00 measures excess balance only. **Actual paydowns in response to requirements and any resulting damages remain unknown.**

## Strategy

**Certification.** Seek denial without prejudice under [Rule 23(a)(1)](https://www.law.cornell.edu/rules/frcp/rule_23). Plaintiffs must establish impracticability of joinder by a preponderance, and the court must resolve disputed certification facts. [Teamsters Local 445 v. Bombardier, 546 F.3d 196, 202–04 (2d Cir. 2008)](https://law.justia.com/cases/federal/appellate-courts/ca2/06-3794/06-3794-cv_opn-2011-03-27.html). A reasonable estimate suffices. Forty members generally trigger a rebuttable presumption. Smaller classes can qualify based on the circumstances. [Consolidated Rail v. Town of Hyde Park, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/) and [Robidoux v. Celani, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://law.justia.com/cases/federal/appellate-courts/F2/987/931/240674/).

Assigning one distinct eligible applicant per event would suggest 22 people. The exports support neither that assumption nor a ceiling on class size. Small recoveries could deter individual suits, but the record lacks evidence of claim values, geographic dispersion, limited resources or judicial savings from avoiding multiple suits. This closed period suggests no future entrants. Submit the reconciliation by declaration. Alternatively seek a short deferral, expedited discovery and supplemental briefing. Membership turns on receipt of a requirement. Reserve payment and causation issues for any Rule 23(b)(3) predominance and damages analysis.

**Subpoena.** Confer now and seek enforcement as narrowed. Check timeliness, place of compliance, SDNY’s authority as compliance court or transferee, and whether the required conference request by letter-motion was denied or the conference left the dispute unresolved. [Local Civil Rule 37.2](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=42). Keep briefing on schedule.

Show relevance and proportionality by documenting which links cannot be obtained from the parties at lower cost. Seek a declaration quantifying hours and expense. On timely motion, Rule 45(d)(3)(A) requires quashing or modification for undue burden, inadequate time, geographic overreach or compelled disclosure of protected matter absent waiver or exception. Allow reasonable time, exclude and log privileged material, offer reasonable extraction costs and restrict coded production to counsel and experts by protective order. If objections require a motion to compel, proceed on notice and protect the nonparty from significant compliance expense. [Rule 26(b)(1), (b)(2)(C) and (c)](https://www.law.cornell.edu/rules/frcp/rule_26) and [Rule 45(c), (d)(1)–(3), (e) and (f)](https://www.law.cornell.edu/rules/frcp/rule_45).

**Targeted discovery**

1. Preserve source tables and audit logs. Obtain party records and plaintiffs’ dashboard queries, definitions, filters, refresh history and overlap rules first. If plaintiffs invoke [Evidence Rule 1006](https://www.law.cornell.edu/rules/fre/rule_1006), demand access to the underlying originals or duplicates.
2. Seek missing April–September event and condition histories, deletion flags, contemporaneous balances and limits, and delivery records. Request stable coded links among events, conditions, accounts, leads and applicants to count unique recipients. Leave the identity key with the custodian. Validate a sample and coverage by custodian declaration or focused deposition.
3. For qualifying notices only, trace ledger postings, allocations, reversals, confirmations and communications through a short follow-up period to distinguish responsive paydowns from routine payments.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. The last service dates assume no contrary order or individual rule and service on each deadline.

| Motion | Defense opposition | Movant’s reply |
|---|---|---|
| Rule 45(d)(3) quash | 7 days · Fri 2026-02-13 | Custodian · 2 days · Tue 2026-02-17 |
| Rule 23 certification | 14 days · Fri 2026-02-20 | Plaintiffs · 7 days · Fri 2026-02-27 |

[SDNY Local Civil Rule 6.1(a)–(c)](https://www.nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=28) expressly puts Rule 45(d)(3) motions on the shorter schedule in (a). Certification falls under (b). Subsection (c) requires ECF absent exemption. The Rule 45(d)(2)(B) subpoena objection period is separate.

Under [Fed. R. Civ. P. 5(b)(2)(E)](https://www.law.cornell.edu/rules/frcp/rule_5) and [Rule 6(a)(1), (4), (6) and (d)](https://www.law.cornell.edu/rules/frcp/rule_6), ECF service is complete on filing. The three extra days under Rule 6(d) do not apply to ECF. Exclude each service day, count intervening weekends and holidays, and start each reply period the day after opposition service. Roll weekend or holiday endpoints forward. Day two after February 13 is Sunday, February 15. Monday, February 16 is [Washington’s Birthday (Presidents’ Day)](https://www.nysd.uscourts.gov/about/holidays), making Tuesday, February 17 the last day. File and serve before midnight New York time.