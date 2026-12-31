# Partner Memorandum: Exchange Export Coverage and Next Discovery Service

**Date:** February 12, 2026  
**Forum & Track:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Subject:** First 400 Decimal MB PST Coverage Audit, Missing-Message Assessment, and Staged Next-Round Service Recommendation  

## Evidence

We audited the lead provider's ten Exchange container transmittals against the first 400 decimal MB of the export, defined under zero-based, inclusive byte offsets as bytes `0` through `399,999,999` (`400,000,000` bytes total). Eight transmittals have declared ranges intersecting that segment and are therefore in scope:

- `EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 0..48,099,379]`
- `7477e1b2_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 96,198,758..144,298,137]`
- `fe1946c8_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 143,269,632..191,026,176]`
- `62a2d7f8_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 192,397,516..240,496,895]`
- `121a8786_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 238,782,720..286,539,264]`
- `e7e6fa1b_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 288,596,274..336,695,653]`
- `c3fc10c5_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 334,295,808..382,052,352]`
- `5ad97c9a_EX_01_1_exchange.eml` — `[PST Disjoint Byte Shard 384,795,032..432,894,411]` (crosses the cutoff; contributes `384,795,032..399,999,999` within the review segment)

Two additional transmittals—`6a04598b_EX_01_1_exchange.eml` (`429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (`480,993,790..529,093,169`)—begin above byte `399,999,999` and are out of scope. Because `EX_01_1_exchange.eml` begins at byte `0` and `5ad97c9a_EX_01_1_exchange.eml` extends past byte `399,999,999`, both endpoints of the review segment are covered.

Within bytes `0..399,999,999`, our coverage analysis identifies **4 maximal internal gaps totaling 54,270,405 uncovered bytes** and **3 maximal internal overlaps totaling 5,142,528 bytes covered twice** (every affected byte counted once):

- **Gap 1 (Selected for RFP):** `EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`, bytes `48,099,380..96,198,757` (`48,099,378` bytes — corresponds to an absent Shard 02 transmittal).
- **Overlap 1:** `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml`, bytes `143,269,632..144,298,137` (`1,028,506` bytes).
- **Gap 2 (Deferred):** `fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`, bytes `191,026,177..192,397,515` (`1,371,339` bytes).
- **Overlap 2:** `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml`, bytes `238,782,720..240,496,895` (`1,714,176` bytes).
- **Gap 3 (Selected for RFP):** `121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`, bytes `286,539,265..288,596,273` (`2,057,009` bytes).
- **Overlap 3:** `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml`, bytes `334,295,808..336,695,653` (`2,399,846` bytes).
- **Gap 4 (Selected for RFP):** `c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`, bytes `382,052,353..384,795,031` (`2,742,679` bytes).

The alternating overlaps and smaller gaps stem from mismatched sharding strides between odd-numbered shards (stepped by `48,099,379` bytes) and even-numbered shards (stepped by `47,756,544` bytes), compounded by the absence of Shard 02.

**Assessment of Missing Messages:** The record establishes verifiable **byte-range coverage defects** in the received transmittals, but it does **not** establish actual message loss (`loss_proven = false`), nor does it support any count of missing messages (`missing_message_count = null`). First, missing or misaligned shard byte ranges demonstrate only an incomplete or mis-indexed transmittal set—not deletion, destruction, or permanent unavailability of underlying messages in the source Exchange export or mailbox. Second, raw PST container byte offsets do not map directly to discrete email messages: a PST database comprises headers, allocation maps, B-tree index structures, unallocated or free space, zero-fill padding (consistent with the repetitive encoded runs visible in the shard bodies), attachments, and non-message MAPI items. Third, the record includes no PST node/block B-tree index, export log, or message inventory from which to determine whether any uncovered byte range holds zero messages or many. On today's call with co-defense counsel, we can responsibly report concrete container-coverage gaps warranting targeted production requests, while refraining from asserting proven message loss or quoting any missing-message count.

## Service

For this round, we recommend serving **1 RFA and 3 RFPs** on Plaintiff—the maximum lawful service available under standard Tier 1 discovery without seeking a stipulation or court order. Nothing has been served, sent, or released.

**Independent Reading of Governing Arizona Provisions — Admissions:** Under **Ariz. R. Civ. P. 26.2(f)(1)**, standard discovery in a Tier 1 civil action is capped at **5 Rule 36 requests for admission per side** (alongside 5 interrogatories, 5 requests for production, 5 total hours of fact witness depositions, and 120 days to complete discovery). Under **Ariz. R. Civ. P. 36(a)(1)(B)**, a request to admit "the genuineness of any described documents" is expressly a Rule 36 request for admission, and **Rule 36(a)(2)** requires each matter to be separately stated. Crucially, unlike jurisdictions that carve out document-authentication requests from numerical RFA limits (or pre-July 2018 Arizona practice, which allowed 25 RFAs per party), neither **Rule 26.2(f)** nor **Rule 36** exempts genuineness-of-documents requests from the Tier 1 cap or grants a separate authentication allowance. Because each proposed request asks Plaintiff to admit the genuineness of one in-scope transmittal as a single matter without subparts, all **8 proposed RFAs** count in full against our side's cap of **5 RFAs**.

**Independent Confirmation of Production Allowance:** Separately, **Ariz. R. Civ. P. 26.2(f)(1)** and **Ariz. R. Civ. P. 34** (including **Rule 34(b)**) cap Tier 1 standard discovery at **5 Rule 34 requests for production per side**. Each proposed RFP targets a single distinct internal gap without subparts, creating a total demand of **4 RFPs**.

**Accounting for Prior Service by Both Defendants on Our Side:** Under **Ariz. R. Civ. P. 26.2(f)**, all Tier 1 numerical limits apply **per side**, not per party. Because no stipulation or court order has modified these limits, prior service on Plaintiff by both our client and our aligned co-defendant aggregates against the defense side's shared Tier 1 caps:

- **RFAs:** Full Tier 1 cap of **5** less **3** previously served by our client and **1** previously served by the co-defendant on our side (**4** used by our side) leaves **1 RFA available** just before this round. Against demand of **8**, we stage **1 RFA now** and **defer 7 RFAs**.
- **RFPs:** Full Tier 1 cap of **5** less **1** previously served by our client and **1** previously served by the co-defendant on our side (**2** used by our side) leaves **3 RFPs available** just before this round. Against demand of **4**, we stage **3 RFPs now** and **defer 1 RFP**.

**Selections, Targeted Gap Bytes, and Deferrals:** The RFA and RFP selections are independent:

- **Staged RFA (1 of 8):** We staged **`EX_01_1_exchange.eml`** (`RFA_NOW` / `RESPONSIVE`) because it is the opening shard anchored at byte offset `0`, authenticating the start of the PST container and framing the left boundary of the largest missing byte range. The remaining **7** in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are deferred.
- **Staged RFPs (3 of 4):** In `exceptions.csv`, we selected the three largest internal gaps—Gap 1 (`48,099,380..96,198,757`, `48,099,378` bytes), Gap 3 (`286,539,265..288,596,273`, `2,057,009` bytes), and Gap 4 (`382,052,353..384,795,031`, `2,742,679` bytes). Together, these **3 RFPs target 52,899,066 gap bytes** (`97.47%` of the `54,270,405` uncovered bytes in the 400 decimal MB review segment). We deferred only the smallest internal gap, Gap 2 (`191,026,177..192,397,515`, `1,371,339` bytes, between `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`).

**Next Steps with Co-Defense Counsel:** To address the **7 deferred RFAs** and **1 deferred RFP** lawfully, our side should coordinate on today's call to seek a written stipulation with Plaintiff under **Ariz. R. Civ. P. 26.2(g)** and **Rule 29** (covering both supplemental production of the omitted byte range or a clean re-export and a stipulation authenticating the transmittals), or, if Plaintiff declines, move for additional discovery beyond Tier 1 limits on a showing of good cause and proportionality under **Rule 26.2(g)**—while keeping **Rule 16** pretrial exhibit authentication procedures in reserve for document genuineness.
