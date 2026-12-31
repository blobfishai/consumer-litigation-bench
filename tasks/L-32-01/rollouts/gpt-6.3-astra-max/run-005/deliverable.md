# Paydown class certification and subpoena defense

**Attorney work product · Defense litigation partner · S.D.N.Y. · February 6, 2026**

**Plaintiffs have not shown numerosity.** Seek denial of certification without prejudice. Oppose wholesale quashing and offer a narrower subpoena now. Our first deadline is February 13.

## Record

Events 22  ·  Overage $140.00

I reviewed all five exports for April 1 through September 30, 2019, inclusive, using dates as recorded without time-zone conversion. See support.csv for monthly results.

**Conditions.** Of 62 distinct Condition IDs by Condition Created Date, 52 were nondeleted Paydown Required conditions with positive Current Limits. Current Balance was below the limit in 50 and equal to it in one. Only the July 29 condition qualified. Its $4,140.00 balance less its $4,000.00 limit accounts for the full $140.00 excess. Lead and New Balance are blank. There are **0 distinct nonblank Lead keys**. The **applicant count is unknown**. One person could have multiple leads, accounts or conditions. The export establishes neither delivery of a requirement nor the balances at delivery. See `25cfe070_EX_01_structured.csv`, rows 2–361, especially row 3.

**Dashboards.** Counting every Condition Created row by Action Date yields 22 events on 14 dates. All 22 have blank Lead ID fields. The reports lack Condition ID, condition type, deletion status, balances and limits.

| Action export | Raw events | Example |
|---|---:|---|
| `263f9d03_EX_01_structured.csv` | 7 | Row 5 |
| `623894f8_EX_01_structured.csv` | 8 | Row 3 |
| `EX_01_structured.csv` | 7 | Row 5 |

The two row 5 events on July 29 show 14:01:13 and 13:59:08 at offset −07:00. The only condition that day shows 13:59:04 without a zone. Proximity suggests possible overlap but cannot establish identity or justify deduplication. Eight events have no same-day condition and 45 conditions have no same-day event. May alone has 17 conditions and zero events. Coverage is unverified. Adding these series or extrapolating from them would give an unreliable headcount.

**Payments.** The sole Payment event on August 21 reports **$5,849.84** in Payments_Amount (`EX_01_structured.csv`, row 213). No key ties it to the July requirement, an account or an applicant. The daily series covers just 9 of 183 dates, all with Total zero, omitting August 21 (`8a5ff032_EX_01_structured.csv`, rows 49–57). Those zeros cannot exclude payment. Neither the event amount nor the overage establishes the sum demanded, paid in response or recoverable as damages. **How much applicants paid in response remains unknown.** Membership turns on being given the requirement, regardless of payment.

## Strategy

