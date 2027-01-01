**MEMORANDUM**

**TO:** Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Canceled Client-Support Training Orders — Maine District Court Small Claims Eligibility and Evidentiary Review of Hesitation-Handling Demonstrations

# Forum Assessment — $6,000

## Governing Authority

Under Maine's Small Claims Act, **14 M.R.S. § 7481**, small claims proceedings are heard in the Maine District Court as a simple, speedy, and informal alternative to regular civil litigation, governed by the **Maine Rules of Small Claims Procedure (M.R.S.C.P. Rules 1–2)**. As of February 20, 2026, **14 M.R.S. § 7482** (as amended by P.L. 2009, c. 209, § 1) defines a "small claim" as a right of action cognizable by a court if the debt or damage does not exceed **$6,000, exclusive of interest and costs**, and does not involve title to real estate.

Two Maine statutory rules govern how each customer's refund and contractual-interest demand interacts with small claims jurisdiction:

1. **Exclusion of Interest and Costs from the $6,000 Ceiling (`14 M.R.S. § 7482`)**: Because § 7482 calculates the jurisdictional limit "exclusive of interest and costs," only the principal refund sought—here, each customer's paid invoice—counts toward the $6,000 cap (`jurisdictional_amount_usd`). Demanded contractual simple interest, statutory post-judgment interest (**14 M.R.S. § 1602-C**), and recoverable court costs (**14 M.R.S. § 7487**; **M.R.S.C.P. Rule 9**) do not count against the $6,000 threshold.
2. **Recoverability of Contractual Prejudgment Interest in Small Claims (`14 M.R.S. § 1602-B(1)`)**: Under **14 M.R.S. § 1602-B(1)**, prejudgment interest is not recoverable in small claims actions *unless* the rate of interest is based on a contract or note. Because each customer here seeks *contractual* simple interest at 6% per year (leaving entitlement on the merits and cancellation defenses for later analysis), a customer whose principal invoice is $6,000 or less can pursue its entire paid invoice *plus* contractual prejudgment interest in Maine small claims court without forfeiting any recovery. Conversely, any customer whose principal invoice exceeds $6,000 cannot pursue its full demand in small claims without waiving the principal amount above $6,000 (see **14 M.R.S. §§ 7482, 7485**); to seek full recovery without giving up any portion of its claim, that customer must file a regular civil action in Maine District Court (**4 M.R.S. § 152(2)**) or Superior Court (**4 M.R.S. § 105**).

## Order Grouping, Calculations, and Forum Availability

Converting each recording's UTC timestamp (`line:13` of each audit file) to Maine local time (`America/New_York` — EST/UTC−5 in January–February 2023 and EDT/UTC−4 in October 2023) groups the six recorded sessions into **five distinct customer orders**:

- **`2023-01-23` (two sessions consolidated)**: `EX_02_media_audit.txt` (`db41acd85741d9ea`, `2023-01-23T18:57:46.000000Z` = `2023-01-23 13:57:46 EST`, `2,203.9` s) and `EX_01_media_audit.txt` (`c3361a9c881ac0cd`, `2023-01-24T01:01:05.000000Z` = `2023-01-23 20:01:05 EST`, `942.98` s) both occurred on January 23, 2023 in Maine and therefore form one customer order totaling `3,146.88` seconds with a single `$500.00` design fee.
- **`2023-01-24` (local-date shift from UTC)**: `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-25T01:15:46.000000Z` = `2023-01-24 20:15:46 EST`, `1,718.02` s) falls on January 24, 2023 in Maine.
- **Unshifted single-session orders**: `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09 13:42:13 EST`, `2,126.82` s), `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22 13:57:51 EST`, `2,104.54` s), and `EX_05_media_audit.txt` (`ad65197a4d16bb63`, `2023-10-05 10:49:27 EDT`, `147.52` s).

Each customer's paid invoice equals `$4.00` per recorded second (including fractions) plus one `$500.00` design fee. Contractual simple interest at 6% per annum from February 20, 2024 (inclusive) through February 20, 2026 (exclusive) includes the 2024 leap day (February 29, 2024), totaling **731 actual days** (`731/365` on an actual/365 basis), with invoice and then interest rounded half-up to the cent.

| Maine Order Date | Audit Exhibit(s) and Source ID(s) | Recorded Seconds | Paid Invoice | Contractual Interest | Full Demand | Jurisdictional Amount | Small Claims Eligible ($6,000 Cap) |
|---|---|---:|---:|---:|---:|---:|---|
| `2023-01-09` | `EX_03_media_audit.txt` (`89fdda00bb2333f1`) | 2,126.82 | $9,007.28 | $1,082.35 | $10,089.63 | $9,007.28 | **No** (exceeds cap by $3,007.28) |
| `2023-01-23` | `EX_02_media_audit.txt` (`db41acd85741d9ea`), `EX_01_media_audit.txt` (`c3361a9c881ac0cd`) | 3,146.88 | $13,087.52 | $1,572.65 | $14,660.17 | $13,087.52 | **No** (exceeds cap by $7,087.52) |
| `2023-01-24` | `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`) | 1,718.02 | $7,372.08 | $885.86 | $8,257.94 | $7,372.08 | **No** (exceeds cap by $1,372.08) |
| `2023-02-22` | `EX_04_media_audit.txt` (`7fa05794d77165ff`) | 2,104.54 | $8,918.16 | $1,071.65 | $9,989.81 | $8,918.16 | **No** (exceeds cap by $2,918.16) |
| `2023-10-05` | `EX_05_media_audit.txt` (`ad65197a4d16bb63`) | 147.52 | $1,090.08 | $130.99 | $1,221.07 | $1,090.08 | **Yes** (within cap by $4,909.92) |

