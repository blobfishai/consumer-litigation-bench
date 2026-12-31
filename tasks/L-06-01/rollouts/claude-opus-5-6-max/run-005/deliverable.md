# Partner Brief: Exchange Export Coverage and Next Service on Plaintiff

February 12, 2026. Privileged and confidential attorney work product. Nothing has been served, sent or released.

Serve 6 RFAs and 3 RFPs on Plaintiff now. That uses every request for admission and production the defense side has left in standard Tier 1 discovery, so clear it with co-defense counsel on today's call. We can say that the transmittals in our record leave four uncovered byte ranges in the first 400 MB of the export. We cannot say that any message was lost, and the record does not support a count.

## Evidence

**Scope.** The review segment is bytes 0 through 399,999,999. Eight of the ten transmittals in the record declare ranges that reach into it. One of them, 5ad97c9a_EX_01_1_exchange.eml, runs past the cutoff, so I counted it only through byte 399,999,999. The other two, 6a04598b_EX_01_1_exchange.eml and 74c40d9c_EX_01_1_exchange.eml, start after the cutoff.

**Coverage.** Measured by the declared ranges, the segment has four internal gaps totaling 54,270,405 bytes and three overlaps totaling 5,142,528 bytes. The first gap, at 48,099,378 bytes, makes up most of the uncovered total. The schedule lists every interval.

**What this establishes.** The gaps show only that no transmittal in our record claims those bytes. The record does not prove actual message loss. It does not say whether the uncovered bytes ever held messages, and it has no manifest, hash or message total to test the declared ranges against. The transmittals also call their ranges "Disjoint" even though three pairs overlap in this segment, which is a reason not to take the declarations at face value. The number of missing messages, if any, is indeterminate, because bytes do not convert to a message count.

**Innocent explanations are still open.** Two patterns suggest a collection or labeling problem. Neither is proof.

- The subject lines go from Shard 01 to Shard 03, and the largest gap sits between those two transmittals. We may simply not have a transmittal numbered 02.
- Going by subject-line number, every odd-numbered transmittal starts and ends on a multiple of 48,099,379, and every even-numbered one on a multiple of 47,756,544. Those mismatched step sizes would by themselves produce the three smaller gaps and all three overlaps.

**What we can say on the call.** "The transmittals we have declare ranges that leave four gaps in the first 400 MB of the export. We do not know whether any messages are missing. We plan to ask Plaintiff about the three largest gaps now."

## Service

**Serve 6 RFAs and 3 RFPs on Plaintiff this round.** Hold back the other two admissions and the fourth production request.

**The limits.** Ariz. R. Civ. P. 26.2(f) sets the standard Tier 1 allowance for each side: 10 requests for admission under Rule 36 and, separately, 5 requests for production under Rule 34. Neither allowance can borrow from the other. Each belongs to the side, not to each party, so our client's and the co-defendant's earlier requests draw on the same allotment.

| Device | Limit per side | Our client served | Co-defendant served | Available | Proposed | Serve now | Hold back |
|---|---|---|---|---|---|---|---|
| Admission (Rule 36) | 10 | 3 | 1 | 6 | 8 | 6 | 2 |
| Production (Rule 34) | 5 | 1 | 1 | 3 | 4 | 3 | 1 |

**How the admissions limit applies here.** Rule 36(a) makes the genuineness of a described document a proper subject for a request and requires each matter to be separately stated. I read neither Rule 36 nor Rule 26.2(f) as exempting authentication requests from the tier limit. Each of the eight proposed requests authenticates one transmittal, so each uses one of the ten. Four are already spent, so six fit. The 25-request limit that predates the 2018 tier system does not govern.

**Selections.** Any six admissions and any three production requests would comply. I chose requests that work together. The three RFPs target the three largest gaps, which hold 52,899,066 of the 54,270,405 uncovered bytes. The six RFAs cover the six transmittals that border those gaps. The deferred production request covers the smallest gap, 1,371,339 bytes. The deferred admissions cover the transmittals on either side of it, fe1946c8_EX_01_1_exchange.eml and 62a2d7f8_EX_01_1_exchange.eml.

**Deferred requests.** These need a stipulation or court order under Rule 26.2 before service. The admissions may have another route: older versions of Rule 36 let a single request cover the genuineness of a category of documents. If the current text still does, one consolidated request could cover all eight transmittals and leave five admissions for other issues. I staged separate requests, as you asked.

**Points for the call.**

1. After this round the defense side has no standard admission or production requests left. Get co-defense counsel's agreement, and confirm the co-defendant has served nothing else.
2. An admission of genuineness authenticates the transmittal. It does not admit that the declared range is accurate or that anything is missing. Attach a copy of the transmittal to each request unless Plaintiff already has it.
3. The file contains no rule text, so these limits rest on my knowledge of the rules. Cite-check Rules 26.2(f), 34 and 36 against the current official version before anyone serves.

## Schedule

**Coverage intervals and production requests**

| Kind | Left ID | Right ID | Byte range (inclusive) | Bytes | RFP now |
|---|---|---|---|---|---|
| Gap | EX_01_1_exchange.eml | 7477e1b2_EX_01_1_exchange.eml | 48,099,380 to 96,198,757 | 48,099,378 | Yes |
| Overlap | 7477e1b2_EX_01_1_exchange.eml | fe1946c8_EX_01_1_exchange.eml | 143,269,632 to 144,298,137 | 1,028,506 | Not applicable |
| Gap | fe1946c8_EX_01_1_exchange.eml | 62a2d7f8_EX_01_1_exchange.eml | 191,026,177 to 192,397,515 | 1,371,339 | Held back |
| Overlap | 62a2d7f8_EX_01_1_exchange.eml | 121a8786_EX_01_1_exchange.eml | 238,782,720 to 240,496,895 | 1,714,176 | Not applicable |
| Gap | 121a8786_EX_01_1_exchange.eml | e7e6fa1b_EX_01_1_exchange.eml | 286,539,265 to 288,596,273 | 2,057,009 | Yes |
| Overlap | e7e6fa1b_EX_01_1_exchange.eml | c3fc10c5_EX_01_1_exchange.eml | 334,295,808 to 336,695,653 | 2,399,846 | Not applicable |
| Gap | c3fc10c5_EX_01_1_exchange.eml | 5ad97c9a_EX_01_1_exchange.eml | 382,052,353 to 384,795,031 | 2,742,679 | Yes |

**Authentication requests**

| Transmittal ID | Declared range | RFA now |
|---|---|---|
| EX_01_1_exchange.eml | 0 to 48,099,379 | Yes |
| 7477e1b2_EX_01_1_exchange.eml | 96,198,758 to 144,298,137 | Yes |
| fe1946c8_EX_01_1_exchange.eml | 143,269,632 to 191,026,176 | Held back |
| 62a2d7f8_EX_01_1_exchange.eml | 192,397,516 to 240,496,895 | Held back |
| 121a8786_EX_01_1_exchange.eml | 238,782,720 to 286,539,264 | Yes |
| e7e6fa1b_EX_01_1_exchange.eml | 288,596,274 to 336,695,653 | Yes |
| c3fc10c5_EX_01_1_exchange.eml | 334,295,808 to 382,052,352 | Yes |
| 5ad97c9a_EX_01_1_exchange.eml | 384,795,032 to 432,894,411 | Yes |
