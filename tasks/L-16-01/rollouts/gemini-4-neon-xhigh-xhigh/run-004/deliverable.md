# Memorandum

**TO:** Consumer Litigation Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** California Personal-Debt Judgment Enforcement Workflow Review and Operations Calendar Simulation  

## Calendar

### Governing California Statutory Authority and Cutoff

Under California law in force on February 20, 2026, two statutory timing requirements govern personal-debt judgment enforcement and repeat earnings withholding order applications in California Superior Court:

1. **Address Verification Lookback (Personal-Debt Levy Instructions):** Pursuant to California Code of Civil Procedure sections 687.010 and 684.130 (applying to money judgments on a "personal debt" as defined in section 683.110), as amended by Assembly Bill 2837 (Stats. 2024, ch. 514, effective January 1, 2025), a judgment creditor submitting levy instructions and an accompanying declaration to a levying officer must have verified the judgment debtor's address within the preceding **12 calendar months** (Cal. Gov. Code §§ 6800, 6804; Cal. Code Civ. Proc. §§ 12, 17(b)(4)). For levy instructions and a declaration executed on **February 20, 2026**, the earliest qualifying verification date (`cutoff`) is **2025-02-20**. Verifications completed on or after `2025-02-20` qualify; verifications dated `2025-02-19` or earlier are stale.
2. **Repeat Application Waiting Periods (Court-Terminated Ordinary Earnings Withholding Order):** Pursuant to California Code of Civil Procedure section 706.105(h) (governing ordinary earnings withholding orders and excluding withholding orders for support or taxes under section 706.105(k)), when a court terminates an earnings withholding order—assuming the same judgment creditor, judgment debtor, and employer, with no contrary court order or material change of circumstances—the judgment creditor may not apply for another earnings withholding order directed to the same employer for the same judgment debtor for **100 days** following the date of service of the prior order or **60 days** after the date of court termination of that order, whichever is later.
3. **California Court Closures:** Under California Code of Civil Procedure sections 12, 12a, and 135 and California Government Code section 6700, California Superior Courts are closed on Saturdays, Sundays, and statutory judicial holidays, including Labor Day (Monday, September 1, 2025).

| Rule | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

### Operations Calendar Simulation Results

The operations calendar simulation is strictly analytical and separate from proof of actual enforcement events. Ranking the six dated media audits strictly by full embedded recording instant in UTC (earliest first) separates `e34645d8_EX_04_media_audit.txt` (`e34645d87bc265d4`, `2020-06-30T23:52:01.000000Z`, Rank 1) from `EX_03_media_audit.txt` (`a786dedf2d82113f`, `2020-06-30T23:52:02.000000Z`, Rank 2) by one second, followed by `EX_01_media_audit.txt` (`85c0245e30e2260e`, `2021-01-12T19:14:59.000000Z`, Rank 3), `EX_04_media_audit.txt` (`b169f5706dc14c9c`, `2021-01-15T19:10:10.000000Z`, Rank 4), `ef892079_EX_05_media_audit.txt` (`ef89207981391097`, `2022-12-21T18:32:33.000000Z`, Rank 5), and `EX_05_media_audit.txt` (`952a6f913a9c80b3`, `2024-04-11T20:23:52.000000Z`, Rank 6). Two undated WAV audits—`7a424beb_EX_05_media_audit.txt` (`7a424beb7f0b3787`) and `EX_02_media_audit.txt` (`6ec6d9111de23fd3`)—contain no embedded timestamp (`not-embedded`) and remain unranked (`null` for `utc`, `replay_date`, and `fresh`).

- **Modeled Address Verifications (as of `2026-02-20`):** Exactly **5** of the 6 dated audits qualify (`current_count = 5`). Rank 1 (`e34645d87bc265d4`, modeled `2025-02-19`) is stale by one day (`fresh: false`). Ranks 2 through 6 (`2025-02-20`, `2025-02-21`, `2025-04-22`, `2025-05-23`, and `2025-07-02`) fall on or after `2025-02-20` and qualify (`fresh: true`).
- **Modeled Repeat-Order Internal Review Dates (No Authorization to File):** Counting each triggering event as day zero, including weekends and holidays, scheduling internal review on the final counted day of the later restriction, and moving to the next open California Superior Court day if the court is closed:
  - **Pair 1 (`e34645d87bc265d4` / `a786dedf2d82113f`):** Service `2025-02-19` + 100 days = `2025-05-30` (Friday, open court day); Termination `2025-02-20` + 60 days = `2025-04-21`. Service controls (`["e34645d87bc265d4"]`); adjusted review date: **`2025-05-30`**.
  - **Pair 2 (`85c0245e30e2260e` / `b169f5706dc14c9c`):** Service `2025-02-21` + 100 days = `2025-06-01`; Termination `2025-04-22` + 60 days = `2025-06-21` (Saturday). Termination controls (`["b169f5706dc14c9c"]`); because California Superior Courts are closed Saturday `2025-06-21` and Sunday `2025-06-22`, internal review moves to **`2025-06-23`** (Monday).
  - **Pair 3 (`ef89207981391097` / `952a6f913a9c80b3`):** Service `2025-05-23` + 100 days = `2025-08-31` (Sunday); Termination `2025-07-02` + 60 days = `2025-08-31` (Sunday). Both audits tie and control before closure adjustments (`["ef89207981391097", "952a6f913a9c80b3"]`); because `2025-08-31` is Sunday and Monday `2025-09-01` is Labor Day (a California judicial holiday), internal review moves to **`2025-09-02`** (Tuesday).