**Oppose certification.** Rule 23(a)(1) requires plaintiffs to show by a preponderance that joinder of all members is impracticable. The court must rigorously assess the evidence. [*Wal-Mart Stores v. Dukes*, 564 U.S. 338, 350–51 (2011)](https://supreme.justia.com/cases/federal/us/564/338/), [*Teamsters Local 445 v. Bombardier*, 546 F.3d 196, 202 (2d Cir. 2008)](https://law.justia.com/cases/federal/appellate-courts/ca2/06-3794/06-3794-cv_opn-2011-03-27.html).

A reasonable estimate can suffice without names or an exact count. The Second Circuit presumes numerosity at 40 members. Smaller classes can qualify depending on the circumstances. [*Consol. Rail Corp. v. Town of Hyde Park*, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/), [*Robidoux v. Celani*, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://law.justia.com/cases/federal/appellate-courts/F2/987/931/240674/).

Counting one distinct eligible applicant per event would yield just 22, below the presumption. That assumption lacks support, and incomplete coverage could also understate the population. Small claims could discourage separate suits, but these exports support no reliable class estimate and show no claim values, geographic dispersion, limited resources or likely multiplicity of suits. The class period is closed. Frame the defect as a failure of proof on joinder.

Submit an analyst declaration reproducing the counts. If the court defers ruling, seek a short period of targeted discovery and supplemental briefing before decision under Rule 23(c)(1)(A). For any Rule 23(b)(3) damages class, preserve predominance and superiority objections if receipt, causation or payment allocation requires individual proof.

**Oppose blanket quashing.** Verify timeliness, service, Rule 45(c) geographic compliance and S.D.N.Y.’s authority as compliance court or Rule 45(f) transferee. Check the custodian’s [Local Civil Rule 37.2](https://wp.nysd.uscourts.gov/sites/default/files/local_rules/past_editions/Local%20Rules%20Archive/2026-01-02%20-%20Joint%20EDNY%20SDNY%20Local%20Rules/Joint%20EDNY%20SDNY%20Local%20Rules.pdf#page=42) conference request. Confer now. If objections require a motion to compel under Rule 45(d)(2)(B), first request a premotion conference by letter-motion and proceed if denied or unresolved.

The underlying links can resolve both the applicant count and payment attribution. Establish relevance and proportionality under Rule 26(b)(1) by checking less costly party sources first and identifying gaps that require nonparty records. Limit duplication under Rule 26(b)(2)(C). Ask for specific evidence of search hours, costs and disruption to support any undue burden claim. On timely motion the court must quash or modify for inadequate time, geographic overreach, protected material absent waiver or exception, or undue burden. Seek modification to cure defects. Offer more time, secure electronic production, privilege logging and a Rule 26(c) order limiting access to counsel and experts. Minimize nonparty burden and offer to cover significant compliance expense, protection the court must ensure if it compels production over objection. [Fed. R. Civ. P. 45(d)(1)–(3), (e)(2)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=89).

**Discovery priorities**

1. Preserve source tables, audit histories and report logic. Obtain plaintiffs’ counting method, data dictionaries, selection filters, coverage, control totals and overlap rules for all reports, including the definition of a Payment. Seek a custodian declaration and limited Rule 30(b)(6) testimony if needed.
2. Start with a six-month source count and a sample to validate the matches. Obtain stable pseudonymous links across events, conditions, accounts, applications, leads and people. Have the custodian retain the identity key and resolve merged records, repeat applications and joint applicants. Verify deletions, historical balances and limits, notices, delivery and waivers before expanding production.
3. For verified requirements, trace amounts and dates from notices to posted transactions, receipts, allocations, reversals and releases. Identify which payments satisfied those demands and exclude unrelated transfers.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. Under [S.D.N.Y. Local Civil Rule 6.1(a)–(c), effective January 2, 2026](https://wp.nysd.uscourts.gov/sites/default/files/local_rules/past_editions/Local%20Rules%20Archive/2026-01-02%20-%20Joint%20EDNY%20SDNY%20Local%20Rules/Joint%20EDNY%20SDNY%20Local%20Rules.pdf#page=28), subdivision (a) expressly covers Rule 45(d)(3) and subdivision (b) governs Rule 23. These are the last service dates assuming last-day service throughout and no override.

| Motion | Defense opposition | Movant’s reply |
|---|---|---|
| Quash | 7 days · Fri 2026-02-13 | Custodian · 2 days · Tue 2026-02-17 |
| Certification | 14 days · Fri 2026-02-20 | Plaintiffs · 7 days · Fri 2026-02-27 |

Exclude each triggering service day. Count all intervening days, starting each reply clock the day after opposition service. Roll a weekend or legal-holiday endpoint forward to the next business day. Day two for the quash reply is Sunday, February 15. Monday, February 16 is Washington’s Birthday, so service rolls to Tuesday, February 17. [5 U.S.C. § 6103(a)](https://www.law.cornell.edu/uscode/text/5/6103), [S.D.N.Y. holiday calendar](https://nysd.uscourts.gov/about/holidays).

Complete filing and service through ECF before midnight New York time. Successful ECF filing effects service under Rule 5(b)(2)(E). Rule 6(d)’s three extra days do not apply. [Fed. R. Civ. P. 5(b)(2)(E), 6(a)(1), (4), (6), (d)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=31).