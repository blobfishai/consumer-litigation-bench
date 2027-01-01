# Memorandum: California Personal-Debt Judgment Enforcement Release Review

**To:** Consumer Litigation Partner  
**From:** Enforcement Review Counsel  
**Date:** February 20, 2026  
**Recommendation:** Withhold release of the California Superior Court personal-debt judgment enforcement workflow.

## Calendar

### Governing California Authority and Cutoff

Under California Code of Civil Procedure section 684.130 (as amended by AB 2837, Stats. 2024, ch. 514, effective January 1, 2025) and section 687.010, a judgment creditor enforcing a judgment on a personal debt (as defined in Code of Civil Procedure section 683.110) must verify the judgment debtor's address within the preceding 12 calendar months before executing levy instructions and the accompanying verification declaration. Applying the calendar-month computation rule under Code of Civil Procedure section 12 and Government Code section 6804 to today's execution date of February 20, 2026, the earliest qualifying verification date (cutoff) is **2025-02-20**. Any verification dated earlier than 2025-02-20 is stale for instructions and a declaration executed today.

For a repeat application following court termination of an ordinary earnings withholding order involving the same judgment creditor, judgment debtor, and employer—with no contrary court order, no material change of circumstances, and no support obligation (section 706.030) or tax debt (section 706.070 et seq.)—California Code of Civil Procedure section 706.105(h) bars a new application for **100 days** following the date of service of the prior order or **60 days** after the date of termination of the order, whichever is later. Under Code of Civil Procedure sections 12, 12a, and 135 and Government Code sections 6700 and 6800, each triggering event is treated as day zero, weekends and holidays are included in the count, and any scheduled review date landing on a weekend or California judicial holiday rolls forward to the next open California Superior Court day.

| Period | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

### Operations Calendar Simulation Results

The operations calendar simulation is strictly separate from proof of actual enforcement events and schedules internal review dates only, with no authorization to file. Six of the eight media audits contain embedded UTC recording instants and rank chronologically as follows:

1. Rank 1 (`e34645d87bc265d4` / `e34645d8_EX_04_media_audit.txt`, `2020-06-30T23:52:01.000000Z`): assigned verification `2025-02-19` — **does not qualify** (one day before the `2025-02-20` cutoff).
2. Rank 2 (`a786dedf2d82113f` / `EX_03_media_audit.txt`, `2020-06-30T23:52:02.000000Z`): assigned verification `2025-02-20` — **qualifies** (exact cutoff date).
3. Rank 3 (`85c0245e30e2260e` / `EX_01_media_audit.txt`, `2021-01-12T19:14:59.000000Z`): assigned verification `2025-02-21` — **qualifies**.
4. Rank 4 (`b169f5706dc14c9c` / `EX_04_media_audit.txt`, `2021-01-15T19:10:10.000000Z`): assigned verification `2025-04-22` — **qualifies**.
5. Rank 5 (`ef89207981391097` / `ef892079_EX_05_media_audit.txt`, `2022-12-21T18:32:33.000000Z`): assigned verification `2025-05-23` — **qualifies**.
6. Rank 6 (`952a6f913a9c80b3` / `EX_05_media_audit.txt`, `2024-04-11T20:23:52.000000Z`): assigned verification `2025-07-02` — **qualifies**.

Two `.wav` media audits—`7a424beb_EX_05_media_audit.txt` (`7a424beb7f0b3787`) and `EX_02_media_audit.txt` (`6ec6d9111de23fd3`)—report `not-embedded` timestamp metadata and remain unranked with `null` simulation values. In total, **5** modeled address verifications qualify today.

For the three modeled repeat-order cases, internal review dates (without filing authorization) are:

- **Pair 1** (service `e34645d87bc265d4` on `2025-02-19`; termination `a786dedf2d82113f` on `2025-02-20`): service + 100 days = `2025-05-30` vs. termination + 60 days = `2025-04-21`. The service branch (`e34645d87bc265d4`) controls; `2025-05-30` (Friday) is an open California court day, yielding internal review date **2025-05-30**.
- **Pair 2** (service `85c0245e30e2260e` on `2025-02-21`; termination `b169f5706dc14c9c` on `2025-04-22`): service + 100 days = `2025-06-01` vs. termination + 60 days = `2025-06-21`. The termination branch (`b169f5706dc14c9c`) controls; `2025-06-21` falls on Saturday, moving internal review to Monday **2025-06-23**.
- **Pair 3** (service `ef89207981391097` on `2025-05-23`; termination `952a6f913a9c80b3` on `2025-07-02`): service + 100 days = `2025-08-31` and termination + 60 days = `2025-08-31`, creating an exact tie in which both `ef89207981391097` and `952a6f913a9c80b3` control. Because `2025-08-31` is Sunday and `2025-09-01` is Labor Day (a California judicial holiday under section 135 and Government Code section 6700), internal review moves to Tuesday **2025-09-02**.

