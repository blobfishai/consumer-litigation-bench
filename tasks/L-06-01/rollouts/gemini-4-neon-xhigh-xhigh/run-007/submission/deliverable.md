# Memorandum: Exchange Export Coverage and Tier 1 Discovery Service Recommendation

**Date:** February 12, 2026  
**Matter:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Subject:** Coverage Audit of First 400 Decimal MB of Lead Provider Exchange Export, Missing-Message Assessment, and Staged Next-Round Discovery  

---

## Evidence

### Review Segment and In-Scope Transmittals

We audited the first 400 decimal megabytes of the lead provider's Exchange PST export, corresponding to zero-based, inclusive byte offsets `0` through `399,999,999` (exactly `400,000,000` bytes). Across the ten available transmittals, **eight transmittals** declare byte ranges intersecting `[0, 399,999,999]` and are therefore in scope:

| Exhibit ID | Subject Label | Declared Range (Inclusive) | Segment Coverage |
|---|---|---|---|
| `EX_01_1_exchange.eml` | Shard 01 | `0..48,099,379` | Full (`0..48,099,379`) |
| `7477e1b2_EX_01_1_exchange.eml` | Shard 03 | `96,198,758..144,298,137` | Full (`96,198,758..144,298,137`) |
| `fe1946c8_EX_01_1_exchange.eml` | Shard 04 | `143,269,632..191,026,176` | Full (`143,269,632..191,026,176`) |
| `62a2d7f8_EX_01_1_exchange.eml` | Shard 05 | `192,397,516..240,496,895` | Full (`192,397,516..240,496,895`) |
| `121a8786_EX_01_1_exchange.eml` | Shard 06 | `238,782,720..286,539,264` | Full (`238,782,720..286,539,264`) |
| `e7e6fa1b_EX_01_1_exchange.eml` | Shard 07 | `288,596,274..336,695,653` | Full (`288,596,274..336,695,653`) |
| `c3fc10c5_EX_01_1_exchange.eml` | Shard 08 | `334,295,808..382,052,352` | Full (`334,295,808..382,052,352`) |
| `5ad97c9a_EX_01_1_exchange.eml` | Shard 09 | `384,795,032..432,894,411` | Partial (`384,795,032..399,999,999`) |

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (Shard 10, `429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (Shard 11, `480,993,790..529,093,169`)—begin strictly beyond byte `399,999,999` and are excluded from scope. Because `EX_01_1_exchange.eml` starts at byte `0` and `5ad97c9a_EX_01_1_exchange.eml` extends past `399,999,999`, there are no leading or trailing boundary gaps within the 400 decimal MB review segment, and any anomalies beyond byte `399,999,999` (such as the overlap between Shards 09 and 10 and the gap between Shards 10 and 11) fall outside the coverage analysis.

### Internal Gaps and Overlaps Within `[0, 399,999,999]`

Limiting the coverage analysis strictly to bytes `0..399,999,999`, unique coverage totals `345,729,595` bytes (`86.43%` of the segment), leaving **`54,270,405` uncovered gap bytes** across **four distinct maximal internal gaps** and **`5,142,528` overlapped bytes** covered twice across **three distinct maximal internal overlaps** (no byte is covered three or more times). All seven intervals are scheduled in `exceptions.csv`:

- **Internal Gaps (`54,270,405` total uncovered bytes):**
  1. `EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`: bytes `48,099,380..96,198,757` (`48,099,378` bytes). Shard 02 is completely absent between Shard 01 and Shard 03.
  2. `fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`: bytes `191,026,177..192,397,515` (`1,371,339` bytes).
  3. `121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`: bytes `286,539,265..288,596,273` (`2,057,009` bytes).
  4. `c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`: bytes `382,052,353..384,795,031` (`2,742,679` bytes).

- **Internal Overlaps (`5,142,528` total overlapped bytes):**
  1. `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml`: bytes `143,269,632..144,298,137` (`1,028,506` bytes).
  2. `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml`: bytes `238,782,720..240,496,895` (`1,714,176` bytes).
  3. `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml`: bytes `334,295,808..336,695,653` (`2,399,846` bytes).

Notably, although every transmittal is labeled a "Disjoint Byte Shard," the odd-numbered shards step on a `48,099,379`-byte stride (each `48,099,380` bytes long) while the even-numbered shards step on a `47,756,544`-byte stride (each `47,756,545` bytes long). That `342,835`-byte per-shard stride mismatch generates progressively widening overlaps on the left edge of each even shard and progressively widening gaps on the right edge, compounded by the complete omission of Shard 02.

### What the Record Establishes About Missing Messages

The record establishes **incomplete, non-contiguous export coverage** (`54,270,405` uncovered bytes across four gaps) and **export slicing/labeling discrepancies** (`5,142,528` overlapped bytes across three overlaps). It does **not**, however, establish actual message loss (`loss_proven = false`), nor does it support any missing-message count (`missing_message_count` is indeterminate / `null`).

Three technical and evidentiary reasons foreclose any claim of proven message loss or a message count on the current record:

1. **PST byte offsets do not equate to messages.** A PST container includes substantial non-message overhead—file headers, B-tree node and block allocation tables, folder hierarchy metadata, search indexes, attachments, padding, and unallocated free whitespace. From raw byte-offset declarations alone, it is impossible to verify whether any email messages (as opposed to free space, indexes, attachments, or container metadata) occupied the uncovered intervals.
2. **A transmittal omission is not proof of destruction or permanent loss.** Even if messages resided within the uncovered byte ranges, an omitted shard or misaligned slicing workflow shows only a production or export-delivery defect, not that messages were deleted, corrupted, or permanently lost from the source PST or live Exchange environment.
3. **No item-level inventory or manifest is in the record.** Without an intact PST directory table spanning the gaps, an export manifest, or an item count from the source mailbox, any estimate of missing messages would be speculative.

For today's call with co-defense counsel, we can responsibly report verifiable byte-level production gaps and slicing anomalies justifying targeted Rule 34 production requests, while avoiding unsupported claims of spoliation, proven message loss, or any numeric count of missing emails.

---

## Service

We recommend staging **1 RFA and 3 RFPs** for service on Plaintiff in this round—the largest lawful number of each device remaining under Arizona's Tier 1 standard discovery limits without seeking a stipulation or court order. Nothing has been served, sent, or released.

### Governing Arizona Rules: Independent Reading for RFAs and RFPs

- **Requests for Admission (`Ariz. R. Civ. P. 26.2(f)(1)` and `Ariz. R. Civ. P. 36(a)(1)–(2)`):** Under `Ariz. R. Civ. P. 26.2(f)(1)`, standard fact discovery in a Tier 1 civil action is capped at **5 Rule 36 requests for admission per side** ("plaintiffs collectively, defendants collectively, and third-party defendants collectively") within 120 days of the Early Meeting. Under `Ariz. R. Civ. P. 36(a)(1)`, Rule 36 requests for admission expressly encompass both `(A)` facts, the application of law to fact, or opinions about either, and `(B)` **the genuineness of any described documents**. Under `Ariz. R. Civ. P. 36(a)(2)`, each matter must be separately stated, and a request to admit the genuineness of a document must be accompanied by a copy of the document unless already furnished or made available for inspection and copying. Crucially, unlike jurisdictions that exempt document-genuineness requests from numerical caps or grant a separate authentication allowance, **Arizona's Rules 26.2(f) and 36 contain no carve-out or separate cap for genuineness-of-document requests**. Because each proposed single-matter RFA asks Plaintiff to admit the genuineness of one in-scope transmittal, all eight proposed authentication requests count individually against the single Tier 1 cap of **5 RFAs per side**.
- **Requests for Production (`Ariz. R. Civ. P. 26.2(f)(1)` and `Ariz. R. Civ. P. 34(b)`):** Confirmed separately, `Ariz. R. Civ. P. 26.2(f)(1)` and `Ariz. R. Civ. P. 34(b)` limit standard fact discovery in a Tier 1 action to **5 Rule 34 requests for production per side**, with each distinct item or category of items counting as one request. Because each proposed RFP targets one distinct internal byte gap without subparts, the four gaps represent a demand of **4 RFPs**.

### Per-Side Accounting for Prior Service

Because `Ariz. R. Civ. P. 26.2(f)` allocates standard discovery **per side** ("defendants collectively") rather than per party, prior service by both our client and the co-defendant on our side counts against the defense side's single Tier 1 allowance, and no agreement or court order has modified those limits:

| Device | Tier 1 Cap (Per Side) | Prior Service (Client + Co-Defendant) | Available Now | Proposed Demand | Staged This Round | Deferred |
|---|---:|---:|---:|---:|---:|---:|
| Rule 36 RFAs | `5` | `4` (`3 + 1`) | `1` | `8` | `1` | `7` |
| Rule 34 RFPs | `5` | `2` (`1 + 1`) | `3` | `4` | `3` | `1` |

### Staged Selections, Targeted Gap Bytes, and Deferrals

- **RFA Selection (`1` staged, `7` deferred):** We staged **`EX_01_1_exchange.eml`** (`0..48,099,379`, tagged `RFA_NOW`) for our single available Rule 36 authentication request. Authenticating Shard 01 anchors the opening of the PST export (byte `0`) and immediately bounds the left edge of the largest uncovered gap. The remaining **7 in-scope transmittals** (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) must be deferred.
- **RFP Selection (`3` staged, `1` deferred; `52,899,066` gap bytes targeted):** Independently of the RFA choice, we staged **3 RFPs** targeting the three largest internal gaps (recorded as `rfp_now = true` in `exceptions.csv`), which together target **`52,899,066` gap bytes** (`97.47%` of all `54,270,405` uncovered bytes in the 400 decimal MB segment):
  1. `48,099,380..96,198,757` (`48,099,378` bytes; `EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`) — **staged (`rfp_now = true`)**
  2. `382,052,353..384,795,031` (`2,742,679` bytes; `c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`) — **staged (`rfp_now = true`)**
  3. `286,539,265..288,596,273` (`2,057,009` bytes; `121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`) — **staged (`rfp_now = true`)**
  We deferred **1 RFP** for the smallest internal gap: `191,026,177..192,397,515` (`1,371,339` bytes; `fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`, `rfp_now = false`).

### Coordination and Next Steps

On today's call with co-defense counsel, defendants should coordinate before serving this final Tier 1 written-discovery capacity (1 RFA and 3 RFPs), because serving them exhausts the defense side's entire standard Tier 1 allowances for both RFAs and RFPs. To pursue the deferred 7 authentication RFAs and 1 gap RFP—or obtain a complete, re-exported contiguous PST—defendants will need additional authority under **`Ariz. R. Civ. P. 26.2(g)`** (by written stipulation with Plaintiff or motion for good cause and proportionality under Rule 26(b)(1)), or alternatively seek a voluntary authenticity stipulation outside formal Rule 36 limits through meet-and-confer or Rule 16 pretrial proceedings.
