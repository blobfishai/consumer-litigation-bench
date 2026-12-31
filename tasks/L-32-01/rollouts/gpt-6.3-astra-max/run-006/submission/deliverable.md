# Paydown class certification and subpoena defense

**Privileged and confidential · Attorney work product**  
**To the litigation partner · S.D.N.Y. · February 6, 2026**

**Plaintiffs have not carried their numerosity burden.** Seek denial of certification without prejudice. Oppose the motion to quash and offer a narrower subpoena. Only one condition meets the proposed financial test. The exports cannot establish how many people received qualifying requirements or how much anyone paid in response.

## Record

**Events 22**  ·  **Overage $140.00**

The reconciliation uses April 1 through September 30, 2019, inclusive, with dates as recorded. See support.csv for monthly figures.

**Condition records**  
Filtering on Condition Created Date yields 62 distinct Condition IDs, including 52 nondeleted Paydown Required conditions with positive Current Limits. Recorded Current Balance was below the limit for 50 and equal to it for one. **Only one condition qualified.** On July 29 the balance was $4,140.00 against a $4,000.00 limit. Summing balance less limit once per qualifying ID yields $140.00 (25cfe070_EX_01_structured.csv, row 3).

The qualifying row has a blank Lead, so there are **0 distinct nonblank Lead keys**. A missing key cannot establish zero applicants. One person could have multiple leads, accounts or conditions. The export does not establish completeness, communication to an applicant or whether current values reflect conditions at issuance.

**Funding dashboards**  
The raw count includes every Condition Created row by Action Date, without deduplication.

| Action export | Raw events | Example row |
|---|---:|---:|
| 263f9d03_EX_01_structured.csv | 7 | 5 |
| 623894f8_EX_01_structured.csv | 8 | 3 |
| EX_01_structured.csv | 7 | 5 |

The 22 events span 14 dates. They lack Condition IDs, populated Lead IDs, condition types, deletion flags, balances and limits. On July 29 two dashboards logged creations at 13:59:08 and 14:01:13. The condition export records a single creation at 13:59:04. Proximity alone proves neither a match nor duplication. May has 14 paydown conditions and zero dashboard creations. The series may overlap or omit records, so their sum cannot establish unique conditions or people.

**Payments**  
The only in-period Payment by Action Date, on August 21, accounts for the full $5,849.84 in Payments_Amount (EX_01_structured.csv, row 213). No link identifies the payer, account, condition or purpose. The separate daily series has nine distinct dates, all with Total zero, and omits August 21 (8a5ff032_EX_01_structured.csv, rows 49–57). Those zeros cannot exclude payments on unreported days. The $140.00 excess establishes neither the amount demanded nor damages. **Actual paydowns in response remain unknown.** Membership turns on receiving a requirement regardless of payment.

## Strategy

### Oppose certification

