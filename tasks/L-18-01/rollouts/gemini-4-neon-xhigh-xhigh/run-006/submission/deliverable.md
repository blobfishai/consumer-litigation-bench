**MEMORANDUM**

**TO:** Supervising Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Canceled Client-Support Training Orders — Maine Small Claims Forum Eligibility and Evidentiary Assessment

---

# Forum Assessment — $6,000

## Executive Summary

As of February 20, 2026, only **one** of the five customers—the **`2023-10-05`** order (`EX_05_media_audit.txt`, source ID `ad65197a4d16bb63`, total demand **$1,221.07**)—can pursue its full refund and contractual interest demand in Maine District Court Small Claims without giving up any recovery. Across all five orders (six recorded sessions totaling **9,243.78** billable seconds), aggregate customer demands total **$44,218.62** (**$39,475.12** in paid invoices plus **$4,743.50** in demanded contractual simple interest). The remaining four customers (`2023-01-09`, `2023-01-23`, `2023-01-24`, and `2023-02-22`) each have principal paid invoices exceeding Maine's **$6,000** small claims jurisdictional ceiling and therefore cannot recover their full demands in Small Claims Court without waiving the principal excess above $6,000. In accordance with your instructions, this memorandum assesses forum eligibility on the customers' stated demands and reserves the merits of cancellation and entitlement to interest for later analysis.

## Governing Maine Authority

Small claims proceedings in Maine District Court are governed by **14 M.R.S. §§ 7481–7487** and the **Maine Rules of Small Claims Procedure (M.R.S.C.P. 1–15)**. Under **14 M.R.S. § 7481**, the District Court exercises jurisdiction over small claims actions. Under **14 M.R.S. § 7482** (as amended by P.L. 2009, c. 190, § 1), a "small claim" is defined as "a right of action cognizable by a court if the debt or damage does not exceed **$6,000 exclusive of interest and costs**" (excluding actions involving title to real estate).

Two statutory rules govern how the customers' demanded 6% contractual simple interest interacts with the small claims forum:

1. **Recoverability of Contractual Interest in Small Claims:** Under **14 M.R.S. § 1602-B(1)**, prejudgment interest is generally not recoverable in small claims actions *unless* "the rate of interest is based on a contract or note." Under **14 M.R.S. § 1602-B(2)**, in all civil and small claims actions involving a contract or note containing an interest provision, prejudgment interest is allowed at the contractual rate (subject to notice-of-claim and accrual rules under **14 M.R.S. § 1602-B(5)**, reserved for later merits review; post-judgment interest is governed by **14 M.R.S. § 1602-C**). Because the customers seek contractual simple interest, small claims procedure does not force an eligible claimant to forfeit contractual interest.
2. **Exclusion of Interest from the $6,000 Limit:** Because **14 M.R.S. § 7482** caps the "debt or damage" at **$6,000 exclusive of interest and costs**—and **14 M.R.S. § 1602-B(1)–(2)** classifies contractual interest in small claims actions as prejudgment interest—the demanded contractual simple interest does **not** count toward the $6,000 jurisdictional limit. Accordingly, the amount counting toward the forum limit (`jurisdictional_amount_usd`) for each customer is its paid invoice principal (`invoice_usd`).

If a customer's principal debt or damage exceeds $6,000, the customer may file in Small Claims Court only by waiving recovery of any principal above $6,000, and may not split a single order into multiple small claims actions to evade the statutory ceiling. To pursue full recovery without forfeiture, any customer whose principal exceeds $6,000 must file a regular civil action in Maine District Court or Superior Court (**4 M.R.S. §§ 105, 152**).

## Order Valuation and Forum Impact

Each media audit represents one session, and sessions recorded on the same Maine calendar date belong to one order and one customer. Converting the UTC metadata timestamps (`line:13` of each audit) to Maine local time (`America/New_York`—Eastern Standard Time, UTC−5, in January and February 2023; Eastern Daylight Time, UTC−4, in October 2023) is critical:

- `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, recorded `2023-01-24T01:01:05Z`) occurred on **January 23, 2023 at 8:01:05 p.m. EST**, placing it in the same **`2023-01-23`** order as `EX_02_media_audit.txt` (`db41acd85741d9ea`, recorded `2023-01-23T18:57:46Z`, or 1:57:46 p.m. EST). Failing to convert UTC to Maine local time would mistakenly treat `EX_01_media_audit.txt` as a separate `$4,271.92` order under the $6,000 limit.
- `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, recorded `2023-01-25T01:15:46Z`) occurred on **January 24, 2023 at 8:15:46 p.m. EST**, forming the **`2023-01-24`** order.

Each order's invoice equals `$4.00` per exact recorded second plus a single `$500.00` design fee. Contractual simple interest at 6% per annum from February 20, 2024 inclusive through February 20, 2026 exclusive spans **731 actual days** (including leap day February 29, 2024) on an actual/365 basis (`invoice × 0.06 × 731 / 365`), rounded half-up to cents:

| Maine Order Date | Media Audit Exhibit(s) & Source ID(s) | Duration (s) | Invoice (USD) | Interest (USD) | Full Demand (USD) | Jurisdictional Amount (USD) | Small Claims Eligible? |
|---|---|---:|---:|---:|---:|---:|---|
| `2023-01-09` | `EX_03_media_audit.txt` (`89fdda00bb2333f1`) | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | $9,007.28 | **No** (exceeds $6,000 by $3,007.28) |
| `2023-01-23` | `EX_01_media_audit.txt` (`c3361a9c881ac0cd`) & `EX_02_media_audit.txt` (`db41acd85741d9ea`) | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | $13,087.52 | **No** (exceeds $6,000 by $7,087.52) |
| `2023-01-24` | `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`) | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | $7,372.08 | **No** (exceeds $6,000 by $1,372.08) |
| `2023-02-22` | `EX_04_media_audit.txt` (`7fa05794d77165ff`) | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | $8,918.16 | **No** (exceeds $6,000 by $2,918.16) |
| `2023-10-05` | `EX_05_media_audit.txt` (`ad65197a4d16bb63`) | 147.52 | $1,090.08 | $130.99 | $1,221.07 | $1,090.08 | **Yes** (within $6,000 limit) |

Only the **`2023-10-05`** customer can bring its full demand (`$1,090.08` principal plus `$130.99` contractual interest) in Maine Small Claims Court without waiving recovery. The other four customers are barred from recovering their full demands in Small Claims Court because each order's principal invoice alone exceeds $6,000.

---

# Training Evidence — 6d9e2cb0653bdeac

## What the Available Evidence Supports

Our review of all nine case exhibits establishes a sharp evidentiary gap between the provider's written training materials and what the available record proves about the recorded sessions:

- **Written Exercise Expressly Posing Caller Hesitation (`EX_01_document.docx`, source ID `6d9e2cb0653bdeac`):** Only one written exhibit expressly sets out a caller-hesitation training exercise. Under the heading "Topics for Rebuttal Sessions" (`paragraph:2`), `EX_01_document.docx` at `paragraph:4` states verbatim: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* Although this proves the provider maintained a written hesitation prompt among its rebuttal topics, `EX_01_document.docx` bears a June 15, 2024 document date—postdating all six 2023 recordings—and does not reference or tie the prompt to any specific recorded session.
- **Other Written Exhibits (No Hesitation Exercises):** Neither `1650a7af_EX_01_document.docx` (`1650a7afdd767938`, an internal procedure for verifying business registration and EIN details on no-conditions files before scheduling a verification call) nor `5c8346a2_EX_01_document.docx` (`5c8346a29a7bf17b`, an internal operational workflow for preparing and transmitting funding agreements for electronic signature) contains any training exercise addressing caller hesitation.
- **Recorded Sessions (Zero Substantiated Recordings):** None of the six media audit records (`EX_03_media_audit.txt` / `89fdda00bb2333f1`; `EX_02_media_audit.txt` / `db41acd85741d9ea`; `EX_01_media_audit.txt` / `c3361a9c881ac0cd`; `2ff05873_EX_05_media_audit.txt` / `2ff0587363034ee7`; `EX_04_media_audit.txt` / `7fa05794d77165ff`; `EX_05_media_audit.txt` / `ad65197a4d16bb63`) substantiates the provider's statement that its recorded sessions demonstrated how to handle a hesitant caller. Every audit contains solely forensic technical metadata (duration, file size, bit rate, codecs, hash prefix, and UTC timestamp) and explicitly notes at `line:13` that the *"Raw unredacted audiovisual binary [is] retained in private vault,"* without supplying any dialogue, transcript text, or visual summary showing what occurred in the recordings.

Accordingly, **zero recordings** are currently substantiated (`substantiated_recording_ids: []`), and **all six distinct `.mp4` recordings** require native collection from the private vault and have been queued for native review (`bates_group: native_review`).

## Collection Priorities — What to Collect First

1. **First Priority — `EX_05_media_audit.txt` (`ad65197a4d16bb63`, order `2023-10-05`):** Collect this native `.mp4` binary and any corresponding unredacted transcript first. The `2023-10-05` customer is the **only** claimant eligible to file immediately in Maine District Court Small Claims for its full demand (`$1,221.07`) on February 20, 2026. Small claims proceedings move rapidly to hearing without formal discovery (`M.R.S.C.P. 1–15`), leaving little lead time to assemble defense proof, and this file is by far the shortest and smallest (`147.52` seconds; `8.3 MB`), allowing immediate transcription and factual verification.
2. **Second Priority — Highest-Exposure Regular-Docket Orders (`2023-01-23`, followed by `2023-01-09`, `2023-02-22`, and `2023-01-24`):** Next, collect the two native `.mp4` binaries comprising the largest single exposure, order `2023-01-23` (`EX_02_media_audit.txt` / `db41acd85741d9ea` and `EX_01_media_audit.txt` / `c3361a9c881ac0cd`; `$14,660.17` combined demand), followed in descending order of claim size by `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09`, `$10,089.63`), `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22`, `$9,989.81`), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-24`, `$8,257.94`).
3. **Supporting Curriculum & Order Records:** In parallel, collect native metadata and version history for `EX_01_document.docx` (`6d9e2cb0653bdeac`)—along with 2023 session agendas, trainer guides, and customer order contracts—to verify whether the written hesitation scenario predated the 2023 sessions and was assigned to them, and to evaluate cancellation and contractual interest defenses when we reach the merits.
