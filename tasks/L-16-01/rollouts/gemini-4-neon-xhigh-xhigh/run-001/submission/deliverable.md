# Memorandum: California Superior Court Personal-Debt Judgment Enforcement Review

**To:** Consumer Litigation Partner  
**From:** Enforcement Review Counsel  
**Date:** February 20, 2026  
**Recommendation:** Withhold release of the personal-debt judgment enforcement workflow (`release = false`).

## Calendar

### Governing Statutory Authority and Cutoff

Under California Code of Civil Procedure sections 684.130 and 687.010, as amended by Assembly Bill 2837 (Stats. 2024, ch. 514, effective January 1, 2025), a judgment creditor enforcing a money judgment on a personal debt (debt incurred by a natural person primarily for personal, family, or household purposes; see Code Civ. Proc., §§ 683.110, 685.010) must verify the judgment debtor's address within the preceding **12 calendar months** and submit a supporting declaration under penalty of perjury with the written levy instructions. Measuring 12 calendar months backward from today's execution date of **2026-02-20** (Code Civ. Proc., § 12; Gov. Code, §§ 6800, 6804), the earliest qualifying address verification date (cutoff) is **2025-02-20** (inclusive). An address verification dated `2025-02-19` expired on `2026-02-19` and does not qualify today.

For a repeat application after a court terminates an ordinary earnings withholding order (EWO) involving the same judgment creditor, judgment debtor, and employer—assuming no contrary court order, no material change of circumstances since the last prior hearing, and no withholding order for support or taxes—California Code of Civil Procedure section 706.105(h) (with exclusions in § 706.105(k)) bars a new application for **100 days** following the date of service of the prior EWO or **60 days** after the date of termination of the order, whichever is later.

| Restriction | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

### Operations Calendar Simulation Results

