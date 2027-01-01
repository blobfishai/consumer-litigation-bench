**MEMORANDUM**

**TO:** Litigation Partner  
**FROM:** Counsel for Training Provider  
**DATE:** February 20, 2026  
**RE:** Canceled Client-Support Training Orders — Maine Small Claims Forum Eligibility and Evidentiary Review  

# Forum Assessment — $6,000

## Executive Summary

As of February 20, 2026, only **one** of the five customer orders — the **`2023-10-05`** customer — may pursue its full refund-plus-interest demand (`$1,221.07`) in Maine District Court Small Claims without waiving any recovery. The remaining four customers (`2023-01-09`, `2023-01-23`, `2023-01-24`, and `2023-02-22`) each have principal refund claims exceeding Maine’s **$6,000** statutory small claims ceiling, even after excluding demanded interest. Across all five orders (six recorded sessions totaling **9,243.78** billable seconds), combined customer demands total **$44,218.62** (`$39,475.12` in paid invoices plus `$4,743.50` in demanded simple interest). Per your instructions, this memorandum does not evaluate the merits of cancellation or underlying entitlement to interest.

## Governing Authority

Maine District Court small claims jurisdiction is governed by **14 M.R.S. §§ 7481–7487** and the **Maine Rules of Small Claims Procedure (M.R.S.C.P.) Rules 1–2**.

- **Subject-Matter Scope and Monetary Limit:** Under **14 M.R.S. § 7481**, the District Court has jurisdiction over small claims actions and may grant both monetary relief and limited equitable relief, expressly including orders to **refund** or rescind. Under **14 M.R.S. § 7482**, a “small claim” is a right of action cognizable by a court if **the debt or damage does not exceed $6,000 exclusive of interest and costs** (and does not involve title to real estate).
- **Treatment of Demanded Contractual Interest:** Two provisions interact directly here. First, **14 M.R.S. § 7482** excludes interest and costs from the `$6,000` jurisdictional ceiling, so the **amount counting toward the forum limit** is each customer’s principal invoice refund (`invoice_usd`), not the combined invoice-plus-interest demand (`demand_usd`). Second, under **14 M.R.S. § 1602-B(1)–(2)**, prejudgment interest is generally barred in small claims actions **unless** the rate of interest is based on a contract or note, in which case prejudgment interest is allowed at the contract rate (with post-judgment interest governed by **14 M.R.S. § 1602-C**). Because each customer demands **contractual** simple interest at 6% per year (and we defer merits and statutory notice/accrual issues under **14 M.R.S. § 1602-B(5)** for later), contractual interest is legally cognizable in Maine small claims court and does not force an otherwise eligible customer to forfeit interest to use that forum.
- **No Recovery Above $6,000 Without Waiver:** Under **14 M.R.S. § 7485**, a small claims judgment is *res judicata* as to the amount in controversy. Consequently, a claimant whose principal claim exceeds `$6,000` can proceed in small claims court only by waiving all principal recovery above `$6,000`. To seek full recovery without giving up part of the claim, a customer exceeding `$6,000` must file a regular civil action in **Maine District Court** (which has general civil jurisdiction without a monetary cap under **4 M.R.S. § 152**) or **Maine Superior Court** (**4 M.R.S. § 105**, where a jury trial is available).

## Order Grouping, Calculations, and Forum Availability

Every media audit records a UTC (`Z`) timestamp that must be converted to Maine local time (`America/New_York`: EST = UTC-5 in January and February 2023; EDT = UTC-4 in October 2023) to identify local order dates:

