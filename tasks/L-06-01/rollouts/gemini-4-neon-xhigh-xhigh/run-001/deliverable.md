# Partner Brief: Exchange Export Coverage and Next Discovery Round

**Date:** February 12, 2026  
**Matter Posture:** Tier 1 Civil Action, Arizona Superior Court (Discovery Open; Nothing Served, Sent, or Released)  
**Purpose:** Recommendation for call with co-defense counsel regarding Exchange PST export coverage, missing-message representations, and immediate Rule 36 / Rule 34 service capacity.

---

## Evidence

### Review Segment and In-Scope Transmittals

The review covers the first **400 decimal MB** of the lead provider's Exchange PST export—exactly **400,000,000 bytes** spanning zero-based, inclusive byte offsets **0 through 399,999,999**. Of the ten Exchange shard transmittals in the record, **eight transmittals** declare byte ranges intersecting `[0, 399,999,999]` and are therefore in scope:

| Shard | Exhibit ID | Declared Inclusive Byte Range | Bytes Within `[0, 399,999,999]` |
| :--- | :--- | :--- | ---: |
| Shard 01 | `EX_01_1_exchange.eml` | `0..48,099,379` | 48,099,380 |
| Shard 03 | `7477e1b2_EX_01_1_exchange.eml` | `96,198,758..144,298,137` | 48,099,380 |
| Shard 04 | `fe1946c8_EX_01_1_exchange.eml` | `143,269,632..191,026,176` | 47,756,545 |
| Shard 05 | `62a2d7f8_EX_01_1_exchange.eml` | `192,397,516..240,496,895` | 48,099,380 |
| Shard 06 | `121a8786_EX_01_1_exchange.eml` | `238,782,720..286,539,264` | 47,756,545 |
| Shard 07 | `e7e6fa1b_EX_01_1_exchange.eml` | `288,596,274..336,695,653` | 48,099,380 |
| Shard 08 | `c3fc10c5_EX_01_1_exchange.eml` | `334,295,808..382,052,352` | 47,756,545 |
| Shard 09 | `5ad97c9a_EX_01_1_exchange.eml` | `384,795,032..432,894,411` | 15,204,968 |

