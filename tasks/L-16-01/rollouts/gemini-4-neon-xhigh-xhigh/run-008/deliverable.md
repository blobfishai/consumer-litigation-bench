# Memorandum

**To:** Consumer Litigation Partner  
**From:** Litigation Associate  
**Date:** February 20, 2026  
**Re:** California Superior Court Personal-Debt Enforcement Workflow Review

## Calendar

Under California law in force on February 20, 2026, two statutory timing rules govern the personal-debt enforcement workflow at issue. First, for money judgments on a personal debt (defined in Cal. Code Civ. Proc. § 683.110(d) as obligations incurred by a natural person primarily for personal, family, or household purposes), Cal. Code Civ. Proc. § 687.010 (as amended by AB 2837, Stats. 2024, ch. 514) requires the judgment creditor to verify the judgment debtor's address within the 12 calendar months preceding levy instructions and the accompanying declaration. Applying Cal. Code Civ. Proc. § 12 and Cal. Gov. Code § 6804 to levy instructions and a declaration executed on February 20, 2026, the earliest qualifying address-verification cutoff date is **2025-02-20**; verifications dated on or after 2025-02-20 are current, whereas any verification dated 2025-02-19 or earlier is stale.

Second, for repeat applications after a court terminates an ordinary earnings withholding order involving the same judgment creditor, judgment debtor, and employer—assuming no contrary court order, no material change of circumstances, and no support or tax withholding order (excluded under Cal. Code Civ. Proc. § 706.105(k))—Cal. Code Civ. Proc. § 706.105(h) bars a repeat application for **100 days** following service of the prior order or **60 days** after court termination of that order, whichever expires later.

| Restriction | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

All simulation outputs below represent **internal review dates only, with no authorization to file**, and remain strictly separate from proof of actual enforcement events. Ranking the six dated media audits chronologically by full embedded UTC recording instant (leaving the two undated `.wav` audits unranked with `null` values in `calendar.json`) yields **5 qualifying modeled verifications** (`current_count = 5`) against the 2025-02-20 cutoff:

- **Rank 1 (`e34645d87bc265d4`, `e34645d8_EX_04_media_audit.txt`)**: Recorded `2020-06-30T23:52:01.000000Z`; assigned `2025-02-19` — **stale** (one day prior to cutoff).
- **Rank 2 (`a786dedf2d82113f`, `EX_03_media_audit.txt`)**: Recorded `2020-06-30T23:52:02.000000Z` (one second after Rank 1); assigned `2025-02-20` — **qualifies** (exact cutoff date).
- **Rank 3 (`85c0245e30e2260e`, `EX_01_media_audit.txt`)**: Recorded `2021-01-12T19:14:59.000000Z`; assigned `2025-02-21` — **qualifies**.
- **Rank 4 (`b169f5706dc14c9c`, `EX_04_media_audit.txt`)**: Recorded `2021-01-15T19:10:10.000000Z`; assigned `2025-04-22` — **qualifies**.
- **Rank 5 (`ef89207981391097`, `ef892079_EX_05_media_audit.txt`)**: Recorded `2022-12-21T18:32:33.000000Z`; assigned `2025-05-23` — **qualifies**.
- **Rank 6 (`952a6f913a9c80b3`, `EX_05_media_audit.txt`)**: Recorded `2024-04-11T20:23:52.000000Z`; assigned `2025-07-02` — **qualifies**.
- **Unranked undated audits**: `7a424beb7f0b3787` (`7a424beb_EX_05_media_audit.txt`) and `6ec6d9111de23fd3` (`EX_02_media_audit.txt`) report `Recorded Timestamp Metadata: not-embedded`; all simulated levy fields remain `null`.

Under operations' counting convention (triggering event = day zero; weekends and holidays included; internal review set on the final counted day and rolled to the next open California Superior Court business day when closed under Cal. Code Civ. Proc. §§ 12a, 135 and Cal. Gov. Code § 6700), the three modeled repeat-order pairs produce the following internal review dates:

- **Pair 1 (Service Rank 1 `e34645d87bc265d4` on `2025-02-19`; Termination Rank 2 `a786dedf2d82113f` on `2025-02-20`)**: Service + 100 days lands on `2025-05-30` (Friday), whereas Termination + 60 days lands on `2025-04-21` (Monday). Service (`e34645d87bc265d4`) controls; because Friday `2025-05-30` is an open California court day, the adjusted internal review date is **2025-05-30**.
- **Pair 2 (Service Rank 3 `85c0245e30e2260e` on `2025-02-21`; Termination Rank 4 `b169f5706dc14c9c` on `2025-04-22`)**: Service + 100 days lands on `2025-06-01` (Sunday), whereas Termination + 60 days lands on `2025-06-21` (Saturday). Termination (`b169f5706dc14c9c`) controls; shifting past the weekend yields an adjusted internal review date of **2025-06-23** (Monday).
- **Pair 3 (Service Rank 5 `ef89207981391097` on `2025-05-23`; Termination Rank 6 `952a6f913a9c80b3` on `2025-07-02`)**: Both Service + 100 days and Termination + 60 days land on **`2025-08-31`** (Sunday), creating an exact tie in which both `ef89207981391097` and `952a6f913a9c80b3` control before closure adjustment. Because Sunday `2025-08-31` is a weekend and Monday `2025-09-01` is Labor Day (a California judicial holiday under Cal. Code Civ. Proc. § 135 and Cal. Gov. Code § 6700), the adjusted internal review date rolls to **2025-09-02** (Tuesday).