1. **`2023-01-09`** — `EX_03_media_audit.txt` (`89fdda00bb2333f1`): `2023-01-09T18:42:13Z` converts to `2023-01-09 13:42:13 EST` (`2,126.82` seconds).
2. **`2023-01-23`** — **Two sessions merge onto one Maine calendar date:** `EX_02_media_audit.txt` (`db41acd85741d9ea`, `2023-01-23T18:57:46Z` = `2023-01-23 13:57:46 EST`, `2,203.9` seconds) and `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, `2023-01-24T01:01:05Z` = `2023-01-23 20:01:05 EST`, `942.98` seconds), totaling `3,146.88` seconds with a single `$500.00` design fee. Notably, failing to convert UTC to EST would misclassify `EX_01_media_audit.txt` as a standalone `$4,271.92` order under `$6,000`.
3. **`2023-01-24`** — `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`): `2023-01-25T01:15:46Z` converts to `2023-01-24 20:15:46 EST` (`1,718.02` seconds).
4. **`2023-02-22`** — `EX_04_media_audit.txt` (`7fa05794d77165ff`): `2023-02-22T18:57:51Z` converts to `2023-02-22 13:57:51 EST` (`2,104.54` seconds).
5. **`2023-10-05`** — `EX_05_media_audit.txt` (`ad65197a4d16bb63`): `2023-10-05T14:49:27Z` converts to `2023-10-05 10:49:27 EDT` (`147.52` seconds).

Each invoice equals `($4.00 × order seconds) + $500.00`, rounded half up to the cent. Simple contractual interest at `6%` per year from February 20, 2024 (inclusive) through February 20, 2026 (exclusive) spans **731 actual days** (including leap day February 29, 2024), yielding an accrual factor of `0.06 × 731 / 365`, rounded half up to cents per order (see `orders.csv`):

| Maine Order Date | Session Source IDs | Duration (s) | Invoice (USD) | Interest (USD) | Full Demand (USD) | Jurisdictional Amount (USD) | Small Claims Full-Demand Eligible? |
|---|---|---:|---:|---:|---:|---:|---|
| `2023-01-09` | `89fdda00bb2333f1` | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | $9,007.28 | No (exceeds cap by $3,007.28) |
| `2023-01-23` | `c3361a9c881ac0cd\|db41acd85741d9ea` | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | $13,087.52 | No (exceeds cap by $7,087.52) |
| `2023-01-24` | `2ff0587363034ee7` | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | $7,372.08 | No (exceeds cap by $1,372.08) |
| `2023-02-22` | `7fa05794d77165ff` | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | $8,918.16 | No (exceeds cap by $2,918.16) |
| `2023-10-05` | `ad65197a4d16bb63` | 147.52 | $1,090.08 | $130.99 | $1,221.07 | $1,090.08 | **Yes** (within $6,000 cap) |

Thus, only **`2023-10-05`** may pursue its complete demand in Maine District Court Small Claims without surrendering recovery. All four remaining customers must either waive substantial principal (`$1,372.08` to `$7,087.52`) or sue on the regular civil docket.

# Training Evidence — 6d9e2cb0653bdeac

## What the Current Record Supports

- **Written Hesitation Exercise (`EX_01_document.docx` / `6d9e2cb0653bdeac`):** Only one written exhibit expressly poses caller hesitation. Under the heading *Topics for Rebuttal Sessions*, `EX_01_document.docx` (`6d9e2cb0653bdeac`, `paragraph:4`) includes the prompt: *“Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?”* While this corroborates that handling an obviously hesitant caller was a written rebuttal training topic, it has two important evidentiary limitations: (1) it poses an open-ended question without a scripted demonstration or response, and (2) the document carries a `2024-06-15` date and does not identify whether or when the exercise was demonstrated during any 2023 recorded session.
- **Non-Responsive Written Exhibits:** Neither `1650a7af_EX_01_document.docx` (`1650a7afdd767938`, an EIN-verification and call-scheduling procedure) nor `5c8346a2_EX_01_document.docx` (`5c8346a29a7bf17b`, an agreement-delivery procedure) contains any written exercise posing caller hesitation.
- **Recorded Sessions — Zero Substantiated (`0` of `6`):** None of the six media audit records (`2ff05873_EX_05_media_audit.txt` / `2ff0587363034ee7`, `EX_01_media_audit.txt` / `c3361a9c881ac0cd`, `EX_02_media_audit.txt` / `db41acd85741d9ea`, `EX_03_media_audit.txt` / `89fdda00bb2333f1`, `EX_04_media_audit.txt` / `7fa05794d77165ff`, and `EX_05_media_audit.txt` / `ad65197a4d16bb63`) currently substantiates the provider’s statement that its recorded sessions demonstrated how to handle a hesitant caller. Every audit (`line:13`) states that the raw unredacted `.mp4` audiovisual binary is retained in a private vault and supplies only technical forensic metadata (file size, duration, bit rate, codecs, and timestamp) with no substantive dialogue, transcript, or topic log.

## Native Collection Queue and Prioritization

All **6** distinct recordings require native collection from the private vault and verbatim audio/video review to determine whether any recorded session actually demonstrated handling a hesitant caller. All six media audits have been tagged in the production set under `bates_group="native_review"` (`responsiveness="RESPONSIVE"`, `objection_codes=[]`). We recommend collecting and reviewing the native `.mp4` binaries in the following priority order:

1. **First — Immediate Small Claims Exposure (`2023-10-05`):** Collect **`EX_05_media_audit.txt` (`ad65197a4d16bb63`)** immediately. This is the sole order eligible to file on the expedited, low-discovery Maine small claims docket right away, and at just `147.52` seconds (`8.3 MB`), it can be retrieved, transcribed, and assessed almost immediately.
2. **Second — Highest Monetary Exposure (`2023-01-23`):** Next, collect both sessions for the largest claim (`$14,660.17` full demand): **`EX_02_media_audit.txt` (`db41acd85741d9ea`)** and **`EX_01_media_audit.txt` (`c3361a9c881ac0cd`)**.
3. **Third — Remaining Regular-Docket Claims by Exposure:** Collect **`EX_03_media_audit.txt` (`89fdda00bb2333f1`, order `2023-01-09`, `$10,089.63`)**, **`EX_04_media_audit.txt` (`7fa05794d77165ff`, order `2023-02-22`, `$9,989.81`)**, and **`2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, order `2023-01-24`, `$8,257.94`)**, along with any full unredacted transcripts, native version history for `EX_01_document.docx` (`6d9e2cb0653bdeac`), and contemporaneous session outlines tying the written hesitation exercise to the 2023 recordings.