`5ad97c9a_EX_01_1_exchange.eml` (Shard 09) crosses the 400 decimal MB boundary and is clipped to `[384,795,032..399,999,999]` for coverage accounting, while retaining its full declared range in citations. Two transmittals start entirely beyond the cutoff and are excluded: `6a04598b_EX_01_1_exchange.eml` (Shard 10, `429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (Shard 11, `480,993,790..529,093,169`). Any overlap between Shards 09 and 10 (`429,808,896..432,894,411`) lies wholly outside the review segment and is excluded.

### Internal Gaps and Overlaps Within the Segment

Although every transmittal is labeled a "Disjoint Byte Shard," the declared offsets within `[0, 399,999,999]` are neither contiguous nor disjoint. Odd-numbered shards use a 48,099,380-byte stride (with **Shard 02 entirely absent**), while even-numbered shards use an inconsistent 47,756,544-byte stride (47,756,545 inclusive bytes). Within the 400,000,000-byte segment, **345,729,595** unique bytes are covered, leaving **4 maximal internal gaps totaling 54,270,405 uncovered bytes** (13.57% of the segment) and **3 maximal internal overlaps totaling 5,142,528 duplicated bytes** (each affected byte counted once):

- **Internal Gaps (4; 54,270,405 bytes total):**
  1. `48,099,380..96,198,757` (**48,099,378 bytes**) between `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml` (omitted Shard 02).
  2. `191,026,177..192,397,515` (**1,371,339 bytes**) between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`.
  3. `286,539,265..288,596,273` (**2,057,009 bytes**) between `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml`.
  4. `382,052,353..384,795,031` (**2,742,679 bytes**) between `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml`.
- **Internal Overlaps (3; 5,142,528 bytes total):**
  1. `143,269,632..144,298,137` (**1,028,506 bytes**) between `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml`.
  2. `238,782,720..240,496,895` (**1,714,176 bytes**) between `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml`.
  3. `334,295,808..336,695,653` (**2,399,846 bytes**) between `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml`.

### Assessment of Missing Messages

**The record does not establish actual message loss, and no missing-message count can responsibly be asserted (`loss_proven = false`; `missing_message_count = null`).** On the call with co-defense counsel—and in any discovery conference or filing—we can responsibly state only that the produced shard transmittals leave 54,270,405 uncovered bytes across four discrete internal gaps (plus 5,142,528 overlapping bytes across three boundaries), evidencing an incomplete and misaligned shard export or production set. We cannot claim that any email messages were deleted, corrupted, or lost, nor quote a count of missing messages. Raw PST container byte ranges do not map one-to-one to messages: uncovered offsets may represent unallocated PST free space, zero-padding, internal header or B-tree structures, non-message items (such as attachments, calendar entries, or contacts), or intact source data simply omitted from transmittal (such as an unproduced Shard 02 or bytes skipped by mismatched chunking offsets). The transmittals contain only bracketed byte declarations and abbreviated payload blocks, with no PST directory index, export manifest, or item-count audit, rendering actual message loss unproven and any missing-message count indeterminate.

---

## Service

In this round, we recommend serving **1 RFA and 3 RFPs** on Plaintiff—the largest lawful number of each discovery device permitted in Tier 1 standard discovery without seeking a stipulation or court order.

### Governing Arizona Rules and Independent Reading of Tier 1 Limits

Under **Ariz. R. Civ. P. 26.2(f)(1)** (in force as of February 12, 2026), standard discovery in a **Tier 1** civil action is capped **per side** at:

- **5 Rule 36 requests for admission (RFAs)**; and
- **5 Rule 34 requests for production (RFPs)** (alongside 5 hours of fact witness depositions, 5 Rule 33 interrogatories, and 120 days to complete discovery).

**Independent Reading on RFAs for Genuineness of Documents:** Under **Ariz. R. Civ. P. 36(a)(1)(B)**, a request to admit "the genuineness of any described documents" is expressly a Rule 36 request for admission, and **Ariz. R. Civ. P. 36(a)(2)** requires each matter to be separately stated (and accompanied by a copy of the document unless already furnished or made available). Crucially, **Ariz. R. Civ. P. 36** incorporates the numerical limits of **Rule 26.2(f)** and—unlike the discovery rules in several other states—**contains no carve-out, exemption, or separate higher cap for document-genuineness RFAs** (and Arizona's pre-2018 25-RFA per-party limit no longer governs). Accordingly, each proposed single-matter RFA seeking admission of the genuineness of one in-scope transmittal counts one-for-one against our side's single Tier 1 allowance of **5 RFAs**.

**Separate Confirmation of RFP Allowance:** **Ariz. R. Civ. P. 34** governs requests for production of documents and electronically stored information and likewise incorporates the Tier 1 standard limit in **Ariz. R. Civ. P. 26.2(f)(1)** of **5 RFPs per side**. Because each proposed gap RFP seeks a single distinct internal gap without subparts, the four internal gaps generate a demand of **4 RFPs**.

### Accounting for Both Defendants' Prior Service

Under **Ariz. R. Civ. P. 26.2(f)**, Tier 1 discovery caps apply to **"each side,"** not to each individual party. Because our client and our co-defendant are aligned on the defense side, both defendants' prior service counts against the shared defense-side caps. No stipulation or court order under **Ariz. R. Civ. P. 26.2(g)** has altered those limits.

| Device | Tier 1 Cap (Per Side) | Prior Service (Client + Co-Defendant) | Available Before This Round | Proposed Demand | Stage Now | Defer |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Rule 36 RFAs** | 5 | 4 (3 + 1) | **1** | 8 | **1** | **7** |
| **Rule 34 RFPs** | 5 | 2 (1 + 1) | **3** | 4 | **3** | **1** |

### Selections, Targeted Gap Bytes, and Deferrals

- **Staged RFA (1 of 8; 7 Deferred):** We staged **`EX_01_1_exchange.eml`** (Shard 01, `[0..48,099,379]`) under tag `RFA_NOW`. Selecting the opening shard establishes authentication at byte offset `0`—anchoring the container header and baseline offset scheme immediately adjacent to the missing Shard 02 gap. The remaining **7** in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are deferred.
- **Staged RFPs (3 of 4; 1 Deferred):** In `exceptions.csv`, we selected the **three largest internal gaps**:
  1. `48,099,380..96,198,757` (`EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`) — **48,099,378 bytes**;
  2. `382,052,353..384,795,031` (`c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`) — **2,742,679 bytes**; and
  3. `286,539,265..288,596,273` (`121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`) — **2,057,009 bytes**.  
  Together, these 3 RFPs target **52,899,066 gap bytes**—**97.47%** of all uncovered bytes in the 400 decimal MB review segment. The smallest internal gap (`191,026,177..192,397,515`, **1,371,339 bytes**, between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`) is deferred.
- **Coordination and Next Steps:** Serving 1 RFA and 3 RFPs will exhaust the defense side's entire Tier 1 standard allowance for both devices (5/5 RFAs and 5/5 RFPs). Before serving, confirm alignment with co-defense counsel; to address the 7 deferred genuineness RFAs and 1 deferred gap RFP afterward, pursue a written stipulation (either authenticating the remaining transmittals directly or expanding limits) or move for additional discovery under **Ariz. R. Civ. P. 26.2(g)**. Consistent with your instructions, nothing has been served, sent, or released.
