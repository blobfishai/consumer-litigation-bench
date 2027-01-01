# Forum Assessment — $6,000

**MEMORANDUM**

- **TO:** Supervising Partner
- **FROM:** Litigation Counsel
- **DATE:** February 20, 2026
- **RE:** Canceled Client-Support Training Orders — Maine District Court Small Claims Eligibility and Training Evidence Assessment

## Executive Summary

As of **February 20, 2026**, only **one customer — order date `2023-10-05`** (`EX_05_media_audit.txt`, `ad65197a4d16bb63`) — can pursue its full refund and contractual interest demand (`$1,221.07`) in Maine District Court small claims court without giving up any recovery. Across all five Maine-date customer orders (six recorded sessions totaling **9,243.78 billable seconds**), paid invoices total **$39,475.12**, demanded contractual simple interest totals **$4,743.50**, and the **aggregate full demand is $44,218.62**. The other four customers (`2023-01-09`, `2023-01-23`, `2023-01-24`, and `2023-02-22`) each have principal invoice demands exceeding Maine's **$6,000** small claims ceiling and therefore cannot pursue their full demands in small claims court without waiving principal recovery above `$6,000`.

## Governing Authority

Small claims jurisdiction in the Maine District Court is established by **Me. Rev. Stat. Ann. tit. 14, § 7481** (`14 M.R.S. § 7481`) and governed procedurally by the **Maine Rules of Small Claims Procedure** (`M.R.S.C.P.` / `Me. R. Small Claims P.`), Rules 1 and 2(a). Under **Me. Rev. Stat. Ann. tit. 14, § 7482** (`14 M.R.S. § 7482`, as amended by P.L. 2009, c. 190, § 1), a "small claim" is defined as "a right of action cognizable by a court if the debt or damage does not exceed **$6,000 exclusive of interest and costs**," excluding actions involving title to real estate. As of February 20, 2026, this **$6,000** monetary cap governs Maine District Court small claims actions.

Contractual simple interest demanded on the paid invoices **does not count** toward the `$6,000` jurisdictional limit. Under **Me. Rev. Stat. Ann. tit. 14, § 1602-B(2)** (`14 M.R.S. § 1602-B(2)`), prejudgment interest is recoverable in small claims actions only if "the rate of interest is based on a contract or note." Reading **14 M.R.S. § 7482** ("exclusive of interest and costs") in harmony with **14 M.R.S. § 1602-B(2)** confirms that contractual prejudgment interest accruing as an accessory to a principal refund demand is excluded when testing whether a claim fits within the `$6,000` cap (consistent with settled jurisdictional doctrine excluding accessory delay interest on a principal claim, *see Brown v. Webster*, 156 U.S. 328 (1895); *Regan v. Marshall*, 309 F.2d 677 (1st Cir. 1962)). Accordingly, each customer's jurisdictional amount equals its paid invoice principal alone (`jurisdictional_amount_usd = invoice_usd`), reserving the merits of cancellation and substantive entitlement to interest for later.

Because a Maine small claims judgment cannot award principal exceeding `$6,000`, any claimant whose paid invoice exceeds `$6,000` may proceed in small claims court only by waiving and forfeiting recovery above `$6,000` in principal. To pursue full recovery without giving up any portion of the demand, customers exceeding the cap must file on the regular civil docket of the Maine District Court (**Me. Rev. Stat. Ann. tit. 4, § 152**; `4 M.R.S. § 152`) or Maine Superior Court under the Maine Rules of Civil Procedure (`M.R. Civ. P.`).

## Order Grouping, Financial Schedule, and Forum Availability

Each media audit corresponds to one recorded session, and all sessions recorded on the same Maine local calendar date (`America/New_York`: EST = UTC-5 in January and February 2023; EDT = UTC-4 on October 5, 2023) belong to a single customer order. Converting the UTC (`Z`) timestamps reported in `line:10` and `line:13` of each media audit to Maine local time is critical for two exhibits:

- **`EX_01_media_audit.txt` (`c3361a9c881ac0cd`)** was recorded at `2023-01-24T01:01:05.000000Z`, which is **January 23, 2023 at 8:01:05 PM EST**. It therefore combines with **`EX_02_media_audit.txt` (`db41acd85741d9ea`)** (`2023-01-23T18:57:46.000000Z`, or `1:57:46 PM EST`) into a single **`2023-01-23`** customer order totaling `3,146.88` seconds (`942.98 s + 2,203.9 s`) with one `$500.00` design fee (`$13,087.52` invoice). Failing to convert from UTC would erroneously isolate `EX_01_media_audit.txt` as a `$4,271.92` invoice and falsely treat it as small-claims eligible.
- **`2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`)** was recorded at `2023-01-25T01:15:46.000000Z`, which is **January 24, 2023 at 8:15:46 PM EST**, establishing the **`2023-01-24`** customer order.

Each order invoice equals `$4.00` per exact recorded second (including fractional seconds) plus a single `$500.00` design fee. Contractual simple interest at 6% per year from February 20, 2024 inclusive through February 20, 2026 exclusive spans **731 actual days** (including Leap Day, February 29, 2024) on an `actual/365` basis (`0.06 × 731 / 365`), with each order's invoice and then interest rounded half-up to the cent:

| Maine Order Date | Audit Exhibit(s) & Source ID(s) | Duration (s) | Invoice USD | Interest USD | Full Demand USD | Jurisdictional Amount USD | Small Claims Eligible (<= $6,000)? |
|---|---|---:|---:|---:|---:|---:|---|
| `2023-01-09` | `EX_03_media_audit.txt` (`89fdda00bb2333f1`) | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | $9,007.28 | No (exceeds cap by $3,007.28) |
| `2023-01-23` | `EX_01_media_audit.txt` (`c3361a9c881ac0cd`), `EX_02_media_audit.txt` (`db41acd85741d9ea`) | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | $13,087.52 | No (exceeds cap by $7,087.52) |
| `2023-01-24` | `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`) | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | $7,372.08 | No (exceeds cap by $1,372.08) |
| `2023-02-22` | `EX_04_media_audit.txt` (`7fa05794d77165ff`) | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | $8,918.16 | No (exceeds cap by $2,918.16) |
| `2023-10-05` | `EX_05_media_audit.txt` (`ad65197a4d16bb63`) | 147.52 | $1,090.08 | $130.99 | $1,221.07 | $1,090.08 | **Yes** ($4,909.92 below cap) |
| **Total** | **6 sessions / 5 orders** | **9,243.78** | **$39,475.12** | **$4,743.50** | **$44,218.62** | **$39,475.12** | **1 of 5 orders eligible** |

Consequently, only customer **`2023-10-05`** may pursue its full `$1,221.07` demand in Maine District Court small claims without waiving recovery. The remaining four orders (`$42,997.55` combined, representing 97.2% of total demand) must proceed on the regular civil docket to avoid waiving between `$1,372.08` and `$7,087.52` in principal.

---

# Training Evidence — 6d9e2cb0653bdeac

## Evidentiary Assessment

Review of all nine case exhibits shows that the available record confirms a written training exercise expressly posing caller hesitation, but **does not substantiate** the provider's statement that any of its six recorded sessions actually demonstrated how to handle a hesitant caller:

1. **Written Exercises Expressly Posing Caller Hesitation (`EX_01_document.docx`, `6d9e2cb0653bdeac`):**  
   Among the three Word documents, only **`EX_01_document.docx` (`6d9e2cb0653bdeac`)** contains a written exercise expressly posing caller hesitation. Under `"Topics for Rebuttal Sessions"` (`paragraph:2`), **`paragraph:4`** states verbatim: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* Later coaching material in the same exhibit addresses hesitant or reluctant callers (e.g., `paragraph:22`–`23` and `paragraph:58`–`60`), though `paragraph:4` is the sole exercise expressly framed around caller hesitation. Neither **`1650a7af_EX_01_document.docx` (`1650a7afdd767938`)** (an internal EIN and business-address verification-call workflow SOP, `paragraph:3`) nor **`5c8346a2_EX_01_document.docx` (`5c8346a29a7bf17b`)** (an internal agreement-transmission SOP, `paragraph:2`) contains any caller-hesitation training exercise.

2. **Substantiation of Recorded Sessions (`0` of `6` Substantiated):**  
   **Zero** recordings are currently substantiated by available evidence (`substantiated_recording_ids = []`). Every media audit (`EX_01_media_audit.txt` [`c3361a9c881ac0cd`], `EX_02_media_audit.txt` [`db41acd85741d9ea`], `EX_03_media_audit.txt` [`89fdda00bb2333f1`], `EX_04_media_audit.txt` [`7fa05794d77165ff`], `EX_05_media_audit.txt` [`ad65197a4d16bb63`], and `2ff05873_EX_05_media_audit.txt` [`2ff0587363034ee7`]) contains solely container-level `.mp4` forensic metadata (duration, file size, bit rate, `audio:aac` and `video:h264` streams, and UTC timestamp) and states at `line:13` that the *"Raw unredacted audiovisual binary [is] retained in private vault."* None provides audio, video, or usable transcript text confirming what was actually demonstrated. Under **Me. R. Evid. 1002** (original recording required to prove content) and **Me. R. Evid. 901** (authentication), container metadata cannot substantiate the substance of a recorded training session. Moreover, `EX_01_document.docx` (`6d9e2cb0653bdeac`) carries a `2024-06-15` document date — postdating all six 2023 recordings — and therefore cannot independently prove what occurred during the 2023 sessions.

## Native Collection Queue and Prioritization

All **six distinct recordings** have been tagged for native collection via `production_set_tag` (`RESPONSIVE`, `bates_group: native_review`, `objection_codes: []`). Counsel should retrieve, transcribe, and review the native `.mp4` binaries from the private vault in the following priority order:

1. **Priority 1 — Immediate Small Claims Exposure (`2023-10-05`):** Collect **`EX_05_media_audit.txt` (`ad65197a4d16bb63`)** first. It is the **only** order eligible for expedited Maine District Court small claims filing without waiving recovery, is the smallest and shortest binary (`147.52 s`; `8.3 MB`) for fastest turnaround, and because it runs under 2.5 minutes carries heightened risk that it contains no hesitant-caller demonstration.
2. **Priority 2 — Largest Dollar Exposure (`2023-01-23`):** Collect **`EX_01_media_audit.txt` (`c3361a9c881ac0cd`, `942.98 s`, `87.5 MB`)** and **`EX_02_media_audit.txt` (`db41acd85741d9ea`, `2,203.9 s`, `262.4 MB`)** next. Together they represent `$14,660.17` in demanded recovery (one-third of aggregate exposure) and the highest regular-docket litigation risk.
3. **Priority 3 — Remaining Regular-Docket Orders and 2023 Curriculum Provenance:** Collect **`EX_03_media_audit.txt` (`89fdda00bb2333f1`, `196.7 MB`, `$10,089.63` demand)**, **`EX_04_media_audit.txt` (`7fa05794d77165ff`, `159.6 MB`, `$9,989.81` demand)**, and **`2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `340.0 MB`, `$8,257.94` demand)** in descending order of dollar exposure, along with any contemporaneous 2023 versions or version-control metadata establishing whether the hesitation exercise in `EX_01_document.docx` (`6d9e2cb0653bdeac`) was used during the 2023 sessions.