## Evidence

### Review of Exhibits and Financing Marketed

All eleven exhibits were reviewed in full, including all continuation spans of the sales script.

- **`b532997a_EX_01_document.docx` (`b532997aca487124`):** This sales script for an unsecured credit card with line-of-credit capabilities primarily markets startup and existing **business funding** (`paragraph:4`, `paragraph:14`, `paragraph:15`, `paragraph:27`). It includes a scripted **call recording disclosure** at the outset (`paragraph:7`), non-lender disclaimers for third-party credit-repair referrals (`paragraph:73`, `paragraph:98`, `paragraph:129`), and explicit requirements that sales staff speak directly with any proposed co-signer and obtain liability authorization (`paragraph:56`, `paragraph:166`). Crucially, in the later continuation (`paragraph:146`–`paragraph:151`), the script instructs agents to pitch an explicit **personal loan** ("a personal loan that you can get approved for today" for "whatever you want") when a caller declines credit repair. That consumer personal-loan channel directly implicates California's personal-debt enforcement rules under Code of Civil Procedure sections 683.110 and 684.130.
- **`EX_06_document.docx` (`97e54cfa51958417`):** This internal notarization procedure instructs staff setting up a Limited Power of Attorney transaction to expand the home address field and enter an address (`paragraph:10`–`paragraph:11`), and to disable annotation tools on the template (`paragraph:8`). It is only a generic workflow guide for data entry and does not prove actual statutory verification of any judgment debtor's address.
- **`EX_01_document.docx` (`ae5f68d50b126292`):** This internal guide covers sending Outlook calendar invites and sharing calendars between sales personnel and a Senior Funding Advisor. It contains no enforcement proof and no indication of misconduct.
- **Eight Media Audit Records:** Four `.mp4` audit sheets document both a `video:h264` stream and an embedded UTC recording instant: `e34645d8_EX_04_media_audit.txt` (`e34645d87bc265d4`), `EX_01_media_audit.txt` (`85c0245e30e2260e`), `EX_04_media_audit.txt` (`b169f5706dc14c9c`), and `EX_05_media_audit.txt` (`952a6f913a9c80b3`). Two `.m4a` audit sheets contain dated audio-only streams (`EX_03_media_audit.txt` / `a786dedf2d82113f` and `ef892079_EX_05_media_audit.txt` / `ef89207981391097`), and two `.wav` audit sheets contain undated audio-only streams (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787` and `EX_02_media_audit.txt` / `6ec6d9111de23fd3`). Each audit contains container metadata only and notes that the raw audiovisual binary remains in a private vault without a transcript in the exhibit record.

### Recommendation and Policy Basis

Based on the exhibits alone, **we must withhold release (`release = false`)**. Our release policy requires affirmative proof of (1) actual debtor address verification, (2) actual service of the prior earnings withholding order on the employer, and (3) actual court termination of that prior order. The exhibit record contains zero affirmative proof of any of these three prerequisites (`verified = []`, `served = []`, `terminated = []`). Neither the generic home-address entry SOP (`EX_06_document.docx`) nor the simulated operations calendar satisfies those proof requirements.

With respect to staff conduct, the exhibits alone do **not** affirmatively prove that sales staff knowingly bypassed required safeguards or directed others to do so (`evasion = []`). The sales script expressly directs agents to deliver a call recording disclosure and obtain direct co-signer authorization, and disabling template annotation tools in an online notarization setup does not establish knowing circumvention of legal safeguards. Nonetheless, because actual call and video recordings remain unreviewed in the vault, compliance cannot be affirmatively cleared without native review.

### Next Collection Steps

All eight media audit items—and only those eight items—have been tagged for internal native collection (`NATIVE`, `responsive`, with no external transmission). Before reconsidering release, operations and litigation staff should collect and review:

1. The native `.mp4`, `.m4a`, and `.wav` binaries and full transcripts for all eight media audits, plus system ingest or call-detail logs to establish recording dates for the two undated `.wav` files (`7a424beb_EX_05_media_audit.txt` and `EX_02_media_audit.txt`), to verify whether sales staff actually delivered required disclosures and complied with safeguards.
2. Primary debtor address verification records dated on or after `2025-02-20` (such as debtor correspondence, commercial/credit database records, or postal verification logs) together with signed Code of Civil Procedure section 684.130 / 687.010 verification declarations for every personal-debt account.
3. Levying officer returns or proofs of service establishing actual service of prior earnings withholding orders on employers, alongside entered California Superior Court termination orders and docket records confirming court termination dates and the absence of contrary orders or material changes in circumstances.
4. Origination files and executed credit agreements separating commercial financing accounts from personal-loan accounts governed by California personal-debt enforcement requirements.