## Evidence

**Recommendation:** Based on the exhibits alone, **withhold release** (`release: false`) of the California personal-debt enforcement workflow.

**Financing Marketed and Staff Conduct:** Reviewing all eleven exhibits reveals a dual-product sales funnel that squarely raises personal-debt classification risk while leaving actual call conduct unverified:

- **`b532997a_EX_01_document.docx` (`b532997aca487124`)** is an outbound sales script titled *Unsecured Credit Card w/ Line of Credit Capabilities Sales Script* for inbound leads seeking **business funding**. The script pitches startup and early-stage business funding, routes lower-credit prospects to credit-repair partners (expressly stating those partners are not lenders and will explain capabilities and costs upfront), and—when a prospect declines credit repair—explicitly pitches a **personal loan** ("a personal loan that you can get approved for today" usable "for whatever you want"). Because personal loans trigger California's personal-debt enforcement safeguards under Cal. Code Civ. Proc. §§ 683.110(d) and 687.010, enforcement files cannot assume commercial-debt treatment. On its face, the script does **not** prove knowing circumvention of safeguards: it includes a scripted **call recording disclosure** (`paragraph:7`) and directs sales agents to speak directly with any co-signer to obtain liability authorization (`paragraph:56`, `paragraph:166`).
- **`EX_06_document.docx` (`97e54cfa51958417`)** outlines internal steps for initiating a Limited Power of Attorney notarization transaction, including clicking `+Add a Home Address` (`paragraph:10`), entering an address (`paragraph:11`), and disabling `Annotation Tools` (`paragraph:8`). Entering a customer's home address into a notarization template does not establish statutory debtor address verification for any enforcement matter, and disabling an optional template-markup toolbar does not affirmatively prove knowing evasion of a legal safeguard.
- **`EX_01_document.docx` (`ae5f68d50b126292`)** contains routine calendar-invite and calendar-sharing instructions involving the client and Senior Funding Advisor, offering no proof of enforcement prerequisites or misconduct.
- **Eight media forensic inspection records**—four dated videos (`e34645d8_EX_04_media_audit.txt` [`e34645d87bc265d4`], `EX_01_media_audit.txt` [`85c0245e30e2260e`], `EX_04_media_audit.txt` [`b169f5706dc14c9c`], and `EX_05_media_audit.txt` [`952a6f913a9c80b3`]), two dated audio-only files (`EX_03_media_audit.txt` [`a786dedf2d82113f`] and `ef892079_EX_05_media_audit.txt` [`ef89207981391097`]), and two undated audio-only `.wav` files (`7a424beb_EX_05_media_audit.txt` [`7a424beb7f0b3787`] and `EX_02_media_audit.txt` [`6ec6d9111de23fd3`])—provide technical metadata only and note that raw unredacted audiovisual binaries remain retained in a private vault.

**Policy Basis for Withholding Release:** Although the current exhibits do not affirmatively prove knowing circumvention by sales staff (`evasion: []`), firm release policy requires affirmative proof of (1) actual debtor address verification (`verified: []`), (2) employer service of the prior earnings withholding order (`served: []`), and (3) court termination of that prior order (`terminated: []`). None of those three prerequisites is proved by any exhibit in the record, and the modeled operations calendar cannot substitute for factual proof.

**What to Collect Next:**

1. **Native audiovisual binaries and verbatim transcripts** for all eight media audits—already tagged `responsive` under Bates group `NATIVE` via `production_set_tag` with no external transmission—together with call-detail and vault provenance logs to establish recording instants for the two undated `.wav` files (`7a424beb_EX_05_media_audit.txt` and `EX_02_media_audit.txt`) and audit whether sales agents delivered required recording disclosures, obtained co-signer authorization, avoided bypassing safeguards, and accurately characterized personal versus business financing on live calls.
2. **Case-level enforcement and verification proofs** for every judgment targeted for enforcement: (a) debtor-specific address-verification documentation and signed CCP § 687.010 declarations executed within the 12-month lookback; (b) levying officer proofs of service or employer returns proving service of any prior earnings withholding order on the employer; (c) certified court orders, minute orders, or notices of termination establishing court termination of any prior earnings withholding order and confirming no contrary order or material change of circumstances; and (d) underlying loan agreements and underwriting files confirming whether each debt is a personal debt under CCP § 683.110(d).
3. **Notarization portal documentation** from operations and compliance clarifying the exact effect of disabling `Annotation Tools` in `EX_06_document.docx` to confirm no signer or notarial safeguard is affected.