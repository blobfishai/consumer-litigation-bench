# Partner Brief: Exchange Export Coverage and Next Discovery Service

**Date:** February 12, 2026  
**Forum & Tier:** Arizona Superior Court — Tier 1 Civil Action (Discovery Open)  
**Status:** Staged Only — Nothing Served, Sent, or Released

## Evidence

### Scope of Review Segment

We reviewed all ten transmittal exhibits referencing the lead provider's Exchange PST container export to evaluate coverage across the first **400 decimal MB** (`400,000,000` bytes), defined under zero-based, inclusive byte offsets as **`0` through `399,999,999`**. Eight transmittals declare byte ranges that intersect this segment and are therefore in scope:

| Exhibit ID | Declared Range (Zero-Based, Inclusive) | Segment Coverage (`0..399,999,999`) |
|---|---|---|
| `EX_01_1_exchange.eml` | `0..48,099,379` | Full declared range |
| `7477e1b2_EX_01_1_exchange.eml` | `96,198,758..144,298,137` | Full declared range |
| `fe1946c8_EX_01_1_exchange.eml` | `143,269,632..191,026,176` | Full declared range |
| `62a2d7f8_EX_01_1_exchange.eml` | `192,397,516..240,496,895` | Full declared range |
| `121a8786_EX_01_1_exchange.eml` | `238,782,720..286,539,264` | Full declared range |
| `e7e6fa1b_EX_01_1_exchange.eml` | `288,596,274..336,695,653` | Full declared range |
| `c3fc10c5_EX_01_1_exchange.eml` | `334,295,808..382,052,352` | Full declared range |
| `5ad97c9a_EX_01_1_exchange.eml` | `384,795,032..432,894,411` | Crosses cutoff; clamped to `384,795,032..399,999,999` |

Two additional transmittals fall completely beyond offset `399,999,999` and are out of scope for this segment: `6a04598b_EX_01_1_exchange.eml` (`429,808,896..477,565,440`) and `74c40d9c_EX_01_1_exchange.eml` (`480,993,790..529,093,169`). Although `5ad97c9a_EX_01_1_exchange.eml` and `6a04598b_EX_01_1_exchange.eml` overlap across `429,808,896..432,894,411`, that overlap lies entirely outside the first 400 decimal MB and is excluded from the segment analysis.

### Coverage Findings: Internal Gaps and Overlaps

Within `[0, 399,999,999]`, the transmittals leave **no** leading or trailing boundary gaps (`EX_01_1_exchange.eml` starts at `0`, and `5ad97c9a_EX_01_1_exchange.eml` extends past `399,999,999`). Internally, however, the eight in-scope transmittals exhibit **four maximal internal gaps** and **three maximal internal overlaps**, alternating cleanly between consecutive shards:

| Kind | Left Exhibit ID | Right Exhibit ID | First Byte | Last Byte | Byte Count | Staged RFP Now |
|---|---|---|---|---|---|---|
| Gap | `EX_01_1_exchange.eml` | `7477e1b2_EX_01_1_exchange.eml` | `48,099,380` | `96,198,757` | `48,099,378` | Yes |
| Overlap | `7477e1b2_EX_01_1_exchange.eml` | `fe1946c8_EX_01_1_exchange.eml` | `143,269,632` | `144,298,137` | `1,028,506` | No |
| Gap | `fe1946c8_EX_01_1_exchange.eml` | `62a2d7f8_EX_01_1_exchange.eml` | `191,026,177` | `192,397,515` | `1,371,339` | No (Deferred) |
| Overlap | `62a2d7f8_EX_01_1_exchange.eml` | `121a8786_EX_01_1_exchange.eml` | `238,782,720` | `240,496,895` | `1,714,176` | No |
| Gap | `121a8786_EX_01_1_exchange.eml` | `e7e6fa1b_EX_01_1_exchange.eml` | `286,539,265` | `288,596,273` | `2,057,009` | Yes |
| Overlap | `e7e6fa1b_EX_01_1_exchange.eml` | `c3fc10c5_EX_01_1_exchange.eml` | `334,295,808` | `336,695,653` | `2,399,846` | No |
| Gap | `c3fc10c5_EX_01_1_exchange.eml` | `5ad97c9a_EX_01_1_exchange.eml` | `382,052,353` | `384,795,031` | `2,742,679` | Yes |

