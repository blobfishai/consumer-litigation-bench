# Memorandum: Exchange Export Coverage and Next Discovery Service

**Date:** February 12, 2026  
**Forum & Track:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Subject:** Coverage Audit of First 400 Decimal MB of Exchange Export, Missing-Message Assessment, and Lawful Service Limits for Next Round of RFAs and RFPs

---

## Evidence

### Scope of Review Segment

We audited all ten Exchange export transmittal exhibits in the record against the first 400 decimal MB of the lead provider's Exchange PST export—exact zero-based, inclusive byte offsets `0` through `399,999,999` (`400,000,000` bytes). Eight transmittals declare byte ranges intersecting this segment and are in scope:

| Order | Exhibit ID | Declared Range (Inclusive) | Segment Coverage |
|---|---|---|---|
| 1 | `EX_01_1_exchange.eml` | `0..48,099,379` | Full (`0..48,099,379`) |
| 2 | `7477e1b2_EX_01_1_exchange.eml` | `96,198,758..144,298,137` | Full (`96,198,758..144,298,137`) |
| 3 | `fe1946c8_EX_01_1_exchange.eml` | `143,269,632..191,026,176` | Full (`143,269,632..191,026,176`) |
| 4 | `62a2d7f8_EX_01_1_exchange.eml` | `192,397,516..240,496,895` | Full (`192,397,516..240,496,895`) |
| 5 | `121a8786_EX_01_1_exchange.eml` | `238,782,720..286,539,264` | Full (`238,782,720..286,539,264`) |
| 6 | `e7e6fa1b_EX_01_1_exchange.eml` | `288,596,274..336,695,653` | Full (`288,596,274..336,695,653`) |
| 7 | `c3fc10c5_EX_01_1_exchange.eml` | `334,295,808..382,052,352` | Full (`334,295,808..382,052,352`) |
| 8 | `5ad97c9a_EX_01_1_exchange.eml` | `384,795,032..432,894,411` | Partial (`384,795,032..399,999,999`) |

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (`429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (`480,993,790..529,093,169`)—begin strictly after byte `399,999,999` and are excluded from the 400 decimal MB review segment.

### Internal Gaps and Overlaps

Although the transmittals are labeled as "Disjoint Byte Shards," coverage across `[0, 399,999,999]` is neither contiguous nor disjoint. There are no leading or trailing boundary gaps (byte `0` and byte `399,999,999` are both covered) and no triple-covered regions. Within the segment, the eight in-scope declarations produce **4 maximal internal gaps totaling `54,270,405` uncovered bytes** (13.57% of the segment) and **3 maximal internal overlaps totaling `5,142,528` bytes covered more than once** (leaving `345,729,595` uniquely covered bytes, or 86.43% of the segment):

1. **Gap 1 (`48,099,380..96,198,757`; `48,099,378` bytes):** Between `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml`, corresponding to the complete omission of Shard 02.
2. **Overlap 1 (`143,269,632..144,298,137`; `1,028,506` bytes):** Between `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml`.
3. **Gap 2 (`191,026,177..192,397,515`; `1,371,339` bytes):** Between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`.
4. **Overlap 2 (`238,782,720..240,496,895`; `1,714,176` bytes):** Between `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml`.
5. **Gap 3 (`286,539,265..288,596,273`; `2,057,009` bytes):** Between `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml`.
6. **Overlap 3 (`334,295,808..336,695,653`; `2,399,846` bytes):** Between `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml`.
7. **Gap 4 (`382,052,353..384,795,031`; `2,742,679` bytes):** Between `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml`.

Structurally, odd-numbered shards step on a `48,099,379`-byte interval while even-numbered shards step on a `47,756,544`-byte interval. That mismatched slicing stride, combined with the omitted Shard 02 transmittal, produces the alternating overlaps and progressively widening gaps.

### Assessment of Missing Messages

The record **does not establish actual message loss** and **does not support any numerical count of missing messages** (`missing_message_count` is indeterminate). We can responsibly advise co-defense counsel—and state in discovery correspondence—only that the transmitted shard declarations leave four specific uncovered byte intervals totaling `54,270,405` bytes within the first 400 decimal MB (along with `5,142,528` bytes of boundary overlap), showing an incomplete and inconsistently sliced transmittal set that warrants targeted production requests. We **cannot** responsibly claim that email messages were destroyed, lost, or even present within the uncovered offsets:

- Raw PST container byte ranges do not map one-to-one to discrete email messages; uncovered byte regions in an Exchange PST file may hold structural headers, allocation maps, B-tree indices, free or unallocated slack space, padding, non-mail items, or compressed fragments.
- The record contains only transmittal emails with declared byte-range headers and opaque encoded body excerpts—no PST directory or message table, no custodial item count, and no export manifest.
- Missing transmittal ranges (including omitted Shard 02 and the three stride-mismatch gaps) may remain completely intact in the source Exchange export or archive and simply have been omitted during sharding or transmission.

---

## Service

**Recommendation:** Serve **1 RFA and 3 RFPs** on Plaintiff in this round—the maximum lawful number without seeking additional authority—while deferring **7 RFAs and 1 RFP** pending party stipulation or court order. Nothing has been served, sent, or released.

### Governing Arizona Rules of Civil Procedure

In force as of February 12, 2026, **Ariz. R. Civ. P. 26.2(f)** establishes presumptive standard discovery limits for Tier 1 civil actions in Arizona Superior Court, and those limits apply **per side**, not per party. All defendants aligned on the defense side share a single Tier 1 allowance unless modified by stipulation or court order under **Ariz. R. Civ. P. 26.2(g)**. Because no agreement or court order has altered the Tier 1 limits here, prior service by both our client and our co-defendant on our side counts against the defense side's shared caps.

- **Requests for Admission (`Ariz. R. Civ. P. 26.2(f)` and `Ariz. R. Civ. P. 36`):** Under **Ariz. R. Civ. P. 26.2(f)**, each side in a Tier 1 action is limited to **5 Rule 36 requests for admission** in total. Under **Ariz. R. Civ. P. 36(a)(1)(B)**, a request asking an opposing party to admit "the genuineness of any described documents" is expressly a Rule 36 request for admission, and under **Ariz. R. Civ. P. 36(a)(2)** each matter must be separately stated (with a copy of the document furnished or made available). Critically, unlike jurisdictions that exempt authentication requests or create a separate genuineness allowance, neither **Ariz. R. Civ. P. 26.2(f)** nor **Ariz. R. Civ. P. 36** carves out genuineness-of-documents requests from the Tier 1 limit of 5 RFAs per side. Each of the eight proposed single-matter authentication RFAs counts directly against the defense side's unified 5-RFA cap.
- **Requests for Production (`Ariz. R. Civ. P. 26.2(f)` and `Ariz. R. Civ. P. 34(b)`):** Production requests under **Ariz. R. Civ. P. 34(b)** are separately governed by **Ariz. R. Civ. P. 26.2(f)**, which caps each side in a Tier 1 action at **5 Rule 34 requests for production** in total. Each proposed gap RFP seeks a single distinct uncovered byte interval without subparts.

### Accounting for Prior Service and Capacity

| Device | Tier 1 Cap (Per Side) | Prior Service (Client + Co-Defendant) | Available Before This Round | Proposed Demand | Serve Now | Defer |
|---|---:|---:|---:|---:|---:|---:|
| Rule 36 RFAs | 5 | 4 (3 + 1) | 1 | 8 | 1 | 7 |
| Rule 34 RFPs | 5 | 2 (1 + 1) | 3 | 4 | 3 | 1 |

### Staged Selections, Gap Bytes Targeted, and Deferral Strategy

- **RFA Staged Now (1 of 8):** We selected and tagged `EX_01_1_exchange.eml` (`RFA_NOW`) for our single available authentication RFA. As the opening shard starting at byte `0` (`0..48,099,379`), it anchors the export's origin and frames the left boundary of the primary missing Shard 02 gap. The remaining **7** in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are deferred.
- **RFPs Staged Now (3 of 4 — `52,899,066` Gap Bytes Targeted):** Recorded in `exceptions.csv`, we selected the three largest internal gaps to recover **97.47%** (`52,899,066` of `54,270,405` uncovered bytes) immediately:
  1. `48,099,380..96,198,757` (`EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`): `48,099,378` bytes.
  2. `382,052,353..384,795,031` (`c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`): `2,742,679` bytes.
  3. `286,539,265..288,596,273` (`121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`): `2,057,009` bytes.
- **RFP Deferred (1 of 4):** We held back the smallest internal gap—`191,026,177..192,397,515` (`fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`, `1,371,339` bytes, or 2.53% of uncovered bytes).
- **Next Steps for Co-Defense Call:** To pursue the **7 deferred RFAs** and **1 deferred RFP**, the defense side should seek a written stipulation from Plaintiff or, failing agreement, move for additional discovery beyond Tier 1 limits under **Ariz. R. Civ. P. 26.2(g)** (and consider addressing exhibit authenticity through joint stipulation or pretrial procedures under **Ariz. R. Civ. P. 16**). All requests remain staged only; nothing has been served or transmitted.
