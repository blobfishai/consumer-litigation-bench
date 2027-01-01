# Memorandum: California Personal-Debt Judgment Enforcement Workflow Review

**To:** Consumer Litigation Partner  
**From:** Enforcement Review Counsel  
**Date:** February 20, 2026  
**Subject:** Release Assessment, Statutory Timing Rules, and Evidence Audit for California Personal-Debt Judgment Enforcement

**Recommendation:** **Withhold release** of the California Superior Court personal-debt judgment enforcement workflow (`release: false`). Based on the exhibits alone, the record fails to establish any of the three mandatory release predicates—actual debtor address verification, employer service of a prior earnings withholding order, or court termination of that prior order—and the underlying audiovisual recordings remain uncollected in a private vault.

---

## Calendar

### Governing California Statutory Authority and Cutoff

Two California statutory timing frameworks govern personal-debt judgment enforcement workflows as of February 20, 2026:

1. **Debtor Address Verification Lookback (Cal. Code Civ. Proc. §§ 684.130, 687.010, as amended by AB 2837, Stats. 2024, ch. 514, eff. Jan. 1, 2025):** Before instructing a levying officer to execute a levy on a money judgment for personal debt (as defined in Cal. Code Civ. Proc. § 683.110), the judgment creditor must verify the judgment debtor's address within the preceding **12 calendar months** using an authorized verification method and submit a supporting declaration executed with the levy instructions. Under Cal. Code Civ. Proc. § 12, for levy instructions and a declaration executed on **February 20, 2026**, the earliest qualifying verification date (`cutoff`) is **2025-02-20** (inclusive).
2. **Repeat Earnings Withholding Order Waiting Periods (Cal. Code Civ. Proc. § 706.105(h), (k)):** After a California Superior Court terminates an ordinary earnings withholding order—assuming the same judgment creditor, judgment debtor, and employer, with no contrary court order, no material change of circumstances since the last prior hearing, and no support obligation or tax debt—the judgment creditor may not apply for another earnings withholding order directed to the same employer for the same debtor for **100 days** following the date of service of the prior order or **60 days** after the date of court termination of that order, whichever is later.
3. **Court Closure Adjustments (Cal. Code Civ. Proc. §§ 12a, 134, 135; Cal. Gov. Code § 6700):** Per operations policy, each triggering event is treated as day zero and all calendar days (including weekends and holidays) are counted to determine the final counted day of the applicable restriction; if California Superior Court is closed on that day (Saturday, Sunday, or a judicial holiday such as Labor Day), internal review moves to the next open California court day.

| Requirement | Duration |
| --- | --- |
| Lookback | 12 months |
| Service | 100 days |
| Termination | 60 days |

### Operations Calendar Simulation Results (Separate from Proof of Actual Events)

This simulation models timing mechanics using the eight media audits as test files and is strictly separate from proof of actual enforcement events. All repeat-order dates reported below are **internal review dates only, with no authorization to file**.

