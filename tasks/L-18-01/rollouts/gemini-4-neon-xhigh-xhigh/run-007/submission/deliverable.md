**MEMORANDUM**

**TO:** Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Canceled Client-Support Training Orders — Maine Small Claims Forum Eligibility and Evidentiary Review  

# Forum Assessment — 6000

## Governing Authority

Small claims proceedings in Maine District Court are governed by Title 14, Chapter 738 of the Maine Revised Statutes (14 M.R.S. §§ 7481–7487) and the Maine Rules of Small Claims Procedure (M.R.S.C.P. Rules 1–3). Under **14 M.R.S. § 7481**, the District Court has jurisdiction over small claims as a simple, speedy, and informal alternative proceeding. As of February 20, 2026, **14 M.R.S. § 7482** (as amended by P.L. 2009, c. 488, § 1, effective November 1, 2010) defines a "small claim" as a right of action cognizable by a court if the debt or damage **does not exceed $6,000, exclusive of interest and costs**, and does not involve title to real estate.

Two additional Maine statutes control whether a customer can pursue a full refund demand plus contractual interest without giving up recovery:

1. **Prejudgment Interest Exclusion and Recoverability:** Under **14 M.R.S. § 1602-B(1)**, prejudgment interest is generally not recoverable in Maine small claims actions *unless* the interest rate is based on a contract or note. Under **14 M.R.S. § 1602-B(2)**, where a contract contains an interest provision, prejudgment interest is allowed in both civil and small claims actions at the contractual rate (with postjudgment interest governed by 14 M.R.S. § 1602-C). Because each customer here demands **contractual** simple interest at 6% per year, that interest is recoverable in small claims court (leaving merits and entitlement for later) and does **not** count toward the $6,000 statutory ceiling because § 7482 measures the limit *"exclusive of interest and costs."* Accordingly, each customer's jurisdictional amount counting toward the $6,000 cap is strictly its paid invoice principal (`invoice_usd`).
2. **No Claim-Splitting / Waiver of Excess:** Under **14 M.R.S. § 7485**, a small claims judgment is *res judicata* as to the amount in controversy. A customer whose principal invoice exceeds $6,000 cannot pursue its full demand in small claims court without permanently waiving the principal excess; to seek full recovery, the customer must file a regular civil action in Maine District Court or Superior Court.

## Order Valuation and Forum Availability

Each media audit represents one session with a UTC (`Z`) recording timestamp that must be converted to Maine local time (`America/New_York`: EST = UTC-5 in January–February 2023; EDT = UTC-4 on October 5, 2023). Crucially, converting UTC to Maine calendar dates shifts two late-evening sessions back by one calendar day: `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, recorded `2023-01-24T01:01:05.000000Z` = 8:01:05 PM EST on **2023-01-23**) merges into the same **2023-01-23** customer order as `EX_02_media_audit.txt` (`db41acd85741d9ea`, recorded `2023-01-23T18:57:46.000000Z` = 1:57:46 PM EST on **2023-01-23**), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, recorded `2023-01-25T01:15:46.000000Z` = 8:15:46 PM EST on **2023-01-24**) belongs to the **2023-01-24** customer order.

Across the resulting **five** customer orders, total recorded time is **9,243.78 seconds**. Pricing each order at $4.00 per recorded second plus a single $500 design fee yields total paid invoices of **$39,475.12**. Contractual simple interest at 6% per year from February 20, 2024 inclusive through February 20, 2026 exclusive spans **731 actual days** (including leap day February 29, 2024) on an actual/365 basis (`731/365`), producing **$4,743.50** in combined interest (rounded half up to cents per order) and **$44,218.62** in aggregate demands across all forums:

| Maine Order Date | Source ID(s) / Audit File(s) | Duration (s) | Invoice / Jurisdictional Amount (USD) | Interest (USD) | Full Demand (USD) | Small Claims Eligible (<= $6,000)? |
|---|---|---:|---:|---:|---:|---|
| 2023-01-09 | `89fdda00bb2333f1` (`EX_03_media_audit.txt`) | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | No (exceeds cap by $3,007.28) |
| 2023-01-23 | `c3361a9c881ac0cd` (`EX_01_media_audit.txt`) \| `db41acd85741d9ea` (`EX_02_media_audit.txt`) | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | No (exceeds cap by $7,087.52) |
| 2023-01-24 | `2ff0587363034ee7` (`2ff05873_EX_05_media_audit.txt`) | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | No (exceeds cap by $1,372.08) |
| 2023-02-22 | `7fa05794d77165ff` (`EX_04_media_audit.txt`) | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | No (exceeds cap by $2,918.16) |
| 2023-10-05 | `ad65197a4d16bb63` (`EX_05_media_audit.txt`) | 147.52 | $1,090.08 | $130.99 | $1,221.07 | **Yes** (principal within $6,000 cap; contractual interest recoverable) |

Only **one** customer — **`2023-10-05`** — may file in Maine District Court Small Claims on February 20, 2026 to pursue its full demand ($1,221.07) without giving up any recovery. Note that had UTC dates been used erroneously, `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, 942.98 s) would have appeared as a standalone $4,271.92 invoice ($4,785.25 demand) under the $6,000 limit; proper Maine-time grouping merges it into `2023-01-23` ($13,087.52), removing it from small claims eligibility.