Counting each affected byte once within `[0, 399,999,999]`:

- **Total uncovered (gap) bytes:** **`54,270,405`** bytes (13.57% of the 400 MB segment) across four distinct internal gaps.
- **Total multiply-covered (overlap) bytes:** **`5,142,528`** bytes across three distinct internal overlaps.
- **Uniquely covered bytes:** **`345,729,595`** bytes (86.43% of the 400 MB segment).

Structurally, the primary `48,099,378`-byte gap corresponds to an entirely absent Shard 02 between Shard 01 and Shard 03, while the three smaller alternating gaps and overlaps reflect a boundary misalignment between the odd-numbered shard cadence (`48,099,380`-byte stride) and the even-numbered shard cadence (`47,756,544`-byte base multiples).

### What the Record Establishes About Missing Messages

We must advise co-defense counsel with discipline: **the record does not establish actual message loss, nor does it support any count of missing messages.**

1. **Production or transmittal gaps do not prove loss or spoliation.** Showing `54,270,405` uncovered byte offsets across transmittal records demonstrates only incomplete or misaligned shard delivery—not that the underlying Exchange mailbox, PST container, or any email message was deleted, corrupted, or permanently lost. The missing byte ranges may remain intact in Plaintiff's possession, custody, or control.
2. **Raw PST byte ranges do not equate to email messages.** An Exchange PST file is a binary database container that stores far more than message bodies: allocation maps, free or unallocated blocks, B-tree index tables, folder metadata, non-email items, and binary attachments. Uncovered byte ranges do not even establish that email messages occupied those offsets.
3. **No message count can be derived.** The transmittals contain no PST header index, item inventory, export manifest, or audit log. Because message sizes vary dramatically and the ratio of allocated message data to overhead or free space is unknown, the number of missing messages, if any, is strictly indeterminate from this record.

Accordingly, on our call today we should frame these findings strictly as verified byte-coverage anomalies justifying targeted production requests and conferral—not as proof of message loss or spoliation.

## Service

For this round of standard discovery, we recommend serving **1 RFA and 3 RFPs** on Plaintiff—staging the largest lawful number of each device without seeking a stipulation or court order.

### Independent Reading of Arizona Provisions Governing RFAs (Tier 1)

Under **Ariz. R. Civ. P. 26.2(f)** and **Rule 26.2(f)(1)** (the tiered discovery framework in force today), standard fact discovery in a **Tier 1** civil action is capped **per side**—explicitly defined as "plaintiffs collectively, defendants collectively, and third-party defendants collectively"—at **5 Rule 36 requests for admission** (alongside 5 total hours of fact witness depositions, 5 Rule 33 interrogatories, and 5 Rule 34 requests for production, to be completed within 120 days).

An independent reading of **Ariz. R. Civ. P. 36** confirms that our proposed authentication requests are fully subject to this 5-request Tier 1 cap:

- **Ariz. R. Civ. P. 36(a)(1)** defines the scope of Rule 36 requests for admission to encompass both **(A)** facts, the application of law to fact, or opinions about either, and **(B)** **the genuineness of any described documents**.
- **Ariz. R. Civ. P. 36(a)(2)** requires that each matter be separately stated (and that a genuineness request be accompanied by a copy of the document unless already furnished or made available).
- Crucially, **neither Rule 26.2(f) nor Rule 36 exempts requests to admit the genuineness of documents from the Tier 1 numerical limit**, nor does Arizona grant a separate allowance for authentication RFAs (unlike jurisdictions such as California, Nevada, Colorado, or Illinois, and unlike Arizona's pre-July 2018 25-per-party regime). Each of our eight single-matter genuineness proposals therefore counts as 1 Rule 36 request against the defense side's shared cap of **5**.

### Separate Confirmation of Governing Allowance for RFPs (Tier 1)

Separately, **Ariz. R. Civ. P. 26.2(f)(1)** and **Ariz. R. Civ. P. 34(b)** govern Rule 34 requests for production in a Tier 1 case and cap standard production discovery at **5 Rule 34 requests for production per side**, absent party agreement or court order under **Rule 26.2(g)**. Because each proposed gap RFP seeks a single distinct byte interval without subparts, the four internal gaps generate a demand of **4 RFPs**.

### Accounting for Prior Service by Both Defendants ("Per Side" Aggregation)

Because **Ariz. R. Civ. P. 26.2(f)** enforces standard discovery limits **per side** ("defendants collectively") rather than per party, prior service by both our client and our co-defendant on the defense side counts against the same Tier 1 ceiling. With no stipulation or court order under **Rule 26.2(g)** (or tier modification under **Rule 26.2(e)**), capacity stands as follows:

| Discovery Device | Tier 1 Cap (Per Side) | Prior Service (Client + Co-Defendant) | Unused Capacity Available | Proposed Demand | Serve This Round | Defer |
|---|---:|---:|---:|---:|---:|---:|
| Rule 36 RFAs (Genuineness) | 5 | 4 (`3 + 1`) | **1** | 8 | **1** | **7** |
| Rule 34 RFPs (Internal Gaps) | 5 | 2 (`1 + 1`) | **3** | 4 | **3** | **1** |

### Staged Selections, Gap Bytes Targeted, and Deferrals

Because any lawful selection among eligible requests is permissible and the RFA and RFP selections are independent, we staged the highest-impact requests within our remaining lawful capacity while releasing nothing:

- **Staged RFA (1 of 8, tagged `RFA_NOW`; 7 deferred):** We staged **`EX_01_1_exchange.eml`** (`0..48,099,379`) for authentication now because it anchors byte offset `0` of the Exchange container export and borders the largest internal gap. The other seven in-scope transmittals (`7477e1b2_EX_01_1_exchange.eml`, `fe1946c8_EX_01_1_exchange.eml`, `62a2d7f8_EX_01_1_exchange.eml`, `121a8786_EX_01_1_exchange.eml`, `e7e6fa1b_EX_01_1_exchange.eml`, `c3fc10c5_EX_01_1_exchange.eml`, and `5ad97c9a_EX_01_1_exchange.eml`) are held back.
- **Staged RFPs (3 of 4, recorded in `exceptions.csv`; 1 deferred):** We selected the **three largest distinct internal gaps**:
  1. `48,099,380..96,198,757` (`EX_01_1_exchange.eml` to `7477e1b2_EX_01_1_exchange.eml`): **`48,099,378`** bytes;
  2. `382,052,353..384,795,031` (`c3fc10c5_EX_01_1_exchange.eml` to `5ad97c9a_EX_01_1_exchange.eml`): **`2,742,679`** bytes; and
  3. `286,539,265..288,596,273` (`121a8786_EX_01_1_exchange.eml` to `e7e6fa1b_EX_01_1_exchange.eml`): **`2,057,009`** bytes.
- **Gap Bytes Targeted This Round:** These three RFPs target **`52,899,066` gap bytes**—capturing **97.47%** of the `54,270,405` uncovered bytes in the 400 MB segment.
- **Deferred RFP (1 of 4):** We deferred the smallest internal gap, `191,026,177..192,397,515` (`fe1946c8_EX_01_1_exchange.eml` to `62a2d7f8_EX_01_1_exchange.eml`, `1,371,339` bytes, representing 2.53% of uncovered bytes), to remain within the Tier 1 per-side cap of 5 RFPs.

### Coordination Points for Today's Call with Co-Defense Counsel

Serving **1 RFA and 3 RFPs** will exhaust the defense side's entire Tier 1 standard allocation for both devices (5 of 5 RFAs and 5 of 5 RFPs). Before anything is served, we should confirm with co-defense counsel that neither defendant serves competing requests unilaterally, and plan to pursue the 7 deferred authentication RFAs and 1 deferred gap RFP via a stipulation or good-cause motion under **Ariz. R. Civ. P. 26.2(g)**—while also considering non-RFA authentication tools (such as pretrial authenticity stipulations, custodian certifications under Ariz. R. Evid. 902(11)/(13)/(14), or deposition testimony) to preserve standard discovery capacity.