Plaintiffs must prove by a preponderance of the evidence that joinder of all members is impracticable. The court must rigorously assess the evidence and resolve material factual disputes. [Fed. R. Civ. P. 23(a)(1)](https://www.law.cornell.edu/rules/frcp/rule_23) and [*Teamsters Local 445 v. Bombardier*, 546 F.3d 196, 202 (2d Cir. 2008)](https://law.justia.com/cases/federal/appellate-courts/ca2/06-3794/06-3794-cv_opn-2011-03-27.html).

The Second Circuit presumes numerosity at 40 members. Smaller classes can qualify, and a reasonable estimate grounded in evidence can suffice without an exact roster. [*Consolidated Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/) and [*Robidoux v. Celani*, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://openjurist.org/987/f2d/931).

Of the 52 paydown entries, 51 fail the financial test. The 22 generic events supply no reliable estimate of recipients. The record shows no geographic dispersion, financial barriers to individual suits or judicial economies sufficient to make joinder impracticable for this historical group. File a declaration explaining the reconciliation. Avoid asserting a one-person ceiling. If the court wants a fuller record, seek brief, targeted discovery and supplemental briefing before it rules under Rule 23(c)(1)(A).

### Preserve the subpoena through targeted modification

Confirm SDNY is the compliance court or a proper transferee. Check that the custodian requested a discovery conference by letter-motion and that the request was denied or the dispute remained unresolved under [Local Civil Rule 37.2](https://nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=42). Confer now. To show relevance and proportionality, inventory party sources first. Limit the subpoena to missing records needed to link applicants to requirements, test dashboard overlap and trace actual payments. Ask the custodian to quantify retrieval time, costs and technical obstacles. [Fed. R. Civ. P. 26(b)(1), (b)(2)(C)](https://www.law.cornell.edu/rules/frcp/rule_26) and [*Adomni, Inc. v. CT Media, LLC*, No. 23-cv-10338, ECF 48 at 3–4 (S.D.N.Y. Nov. 19, 2024)](https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1%3A2023cv10338/610971/48/).

On timely motion the court must quash or modify for undue burden, insufficient time, violation of geographic limits or compelled disclosure of protected matter absent waiver or exception. Offer reasonable time, a compliant location, secure electronic delivery, a privilege log and a Rule 26(c) order restricting coded records to counsel. Minimize nonparty burden and offer to cover reasonable extraction costs. Any order compelling production over objection must protect the nonparty from significant expense. [Fed. R. Civ. P. 45(c), (d)(1)–(3), (e)(2), (f)](https://www.law.cornell.edu/rules/frcp/rule_45).

### Stage discovery

1. **Who received a requirement?** Preserve the source tables and audit logs. Use [Rule 34](https://www.law.cornell.edu/rules/frcp/rule_34) to seek plaintiffs’ dashboard queries and source files. Ask the custodian for native extracts for April–September 2019, data definitions, filters, coverage and overlap rules. Obtain stable coded links among events, conditions, accounts, leads and people, plus edit, deletion, balance and limit histories. Match notices and delivery logs, then deduplicate recipients across accounts and months. Request a custodian declaration and, if necessary, a focused [Rule 30(b)(6)](https://www.law.cornell.edu/rules/frcp/rule_30) deposition.
2. **What was paid in response?** For matched accounts, trace instructions and amounts demanded to dated ledger postings, allocation records, receipts, reversals and waiver or satisfaction records. Verify the August event’s purpose and how the daily Total is calculated. Sample disputed matches before expanding production.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. The [SDNY Local Civil Rules, effective January 2, 2026](https://nysd.uscourts.gov/sites/default/files/local_rules/2026-01-02%20-%20EDNY%20and%20SDNY%20Joint%20Local%20Rules%20As%20Amended.pdf#page=28) set two schedules. Local Civil Rule 6.1(b) governs the Rule 23 motion. Local Civil Rule 6.1(a) expressly covers the Rule 45(d)(3) motion to quash. These last service dates assume default practice and last-day service via ECF under Rule 6.1(c).

| Motion | Opposition period | Defendant serves by | Reply period | Movant serves by |
|---|---:|---|---|---|
| Quash | 7 days | Fri 2026-02-13 | Custodian · 2 days | Tue 2026-02-17 |
| Certification | 14 days | Fri 2026-02-20 | Plaintiffs · 7 days | Fri 2026-02-27 |

Exclude each triggering service day, count all intervening calendar days and roll a weekend or holiday endpoint forward to the next business day. Each reply runs from service of the opposition. Day two for the custodian is Sunday, February 15. Monday, February 16 is Washington’s Birthday, so the reply carries to Tuesday, February 17. [Fed. R. Civ. P. 6(a)(1), (6)](https://www.law.cornell.edu/rules/frcp/rule_6), [5 U.S.C. § 6103(a)](https://www.govinfo.gov/content/pkg/USCODE-2024-title5/html/USCODE-2024-title5-partIII-subpartE-chap61-subchapI-sec6103.htm) and [SDNY holiday calendar](https://nysd.uscourts.gov/about/holidays).

Complete filing and service via ECF before midnight Eastern time on each listed date. ECF service is complete upon successful filing under [Rule 5(b)(2)(E)](https://www.law.cornell.edu/rules/frcp/rule_5). [Rules 6(a)(4)(A) and 6(d)](https://www.law.cornell.edu/rules/frcp/rule_6) set the electronic cutoff and give no three-day extension for ECF service.