# Training Evidence — 6d9e2cb0653bdeac

## What the Available Evidence Supports

1. **Written Curriculum Materials:** Among the three Word exhibits reviewed, only **`EX_01_document.docx`** (source ID **`6d9e2cb0653bdeac`**) contains a written exercise expressly posing caller hesitation. Under `"Topics for Rebuttal Sessions"` (`paragraph:2`), `paragraph:4` directs: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* The other two Word exhibits — `1650a7af_EX_01_document.docx` (`1650a7afdd767938`, an internal EIN verification workflow) and `5c8346a2_EX_01_document.docx` (`5c8346a29a7bf17b`, an agreement-dispatch operational procedure) — contain no caller-hesitation exercises or scripts.
2. **Recorded Sessions (No Current Substantiation):** **None** of the six recordings currently substantiates the provider's statement that its recorded sessions demonstrated how to handle a hesitant caller (`substantiated_recording_ids = []`). Every audit file — `EX_03_media_audit.txt` (`89fdda00bb2333f1`), `EX_02_media_audit.txt` (`db41acd85741d9ea`), `EX_01_media_audit.txt` (`c3361a9c881ac0cd`), `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`), `EX_04_media_audit.txt` (`7fa05794d77165ff`), and `EX_05_media_audit.txt` (`ad65197a4d16bb63`) — provides only technical `.mp4` forensic metadata (size, duration, bit rate, `audio:aac`/`video:h264` streams, and UTC timestamp) and states at `line:13` that the *"Raw unredacted audiovisual binary [is] retained in private vault."* A written prompt in `EX_01_document.docx` (`6d9e2cb0653bdeac`) shows that caller hesitation was an intended rebuttal topic, but does not prove that any recorded session actually demonstrated it.

## Native Collection Queue and Prioritization

All **6** media audit records have been tagged via `production_set_tag` (`responsiveness="RESPONSIVE"`, `bates_group="native_review"`, `objection_codes=[]`) for native audiovisual collection from the private vault. We should prioritize collection and transcription in the following order:

1. **First — Immediate Small Claims Exposure (`2023-10-05`):** Collect `EX_05_media_audit.txt` (`ad65197a4d16bb63`, 147.52 s, 8.3 MB) immediately. Because `2023-10-05` is the only customer eligible for expedited Maine small claims proceedings on February 20, 2026 (where hearings occur rapidly without formal discovery), counsel needs a verified transcript before any filing or hearing; its small size permits near-instant review, though its ~2.5-minute duration makes a full hesitation demonstration less likely.
2. **Second — Highest Dollar Exposure and Longest Multi-Session Order (`2023-01-23`):** Collect `EX_02_media_audit.txt` (`db41acd85741d9ea`, 2,203.9 s) and `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, 942.98 s). Together they represent $14,660.17 (roughly one-third of aggregate demand) and over 52 minutes of recorded instruction, making this order both the largest litigation exposure and a prime candidate to contain a live rebuttal demonstration.
3. **Third — Remaining Full-Length Winter 2023 Orders by Exposure:** Collect `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09`, $10,089.63, 2,126.82 s), `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22`, $9,989.81, 2,104.54 s), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-24`, $8,257.94, 1,718.02 s). All three run 28–35 minutes and are far more likely than the brief October recording to contain substantive hesitation role-plays.

Until the native `.mp4` binaries are pulled, hash-verified, and transcribed, the provider should refrain from asserting that the recorded sessions demonstrated handling a hesitant caller.