The operations simulation ranks all six dated media audits strictly by their full embedded UTC recording instant (earliest first) and leaves the two undated `.wav` audits (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787` and `EX_02_media_audit.txt` / `6ec6d9111de23fd3`, both marked `not-embedded`) unranked with `null` values in `calendar.json`. Full-second precision separates Rank 1 (`e34645d8_EX_04_media_audit.txt` / `e34645d87bc265d4` at `2020-06-30T23:52:01.000000Z`) from Rank 2 (`EX_03_media_audit.txt` / `a786dedf2d82113f` at `2020-06-30T23:52:02.000000Z`), followed by Rank 3 (`EX_01_media_audit.txt` / `85c0245e30e2260e`, `2021-01-12T19:14:59.000000Z`), Rank 4 (`EX_04_media_audit.txt` / `b169f5706dc14c9c`, `2021-01-15T19:10:10.000000Z`), Rank 5 (`ef892079_EX_05_media_audit.txt` / `ef89207981391097`, `2022-12-21T18:32:33.000000Z`), and Rank 6 (`EX_05_media_audit.txt` / `952a6f913a9c80b3`, `2024-04-11T20:23:52.000000Z`).

- **Modeled Address Verifications:** Five of the six dated audits (`current_count = 5`) qualify today (`2026-02-20`) against the `2025-02-20` cutoff: Rank 2 (`2025-02-20`), Rank 3 (`2025-02-21`), Rank 4 (`2025-04-22`), Rank 5 (`2025-05-23`), and Rank 6 (`2025-07-02`). Rank 1 (`e34645d87bc265d4`, `2025-02-19`) falls one day before the cutoff and fails (`fresh = false`).
- **Modeled Repeat-Order Internal Review Schedule:** Counting each triggering event as day zero and including weekends and holidays, operations schedules internal review on the final counted day of the controlling statutory restriction, advancing to the next open California Superior Court day when the court is closed (Code Civ. Proc., §§ 12a, 135; Gov. Code, § 6700). **These are internal review dates only, with no authorization to file:**
  1. **Pair 1 (`e34645d87bc265d4` / `a786dedf2d82113f`):** Service on `2025-02-19` plus 100 days reaches `2025-05-30`, while termination on `2025-02-20` plus 60 days reaches `2025-04-21`. The service audit (`e34645d87bc265d4`) controls. Because `2025-05-30` is an open California court Friday, the review date is **2025-05-30**.
  2. **Pair 2 (`85c0245e30e2260e` / `b169f5706dc14c9c`):** Service on `2025-02-21` plus 100 days reaches `2025-06-01`, while termination on `2025-04-22` plus 60 days reaches `2025-06-21`. The termination audit (`b169f5706dc14c9c`) controls. Because `2025-06-21` is a Saturday, internal review moves to Monday, **2025-06-23**.
  3. **Pair 3 (`ef89207981391097` / `952a6f913a9c80b3`):** Service on `2025-05-23` plus 100 days and termination on `2025-07-02` plus 60 days both reach `2025-08-31`, producing an exact tie controlled by both `ef89207981391097` and `952a6f913a9c80b3`. Because `2025-08-31` is a Sunday and Monday, `2025-09-01`, is Labor Day (a California judicial holiday), internal review moves to Tuesday, **2025-09-02**.

This simulation models hypothetical compliance dates only and does not constitute proof of actual address verification, employer service, or court termination.

## Evidence

### Review of Exhibits, Marketed Financing, and Staff Conduct

A review of all eleven exhibits establishes the following facts and evidentiary gaps:

- **Sales Script (`b532997a_EX_01_document.docx` / `b532997aca487124`):** Titled *Unsecured Credit Card w/ Line of Credit Capabilities Sales Script*, this exhibit markets **business funding** (startup and early-stage business funding and business-loan matching) alongside third-party credit-repair referrals when applicants fall below the 720 credit-score threshold, and also contains an **explicit personal loan offer** ("a personal loan that you can get approved for today" usable "for whatever you want") when an applicant declines credit repair. Because personal loans are expressly marketed, personal-debt judgment enforcement rules apply to any resulting consumer obligations. Regarding staff conduct, the script instructs agents to deliver a **call-recording disclosure** ("this call is being recorded for quality and coaching purposes"), clarifies that credit-repair partners are not lenders and will state fees during complimentary consultations, and requires agents to speak directly with any co-signer to obtain authorization confirming liability. On its face, the script does not direct staff to bypass legal safeguards.
- **Notarization Workflow SOP (`EX_06_document.docx` / `97e54cfa51958417`):** Provides generic portal steps to prepare a Limited Power of Attorney template for notarization, including **home address entry instructions** ("Click on '+Add a Home Address' to expand" and "Fill out 'Address'") and disabling template annotation tools. This procedural guide neither verifies any judgment debtor's actual address nor establishes knowing circumvention of required safeguards.
- **Calendar SOP (`EX_01_document.docx` / `ae5f68d50b126292`):** Provides standard Outlook instructions for an agent to send calendar invites to a client and Senior Funding Advisor and to share calendars internally. It contains no evidence of financing pitches, enforcement steps, or staff misconduct.
- **Media Forensic Audits (8 `.txt` files):** Four `.mp4` audits document both a `video:h264` stream and an embedded UTC recording instant (`e34645d8_EX_04_media_audit.txt` / `e34645d87bc265d4`, `EX_01_media_audit.txt` / `85c0245e30e2260e`, `EX_04_media_audit.txt` / `b169f5706dc14c9c`, and `EX_05_media_audit.txt` / `952a6f913a9c80b3`), two `.m4a` audits document dated audio-only streams (`EX_03_media_audit.txt` / `a786dedf2d82113f` and `ef892079_EX_05_media_audit.txt` / `ef89207981391097`), and two `.wav` audits lack embedded timestamps (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787` and `EX_02_media_audit.txt` / `6ec6d9111de23fd3`). Each audit contains technical metadata only and notes that the raw audiovisual binary remains retained in a private vault; none contains call transcripts or enforcement records.

### Recommendation and Required Next Collection

**Recommendation: Withhold release (`release = false`).** Although the exhibits currently in the record do not affirmatively establish knowing circumvention by sales staff (`evasion = []`), firm policy requires affirmative proof of (1) actual debtor address verification (`verified = []`), (2) actual service of the prior EWO on the employer (`served = []`), and (3) actual termination of that order by the court (`terminated = []`). None of these three mandatory prerequisites is proven by the eleven exhibits.

Before reconsidering release, the litigation and operations teams should collect and review:

1. **Native Audiovisual Files and Transcripts:** All eight media audit exhibits have been tagged for internal `NATIVE` collection (`production_set_tag`, no external transmission). Retrieve the underlying `.mp4`, `.m4a`, and `.wav` binaries from the vault and produce verbatim transcripts to audit actual agent conduct against scripted disclosures and rule out unscripted circumvention.
2. **Debtor Address Verification Records:** Collect primary verification records and executed declarations under penalty of perjury satisfying Code of Civil Procedure sections 684.130 and 687.010, confirming verification within 12 calendar months (on or after `2025-02-20` for declarations executed today).
3. **Employer Service Proof:** Obtain levying officer returns and proofs of service establishing the actual date of service of each prior EWO on the debtor's employer.
4. **Court Termination and Case Classification Records:** Collect certified court orders, minute orders, or clerk notices of termination under Code of Civil Procedure section 706.105(g)–(h) confirming termination dates, the personal versus commercial nature of each underlying obligation, and the absence of any contrary court order, material change of circumstances, support obligation, or tax debt.
