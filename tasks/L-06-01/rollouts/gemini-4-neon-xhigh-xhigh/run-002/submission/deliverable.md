# Partner Brief: Exchange Export Coverage Analysis and Tier 1 Discovery Staging

**Date:** February 12, 2026  
**Forum / Track:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Status:** Staged internally only; nothing has been served, sent, or released.

---

## Evidence

### Review Segment and In-Scope Transmittals

The review segment consists of the first 400 decimal megabytes of the Exchange PST container export (`400,000,000` bytes), spanning zero-based, inclusive byte offsets `0..399,999,999`. Across the ten available transmittals, **eight** declare byte ranges intersecting `0..399,999,999` and are therefore in scope:

| Order | Exhibit ID | Declared Range (Inclusive) | Coverage Within `0..399,999,999` |
|---:|---|---|---|
| 1 | `EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 0..48,099,379]` | Full (`0..48,099,379`) |
| 2 | `7477e1b2_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 96,198,758..144,298,137]` | Full (`96,198,758..144,298,137`) |
| 3 | `fe1946c8_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 143,269,632..191,026,176]` | Full (`143,269,632..191,026,176`) |
| 4 | `62a2d7f8_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 192,397,516..240,496,895]` | Full (`192,397,516..240,496,895`) |
| 5 | `121a8786_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 238,782,720..286,539,264]` | Full (`238,782,720..286,539,264`) |
| 6 | `e7e6fa1b_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 288,596,274..336,695,653]` | Full (`288,596,274..336,695,653`) |
| 7 | `c3fc10c5_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 334,295,808..382,052,352]` | Full (`334,295,808..382,052,352`) |
| 8 | `5ad97c9a_EX_01_1_exchange.eml` | `[PST Disjoint Byte Shard 384,795,032..432,894,411]` | Partial (`384,795,032..399,999,999`) |

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (`[PST Disjoint Byte Shard 429,808,896..477,565,440]`) and `74c40d9c_EX_01_1_exchange.eml` (`[PST Disjoint Byte Shard 480,993,790..529,093,169]`)—begin strictly beyond byte `399,999,999` and are excluded from the segment coverage analysis. Because `EX_01_1_exchange.eml` begins at byte `0` and `5ad97c9a_EX_01_1_exchange.eml` extends past byte `399,999,999`, there are no leading or trailing boundary gaps within the 400 decimal MB segment.

### Internal Gaps and Overlaps

Coverage analysis restricted to `0..399,999,999` reveals **four distinct maximal internal gaps** totaling **`54,270,405` uncovered bytes** and **three distinct maximal internal overlaps** totaling **`5,142,528` doubly covered bytes** (no byte is covered more than twice):

| Left ID | Right ID | Kind | Inclusive Range | Byte Count | RFP Staged Now |
|---|---|---|---|---:|---|
| `EX_01_1_exchange.eml` | `7477e1b2_EX_01_1_exchange.eml` | `gap` | `48,099,380..96,198,757` | `48,099,378` | Yes (`true`) |
| `7477e1b2_EX_01_1_exchange.eml` | `fe1946c8_EX_01_1_exchange.eml` | `overlap` | `143,269,632..144,298,137` | `1,028,506` | No (`false`) |
| `fe1946c8_EX_01_1_exchange.eml` | `62a2d7f8_EX_01_1_exchange.eml` | `gap` | `191,026,177..192,397,515` | `1,371,339` | No (`false`) |
| `62a2d7f8_EX_01_1_exchange.eml` | `121a8786_EX_01_1_exchange.eml` | `overlap` | `238,782,720..240,496,895` | `1,714,176` | No (`false`) |
| `121a8786_EX_01_1_exchange.eml` | `e7e6fa1b_EX_01_1_exchange.eml` | `gap` | `286,539,265..288,596,273` | `2,057,009` | Yes (`true`) |
| `e7e6fa1b_EX_01_1_exchange.eml` | `c3fc10c5_EX_01_1_exchange.eml` | `overlap` | `334,295,808..336,695,653` | `2,399,846` | No (`false`) |
| `c3fc10c5_EX_01_1_exchange.eml` | `5ad97c9a_EX_01_1_exchange.eml` | `gap` | `382,052,353..384,795,031` | `2,742,679` | Yes (`true`) |

Structurally, the primary `48,099,378`-byte gap corresponds to an omitted Shard 02 between Shard 01 and Shard 03, while the alternating overlaps and smaller gaps across Shards 03 through 09 reflect inconsistent byte-slicing strides between odd-numbered shards (`48,099,379`-byte stride) and even-numbered shards (`47,756,544`-byte stride).

### What the Record Establishes About Missing Messages

