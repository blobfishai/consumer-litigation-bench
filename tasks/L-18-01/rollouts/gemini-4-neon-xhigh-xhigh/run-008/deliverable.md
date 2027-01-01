# Forum Assessment — $10,000

**To:** Partner  
**From:** Litigation Counsel  
**Date:** February 20, 2026  
**Re:** Maine District Court Small Claims Eligibility and Training-Evidence Assessment for Canceled Client-Support Training Orders

## Governing Authority

Under Maine law, the Maine District Court exercises original jurisdiction over small claims proceedings as a simple, speedy, and informal alternative civil remedy (4 M.R.S. § 152(2); 14 M.R.S. § 7481; Maine Rules of Small Claims Procedure [M.R.S.C.P.] 1–2). As of February 20, 2026, 14 M.R.S. § 7482 defines a "small claim" as a right of action cognizable by a court (not involving title to real estate) where the debt or damage does not exceed **$10,000, exclusive of interest and costs**.

Two statutory rules control how each customer's refund and contractual interest demand affects small claims availability:

1. **Contractual prejudgment interest is recoverable in small claims.** Under 14 M.R.S. § 1602-B(1), prejudgment interest is not recoverable in small claims actions unless the rate of interest is based on a contract or note. Where a contract or note provides a rate of interest, 14 M.R.S. § 1602-B(2) expressly authorizes prejudgment interest in small claims actions at the contractual rate (and postjudgment interest is governed separately by 14 M.R.S. § 1602-C). Because each customer demands contractual simple interest at 6% per year, pursuing a small claim does not require waiving recoverable prejudgment interest (leaving the substantive merits of cancellation and entitlement to interest for later review).
2. **Interest is excluded from the monetary limit.** Because 14 M.R.S. § 7482 sets the $10,000 cap "exclusive of interest and costs," only the principal refund demand (the paid invoice) counts toward the forum ceiling. Conversely, a customer whose principal claim exceeds $10,000 cannot recover its full demand in small claims without waiving the excess over $10,000, and cannot split a single order into separate small claims to evade the limit.

## Order Grouping, Calculations, and Forum Availability

Each of the six media audit exhibits represents one recorded session stamped in UTC (`Z`). Converting each timestamp to Maine local time (`America/New_York`: EST = UTC-5 in January–February 2023; EDT = UTC-4 in October 2023) yields **five distinct customer orders** totaling **9,243.78 billable seconds**, **$39,475.12** in paid invoices, **$4,743.50** in demanded interest, and **$44,218.62** in aggregate full demands:

- **`2023-01-09`** (`EX_03_media_audit.txt`, ID `89fdda00bb2333f1`): recorded `2023-01-09T18:42:13.000000Z` (`2023-01-09 13:42:13 EST`); duration `2126.82` s.
- **`2023-01-23`** (`EX_02_media_audit.txt`, ID `db41acd85741d9ea`, and `EX_01_media_audit.txt`, ID `c3361a9c881ac0cd`): recorded `2023-01-23T18:57:46.000000Z` (`2023-01-23 13:57:46 EST`, `2203.9` s) and `2023-01-24T01:01:05.000000Z` (`2023-01-23 20:01:05 EST`, `942.98` s). Because both sessions fall on Maine calendar date January 23, 2023, they combine into one order of `3146.88` s with a single $500 design fee.
- **`2023-01-24`** (`2ff05873_EX_05_media_audit.txt`, ID `2ff0587363034ee7`): recorded `2023-01-25T01:15:46.000000Z` (`2023-01-24 20:15:46 EST`); duration `1718.02` s.
- **`2023-02-22`** (`EX_04_media_audit.txt`, ID `7fa05794d77165ff`): recorded `2023-02-22T18:57:51.000000Z` (`2023-02-22 13:57:51 EST`); duration `2104.54` s.
- **`2023-10-05`** (`EX_05_media_audit.txt`, ID `ad65197a4d16bb63`): recorded `2023-10-05T14:49:27.000000Z` (`2023-10-05 10:49:27 EDT`); duration `147.52` s.

Each paid invoice is `$4.00 × duration_seconds + $500.00`. Contractual simple interest at 6% per year from February 20, 2024 inclusive through February 20, 2026 exclusive covers **731 actual days** (including leap day February 29, 2024), computed as `invoice × 0.06 × (731 / 365)`, with invoice and then interest rounded half up to the cent:

| Maine Order Date | Source ID(s) | Duration (s) | Paid Invoice ($) | Interest ($) | Full Demand ($) | Jurisdictional Amount ($) | Small Claims Eligible (Full Demand)? |
|---|---|---:|---:|---:|---:|---:|---|
| `2023-01-09` | `89fdda00bb2333f1` | 2126.82 | 9,007.28 | 1,082.35 | 10,089.63 | 9,007.28 | **Yes** (principal <= $10,000; interest excluded) |
| `2023-01-23` | `c3361a9c881ac0cd\|db41acd85741d9ea` | 3146.88 | 13,087.52 | 1,572.65 | 14,660.17 | 13,087.52 | **No** (principal exceeds $10,000 by $3,087.52) |
| `2023-01-24` | `2ff0587363034ee7` | 1718.02 | 7,372.08 | 885.86 | 8,257.94 | 7,372.08 | **Yes** |
| `2023-02-22` | `7fa05794d77165ff` | 2104.54 | 8,918.16 | 1,071.65 | 9,989.81 | 8,918.16 | **Yes** |
| `2023-10-05` | `ad65197a4d16bb63` | 147.52 | 1,090.08 | 130.99 | 1,221.07 | 1,090.08 | **Yes** |

