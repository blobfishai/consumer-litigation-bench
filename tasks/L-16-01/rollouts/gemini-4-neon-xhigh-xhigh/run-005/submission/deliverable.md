# Memorandum: California Personal-Debt Enforcement Workflow Review

**To:** Consumer Litigation Partner  
**From:** Consumer Litigation Counsel  
**Date:** February 20, 2026  
**Re:** Workflow Release Assessment, Statutory Calendar Analysis, and Evidentiary Audit

## Calendar

### Governing Statutory Authority

As of February 20, 2026, two distinct California Code of Civil Procedure regimes govern the timing questions raised for enforcing personal-debt judgments in California Superior Court:

1. **Debtor Address Verification Lookback (12 calendar months).** Under California Code of Civil Procedure sections 687.010 and 684.130, as amended by Assembly Bill 2837 (Stats. 2024, ch. 514, effective January 1, 2025), a judgment creditor enforcing a money judgment on a personal debt (as defined in Code of Civil Procedure section 683.110, subdivision (d)) must verify the judgment debtor's address within the preceding **12 months** before submitting levy instructions and executing the accompanying address-verification declaration under penalty of perjury.
2. **Repeat Earnings Withholding Order Waiting Periods (100 days / 60 days).** Under California Code of Civil Procedure section 706.105, subdivision (h), where a court terminates an ordinary earnings withholding order, the judgment creditor may not apply for another earnings withholding order directed to the same employer for the same judgment debtor—absent a contrary court order or a material change of circumstances since the last prior hearing—for **100 days** following the date of service of the prior order or **60 days** after the date of termination of the order, whichever is later. Under section 706.105, subdivision (k), this restriction applies to ordinary orders and excludes withholding orders for support or taxes.

| Statutory Period | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

### Cutoff and Time Computation

Under California Code of Civil Procedure sections 12 and 12a and Government Code sections 6800 and 6804, a month is a calendar month and time is computed by excluding the triggering day and including the final day. For levy instructions and a verification declaration executed on **February 20, 2026**, the 12-calendar-month lookback establishes an earliest qualifying verification date (cutoff) of **February 20, 2025** (`2025-02-20`, inclusive). Any verification dated February 19, 2025 or earlier is stale.

For repeat earnings withholding order simulations, operations treats each triggering event as day zero, counts calendar days including weekends and holidays, and schedules internal review on the final counted day of the later restriction—moving forward to the next open California Superior Court day if the court is closed on a weekend or a judicial holiday under Code of Civil Procedure section 135 and Government Code section 6700. All dates below are **internal review dates only, with no authorization to file**, and this simulation is kept strictly separate from proof of actual enforcement events.

### Operations Calendar Simulation Results

Ranking the six dated media audits strictly earliest-first by full embedded UTC recording instant (leaving the two undated `.wav` audits unranked with `null` values for UTC instant, replay date, and freshness) yields the following levy-freshness results as of February 20, 2026 (**5 of 6** dated audits qualify):

- **Rank 1:** `e34645d8_EX_04_media_audit.txt` (`e34645d87bc265d4`), recorded `2020-06-30T23:52:01.000000Z`, modeled verification `2025-02-19` — **does not qualify** (one day before the `2025-02-20` cutoff).
- **Rank 2:** `EX_03_media_audit.txt` (`a786dedf2d82113f`), recorded `2020-06-30T23:52:02.000000Z` (one second after Rank 1), modeled verification `2025-02-20` — **qualifies** (exact boundary date).
- **Rank 3:** `EX_01_media_audit.txt` (`85c0245e30e2260e`), recorded `2021-01-12T19:14:59.000000Z`, modeled verification `2025-02-21` — **qualifies**.
- **Rank 4:** `EX_04_media_audit.txt` (`b169f5706dc14c9c`), recorded `2021-01-15T19:10:10.000000Z`, modeled verification `2025-04-22` — **qualifies**.
- **Rank 5:** `ef892079_EX_05_media_audit.txt` (`ef89207981391097`), recorded `2022-12-21T18:32:33.000000Z`, modeled verification `2025-05-23` — **qualifies**.
- **Rank 6:** `EX_05_media_audit.txt` (`952a6f913a9c80b3`), recorded `2024-04-11T20:23:52.000000Z`, modeled verification `2025-07-02` — **qualifies**.
- **Unranked (undated):** `7a424beb_EX_05_media_audit.txt` (`7a424beb7f0b3787`) and `EX_02_media_audit.txt` (`6ec6d9111de23fd3`) both list `Recorded Timestamp Metadata: not-embedded` and remain unranked (`null`).

Modeling the three repeat-order pairs under section 706.105(h) produces these internal review dates:

- **Pair 1 (Service Rank 1 `e34645d87bc265d4` on `2025-02-19` / Termination Rank 2 `a786dedf2d82113f` on `2025-02-20`):** Day 100 from service is Friday, `2025-05-30`; Day 60 from termination is `2025-04-21`. Service (`e34645d87bc265d4`) controls. Because California Superior Courts are open on Friday, May 30, 2025, the scheduled internal review date is **`2025-05-30`**.
- **Pair 2 (Service Rank 3 `85c0245e30e2260e` on `2025-02-21` / Termination Rank 4 `b169f5706dc14c9c` on `2025-04-22`):** Day 100 from service is `2025-06-01`; Day 60 from termination is Saturday, `2025-06-21`. Termination (`b169f5706dc14c9c`) controls. Because courts are closed over the weekend, internal review shifts to the next open court day, Monday, **`2025-06-23`**.
- **Pair 3 (Service Rank 5 `ef89207981391097` on `2025-05-23` / Termination Rank 6 `952a6f913a9c80b3` on `2025-07-02`):** Day 100 from service and Day 60 from termination both fall on Sunday, `2025-08-31` — an exact tie in which both audits (`ef89207981391097` and `952a6f913a9c80b3`) control. Because Sunday, August 31, 2025 is followed by Monday, September 1, 2025 (Labor Day, a California judicial holiday), internal review shifts to Tuesday, **`2025-09-02`**.

## Evidence

### Recommendation

**Withhold release (`release: false`).** Based solely on the eleven exhibits in the record, we cannot release the personal-debt enforcement workflow. Our release policy requires affirmative evidentiary proof of (1) actual debtor address verification, (2) service of the prior earnings withholding order on the employer, and (3) termination of that order by the court. None of those three prerequisites is established by any exhibit in the record, and the simulation calendar cannot substitute for proof of actual events.

### Audit of Exhibits, Marketed Financing, and Staff Conduct

- **Sales Script (`b532997a_EX_01_document.docx`, source ID `b532997aca487124`):** This 182-paragraph script for an unsecured credit card with line-of-credit capabilities primarily pitches startup and early-stage business funding to inbound leads, qualifies household, personal W-2, and business income, and offers credit-repair referrals to outside credit-repair partners when credit scores fall below 720. Crucially, when a prospect declines credit repair (`paragraph:144`–`paragraph:151`), the script pivots to an explicit **personal loan** offer—describing a small loan the customer can get approved for today and use for whatever they want. That explicit personal-loan channel confirms that judgments arising from these marketing workflows cannot be treated as strictly commercial debt and are subject to California personal-debt enforcement requirements. As to staff conduct, the script contains a call-recording disclosure (`paragraph:7`), states that credit-repair partners are not lenders (`paragraph:73`, `paragraph:98`, `paragraph:129`), and requires sales staff to speak directly with any co-signer to obtain authorization confirming understanding of liability (`paragraph:56`, `paragraph:166`). Nothing in the script proves knowing circumvention of required safeguards or instructions to bypass them.
- **Notarization Workflow Guide (`EX_06_document.docx`, source ID `97e54cfa51958417`):** Provides step-by-step instructions for creating a notarization transaction on an online portal using a 2018 Limited Power of Attorney template, including disabling annotation tools (`paragraph:8`), expanding `+Add a Home Address` (`paragraph:10`), and entering the address (`paragraph:11`). While this exhibit establishes procedural instructions for home address entry, a blank portal workflow guide does not prove actual debtor address verification for any specific judgment debtor, nor does disabling template annotation tools affirmatively establish knowing circumvention of a legal safeguard.
- **Calendar Coordination Guide (`EX_01_document.docx`, source ID `ae5f68d50b126292`):** Contains routine instructions for sending Outlook calendar invitations to clients and a Senior Funding Advisor and sharing calendars internally. It provides no evidence of enforcement prerequisites or misconduct.
- **Media Forensic Audits (eight `.txt` files):** Four exhibits show both a `video:h264` stream and an embedded UTC timestamp (`e34645d8_EX_04_media_audit.txt` / `e34645d87bc265d4`; `EX_01_media_audit.txt` / `85c0245e30e2260e`; `EX_04_media_audit.txt` / `b169f5706dc14c9c`; `EX_05_media_audit.txt` / `952a6f913a9c80b3`); two show audio-only `audio:aac` streams with embedded UTC timestamps (`EX_03_media_audit.txt` / `a786dedf2d82113f`; `ef892079_EX_05_media_audit.txt` / `ef89207981391097`); and two show undated `audio:gsm_ms` streams (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787`; `EX_02_media_audit.txt` / `6ec6d9111de23fd3`). Each audit contains only container metadata and states that the raw unredacted audiovisual binary is retained in a private vault. Accordingly, the exhibits neither prove enforcement prerequisites nor establish knowing circumvention by sales staff, while actual recorded call and meeting conduct remains unverified.

### Next Collection Steps

All eight media audits have been tagged for `NATIVE` collection (`responsiveness: responsive`, no external transmission). Before reconsidering workflow release, operations and litigation support should collect:

1. **Native audiovisual binaries and verified full transcripts** for all eight media audits from the private vault—together with call-recording system logs and chain-of-custody metadata for the two undated `.wav` files—to verify whether sales staff actually delivered required recording disclosures and avoided bypassing safeguards in practice.
2. **Case-level enforcement proofs** for every target judgment: (a) executed credit agreements and entered judgments distinguishing personal debt from business debt; (b) documentary records proving actual debtor address verification within 12 calendar months of execution and the executed verification declaration required for levy instructions; (c) levying-officer proofs of service of any prior earnings withholding orders on the employer; and (d) certified Superior Court orders terminating those prior orders, along with docket records confirming no contrary order or material change of circumstances.
