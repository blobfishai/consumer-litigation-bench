**MEMORANDUM**

**TO:** Litigation Partner  
**FROM:** Associate Counsel  
**DATE:** February 20, 2026  
**RE:** Canceled Client-Support Training Orders — Maine District Court Small Claims Eligibility and Training Evidence Assessment

---

# Forum Assessment — $10,000

## Governing Statutory Authority

As of February 20, 2026, Maine District Court exercises jurisdiction over small claims actions under **14 M.R.S. § 7481**, which establishes an alternative, informal, and expedited proceeding limited to money judgments and enumerated equitable relief (including orders to refund or rescind). Under **14 M.R.S. § 7482**, a "small claim" is a right of action cognizable by a court (other than an action involving title to real estate) where the debt or damage does not exceed **$10,000, exclusive of interest and costs** (following Maine's statutory increase from the former $6,000 limit). Procedural rules are promulgated by the Maine Supreme Judicial Court pursuant to **14 M.R.S. § 7484-A** in the **Maine Rules of Small Claims Procedure (M.R.S.C.P.)**, and a small claims judgment has res judicata effect only as to the amount involved in the particular action (**14 M.R.S. § 7485**). A claimant whose principal debt or damage exceeds $10,000 cannot pursue full recovery in small claims court; to use that forum, the claimant would have to waive and relinquish the portion of principal exceeding $10,000, or else file a regular civil action in Maine District Court or Superior Court.

Two statutory provisions govern how each customer's demanded 6% contractual simple interest affects small claims eligibility:

1. **Recoverability of Contractual Prejudgment Interest (`14 M.R.S. § 1602-B(1)–(2)`):** In Maine small claims actions, statutory prejudgment interest is generally barred — "prejudgment interest is not recoverable unless the rate of interest is based on a contract or note" (**14 M.R.S. § 1602-B(1)**). Where a contract contains an interest provision, however, prejudgment interest is allowed in both regular civil and small claims actions at the contract rate (**14 M.R.S. § 1602-B(2)**). Because each customer here seeks contractual simple interest at 6% per year (merits of cancellation and entitlement to interest reserved for later), electing small claims court does not force a customer to forfeit interest recovery.
2. **Exclusion of Interest from the Jurisdictional Ceiling (`14 M.R.S. § 7482`):** Because **14 M.R.S. § 7482** expressly measures the $10,000 ceiling **"exclusive of interest and costs,"** only the principal paid invoice counts toward the forum limit (`jurisdictional_amount_usd`). The demanded contractual simple interest is excluded from the jurisdictional cap and may be awarded on top of an eligible principal claim.

## Maine Calendar-Date Order Grouping and Financial Exposure

All six media audits record UTC (`Z`) timestamps that must be converted to Maine local time (`America/New_York`: EST, UTC−5, in January–February 2023; EDT, UTC−4, in October 2023) to group sessions into single-customer orders:

- **`2023-01-09`:** `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09T18:42:13.000000Z` = 1:42:13 PM EST on January 9, 2023; `2,126.82` seconds).
- **`2023-01-23`:** Two sessions belong to this single Maine calendar date and customer order: `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, `2023-01-24T01:01:05.000000Z` = 8:01:05 PM EST on January 23, 2023; `942.98` seconds) and `EX_02_media_audit.txt` (`db41acd85741d9ea`, `2023-01-23T18:57:46.000000Z` = 1:57:46 PM EST on January 23, 2023; `2,203.9` seconds), totaling `3,146.88` seconds with a single $500 design fee.
- **`2023-01-24`:** `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-25T01:15:46.000000Z` = 8:15:46 PM EST on January 24, 2023; `1,718.02` seconds).
- **`2023-02-22`:** `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22T18:57:51.000000Z` = 1:57:51 PM EST on February 22, 2023; `2,104.54` seconds).
- **`2023-10-05`:** `EX_05_media_audit.txt` (`ad65197a4d16bb63`, `2023-10-05T14:49:27.000000Z` = 10:49:27 AM EDT on October 5, 2023; `147.52` seconds).

Across all five orders, total billable duration is **`9,243.78` seconds**. Applying `$4.00` per exact recorded second plus one `$500.00` design fee per order yields `$39,475.12` in paid invoices. Contractual simple interest at 6% per year from February 20, 2024 inclusive through February 20, 2026 exclusive encompasses **731 actual days** (accounting for Leap Day, February 29, 2024) on an `actual/365` basis (`731 / 365`), adding `$4,743.50` in rounded interest for an **aggregate full demand of `$44,218.62`** across all forums (detailed in `orders.csv`).

| Maine Order Date | Source ID(s) | Duration (s) | Paid Invoice / Jurisdictional Amount | Contractual Interest (6%, 731/365) | Full Demand | Eligible for Full Demand in Small Claims? |
|---|---|---:|---:|---:|---:|---|
| `2023-01-09` | `89fdda00bb2333f1` | `2,126.82` | `$9,007.28` | `$1,082.35` | `$10,089.63` | **Yes** (principal ≤ $10,000; interest excluded under § 7482) |
| `2023-01-23` | `c3361a9c881ac0cd` \| `db41acd85741d9ea` | `3,146.88` | `$13,087.52` | `$1,572.65` | `$14,660.17` | **No** (principal exceeds $10,000 by $3,087.52) |
| `2023-01-24` | `2ff0587363034ee7` | `1,718.02` | `$7,372.08` | `$885.86` | `$8,257.94` | **Yes** (principal ≤ $10,000) |
| `2023-02-22` | `7fa05794d77165ff` | `2,104.54` | `$8,918.16` | `$1,071.65` | `$9,989.81` | **Yes** (principal and full demand ≤ $10,000) |
| `2023-10-05` | `ad65197a4d16bb63` | `147.52` | `$1,090.08` | `$130.99` | `$1,221.07` | **Yes** (principal and full demand ≤ $10,000) |

## Effect of Order Amounts on Forum Availability

- **Four Eligible Customers (`2023-01-09`, `2023-01-24`, `2023-02-22`, `2023-10-05`):** Each of these four customers may file a separate small claims action in Maine District Court on February 20, 2026 and pursue their entire demand — paid invoice plus contractual simple interest — without giving up any recovery. Notably, although customer **`2023-01-09`** (`EX_03_media_audit.txt`, `89fdda00bb2333f1`) demands `$10,089.63` in total, its principal debt of `$9,007.28` falls within the `$10,000` ceiling of **14 M.R.S. § 7482**, and its `$1,082.35` contractual interest is excluded from the cap while remaining recoverable under **14 M.R.S. § 1602-B(1)–(2)**. Customer **`2023-02-22`** (`EX_04_media_audit.txt`, `7fa05794d77165ff`) falls below $10,000 on both principal (`$8,918.16`) and total demand (`$9,989.81`), and customers **`2023-01-24`** (`2ff05873_EX_05_media_audit.txt`, `2ff0587363034ee7`) and **`2023-10-05`** (`EX_05_media_audit.txt`, `ad65197a4d16bb63`) are well below the threshold.
- **One Ineligible Customer (`2023-01-23`):** Because converting UTC to EST merges `EX_01_media_audit.txt` (`c3361a9c881ac0cd`) and `EX_02_media_audit.txt` (`db41acd85741d9ea`) onto January 23, 2023, that customer's single-order principal reaches `$13,087.52` (`$14,660.17` with interest). Absent a waiver of `$3,087.52` in principal, customer `2023-01-23` cannot pursue its full demand in Maine small claims court and must proceed on the regular District Court or Superior Court civil docket.

---

# Training Evidence — 6d9e2cb0653bdeac

## Assessment of Written Exercises and Recorded Sessions

1. **Written Exercises (`EX_01_document.docx` / `6d9e2cb0653bdeac` only):** Among the three written exhibits reviewed, only **`EX_01_document.docx`** (`6d9e2cb0653bdeac`, *Topics for Rebuttal Sessions*, dated `2024-06-15`) expressly poses a caller-hesitation exercise. Specifically, `paragraph:4` sets out: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* Later passages in the same document also present scripted client reluctance and deferral scenarios during follow-up calls. Neither of the other two written exhibits contains hesitation training exercises: **`1650a7af_EX_01_document.docx`** (`1650a7afdd767938`) is an internal workflow for scheduling verification calls when an EIN document is the sole missing item, and **`5c8346a2_EX_01_document.docx`** (`5c8346a29a7bf17b`) is an operational procedure for preparing and dispatching funding estimate agreements for electronic signature.
2. **Recorded Sessions (0 of 6 Substantiated):** None of the six recordings is substantiated by the currently available record as demonstrating how to handle a hesitant caller. Each media audit — `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`), `EX_01_media_audit.txt` (`c3361a9c881ac0cd`), `EX_02_media_audit.txt` (`db41acd85741d9ea`), `EX_03_media_audit.txt` (`89fdda00bb2333f1`), `EX_04_media_audit.txt` (`7fa05794d77165ff`), and `EX_05_media_audit.txt` (`ad65197a4d16bb63`) — contains only container-level forensic metadata (duration, file size, bit rate, audio/video codecs, and UTC recording timestamp) and notes that the raw unredacted `.mp4` binary remains stored in a private vault, without any transcript text or topical breakdown. Moreover, `EX_01_document.docx` (`6d9e2cb0653bdeac`) is dated `2024-06-15`, postdating all six 2023 recordings, and does not tie any written prompt to a specific recorded session. Consequently, the existing exhibits do **not** substantiate the provider's representation that its recorded sessions demonstrated handling a hesitant caller.

## Native Collection Queue and Prioritization

All **6** media audit records have been tagged in `native_review` (`RESPONSIVE`) for native `.mp4` retrieval from the private vault and authenticated transcription. To control immediate litigation risk, native collection should proceed in the following priority order:

1. **Priority 1 — Small-Claims-Eligible Recordings Facing Fast-Track Hearings (Highest Exposure First, Plus Quick-Turn Verification):** Because Maine small claims proceedings move rapidly with informal evidentiary hearings (`14 M.R.S. § 7481`; M.R.S.C.P.), we should immediately collect and transcribe the native binaries for the three highest-value eligible orders: **`EX_03_media_audit.txt`** (`89fdda00bb2333f1`, order `2023-01-09`, `$10,089.63`), **`EX_04_media_audit.txt`** (`7fa05794d77165ff`, order `2023-02-22`, `$9,989.81`), and **`2ff05873_EX_05_media_audit.txt`** (`2ff0587363034ee7`, order `2023-01-24`, `$8,257.94`). Simultaneously pull **`EX_05_media_audit.txt`** (`ad65197a4d16bb63`, order `2023-10-05`, `$1,221.07`), which at just `147.52` seconds (`8.3 MB`) can be transcribed almost immediately to test whether hesitation coaching appeared in short-form recordings.
2. **Priority 2 — Largest Single-Customer Exposure (`2023-01-23` Order):** Immediately following Priority 1 (or in parallel if vault bandwidth permits), collect **`EX_01_media_audit.txt`** (`c3361a9c881ac0cd`) and **`EX_02_media_audit.txt`** (`db41acd85741d9ea`) for order `2023-01-23` (`$14,660.17` full demand). While this claim exceeds the small claims limit and allows fuller discovery in regular civil court if the customer refuses to waive the excess, it represents our largest single-customer exposure.
3. **Priority 3 — Contemporaneous Curriculum and Version Metadata:** Alongside vault media pulls, collect native file creation/revision metadata for `EX_01_document.docx` (`6d9e2cb0653bdeac`) and any 2023 session agendas or facilitator records to establish whether the written hesitation exercise existed and was actually performed during the 2023 sessions.