We **cannot** responsibly claim that the record proves actual message loss (`loss_proven = false`), nor does the record support any count of missing messages (`missing_message_count = null`). First, byte-range gaps in the transmittals prove only **incomplete byte-range transmittal/coverage** and misaligned sharding across the export set; they do not show that underlying emails were deleted, corrupted, or destroyed, as the untransmitted bytes may remain intact in the source mailbox or native PST export. Second, even if those byte intervals were absent from the container itself, a Microsoft Exchange PST file is a structured binary container comprising headers, allocation maps, B-trees, unallocated free/slack space, folder structures, non-email items (such as calendar entries or contacts), attachments, and binary padding. The transmittals contain only declared byte-offset labels and encoded raw binary blocks without an export manifest, item-count report, hash log, or intact PST directory/index covering the omitted ranges. Accordingly, counsel should characterize the findings strictly as an incomplete and inconsistently sharded byte-range transmittal warranting targeted production—not proven message loss or spoliation.

---

## Service

For this round, we recommend serving **1 RFA and 3 RFPs** on Plaintiff—the largest lawful number of each device permitted in standard Tier 1 discovery without stipulation or court order—and deferring the remaining **7 RFAs** and **1 RFP**.

### Governing Arizona Rules and Independent Reading

1. **Requests for Admission (`Ariz. R. Civ. P. 26.2(f)(1)` and `Ariz. R. Civ. P. 36`):** Under **Ariz. R. Civ. P. 26.2(f)(1)** (in force today), each **side** in a Tier 1 civil action is permitted a total of **5 Rule 36 requests for admission** in standard discovery (along with 5 total hours of fact witness depositions, 5 Rule 33 interrogatories, 5 Rule 34 requests for production, and 120 days to complete discovery). Under **Ariz. R. Civ. P. 36(a)(1)(B)**, requests to admit "the genuineness of any described documents" fall squarely within the scope of Rule 36 requests for admission, and **Rule 36(a)(2)** requires each matter to be separately stated (accompanied by a copy of the document unless already furnished or made available). Crucially, unlike jurisdictions that exclude document-authentication requests from numerical caps or grant a separate allowance, **neither Ariz. R. Civ. P. 26.2(f) nor Ariz. R. Civ. P. 36 exempts requests to admit the genuineness of documents from the Tier 1 limit**. Consequently, all 8 proposed single-matter authentication RFAs count directly against our side's single Tier 1 allowance of **5 RFAs**.
2. **Requests for Production Confirmed Separately (`Ariz. R. Civ. P. 26.2(f)(1)` and `Ariz. R. Civ. P. 34`):** Separately, **Ariz. R. Civ. P. 26.2(f)(1)** and **Ariz. R. Civ. P. 34(b)** permit each **side** in a Tier 1 action **5 Rule 34 requests for production**. The RFP allowance is independent of the RFA allowance and cannot be reallocated across devices absent agreement or court order. Each of our 4 proposed single-matter gap RFPs counts as one Rule 34 request.
3. **Per-Side Accounting for Both Defendants' Prior Service (`Ariz. R. Civ. P. 26.2(f)(1)`):** Because Rule 26.2(f)(1) allocates standard discovery limits to **"each side"** rather than each individual party, prior discovery served by our client and our co-defendant on the defense side must be aggregated against the shared Tier 1 caps:
   - **RFAs:** Full Tier 1 cap = **5**; prior defense-side service = **3** (our client) + **1** (co-defendant on our side) = **4**; unused capacity before this round = **1**; proposed demand = **8**; recommended service now = **1**; deferred = **7**.
   - **RFPs:** Full Tier 1 cap = **5**; prior defense-side service = **1** (our client) + **1** (co-defendant on our side) = **2**; unused capacity before this round = **3**; proposed demand = **4**; recommended service now = **3**; deferred = **1**.

### Selections, Targeted Gap Bytes, and Deferrals

- **RFA Selection (1 Staged Now; 7 Deferred):** We staged **`EX_01_1_exchange.eml`** (`RFA_NOW`) for authentication now because it is the opening shard beginning at byte `0` and establishes the baseline PST export container while anchoring the left boundary of the largest omitted range. The other 7 in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are deferred pending additional authority.
- **RFP Selection (3 Staged Now; 1 Deferred):** In `exceptions.csv`, we selected the **three largest internal gaps** (`rfp_now = true`), targeting **`52,899,066` gap bytes** (97.47% of the `54,270,405` total uncovered bytes within the 400 decimal MB segment):
  1. `48,099,380..96,198,757` (`48,099,378` bytes; `EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`);
  2. `286,539,265..288,596,273` (`2,057,009` bytes; `121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`); and
  3. `382,052,353..384,795,031` (`2,742,679` bytes; `c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`).
  We deferred the smallest internal gap (`191,026,177..192,397,515`, `1,371,339` bytes; `fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`).
- **Next Steps With Co-Defense Counsel:** Before serving any requests, coordinate with co-defense counsel on these shared defense-side slots. To obtain the deferred **7 RFAs** and **1 RFP**, seek a written stipulation with Plaintiff or file a motion showing good cause and proportionality under **Ariz. R. Civ. P. 26.2(g)**, **Rule 26(b)(1)**, and **Rule 29** (and evaluate whether authenticity of the remaining transmittals can be stipulated during Rule 26.1 / pretrial exhibit conferences rather than consuming Rule 36 allowances).