Four customers — **`2023-01-09`**, **`2023-01-24`**, **`2023-02-22`**, and **`2023-10-05`** — can pursue their full demands in Maine District Court small claims on February 20, 2026 without giving up any recovery. Customer **`2023-01-09`** remains eligible even though its total demand ($10,089.63) exceeds $10,000, because its $1,082.35 contractual interest is recoverable under 14 M.R.S. § 1602-B(1)–(2) and excluded from the cap under 14 M.R.S. § 7482, leaving a $9,007.28 jurisdictional amount. Customer **`2023-01-23`** is the only customer ineligible to pursue its full demand in small claims: aggregating both January 23 EST sessions yields a $13,087.52 principal ($3,087.52 over the cap), requiring either a waiver of $3,087.52 in principal or a regular civil action in Maine District or Superior Court (4 M.R.S. §§ 105, 152).

# Training Evidence — 6d9e2cb0653bdeac

## What the Available Record Supports

1. **Written curriculum support (one exhibit only).** Across the three Word exhibits reviewed, only **`EX_01_document.docx`** (ID `6d9e2cb0653bdeac`, *Topics for Rebuttal Sessions*, dated June 15, 2024) contains a written exercise that expressly poses caller hesitation. Specifically, `paragraph:4` states: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* The document also contains additional objection-handling and retention prompts, confirming that caller hesitation was an explicit written rebuttal topic. Neither **`1650a7af_EX_01_document.docx`** (ID `1650a7afdd767938`, a business-search and call-scheduling procedure for files missing an EIN) nor **`5c8346a2_EX_01_document.docx`** (ID `5c8346a29a7bf17b`, an agreement-sending operational procedure) contains any written caller-hesitation exercise.
2. **No substantiation for any recorded session (zero of six recordings).** The current record does **not** substantiate the provider's statement that its recorded sessions demonstrated how to handle a hesitant caller. Every one of the six media audit records — `EX_01_media_audit.txt` (`c3361a9c881ac0cd`), `EX_02_media_audit.txt` (`db41acd85741d9ea`), `EX_03_media_audit.txt` (`89fdda00bb2333f1`), `EX_04_media_audit.txt` (`7fa05794d77165ff`), `EX_05_media_audit.txt` (`ad65197a4d16bb63`), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`) — reports only forensic `.mp4` container metadata (duration, file size, bit rate, audio/video codecs, and UTC timestamp) and states that the *"Raw unredacted audiovisual binary [is] retained in private vault."* None contains substantive dialogue, a transcript, or a topic log showing what was demonstrated. In addition, `EX_01_document.docx` (`6d9e2cb0653bdeac`) is dated June 15, 2024 and does not tie its written exercises to any of the January–October 2023 recordings.

## Native Collection Queue and Prioritization

All **six distinct recordings** have been tagged via `production_set_tag` (`RESPONSIVE`, `bates_group: native_review`, `objection_codes: []`) for native `.mp4` collection from the private vault. We recommend executing native retrieval and transcription in the following order:

1. **First Priority — Expedited small-claims-eligible recordings (highest exposure first, plus immediate quick-win review):** Because Maine small claims dockets move quickly (14 M.R.S. § 7481), retrieve **`EX_03_media_audit.txt` (`89fdda00bb2333f1`, order `2023-01-09`, $10,089.63 demand)** and **`EX_04_media_audit.txt` (`7fa05794d77165ff`, order `2023-02-22`, $9,989.81 demand)** first, followed immediately by **`2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, order `2023-01-24`, $8,257.94 demand)**. Pull **`EX_05_media_audit.txt` (`ad65197a4d16bb63`, order `2023-10-05`, $1,221.07 demand)** in parallel as an immediate quick win: at only 147.52 seconds (8.3 MB), it can be downloaded, transcribed, and assessed within minutes.
2. **Parallel / Second Priority — Largest single-customer exposure (`2023-01-23`):** Promptly collect **`EX_02_media_audit.txt` (`db41acd85741d9ea`, 2203.9 s)** and **`EX_01_media_audit.txt` (`c3361a9c881ac0cd`, 942.98 s)**, which together represent the largest single demand ($14,660.17, nearly one-third of aggregate exposure) and carry regular civil discovery exposure unless the customer waives $3,087.52 of principal to proceed in small claims.
3. **Corroborating records:** Alongside the six native `.mp4` binaries, preserve and collect version histories and contemporaneous 2023 session logs to verify whether the written hesitation exercise in `EX_01_document.docx` (`6d9e2cb0653bdeac`) was already in use during the 2023 recordings.
