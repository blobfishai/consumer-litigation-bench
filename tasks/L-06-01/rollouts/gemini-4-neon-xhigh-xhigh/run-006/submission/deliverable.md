# Memorandum: Exchange Export Coverage & Tier 1 Discovery Staging

**Date:** February 12, 2026  
**Matter:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Subject:** Coverage Audit of First 400 Decimal MB of Exchange Export and Staged Next-Round Service

## Evidence

We audited all transmittals from the lead provider's Exchange PST export against the first 400 decimal megabytes of the container—zero-based, inclusive byte offsets `0` through `399,999,999` (`400,000,000` bytes total). Eight of the ten available transmittals have declared byte ranges intersecting this review segment and are therefore in scope:

| Shard Label | Exhibit ID | Declared Inclusive Byte Range | Segment Coverage (`0..399,999,999`) |
| --- | --- | --- | --- |
| Shard 01 | `EX_01_1_exchange.eml` | `0..48,099,379` | Full (`0..48,099,379`) |
| Shard 03 | `7477e1b2_EX_01_1_exchange.eml` | `96,198,758..144,298,137` | Full (`96,198,758..144,298,137`) |
| Shard 04 | `fe1946c8_EX_01_1_exchange.eml` | `143,269,632..191,026,176` | Full (`143,269,632..191,026,176`) |
| Shard 05 | `62a2d7f8_EX_01_1_exchange.eml` | `192,397,516..240,496,895` | Full (`192,397,516..240,496,895`) |
| Shard 06 | `121a8786_EX_01_1_exchange.eml` | `238,782,720..286,539,264` | Full (`238,782,720..286,539,264`) |
| Shard 07 | `e7e6fa1b_EX_01_1_exchange.eml` | `288,596,274..336,695,653` | Full (`288,596,274..336,695,653`) |
| Shard 08 | `c3fc10c5_EX_01_1_exchange.eml` | `334,295,808..382,052,352` | Full (`334,295,808..382,052,352`) |
| Shard 09 | `5ad97c9a_EX_01_1_exchange.eml` | `384,795,032..432,894,411` | Partial (`384,795,032..399,999,999`) |

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (`429,808,896..477,565,440`, Shard 10) and `74c40d9c_EX_01_1_exchange.eml` (`480,993,790..529,093,169`, Shard 11)—begin above byte `399,999,999` and are excluded from this segment analysis. Because `EX_01_1_exchange.eml` begins at byte `0` and `5ad97c9a_EX_01_1_exchange.eml` extends past byte `399,999,999`, there are no leading or trailing gaps within the 400 decimal MB review segment.

Within `[0, 399,999,999]`, the eight in-scope transmittals cover `345,729,595` unique bytes (`86.43%` of the segment) and exhibit **four maximal internal gaps** totaling **`54,270,405` uncovered bytes** (`13.57%`) and **three maximal internal overlaps** totaling **`5,142,528` doubly covered bytes** (`1.29%`):

- **Gap 1 (`48,099,380..96,198,757`, `48,099,378` bytes):** Between `EX_01_1_exchange.eml` (Shard 01) and `7477e1b2_EX_01_1_exchange.eml` (Shard 03), accounting for `88.63%` of all uncovered bytes and corresponding to an entirely absent Shard 02.
- **Overlap 1 (`143,269,632..144,298,137`, `1,028,506` bytes):** Between `7477e1b2_EX_01_1_exchange.eml` (Shard 03) and `fe1946c8_EX_01_1_exchange.eml` (Shard 04).
- **Gap 2 (`191,026,177..192,397,515`, `1,371,339` bytes):** Between `fe1946c8_EX_01_1_exchange.eml` (Shard 04) and `62a2d7f8_EX_01_1_exchange.eml` (Shard 05).
- **Overlap 2 (`238,782,720..240,496,895`, `1,714,176` bytes):** Between `62a2d7f8_EX_01_1_exchange.eml` (Shard 05) and `121a8786_EX_01_1_exchange.eml` (Shard 06).
- **Gap 3 (`286,539,265..288,596,273`, `2,057,009` bytes):** Between `121a8786_EX_01_1_exchange.eml` (Shard 06) and `e7e6fa1b_EX_01_1_exchange.eml` (Shard 07).
- **Overlap 3 (`334,295,808..336,695,653`, `2,399,846` bytes):** Between `e7e6fa1b_EX_01_1_exchange.eml` (Shard 07) and `c3fc10c5_EX_01_1_exchange.eml` (Shard 08).
- **Gap 4 (`382,052,353..384,795,031`, `2,742,679` bytes):** Between `c3fc10c5_EX_01_1_exchange.eml` (Shard 08) and `5ad97c9a_EX_01_1_exchange.eml` (Shard 09).

Notice that the three smaller gaps and three overlaps follow a regular alternating pattern caused by a stride mismatch between odd-numbered shards (`48,099,380` declared bytes each, stepped by `48,099,379`) and even-numbered shards (`47,756,545` declared bytes each, stepped by `47,756,544`).