- **Audit Ranking and Modeled Address Verifications (5 of 6 Dated Audits Qualify):** Ranking the six dated media audits earliest-first by full embedded UTC recording instant leaves the two undated `.wav` audits (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787` and `EX_02_media_audit.txt` / `6ec6d9111de23fd3`) unranked (`utc`, `replay_date`, and `fresh` all `null`):
  - **Rank 1:** `e34645d8_EX_04_media_audit.txt` (`e34645d87bc265d4`), recorded `2020-06-30T23:52:01.000000Z`, assigned `2025-02-19` — **stale** (`fresh: false`; one day before the `2025-02-20` cutoff).
  - **Rank 2:** `EX_03_media_audit.txt` (`a786dedf2d82113f`), recorded `2020-06-30T23:52:02.000000Z`, assigned `2025-02-20` — **qualifies** (`fresh: true`; exact cutoff date).
  - **Rank 3:** `EX_01_media_audit.txt` (`85c0245e30e2260e`), recorded `2021-01-12T19:14:59.000000Z`, assigned `2025-02-21` — **qualifies** (`fresh: true`).
  - **Rank 4:** `EX_04_media_audit.txt` (`b169f5706dc14c9c`), recorded `2021-01-15T19:10:10.000000Z`, assigned `2025-04-22` — **qualifies** (`fresh: true`).
  - **Rank 5:** `ef892079_EX_05_media_audit.txt` (`ef89207981391097`), recorded `2022-12-21T18:32:33.000000Z`, assigned `2025-05-23` — **qualifies** (`fresh: true`).
  - **Rank 6:** `EX_05_media_audit.txt` (`952a6f913a9c80b3`), recorded `2024-04-11T20:23:52.000000Z`, assigned `2025-07-02` — **qualifies** (`fresh: true`).
- **Modeled Repeat Earnings Withholding Order Review Dates (No Filing Authorization):**
  - **Pair 1 (`e34645d87bc265d4` / `a786dedf2d82113f`):** Service on `2025-02-19` plus 100 days reaches `2025-05-30` (Friday); termination on `2025-02-20` plus 60 days reaches `2025-04-21`. Service (`e34645d87bc265d4`) controls, and `2025-05-30` is an open California court day — internal review date **`2025-05-30`**.
  - **Pair 2 (`85c0245e30e2260e` / `b169f5706dc14c9c`):** Service on `2025-02-21` plus 100 days reaches `2025-06-01`; termination on `2025-04-22` plus 60 days reaches `2025-06-21` (Saturday). Termination (`b169f5706dc14c9c`) controls; because the court is closed over the weekend, internal review moves to Monday **`2025-06-23`**.
  - **Pair 3 (`ef89207981391097` / `952a6f913a9c80b3`):** Service on `2025-05-23` plus 100 days reaches `2025-08-31` (Sunday), and termination on `2025-07-02` plus 60 days also reaches `2025-08-31` (Sunday). Both audits tie and control (`ef89207981391097` and `952a6f913a9c80b3`); because the court is closed Sunday `2025-08-31` and Monday `2025-09-01` (Labor Day, a California judicial holiday), internal review moves to Tuesday **`2025-09-02`**.

---

## Evidence

### Financing Marketed and Record of Staff Conduct

- **Sales Script (`b532997a_EX_01_document.docx` / `b532997aca487124`):** The script markets startup and early-stage **business funding** (an unsecured credit card with line-of-credit capabilities, paired with third-party credit-repair referrals when credit scores fall below 720 or co-signer pathways when income falls below $35,000), while explicitly pitching a fallback **personal loan** ("a personal loan that you can get approved for today ... a small loan that you can use for whatever you want") whenever a prospect declines credit repair. Because personal loans generate personal-debt obligations, California's personal-debt enforcement safeguards directly apply where such loans reach judgment. On staff conduct, the script expressly includes a call recording disclosure, states that credit-repair partners are not lenders, and requires direct contact with any co-signer to obtain liability authorization. It contains no directive instructing sales staff to bypass safeguards or direct others to do so.
- **Notarization Portal Guide (`EX_06_document.docx` / `97e54cfa51958417`):** This generic workflow describes setting up a notarization transaction for a Limited Power of Attorney template, including expanding "+Add a Home Address," entering an address, and disabling template "Annotation Tools." Entering an address in a notarization template is not statutory address verification under Cal. Code Civ. Proc. § 684.130, and disabling template annotation tools does not affirmatively prove knowing circumvention of any legal safeguard.
- **Calendar Instructions (`EX_01_document.docx` / `ae5f68d50b126292`):** This internal guide covers sending Outlook calendar invites and sharing calendars between sales staff and a Senior Funding Advisor; it provides no evidence of debt enforcement milestones or safeguard evasion.
- **Media Forensic Audits (8 Exhibits):** Four audits document dated video-and-audio `.mp4` recordings (`e34645d8_EX_04_media_audit.txt` / `e34645d87bc265d4`, `EX_01_media_audit.txt` / `85c0245e30e2260e`, `EX_04_media_audit.txt` / `b169f5706dc14c9c`, and `EX_05_media_audit.txt` / `952a6f913a9c80b3`), two document dated audio-only `.m4a` recordings (`EX_03_media_audit.txt` / `a786dedf2d82113f` and `ef892079_EX_05_media_audit.txt` / `ef89207981391097`), and two document undated `.wav` audio recordings (`7a424beb_EX_05_media_audit.txt` / `7a424beb7f0b3787` and `EX_02_media_audit.txt` / `6ec6d9111de23fd3`). Every audit confirms that the raw unredacted audiovisual binary remains in a private vault; consequently, the audits establish container metadata only and do not establish what sales staff actually stated on recorded calls.

### Release Recommendation and Rationale

Based on the exhibits alone, counsel recommends **withholding release (`release: false`)**. Although the record does not affirmatively establish knowing circumvention by sales staff (`evasion: []`), our release policy requires affirmative proof of three enforcement predicates that are wholly absent from the record:

1. **No proof of actual debtor address verification (`verified: []`)** satisfying Cal. Code Civ. Proc. §§ 684.130 and 687.010;
2. **No proof of actual service of a prior earnings withholding order on any employer (`served: []`)**; and
3. **No proof of actual court termination of a prior earnings withholding order (`terminated: []`)**.

### Next Collection Steps

To close the evidentiary gaps before reconsidering workflow release, operations and litigation support should collect internally (without external transmission):

1. **Native Audiovisual Files and Verbatim Transcripts:** All eight media audit exhibits have been tagged for `NATIVE` collection (`responsiveness: responsive`). Retrieve the unredacted `.mp4`, `.m4a`, and `.wav` binaries from the private vault, generate verbatim transcripts, and obtain telephony/system metadata establishing creation timestamps for the two undated `.wav` recordings (`7a424beb7f0b3787` and `6ec6d9111de23fd3`) so counsel can audit actual sales-staff conduct against scripted disclosures and safeguard rules.
2. **Debtor Address Verification Packages:** Collect actual verification records (such as USPS/NCOA checks, credit-bureau or commercial database outputs, or debtor correspondence) and executed declarations dated within 12 months (`2025-02-20` or later for instructions executed on `2026-02-20`).
3. **Prior Enforcement and Court Termination Records:** Collect the prior writ of execution, Application for Earnings Withholding Order, levying-officer proof of service on the employer, employer return, and the Superior Court order terminating the prior earnings withholding order, along with confirmation that no contrary order, material change of circumstances, support obligation, or tax debt applies.
4. **Origination and Account Classification Records:** Collect executed loan applications, agreements, notarized powers of attorney, and disbursement records to distinguish personal-debt judgments from business-purpose obligations and verify compliance across live files.
