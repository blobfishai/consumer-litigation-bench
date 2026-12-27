# Analysis

**MEMORANDUM**

**TO:** Supervising Litigation Partner  
**FROM:** Senior Litigation & Regulatory Counsel  
**DATE:** June 30, 2024  
**CLIENT:** Meridian Capital Advisory (Outside Defense and Regulatory Compliance Counsel)  
**MATTER:** L-30-01 — Sales-Call Transcript Timing, Speaker-Segment, and Compliance-Supervision Evidentiary Audit  
**GOVERNING STANDARDS:** FTC Act § 5 (15 U.S.C. § 45); Telemarketing Sales Rule ("TSR") (16 C.F.R. Part 310); Credit Repair Organizations Act ("CROA") (15 U.S.C. § 1679 et seq.); Fed. R. Evid. 106, 702, 803(6), 901; Fed. R. Civ. P. 23

---

## I. Executive Conclusion and `overall_status` Determination

On the closed-book evidentiary record as of June 30, 2024—consisting exclusively of two structured CSV extracts, `EX_01_structured.csv` (360 transcript-segment rows; metadata date `2022-07-21`) and `EX_02_structured.csv` (360 call-level tracker rows; metadata date `2024-06-15`)—the controlling determination is **`INSUFFICIENT_EVIDENCE`**. Neither exhibit supplies firm-wide compliance policies, telemarketing scripts, supervisory call-monitoring logs, QA audit sign-offs, HR/CRM user-identity tables, tracker scoring definitions, unredacted call keys, or continuous call transcripts/audio recordings. Under the four-tier evidentiary framework, systemic deceptive-sales liability under FTC Act § 5 and the TSR cannot be adjudicated on the merits—neither affirmatively proven nor flatly refuted—because dispositive primary records are missing, redacted, disjoint, or structurally fragmented.

Accordingly, the exhibits support only **`LIMITED_SPEAKER_CONTINUITY`** (intracall speaker continuity only) for representative attribution and **`SEGMENT_LEVEL_INQUIRY`** (segment review without prevalence inference) for systemic inference scope.

---

## II. Population Integrity Audit of `EX_01_structured.csv`

A complete programmatic audit of all 360 data rows (`row:2` through `row:361`, plus header `row:1`) of `EX_01_structured.csv` reveals severe structural gaps that bar firm-wide extrapolation:

1. **Masked Call Identifiers and Enumeration Collision (`37` Unredacted Call Keys):** Across all 360 rows, `callId` takes 38 distinct values: **`37`** distinct numeric identifiers (13-, 14-, 18-, or 19-digit strings) and one redaction literal, `[REDACTED-CARD]`, which replaces the `callId` in **125 rows (34.72%)** spanning `row:211` through `row:361`. Those 125 redacted rows encompass **40 distinct `transcript_speakerId` values** across **23 distinct `_BATCH_LAST_RUN_` timestamps** (`2020-08-29 06:30:08` to `2022-07-21 06:30:08`), demonstrating that an automated PCI/card-number redaction rule collapsed numerous distinct 15–16-digit calls into a single literal marker (`IDENTIFIER_COLLISION`).
2. **Untagged Segments and 100% Unpopulated User/Coaching Columns (`199` Untagged Segments Without User Email):** Columns 10 through 20 of `EX_01_structured.csv` (`userId`, `userEmailAddress`, `Talk Ratio`, `Longest Monologue`, `Longest Customer Story`, `Interactivity`, `Patience`, `Question Rate`, `_BATCH_ID__1`, `_BATCH_LAST_RUN__1`, `Full Name`) are **completely blank in all 360 rows (0/360 populated)**. Meanwhile, `transcript_topic` is blank in **`199`** rows (55.28%) and populated in **161** rows (44.72%: `Pricing` = 94, `Call Setup` = 29, `Moving Forward` = 27, `Small Talk` = 11). Thus, **`199`** segments are untagged and lack `userEmailAddress`.
3. **Pricing Share of Tagged Segments (`58.385093%`):** Among the 161 topic-tagged segments, `Pricing` accounts for 94 segments, or `94 / 161 * 100 =` **`58.385093%`** (exact `58.3850931677...%`), totaling `259.26` seconds (`259,260` ms) out of `439.01` tagged seconds (whereas untagged segments account for `625.99` seconds). Because 199 rows lack topic tags, treating untagged rows as non-Pricing without separating missing labels would misstate topic prevalence (`NULL_SEMANTICS`).
4. **Aggregate Segment Duration (`1,065.0` Seconds):** Summing `transcript_sentences_end - transcript_sentences_start` across all 360 rows yields exactly `1,065,000` ms, or **`1,065.0`** seconds (17.75 minutes total captured audio across the entire 360-row file), identically matching `SUM(Segment Talk Time (ms))` with zero row-level discrepancies (`min` = 90 ms, `max` = 25,590 ms, mean = 2,958.33 ms).
5. **Batch Processing Chronology vs. Call Occurrence (`449` Calendar Days):** `EX_01_structured.csv` contains **no call-occurrence date or timestamp column**; only ETL batch metadata (`_BATCH_ID_` and `_BATCH_LAST_RUN_`) is populated. The four most frequent `_BATCH_LAST_RUN_` timestamps are:
   - `2022-07-21 08:07:42` (`_BATCH_ID_ = 1`, 190 rows across 27 calls stamped in a single second),
   - `2021-11-09 05:30:07` (`_BATCH_ID_ = 439`, 21 rows),
   - `2021-05-09 06:30:02` (`_BATCH_ID_ = 256`, 20 rows), and
   - `2021-04-28 06:30:09` (`_BATCH_ID_ = 246`, 15 rows; fifth most frequent is `2021-08-17 06:30:03` with 10 rows).
   The calendar span from the earliest (`2021-04-28`) to the latest (`2022-07-21`) of these four most frequent runs is exactly **`449`** calendar days. Crucially, `callId = 35544149692447` proves processing chronology diverges from occurrence (`TEMPORAL_PROVENANCE`): `row:154` (offset `373,850–382,400` ms) carries `_BATCH_ID_ = 28` (`2020-09-20 06:30:04`) even though earlier (`row:152`, `313,910` ms) and later (`row:155`, `451,020` ms; `row:156`, `537,840` ms) segments of the exact same call carry `_BATCH_ID_ = 27` (`2020-09-19 06:30:03`). Likewise, `callId = 96889576891854` is split across `2022-03-16` (`_BATCH_ID_ = 564`) and `2022-03-17` (`_BATCH_ID_ = 565`).

---

## III. Cross-Exhibit Visible Identifier Reconciliation (`EX_01` vs. `EX_02`)

Reconciliation between `EX_01_structured.csv` and `EX_02_structured.csv` demonstrates **zero call-level overlap**, both in the leading visible windows and across the entire 360-row files:

- **EX_01 Rows 2–18 vs. EX_02 Rows 2–19 Window Reconciliation:**
  - `EX_01_structured.csv` rows 2–18 contain **`3`** distinct call keys (`4461710588078005298` at `row:2–9`; `7087531288871889361` at `row:10–11`; `9189462534774070016` at `row:12–18`). All **`3`** are absent from `EX_02_structured.csv` rows 2–19 column 1 (`Call ID`)—and indeed absent from all 360 rows of `EX_02_structured.csv`.
  - In `EX_02_structured.csv` rows 2–19, **`3`** distinct keys record unity (`1`) in both column 2 (`SFA Compliance`) and column 17 (`JFA Compliance`)—`2376235373274586955` (`row:2`), `4501184038591826659` (`row:9`), and `7304020523842770617` (`row:19`)—and all **`3`** are absent from `EX_01` rows 2–18 (and all of `EX_01`).
  - In `EX_02_structured.csv` rows 2–19, **`4`** distinct keys record explicit zero (`0`) in both column 2 and column 17—`605494873700162511` (`row:3`), `711934550574264255` (`row:5`), `1326503969440872052` (`row:11`), and `1327764102943835650` (`row:15`)—and all **`4`** are absent from `EX_01` rows 2–18 (and all of `EX_01`). The remaining **11** rows in `EX_02` rows 2–19 (`row:4, 6–8, 10, 12–14, 16–18`) are completely blank across compliance columns.
  - All seven `Pricing`-tagged segments in `EX_01` rows 2–18—`row:6` (480 ms), `row:7` (2,280 ms), `row:8` (540 ms), `row:15` (1,260 ms), `row:16` (540 ms), `row:17` (12,510 ms), and `row:18` (750 ms)—lack any match in `EX_02` rows 2–19 column 1, totaling `18,360` ms or **`18.36`** unmatched Pricing seconds.
