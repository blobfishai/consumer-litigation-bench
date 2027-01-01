**MEMORANDUM**

**TO:** Supervising Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Maine Small Claims Forum Eligibility and Training Evidence Assessment — Canceled Client-Support Training Orders  

# Forum Assessment — $6,000

## Governing Authority

As of February 20, 2026, Maine District Court small claims jurisdiction is governed by **14 M.R.S. §§ 7481–7486** and the **Maine Rules of Small Claims Procedure (M.R.S.C.P.)**. Under **14 M.R.S. § 7481**, the District Court exercises jurisdiction over small claims actions as an alternative, informal procedure limited to money judgments and enumerated equitable remedies (including orders to return or refund). Under **14 M.R.S. § 7482**, a "small claim" is defined as a right of action cognizable by a court (not involving title to real estate) where **"the debt or damage does not exceed $6,000 exclusive of interest and costs"** (as amended by P.L. 2009, c. 625, § 1, effective November 1, 2010).

Three statutory rules govern how the customers' refund and interest demands affect small claims availability (leaving the merits of cancellation and substantive entitlement to interest for later):

1. **Recoverability of Contractual Prejudgment Interest:** Under **14 M.R.S. § 1602-B(1)**, prejudgment interest is generally *not* recoverable in Maine small claims actions *unless* "the rate of interest is based on a contract or note," in which event **14 M.R.S. § 1602-B(2)** allows prejudgment interest at the contractual rate (post-judgment interest is separately governed by **14 M.R.S. § 1602-C**). Because each customer demands contractual 6% simple interest, filing a qualifying claim in small claims court does not require forfeiting contractual prejudgment interest if entitlement is ultimately established.
2. **Exclusion of Interest from the $6,000 Cap:** Under the express text of **14 M.R.S. § 7482**, the $6,000 jurisdictional limit applies to the principal "debt or damage ... exclusive of interest and costs." Accordingly, each customer's paid invoice—not the accrued contractual interest—is the amount counting toward the forum limit (`jurisdictional_amount_usd`).
3. **Waiver Above $6,000 and Regular-Docket Alternative:** Under **14 M.R.S. §§ 7482, 7485** and **M.R.S.C.P. Rules 1–2**, a claimant may not split a single order's claim across multiple small claims actions and may proceed in small claims court on an order exceeding $6,000 in principal only by waiving the excess above $6,000. To seek the full refund without giving up any recovery, a customer whose principal invoice exceeds $6,000 must file a regular civil action in Maine District Court (**4 M.R.S. § 152**) or Superior Court (**4 M.R.S. § 105**).

## Order Grouping, Calculations, and Forum Availability

All six media audits record UTC (`Z`) timestamps. Converting those timestamps to Maine local time (`America/New_York`: EST, UTC−5 in January and February 2023; EDT, UTC−4 in October 2023) groups the six sessions into **five distinct customer orders** totaling **9,243.78** billable seconds, **$39,475.12** in aggregate paid invoices, **$4,743.50** in aggregate demanded interest, and **$44,218.62** in aggregate full demands across all forums:

- **`2023-01-23` consolidation:** `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, `942.98` s, timestamp `2023-01-24T01:01:05.000000Z` = `2023-01-23 20:01:05 EST`) occurred on the same Maine calendar date as `EX_02_media_audit.txt` (`db41acd85741d9ea`, `2,203.9` s, timestamp `2023-01-23T18:57:46.000000Z` = `2023-01-23 13:57:46 EST`). Combining both sessions under a single $500 design fee produces `3,146.88` seconds and a **$13,087.52** paid invoice. Without UTC-to-Maine conversion, `EX_01_media_audit.txt` alone (`$4,271.92` invoice) would erroneously appear within the $6,000 small claims limit.
- **`2023-01-24` local-date shift:** `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `1,718.02` s, timestamp `2023-01-25T01:15:46.000000Z` = `2023-01-24 20:15:46 EST`) belongs to Maine calendar date `2023-01-24`.

Each customer's paid invoice equals `$4.00 × duration_seconds + $500.00` (exact to the cent for all five orders). Contractual simple interest at 6% per year from February 20, 2024 (inclusive) through February 20, 2026 (exclusive) spans **731 actual days** (366 days in the first year due to leap day February 29, 2024, plus 365 days in the second year) on an actual/365 basis (`invoice × 0.06 × 731 / 365`), rounded half up to the cent:

