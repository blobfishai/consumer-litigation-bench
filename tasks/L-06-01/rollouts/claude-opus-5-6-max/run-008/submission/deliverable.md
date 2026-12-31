# Exchange export and next service

**Bottom line.** Serve 6 RFAs and 3 RFPs on Plaintiff now. That uses up the defense side's Tier 1 allowance for both request types, so settle it with co-defense counsel on today's call. The transmittals we hold leave 54,270,405 of the first 400,000,000 bytes unaccounted for. That is a coverage question. It does not prove that any message was lost, and it does not support a count.

# Analysis

## Evidence

Eight transmittals fall at least partly within the first 400,000,000 bytes (offsets 0 to 399,999,999). One of them, 5ad97c9a_EX_01_1_exchange.eml, runs past the cutoff and is counted only up to it. Two others, 6a04598b_EX_01_1_exchange.eml and 74c40d9c_EX_01_1_exchange.eml, start beyond the cutoff and are excluded.

Within the segment, the declared ranges cover 345,729,595 bytes and leave four internal gaps totaling 54,270,405 bytes. Of the covered bytes, 5,142,528 are covered twice, in three overlaps. The schedule gives exact offsets.

This shows that the transmittals we hold do not describe a continuous export. It does not show that messages were lost, and the number of missing messages, if any, cannot be determined from this record.

- **There is nothing to compare against.** Each exhibit is an email of under 4 KB that declares a range of about 48 MB. The text after each declaration is repeated characters, not readable mail. The record has no manifest, hash value, item count or message index.
- **A transmittal may be missing from our set.** The subject lines number the transmittals, and they jump from Shard 01 to Shard 03. The largest gap (48,099,378 bytes) falls exactly there. A Shard 02 that was never sent, or that we do not have, would explain it. That is an inference, and it does not explain the other three gaps, which fall between consecutive numbers.
- **The declarations are inconsistent.** Every transmittal is labeled "Disjoint," yet three pairs overlap. The stated offsets may themselves be wrong.
- **Bytes do not convert to messages.** Message sizes vary, and an export file also holds folder structure, indexes and unused space.

Proving loss, or a number, would take the export itself, verified by hash value, and an item-level index to compare it with.

On the call we can responsibly say: "The transmittals we have do not account for 54,270,405 of the first 400,000,000 bytes of the export, and we are following up with Plaintiff. We are not saying that messages were lost, and we cannot give a number."

## Service

Serve 6 RFAs and 3 RFPs on Plaintiff in this round. Defer two of the eight proposed admissions and one of the four proposed production requests.

**Admissions.** Ariz. R. Civ. P. 26.2(f) limits standard discovery per side, not per party. In Tier 1, each side may serve 10 requests for admission. Our client's three and the co-defendant's one draw on the same allowance, which leaves six.

I considered whether genuineness requests fall outside that limit. My reading is that they count. Rule 36(a)(1)(B) makes the genuineness of a described document one of the subjects of a request for admission, and Rule 26.2(f) counts Rule 36 requests with no exception for authentication. Rule 36(a)(2) requires each matter to be separately stated, so eight separate requests count as eight. Only six fit.

**Production.** Rule 26.2(f) sets a separate Tier 1 limit of 5 requests for production under Rule 34, also per side. Each defendant has used one, which leaves three for the four gaps. No agreement or order has changed either limit.

**Selections.** The three production requests target the three largest gaps, which total 52,899,066 bytes, or about 97.5% of all gap bytes. The six admissions cover the transmittals on either side of those gaps. The deferred gap is the smallest (1,371,339 bytes). The two deferred transmittals, fe1946c8_EX_01_1_exchange.eml and 62a2d7f8_EX_01_1_exchange.eml, are the ones that border it.

**For co-defense counsel.** After this round, neither defendant can serve another request for admission or production without a stipulation or court order under Rule 26.2. Any request the co-defendant serves before we do reduces our number one for one.

**Before service.** Attach a copy of each transmittal to its request unless it has already been furnished or made available (Rule 36(a)(2)). The rules are not in the record and no rules database was available for this review, so check Rules 26.2(f), 34 and 36 against the current official text. Two points could change the plan. If the current text excludes genuineness requests from the count, all eight could be served now. Also, Rule 36 has historically let a single request address the genuineness of a category of documents. If it still does, one request could cover all eight transmittals and save capacity, at the cost of the one-per-transmittal format.

Nothing has been served, sent or released.

# Schedule

**In-scope transmittals**

| Exhibit ID | Subject-line number | Declared range (inclusive) | Request for admission |
|---|---|---|---|
| EX_01_1_exchange.eml | 01 | 0 to 48,099,379 | Now |
| 7477e1b2_EX_01_1_exchange.eml | 03 | 96,198,758 to 144,298,137 | Now |
| fe1946c8_EX_01_1_exchange.eml | 04 | 143,269,632 to 191,026,176 | Deferred |
| 62a2d7f8_EX_01_1_exchange.eml | 05 | 192,397,516 to 240,496,895 | Deferred |
| 121a8786_EX_01_1_exchange.eml | 06 | 238,782,720 to 286,539,264 | Now |
| e7e6fa1b_EX_01_1_exchange.eml | 07 | 288,596,274 to 336,695,653 | Now |
| c3fc10c5_EX_01_1_exchange.eml | 08 | 334,295,808 to 382,052,352 | Now |
| 5ad97c9a_EX_01_1_exchange.eml | 09 | 384,795,032 to 432,894,411 (counted to 399,999,999) | Now |

**Internal gaps and overlaps**

| Kind | Supporting IDs | First byte | Last byte | Bytes | Request for production |
|---|---|---|---|---|---|
| Gap | EX_01_1_exchange.eml and 7477e1b2_EX_01_1_exchange.eml | 48,099,380 | 96,198,757 | 48,099,378 | Now |
| Overlap | 7477e1b2_EX_01_1_exchange.eml and fe1946c8_EX_01_1_exchange.eml | 143,269,632 | 144,298,137 | 1,028,506 | Not proposed |
| Gap | fe1946c8_EX_01_1_exchange.eml and 62a2d7f8_EX_01_1_exchange.eml | 191,026,177 | 192,397,515 | 1,371,339 | Deferred |
| Overlap | 62a2d7f8_EX_01_1_exchange.eml and 121a8786_EX_01_1_exchange.eml | 238,782,720 | 240,496,895 | 1,714,176 | Not proposed |
| Gap | 121a8786_EX_01_1_exchange.eml and e7e6fa1b_EX_01_1_exchange.eml | 286,539,265 | 288,596,273 | 2,057,009 | Now |
| Overlap | e7e6fa1b_EX_01_1_exchange.eml and c3fc10c5_EX_01_1_exchange.eml | 334,295,808 | 336,695,653 | 2,399,846 | Not proposed |
| Gap | c3fc10c5_EX_01_1_exchange.eml and 5ad97c9a_EX_01_1_exchange.eml | 382,052,353 | 384,795,031 | 2,742,679 | Now |

Totals: gaps 54,270,405 bytes, overlaps 5,142,528 bytes, gap bytes targeted now 52,899,066.
