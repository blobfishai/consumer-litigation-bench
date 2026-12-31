# Paydown class certification and nonparty subpoena

**Defense partner memorandum · Southern District of New York · February 6, 2026**

**Plaintiffs have not established numerosity.** Oppose certification and ask the court to preserve a narrowed subpoena. Our opposition to quashing comes first, on February 13. The missing records would let us test who received a requirement and whether anyone paid in response.

## Record

**Events 22**  ·  **Overage $140.00**

The analysis covers all five exports from April 1 through September 30, 2019 inclusive and uses dates as recorded, without time-zone conversion.

**Condition records**

By Condition Created Date, `25cfe070_EX_01_structured.csv` contains 62 distinct in-period Condition IDs. Of these, 52 were nondeleted Paydown Required conditions with positive Current Limits. Current Balance was below the limit on 50 and exactly at it on one (row 2). Only **one condition** qualified. On the July 29 record, $4,140.00 less $4,000.00 yields $140.00 (row 3). Its Lead is blank, giving **0 distinct nonblank Lead keys**. A missing key says nothing about how many people received notice. The record was modified in August. The current fields alone cannot establish the balance at notice, the amount demanded or delivery to an applicant.

**Funding dashboards**

The raw total counts each Condition Created row once by Action Date, retaining possible overlap across files.

| Action export | Events | Example row |
|---|---:|---:|
| `263f9d03_EX_01_structured.csv` | 7 | 5 |
| `623894f8_EX_01_structured.csv` | 8 | 3 |
| `EX_01_structured.csv` | 7 | 5 |

These 22 events span 14 dates. May has 14 Paydown Required conditions but no dashboard creation events. On July 29, the first and third exports show events close to the recorded creation time. That proximity cannot establish a match. The events lack Condition IDs, type, deletion status and account figures, and all Lead IDs are blank. We cannot resolve overlap across exports, screen events for eligibility or deduplicate people across accounts and applications. A person may receive multiple conditions, and the exports may be incomplete. **The distinct applicant count is unknown.**

**Payment evidence**

Summing Payments_Amount by Action Date yields one in-period Payment of **$5,849.84** (`EX_01_structured.csv`, row 213, August 21). Nothing ties that entry to the July condition, an applicant, the creditor or a reason for payment. The separate `8a5ff032_EX_01_structured.csv` reports only **9 distinct dates**, all with Total zero (rows 49–57). Its only August date is August 15 (row 55). Missing days cannot be treated as zeros, and the series does not identify paydowns. The $140.00 gap and the dashboard entry prove neither loss nor satisfaction. **We cannot tell whether anyone paid in response or how much they paid.**

## Strategy

**Oppose certification**

Plaintiffs bear the burden of showing by a preponderance of the evidence that joinder of all members is impracticable. The court must rigorously assess the evidence and resolve disputed certification facts. [Fed. R. Civ. P. 23(a)(1)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=51) and [Teamsters Local 445 v. Bombardier Inc., 546 F.3d 196, 202 (2d Cir. 2008)](https://law.justia.com/cases/federal/appellate-courts/ca2/06-3794/06-3794-cv_opn-2011-03-27.html). A reasonable estimate can suffice without exact names or numbers. The Second Circuit presumes numerosity at 40 members. Smaller classes may qualify based on the circumstances. [Consol. Rail Corp. v. Town of Hyde Park, 47 F.3d 473, 483 (2d Cir. 1995)](https://law.justia.com/cases/federal/appellate-courts/F3/47/473/472732/) and [Robidoux v. Celani, 987 F.2d 931, 935–36 (2d Cir. 1993)](https://law.justia.com/cases/federal/appellate-courts/F2/987/931/240674/).

Counting all 52 requirements would ignore the over-limit criterion. Even assigning each raw event to a different eligible applicant would yield only 22, and that assumption lacks support. Small claims could deter individual suits, but the exports give no basis to estimate claim values, financial barriers, geographic dispersion or savings from avoiding multiple suits. The fixed period raises no apparent issue of future entrants.

Support our opposition with an analyst declaration explaining the filters and the monthly reconciliation in `support.csv`. Seek denial without prejudice or a short deferral for targeted discovery and supplemental briefing. The proposed class turns on receiving a requirement regardless of payment. If damages are sought, separately test common proof of payment and causation.

**Oppose blanket quashing and offer narrower terms**

Confer immediately. Check timeliness and confirm that SDNY is the compliance district or received a Rule 45(f) transfer. Verify the [Local Civil Rule 37.2](https://www.nyed.uscourts.gov/sites/default/files/uploads/2026-01-02%20-%20edny%20and%20sdny%20joint%20local%20rules%20as%20amended.pdf#page=42) pre-motion conference request and its disposition. On timely motion, [Rule 45(d)(3)(A)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=90) requires quashing or modification for inadequate time, geographic overreach, privilege or protection absent waiver or exception, or undue burden. Request a sworn estimate of search hours and cost.

Under [Rule 26(b)(1), (b)(2)(C) and (c)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=61), first obtain plaintiffs’ dashboard methodology and available party records. Show why only the underlying links can resolve the conflicting counts. For proportionality, limit nonparty discovery to essential records unavailable from easier sources. Offer rolling electronic production, reasonable time, coded records under a protective order and a privilege log. Minimize burden under Rule 45(d)(1). If objections persist, seek a limited production order on notice with protection against significant nonparty expense under Rule 45(d)(2)(B).

**Proposed discovery sequence**

1. Preserve native records. Obtain the six-month condition and action tables, extraction queries, filters, data dictionary, audit history and control totals. Have the custodian explain coverage, duplicates and blank fields by declaration or focused Rule 30(b)(6) testimony.
2. Obtain a coded crosswalk among events, conditions, accounts, applications, leads and unique applicants, including merges and joint applications. Verify contemporaneous balances and limits against statements. Check notices for amount, deadline, delivery, waivers and completion. Deduplicate recipients across the entire period.
3. For matched accounts, request linked creditor statements and transaction ledgers through resolution. Check payee, posting, allocation, reversals and evidence of purpose against the notice and clearance records. Test the August entry separately.

## Calendar

Both noticed motions were served by ECF on Friday, February 6, 2026. No order or individual rule displaces [SDNY Local Civil Rule 6.1(a)–(c), effective January 2, 2026](https://www.nyed.uscourts.gov/sites/default/files/uploads/2026-01-02%20-%20edny%20and%20sdny%20joint%20local%20rules%20as%20amended.pdf#page=28). Subdivision (a) expressly covers Rule 45(d)(3) motions to quash. Rule 23 certification falls under (b). Subdivision (c) calls for ECF. These deadlines assume each paper is served on the last permissible day.

| Motion | Defense opposition from motion service | Reply from opposition service |
|---|---|---|
| Quash subpoena · Rule 6.1(a) | 7 days · Fri 2026-02-13 | Custodian · 2 days · Tue 2026-02-17 |
| Certification · Rule 6.1(b) | 14 days · Fri 2026-02-20 | Plaintiffs · 7 days · Fri 2026-02-27 |

Under [Fed. R. Civ. P. 5(b)(2)(E)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=28) and [6(a)(1), (4)–(6), (d)](https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf#page=31), ECF service is complete on filing. Rule 6(d)’s three extra days do not apply to electronic service. Exclude each service day, count every intervening calendar day and roll a weekend or legal holiday deadline forward to the next business day. For the custodian’s reply, Saturday, February 14 is day one and Sunday, February 15 is day two. Monday, February 16 is [Washington’s Birthday](https://www.nysd.uscourts.gov/about/holidays), so Tuesday controls. No other date shifts. Complete filing before midnight Eastern time.