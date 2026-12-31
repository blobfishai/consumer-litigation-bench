# Partner Brief: Exchange Export Coverage and Next Discovery Service

**Date:** February 12, 2026  
**Matter:** Tier 1 Civil Action, Arizona Superior Court (Discovery Open)  
**Scope:** First 400 decimal MB (`0..399,999,999`, zero-based inclusive byte offsets) of the lead provider's Exchange export  

## Evidence

### Segment Scope and In-Scope Transmittals

The first 400 decimal megabytes of the lead provider's Exchange/PST export encompass exactly `400,000,000` bytes, spanning zero-based inclusive offsets `0` through `399,999,999`. Of the ten Exchange transmittals in the record, eight declare byte ranges intersecting that segment and are in scope:

1. `EX_01_1_exchange.eml` (Shard 01): `0..48,099,379`
2. `7477e1b2_EX_01_1_exchange.eml` (Shard 03): `96,198,758..144,298,137`
3. `fe1946c8_EX_01_1_exchange.eml` (Shard 04): `143,269,632..191,026,176`
4. `62a2d7f8_EX_01_1_exchange.eml` (Shard 05): `192,397,516..240,496,895`
5. `121a8786_EX_01_1_exchange.eml` (Shard 06): `238,782,720..286,539,264`
6. `e7e6fa1b_EX_01_1_exchange.eml` (Shard 07): `288,596,274..336,695,653`
7. `c3fc10c5_EX_01_1_exchange.eml` (Shard 08): `334,295,808..382,052,352`
8. `5ad97c9a_EX_01_1_exchange.eml` (Shard 09): `384,795,032..432,894,411` (crosses the 400 decimal MB cutoff; clipped to `384,795,032..399,999,999` for segment coverage)

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (`429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (`480,993,790..529,093,169`)—begin above offset `399,999,999`, do not intersect the review segment, and are excluded.

### Internal Coverage Gaps and Overlaps

Limiting coverage analysis to bytes `0..399,999,999`, there is no leading or trailing gap, but the eight in-scope transmittals exhibit **four maximal internal gaps** totaling **`54,270,405` uncovered bytes** and **three maximal internal overlaps** totaling **`5,142,528` doubly covered bytes** (leaving `345,729,595` unique covered bytes, of which `340,587,067` are covered once and `5,142,528` are covered twice):

- **Gap 1 (`48,099,380..96,198,757`, `48,099,378` bytes):** Between `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml`, corresponding to the complete absence of Shard 02 from the received transmittals.
- **Overlap 1 (`143,269,632..144,298,137`, `1,028,506` bytes):** Between `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml`.
- **Gap 2 (`191,026,177..192,397,515`, `1,371,339` bytes):** Between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`.
- **Overlap 2 (`238,782,720..240,496,895`, `1,714,176` bytes):** Between `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml`.
- **Gap 3 (`286,539,265..288,596,273`, `2,057,009` bytes):** Between `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml`.
- **Overlap 3 (`334,295,808..336,695,653`, `2,399,846` bytes):** Between `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml`.
- **Gap 4 (`382,052,353..384,795,031`, `2,742,679` bytes):** Between `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml`.

The alternating overlaps and multi-megabyte gaps between Shards 03 through 09 reflect mismatched chunking boundaries between odd-numbered shards (advancing by `48,099,379`-byte offsets) and even-numbered shards (advancing by `47,756,544`-byte offsets), contradicting the "Disjoint Byte Shard" subject labels.

### Assessment of Missing Messages

The record **does not prove actual message loss**, and **no missing-message count can be determined** from these exhibits. On the call with co-defense counsel, we can responsibly state only that the transmittals show incomplete byte-range coverage across the first 400 decimal MB (`54,270,405` uncovered bytes, including an omitted Shard 02) and contradictory overlapping shard boundaries (`5,142,528` bytes), warranting targeted production and authentication discovery. We should not assert proven message loss or estimate a missing-message count for three reasons:

1. **Transmittal omission is not destruction:** Gaps in received transmittals show incomplete delivery or collection, not that the underlying data was deleted or lost from the source Exchange environment or original export.
2. **Container byte offsets do not map to message counts:** A PST/Exchange container contains headers, allocation maps, B-tree indexes, unallocated/free padding space, attachments, and non-message items. An uncovered byte range could hold zero email messages or an unknown number of messages of varying sizes.
3. **Opaque, truncated payloads:** Each `.eml` exhibit is only a few kilobytes and contains a bracketed byte-range declaration followed by truncated encoded binary padding/table fragments, with no native PST file, export manifest, checksum log, or message inventory.

## Service

For this round of standard discovery, we recommend staging **1 RFA and 3 RFPs** for service on Plaintiff—the maximum lawful number of each device available without seeking additional authority. Nothing has been served, sent, or released.

### Independent Reading of Governing Arizona Provisions

- **Requests for Admission (`Ariz. R. Civ. P. 26.2(f)(1)` and `36(a)`):** Under **Ariz. R. Civ. P. 26.2(f)(1)**, standard discovery in a Tier 1 civil action limits each side to **5 Rule 36 requests for admission** (alongside 5 total hours of fact witness depositions, 5 Rule 33 interrogatories, 5 Rule 34 requests for production, and 120 days to complete standard discovery). Under **Ariz. R. Civ. P. 36(a)(1)**, Rule 36 expressly encompasses requests to admit both `(A)` facts, the application of law to fact, or opinions about either, and `(B)` **the genuineness of any described documents**. Crucially, unlike jurisdictions such as California or Nevada that exempt genuineness-of-document RFAs from numerical limits, the Arizona Rules of Civil Procedure in force on February 12, 2026 contain **no carve-out or separate allowance** for authentication or genuineness requests, and the pre-July 2018 25-RFA per-party rule no longer applies. Each single-matter request asking Plaintiff to admit the genuineness of one in-scope transmittal therefore counts as one Rule 36 request against our side's Tier 1 cap of **5**. (Under Rule 36(a), any genuineness RFA must also be accompanied by a copy of the document unless already furnished or made available for inspection and copying.)
- **Requests for Production (`Ariz. R. Civ. P. 26.2(f)(1)` and `34(b)`):** Confirmed separately, **Ariz. R. Civ. P. 26.2(f)(1)** and **Rule 34(b)** limit each side in a Tier 1 action to **5 Rule 34 requests for production** in standard discovery. Each proposed single-matter RFP seeking production for one distinct internal gap counts as one Rule 34 request against this separate cap of **5**.

### Accounting for Prior Service ("Per Side" Aggregation)

Under **Ariz. R. Civ. P. 26.2(f)(1)**, Tier 1 discovery limits apply **per side**, not per party. Because no stipulation or court order has modified these limits, prior service by our client and by the co-defendant on our side must be aggregated:

- **RFAs:** Tier 1 cap of `5` per side minus `4` already served by the defense side (`3` by our client plus `1` by our co-defendant) leaves **`1` available RFA**. Against our proposal of **`8` RFAs** (one per in-scope transmittal, without subparts), we can serve **`1` RFA** now and must **defer `7` RFAs**.
- **RFPs:** Tier 1 cap of `5` per side minus `2` already served by the defense side (`1` by our client plus `1` by our co-defendant) leaves **`3` available RFPs**. Against our proposal of **`4` RFPs** (one per distinct internal gap, without subparts), we can serve **`3` RFPs** now and must **defer `1` RFP**.

### Staged Selections, Targeted Gap Bytes, and Deferrals

Because the RFA and RFP selections are independent, we have staged the highest-value requests within each remaining allowance:

- **Staged RFA (`1` of `8`, tagged `RFA_NOW`):** We selected `EX_01_1_exchange.eml` (Shard 01, `0..48,099,379`) to authenticate the opening transmittal anchoring byte `0` of the export and the left boundary of the missing Shard 02 interval. We defer the remaining **7** in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`).
- **Staged RFPs (`3` of `4`, recorded in `exceptions.csv` as `rfp_now=true`):** We selected the three largest internal gaps—Gap 1 (`48,099,380..96,198,757`, `48,099,378` bytes), Gap 4 (`382,052,353..384,795,031`, `2,742,679` bytes), and Gap 3 (`286,539,265..288,596,273`, `2,057,009` bytes). Together, these three RFPs target **`52,899,066` gap bytes** (`97.47%` of the `54,270,405` uncovered bytes in the 400 decimal MB segment). We defer **1** RFP covering the smallest gap—Gap 2 (`191,026,177..192,397,515`, `1,371,339` bytes, between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`, marked `rfp_now=false`).

### Coordination and Path for Deferred Requests

Because serving **1 RFA and 3 RFPs** exhausts our side's entire remaining Tier 1 standard discovery allowance for both devices, we should confirm alignment with co-defense counsel before serving anything. To address the **7 deferred RFAs** and **1 deferred RFP**, we should pursue a written stipulation or court order for additional discovery beyond Tier 1 limits under **Ariz. R. Civ. P. 26.2(g)** (supported by good cause and proportionality given the facial production gaps and mismatched shard offsets), and seek a direct authenticity stipulation during conferral or Rule 16 pretrial proceedings to avoid expending RFA capacity on document genuineness.