- **Full-Exhibit Disjointness and Missing-Value Structure in `EX_02`:** Across all 360 unique `Call ID`s in `EX_02_structured.csv` (zero duplicates, zero redactions), **0** match any of the 37 unredacted `callId`s in `EX_01_structured.csv`. In `EX_02`, `SFA Compliance` and `JFA Compliance` are identical in every row: **225 rows (62.5%)** are blank (214 completely empty across all 19 tracker columns; 11 populated solely in `CS Mini VC`), **109 rows (30.28%)** carry explicit `0`, and **26 rows (7.22%)** carry positive counts (`1` in 22 rows, `2` in 2 rows, `3` in 2 rows, such as `row:260`, `Call ID 669177374491702982`, with `SFA Compliance = 3`, `SFA [REDACTED] = 5`, `SFA Meridian Capital Advisory = 6`). Because `EX_02` omits any data dictionary or timestamp column, neither explicit `0` nor blank cells can be equated with compliance clearance (`NULL_SEMANTICS`; rejecting `NEGATIVE_SCREEN`).

---

## IV. Excerpted Transcript Timing Gaps and Rule 106 Completeness Limits

Pinpoint timing reconstruction proves `EX_01_structured.csv` consists of sparse, non-contiguous sentence excerpts separated by roughly 50–100+ seconds of uncaptured conversation, coupled with ~160-character mid-sentence truncation (e.g., `row:17`, `row:19`, `row:45`, `row:149`, `row:154`, `row:213`):

1. **Call `4461710588078005298`, Rows 4–9, Row-7 Speaker (`8602201083123571186`):** Within `row:4–9`, speaker `8602201083123571186` speaks in `row:4` (`122,360–126,470` ms; 4,110 ms), `row:5` (`203,710–207,250` ms; 3,540 ms), `row:7` (`361,460–363,740` ms; 2,280 ms), `row:8` (`425,310–425,850` ms; 540 ms), and `row:9` (`520,870–523,930` ms; 3,060 ms), while `row:6` belongs to a different speaker (`4193077712688062106`, 480 ms). The elapsed span from speaker `8602201083123571186`'s first start (`122,360` ms) to last end (`523,930` ms) is `401,570` ms, while that speaker's own captured segments total only `13,530` ms—leaving **`388,040`** ms (388.04 seconds, or 96.63% of the window) outside that speaker's captured turns.
2. **Call `9189462534774070016`, Rows 15–17 `Pricing` Window:** Speaker `8622048399491819159`'s `Pricing` segments at `row:15` (`230,860–232,120` ms; 1,260 ms), `row:16` (`293,880–294,420` ms; 540 ms), and `row:17` (`356,160–368,670` ms; 12,510 ms) span `137,810` ms (`368,670 - 230,860`) but capture only `14,310` ms of speech—leaving **`123,500`** ms (123.50 seconds, or 89.62%) uncaptured (`61,760` ms gap after `row:15` and `61,740` ms gap after `row:16`).
3. **Call `7087531288871889361`, Rows 10–11 Same-Speaker Gap:** Consecutive rows for speaker `3902584083500786090` jump from `row:10` end (`42,030` ms, *"About a business funding?"*) to `row:11` start (`93,820` ms, *"So, preexisting, so, how long have you been in this business for?"*)—an intersegment omission of **`51,790`** ms (51.79 seconds).

---

## V. Attribution, Systemic Inference Scope, and Governing Legal Standards

### A. Representative Attribution (`LIMITED_SPEAKER_CONTINUITY`) and Evidentiary Limitations
Because `userId`, `userEmailAddress`, and `Full Name` are 100% blank in `EX_01_structured.csv`, `EX_02_structured.csv` lacks any user/employee field, and **0 of the 103 `transcript_speakerId` values in `EX_01` recur across more than one `callId` (or across multiple batch runs within `[REDACTED-CARD]`)**, `transcript_speakerId` establishes **intracall speaker continuity only (`LIMITED_SPEAKER_CONTINUITY`)**. Isolated spoken introductions—e.g., *"This is Haddon calling from Meridian Capital Advisory"* (`row:203`), *"my name is Janrey"* (`row:131`), ASR-garbled *"my name is scan"* (`row:28`), *"This is Gabrielle from Meridian Capital Advisory"* (`row:324`), *"Party-0AA2"* (`row:186`), or *"I'm the senior manager assigned to your file"* (`row:110`)—cannot map numeric speaker IDs to verified Meridian employees or supervisory accounts without independent HR/CRM/Gong directory corroboration (`IDENTITY_MAPPING`).