Across all five customers, billable recorded time totals **9,243.78 seconds**, combined paid invoices total **$39,475.12**, combined demanded contractual interest totals **$4,743.50**, and aggregate full demand across all forums is **$44,218.62**.

**Conclusion on Forum Availability**: Only customer **`2023-10-05`** (`$1,090.08` principal; `$1,221.07` full demand) can pursue its entire demand in Maine District Court small claims as of February 20, 2026 without giving up any recovery. The UTC-to-Maine calendar conversion directly alters forum exposure: treating `EX_01_media_audit.txt` (`942.98` s) on its UTC date (`2023-01-24`) would have yielded a `$4,271.92` invoice below $6,000, whereas proper local-date grouping combines it with `EX_02_media_audit.txt` on `2023-01-23` (`$13,087.52` principal) and shifts `2ff05873_EX_05_media_audit.txt` to `2023-01-24` (`$7,372.08` principal), placing all four winter 2023 orders above the $6,000 statutory cap.

# Training Evidence — 6d9e2cb0653bdeac

## Evidentiary Assessment

1. **Written Hesitation Exercise (`EX_01_document.docx` / `6d9e2cb0653bdeac`)**: Only one exhibit expressly poses a caller-hesitation training exercise. Under "Topics for Rebuttal Sessions," `EX_01_document.docx` (`6d9e2cb0653bdeac`, `paragraph:4`) states: *"Hesitation: MINI VC scenario. The CS will conduct a mini VC and the client will answer with obvious hesitation. How are you going to address it?"* The other two Word exhibits do not contain hesitation exercises: `1650a7af_EX_01_document.docx` (`1650a7afdd767938`, `paragraph:13`) is an internal procedure for handling no-condition files missing an EIN document, and `5c8346a2_EX_01_document.docx` (`5c8346a29a7bf17b`, `paragraph:18`) is an electronic agreement-transmission and document-validation procedure unrelated to caller-hesitation training.
2. **Recorded Sessions — Zero Substantiated (0 of 6)**: None of the six media audit records (`EX_03_media_audit.txt` / `89fdda00bb2333f1`; `EX_02_media_audit.txt` / `db41acd85741d9ea`; `EX_01_media_audit.txt` / `c3361a9c881ac0cd`; `2ff05873_EX_05_media_audit.txt` / `2ff0587363034ee7`; `EX_04_media_audit.txt` / `7fa05794d77165ff`; `EX_05_media_audit.txt` / `ad65197a4d16bb63`) substantiate the provider's assertion that its recorded sessions demonstrated how to handle a hesitant caller. Each audit contains only technical forensic metadata (`.mp4` format, file size, bit rate, `audio:aac` and `video:h264` streams, duration, and UTC timestamp) and states on `line:13` that the raw unredacted audiovisual binary is retained in a private vault, with the excerpt ending before any substantive transcript text appears. Moreover, `EX_01_document.docx` (`6d9e2cb0653bdeac`) is dated June 15, 2024—months after all six 2023 recordings—and shows only that a written rebuttal prompt existed, not what occurred during any recorded session. Under **M.R. Evid. 1002** (original recording required to prove content) and **M.R. Evid. 901** (authentication), forensic metadata summaries cannot prove spoken content.

## Native Collection Priorities

All **six** distinct recordings have been queued via `production_set_tag` (`RESPONSIVE`, `bates_group="native_review"`, `objection_codes=[]`) for native `.mp4` collection and verbatim time-coded transcription from the private vault. Collection should be sequenced as follows:

1. **First Priority — `EX_05_media_audit.txt` (`ad65197a4d16bb63`, customer `2023-10-05`)**: Collect and review this `.mp4` immediately. It is the sole order eligible for fast-track Maine small claims litigation (where hearings proceed quickly with limited formal discovery), and at `147.52` seconds (`8.3` MB) it is the fastest file to collect and verify—while its short runtime creates substantial evidentiary risk that no hesitation demonstration occurred.
2. **Second Priority — `EX_02_media_audit.txt` (`db41acd85741d9ea`) and `EX_01_media_audit.txt` (`c3361a9c881ac0cd`) (customer `2023-01-23`)**: Collect both recordings next to address the single largest exposure (`$14,660.17`, representing 33.2% of aggregate demand).
3. **Third Priority — Remaining Regular-Civil Orders**: Collect `EX_03_media_audit.txt` (`89fdda00bb2333f1`, `2023-01-09`, `$10,089.63`), `EX_04_media_audit.txt` (`7fa05794d77165ff`, `2023-02-22`, `$9,989.81`), and `2ff05873_EX_05_media_audit.txt` (`2ff0587363034ee7`, `2023-01-24`, `$8,257.94`).
4. **Corroborating Curriculum Records**: Obtain native document metadata and revision history for `EX_01_document.docx` (`6d9e2cb0653bdeac`), plus any 2023 training agendas or session logs, to verify whether the written hesitation exercise existed and was used during the 2023 sessions.