All modeled dates are internal review dates only and provide no authorization to file any repeat application.

## Evidence

### Recommendation

**Withhold release (`release: false`).** Based solely on the eleven exhibits reviewed, the firm must withhold release of the California personal-debt judgment enforcement workflow. Under firm release policy, release requires affirmative proof of actual debtor address verification, actual service of the prior earnings withholding order on the employer, and actual termination of that order by the court. None of those three prerequisites is proved by any exhibit in the record (`verified = []`, `served = []`, `terminated = []`).

### Supporting Exhibits, Marketed Financing, and Staff Conduct

1. **Financing Marketed (`b532997a_EX_01_document.docx`, `b532997aca487124`):** Review of all 183 spans of the sales script confirms that sales agents pitch **startup and early-stage business funding** (unsecured credit cards with line-of-credit capabilities, paragraphs 2, 4, 14–15, 27, 94) and warm-transfer prospects with sub-720 credit profiles to third-party credit-repair partners (a partner law firm and a partner credit-repair firm). Critically, however, in the later continuation spans (paragraphs 144–151), when a prospect declines credit repair, the script directs the sales agent to make an **explicit personal loan offer**—"a personal loan that you can get approved for today" described as "a small loan that you can use for whatever you want." Because personal loans create personal debt, California's personal-debt enforcement requirements squarely govern enforcement of resulting judgments.
2. **Scripted Safeguards and Administrative Procedures (`b532997a_EX_01_document.docx`, `b532997aca487124`; `EX_01_document.docx`, `ae5f68d50b126292`; `EX_06_document.docx`, `97e54cfa51958417`):**
   - `b532997a_EX_01_document.docx` includes an explicit call-recording disclosure ("this call is being recorded for quality and coaching purposes," paragraph 7), requires sales agents to speak directly with any co-signer to confirm authorization and understanding of liability (paragraphs 56, 166), and clarifies that credit-repair partners are not lenders (paragraphs 45, 73, 98, 129).
   - `EX_01_document.docx` provides routine instructions for sending Outlook calendar invites and sharing calendars with a Senior Funding Advisor.
   - `EX_06_document.docx` provides generic remote-notarization instructions for a Limited Power of Attorney template directing staff to click `"+Add a Home Address"` (paragraph 10), enter `"Address"` (paragraph 11), and disable template annotation tools (paragraph 8). That generic portal step does not verify any specific judgment debtor's address or establish a statutory verification date.
3. **Forensic Media Audits (8 files):** Four audits reflect both a `video:h264` stream and a UTC recording instant (`EX_01_media_audit.txt`, `85c0245e30e2260e`; `EX_04_media_audit.txt`, `b169f5706dc14c9c`; `EX_05_media_audit.txt`, `952a6f913a9c80b3`; `e34645d8_EX_04_media_audit.txt`, `e34645d87bc265d4`). Two are dated audio-only `.m4a` audits (`EX_03_media_audit.txt`, `a786dedf2d82113f`; `ef892079_EX_05_media_audit.txt`, `ef89207981391097`), and two are undated `.wav` audits (`7a424beb_EX_05_media_audit.txt`, `7a424beb7f0b3787`; `EX_02_media_audit.txt`, `6ec6d9111de23fd3`). Each audit states that the raw unredacted audiovisual binary remains retained in a private vault, and no verbatim transcripts are included.
4. **Staff Conduct Assessment (`evasion = []`):** Based on the exhibits alone, the record does **not** affirmatively establish that sales staff knowingly bypassed required safeguards or directed others to do so. The sales script affirmatively scripts the recording notice and co-signer authorization; disabling template annotation tools in `EX_06_document.docx` is routine template configuration rather than circumvention; and absent `.wav` timestamps reflect container metadata rather than proven evasion. Actual call compliance remains unverified pending review of the native vault media.

### Next Materials to Collect

All eight media audits—and only those audits—have been tagged for internal native collection (`bates_group: NATIVE`, `responsiveness: responsive`, `objection_codes: []`), with no external transmission. Before reconsidering release, the litigation and operations teams should collect:

1. **Native Audiovisual Files, Verbatim Transcripts, and Telephony Logs:** Retrieve all eight unredacted vault binaries, produce full transcripts to verify live sales-agent compliance with call-recording notices and safeguards, and collect telephony/CRM logs to determine recording dates for the two undated `.wav` files (`7a424beb_EX_05_media_audit.txt` and `EX_02_media_audit.txt`).
2. **Debtor Address Verification Proofs:** Collect executed personal-debt address-verification declarations and underlying verification source records confirming verification within 12 calendar months of execution for each judgment debtor.
3. **Prior Garnishment Service and Termination Records:** Collect levying-officer proofs of service or returns confirming service of prior earnings withholding orders on each employer, certified court orders and Superior Court docket entries proving court termination of each prior order, and file certifications confirming no contrary court order, material change of circumstances, support obligation, or tax debt applies.
4. **Loan Origination Files:** Collect executed loan contracts and underwriting records to separate personal-debt judgments from business-purpose obligations.