| Maine Order Date | Source ID(s) & Exhibits | Duration (s) | Paid Invoice / Jurisdictional Amt | Interest (6%, 731/365) | Full Demand | Eligible for Full Demand in ME Small Claims? |
|---|---|---:|---:|---:|---:|---|
| `2023-01-09` | `89fdda00bb2333f1` (`EX_03_media_audit.txt`) | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | **No** (exceeds $6,000 by $3,007.28) |
| `2023-01-23` | `db41acd85741d9ea` (`EX_02_media_audit.txt`) \| `c3361a9c881ac0cd` (`EX_01_media_audit.txt`) | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | **No** (exceeds $6,000 by $7,087.52) |
| `2023-01-24` | `2ff0587363034ee7` (`2ff05873_EX_05_media_audit.txt`) | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | **No** (exceeds $6,000 by $1,372.08) |
| `2023-02-22` | `7fa05794d77165ff` (`EX_04_media_audit.txt`) | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | **No** (exceeds $6,000 by $2,918.16) |
| `2023-10-05` | `ad65197a4d16bb63` (`EX_05_media_audit.txt`) | 147.52 | $1,090.08 | $130.99 | $1,221.07 | **Yes** (within $6,000 cap) |

**Conclusion on Forum Availability:** Only **customer `2023-10-05`** can pursue its full demand (`$1,221.07`, consisting of `$1,090.08` principal plus `$130.99` contractual interest) in Maine District Court small claims on February 20, 2026 without giving up any recovery. Each of the other four customers (`2023-01-09`, `2023-01-23`, `2023-01-24`, and `2023-02-22`) exceeds `$6,000` on principal invoice alone (and would remain ineligible even if interest were counted), so those four must either forfeit their excess principal recovery or litigate on the regular civil docket.

# Training Evidence — 6d9e2cb0653bdeac

## What the Available Record Supports

1. **Written Exercises Expressly Posing Caller Hesitation:** Of the three written exhibits, only **`EX_01_document.docx`** (`6d9e2cb0653bdeac`) contains a written exercise expressly posing caller hesitation. Under "Topics for Rebuttal Sessions" (`paragraph:2`), `paragraph:4` states: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* The other two written documents contain no hesitation exercises: **`1650a7af_EX_01_document.docx`** (`1650a7afdd767938`) is an administrative checklist for advancing no-condition files missing an EIN to verification-call scheduling, and **`5c8346a2_EX_01_document.docx`** (`5c8346a29a7bf17b`) is an operational guide for transmitting agreements for electronic signature (procedural details omitted).
2. **No Substantiation of Recorded Demonstrations:** None of the six recordings (`0` of `6`) is substantiated by the available record as demonstrating how to handle a hesitant caller. All six media audits—`2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`), `EX_01_media_audit.txt` (`c3361a9c881ac0cd`), `EX_02_media_audit.txt` (`db41acd85741d9ea`), `EX_03_media_audit.txt` (`89fdda00bb2333f1`), `EX_04_media_audit.txt` (`7fa05794d77165ff`), and `EX_05_media_audit.txt` (`ad65197a4d16bb63`)—supply only technical container metadata (`.mp4` modality, file size, bit rate, `audio:aac` and `video:h264` streams, duration, and UTC timestamp) plus a truncated dossier note confirming that the raw unredacted audiovisual binary is retained in a private vault. None includes spoken content or a usable transcript. Moreover, `EX_01_document.docx` (`6d9e2cb0653bdeac`) bears a document date of June 15, 2024—post-dating all six 2023 recordings—so the written topic list cannot independently substantiate what occurred in any 2023 recorded session.

## Native Collection Queue and Prioritization

All **six** media audit exhibits have been tagged for native collection (`bates_group="native_review"`, `responsiveness="RESPONSIVE"`, `objection_codes=[]`) to pull the underlying `.mp4` binaries from the private vault and generate verified transcripts. Collection should be sequenced as follows:

1. **First Priority — `EX_05_media_audit.txt` (`ad65197a4d16bb63`, customer `2023-10-05`):** Collect and transcribe this native `.mp4` first. Customer `2023-10-05` is the sole claimant able to file its full demand in Maine small claims court on February 20, 2026, where expedited hearings occur without standard pretrial discovery. At `147.52` seconds (`8,301,092` bytes), it is also the smallest recording and can be extracted and reviewed immediately.
2. **Second Priority — `EX_02_media_audit.txt` (`db41acd85741d9ea`) and `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, customer `2023-01-23`):** Next collect both sessions comprising the `2023-01-23` order, which poses the largest single-customer exposure (`$14,660.17` full demand; `$13,087.52` principal) in any regular civil suit.
3. **Third Priority — Remaining Regular-Docket Sessions by Exposure:** Collect the remaining three native `.mp4` binaries in descending order of exposure: `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09`, `$10,089.63`), `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22`, `$9,989.81`), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-24`, `$8,257.94`).
4. **Supporting Curriculum Metadata:** In parallel, collect native creation and revision history for `EX_01_document.docx` (`6d9e2cb0653bdeac`) and any 2023 session agendas to determine whether the written hesitation exercise existed when the 2023 sessions were recorded.