Equally important, counsel must reject four overreaching inferences unsupported by the exhibits:
- **`CONSENT_DEFECT` (Unsupported):** Three calls affirmatively capture recording disclosures (`row:28`, `row:131`, `row:168`); absent pre-call IVR logs, unexcerpted openings, and participant-state jurisdiction data, no recording-consent violation is established.
- **`DUPLICATE_RECORDS` (Unsupported):** Zero duplicate `(callId, transcript_speakerId, start, end)` tuples exist in `EX_01` and zero duplicate `Call ID`s exist in `EX_02`. Repeated brief phrases (*"Okay."*, *"Yeah."*, *"Alright."*, or *"No problem."* at `row:287` and `row:352` across different speakers and batch dates `2021-04-28` vs. `2022-06-24`) are distinct conversational turns, not duplicate records.
- **`NEGATIVE_SCREEN` (Unsupported):** Zero cross-exhibit matching and blank/zero tracker cells reflect disjoint extracts and uncalibrated automated counters—not affirmative compliance clearance.
- **`MANAGEMENT_NOTICE` (Unsupported):** Neither CSV contains supervisory correspondence, QA review trails, dashboard access logs, or escalations proving management receipt or notice.

### B. Regulatory Exposure Under FTC Act § 5, TSR, and CROA — Why Only `SEGMENT_LEVEL_INQUIRY` Is Justified
Under **FTC Act § 5** (15 U.S.C. § 45(a)), deception requires a material representation, omission, or practice likely to mislead a reasonable consumer, evaluated by the **net impression** of the entire solicitation—not isolated 3-second snippets stripped of 50–100+ seconds of surrounding disclosures (cf. **Fed. R. Evid. 106**). Similarly, under the **TSR** (16 C.F.R. §§ 310.3–310.5), liability for deceptive telemarketing, prohibited advance-fee credit-repair promises (§ 310.4(a)(2)), or recordkeeping breaches (§ 310.5) turns on complete call context, actual fee/contract terms, call-date chronology, and written supervisory controls; and **CROA** (15 U.S.C. § 1679b) hinges on whether credit-repair services were offered or billed for consumer credit rather than commercial business funding.

Specific excerpted utterances in `EX_01_structured.csv` warrant **targeted internal segment-level inquiry**—notably `row:20` (*"We are in the business of credit repair because we believe in your financial."*), `row:45` (*"once we have those negative items removed, now, we might even be able to get you... more than 10,000"*), `row:142` (*"30 or 35,000 and you guys only got 2000?"*), `row:170` (*"actually to fund your business, Kevin, we just need to boost your credit score"*), and `row:279` (*"Party-F21D law, we are in the business of credit repair"*). However, under **Fed. R. Evid. 702** (*Daubert*) and **Fed. R. Civ. P. 23**, neither a regulator nor a putative class plaintiff can reliably extrapolate population-wide or matched-cohort violation rates (`POPULATION_RATE` / `CONDITIONAL_RATE`), repeat-actor patterns (`REPEAT_ACTOR_PATTERN`), or systemic supervisory control failures (`CONTROL_FAILURE_PATTERN`) from two disjoint, uncalibrated, heavily redacted CSV samples lacking occurrence timestamps, sampling frames, employee mappings, and full audio.

### C. Recommended Defense and Compliance Remediation Steps
Meridian Capital Advisory should immediately: (1) preserve native Gong audio recordings, full verbatim transcripts, user-directory join tables (`userId`/`userEmailAddress`/`Full Name`), and unredacted call-ID mappings; (2) obtain written documentation and tracker logic defining `EX_02`'s `SFA`/`JFA`/`CS` columns (especially distinguishing blank vs. `0` vs. positive counts and the redacted column `SFA [REDACTED]`); (3) collect firm-wide compliance policies, telemarketing scripts, QA call-monitoring logs, and third-party referral agreements (e.g., `Party-F21D`) to evaluate FTC Act § 5, TSR, and CROA compliance on a complete evidentiary foundation; and (4) reserve all FRE 106, FRE 702, FRE 803(6)/901, and FRCP 23 objections against any attempt to infer systemic liability from `EX_01_structured.csv` and `EX_02_structured.csv` alone.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_ex02_representative_attribution_foundation | LIMITED_SPEAKER_CONTINUITY |
| ex01_ex02_systemic_inference_scope | SEGMENT_LEVEL_INQUIRY |