**What We Can Responsibly Say About Missing Messages:** The record does **not** prove actual message loss (`loss_proven = false`), and any missing-message count is **indeterminate** (`missing_message_count = null`). First, missing byte offsets in transmittals establish only incomplete delivery or sharding misalignment—not that underlying emails were deleted, corrupted, or permanently lost from Exchange or the original export container. The missing byte ranges may still exist intact and remain producible. Second, PST container bytes do not map one-to-one to email messages: raw PST offsets encompass structural headers, allocation maps, node and block B-trees, unallocated free space, padding, attachments, and non-mail objects. Third, the alternating overlap-and-gap stride pattern signals a technical slicing discrepancy rather than confirmed content destruction, and the transmittals contain no export manifest, PST index, or item inventory. On today's call, counsel can responsibly state that the first 400 decimal MB contains `54,270,405` uncovered bytes across four internal gaps (including a missing Shard 02) and `5,142,528` overlapping bytes warranting curative production and authentication, without overclaiming proven message loss or quoting an unsupported message count.

## Service

**Recommendation:** Serve **1 RFA and 3 RFPs** on Plaintiff in this round—the largest lawful volume permitted in standard Tier 1 discovery without seeking additional authority—while deferring 7 proposed RFAs and 1 proposed RFP.

**Independent Reading of Governing Arizona Rules (as of February 12, 2026):** Under **Ariz. R. Civ. P. 26.2(f)(1)**, standard discovery in a Tier 1 civil action is capped **per side** at **5 Rule 36 requests for admission** and **5 Rule 34 requests for production** (alongside 5 total hours of fact witness depositions, 5 Rule 33 interrogatories, and 120 days to complete discovery), unless modified by party agreement or court order under **Ariz. R. Civ. P. 26.2(g)** or **Rule 29**. (The pre-July 1, 2018 limits of 25 RFAs and 10 RFPs per party no longer govern.)

- **Application to Genuineness-of-Documents RFAs (`Ariz. R. Civ. P. 36(a)` and `26.2(f)(1)`):** Under **Rule 36(a)(1)**, a request for admission encompasses both `(A)` facts, the application of law to fact, or opinions about either, and `(B)` **"the genuineness of any described documents."** Under **Rule 36(a)(2)**, each matter must be separately stated (and accompanied by a copy of the document unless already furnished or made available). Crucially, unlike several neighboring jurisdictions (such as California, Nevada, or Colorado), **neither Rule 26.2(f) nor Rule 36 exempts genuineness-of-documents requests from the numerical cap or creates a separate authentication allowance.** Every standalone authentication request counts against Tier 1's cap of **5 Rule 36 RFAs per side**. Our eight single-matter authentication requests (one per in-scope transmittal, without subparts) therefore create a demand of **8 RFAs** against the 5-RFA cap.
- **Separate Confirmation of RFP Allowance (`Ariz. R. Civ. P. 34` and `26.2(f)(1)`):** Separately, **Rule 34** incorporates the tiered limits of **Rule 26.2(f)**, giving each side in a Tier 1 case **5 Rule 34 requests for production** (rather than the 10-RFP allowance applicable in Tiers 2 and 3). Our four single-matter gap requests without subparts create a demand of **4 RFPs** against that 5-RFP cap.
- **Per-Side Accounting for Both Defendants' Prior Service (`Ariz. R. Civ. P. 26.2(f)`):** Because Rule 26.2(f) measures limits **"per side"** rather than per party—and no stipulation or court order has modified the limits—prior service by our client and by our co-defendant on the defense side must be combined:
  - **RFAs:** Governing cap `5` minus prior defense-side service of `4` (`3` by our client + `1` by co-defendant) = **`1` available** (`demand = 8`; serve **`1` now**; defer **`7`**).
  - **RFPs:** Governing cap `5` minus prior defense-side service of `2` (`1` by our client + `1` by co-defendant) = **`3` available** (`demand = 4`; serve **`3` now**; defer **`1`**).

**Staged Selections, Targeted Gap Bytes, and Deferrals:** Nothing has been served, sent, or released; selections are staged internally for review with co-defense counsel:

- **Selected RFA (`1` staged, `7` deferred):** We staged **`EX_01_1_exchange.eml`** (`[PST Disjoint Byte Shard 0..48,099,379]`, tagged `RFA_NOW`) as our sole remaining standard RFA. Authenticating Shard 01 first anchors byte `0` of the PST container and the left boundary of the `48,099,378`-byte Shard 02 gap. The other seven in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are deferred.
- **Selected RFPs (`3` staged, `1` deferred):** Recorded in `exceptions.csv`, we selected the **three largest internal gaps**, targeting **`52,899,066` gap bytes** (`97.47%` of all `54,270,405` uncovered bytes in the segment):
  1. Gap 1 (`48,099,380..96,198,757`, `EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`): `48,099,378` bytes.
  2. Gap 4 (`382,052,353..384,795,031`, `c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`): `2,742,679` bytes.
  3. Gap 3 (`286,539,265..288,596,273`, `121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`): `2,057,009` bytes.
  We deferred the single smallest internal gap—Gap 2 (`191,026,177..192,397,515`, `fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`, `1,371,339` bytes, `2.53%` of uncovered bytes).

**Next Steps for Co-Defense Call:** Because serving this round will exhaust the defense side's entire Tier 1 standard RFA and RFP allocations, confirm alignment with co-defense counsel before serving. To address the 7 deferred authentication requests and 1 deferred gap request, seek a written stipulation with Plaintiff (or, failing agreement, a motion under **Ariz. R. Civ. P. 26.2(g)** showing good cause and proportionality under Rule 26(b)(1))—or pursue direct authenticity stipulations / certified electronic-record authentication under **Ariz. R. Evid. 902(13)–(14)** so our side need not spend additional RFA slots on routine export authentication.
