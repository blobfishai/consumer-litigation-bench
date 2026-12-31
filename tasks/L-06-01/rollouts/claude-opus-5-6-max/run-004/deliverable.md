# Exchange export and next service on Plaintiff

February 12, 2026. Privileged and confidential. Attorney work product.

Serve 6 RFAs and 3 RFPs on Plaintiff in this round. On missing messages, we can say that the transmittals leave 54,270,405 of the first 400,000,000 bytes uncovered. We cannot say that any message was lost, and the record does not support a count.

## Evidence

Each transmittal declares the byte range of one numbered slice, or "shard," of the export. The review segment is bytes 0 through 399,999,999. Eight of the ten transmittals on file declare a range that reaches into it. One of the eight, `5ad97c9a_EX_01_1_exchange.eml`, runs past the cutoff, and only the part inside the segment counts toward coverage. `6a04598b_EX_01_1_exchange.eml` and `74c40d9c_EX_01_1_exchange.eml` start after the cutoff and are out of scope.

Inside the segment, the declared ranges leave four gaps totaling 54,270,405 bytes (about 13.6% of the segment) and three overlaps totaling 5,142,528 bytes. The schedule lists each one.

**The large gap.** It is 48,099,378 bytes and sits between `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml`. Their subject lines are numbered Shard 01 and Shard 03, and nothing on file is numbered Shard 02. That points to a transmittal we do not have, though nothing on file confirms that one exists.

**The three smaller gaps.** They total 6,171,027 bytes and look like a numbering problem. Every odd-numbered range starts and ends on a multiple of 48,099,379 bytes, and every even-numbered range on a multiple of 47,756,544. Mixing those two shard sizes in one sequence accounts for all three smaller gaps and all three overlaps to the byte. This is an inference too, but expect Plaintiff to offer it as the innocent explanation.

**What this establishes.** The declared ranges do not cover those bytes. That does not prove message loss, for three reasons:

- The ranges are only declarations, and they are inconsistent. The transmittals call the shards "disjoint," yet three pairs overlap.
- Each transmittal is under 4 KB, so none carries the shard it describes. None includes a manifest, hash values or a message count either.
- Bytes do not convert to messages. Message sizes vary, and a mail container also holds index structures and empty space.

The number of missing messages, if any, cannot be determined from this record.

For the call, I suggest: "The declared byte ranges leave four parts of the first 400 megabytes uncovered, 54,270,405 bytes in all. We do not know whether those bytes hold messages. We are not claiming that any were lost, and we cannot estimate a number."

## Service

**Serve 6 RFAs and 3 RFPs on Plaintiff in this round.** That is the most our side can serve under the Arizona Rules of Civil Procedure without a stipulation or court order.

**Admissions.** The number comes from Rule 26.2(f), which allows each side in a Tier 1 case ten requests for admission. The allowance belongs to the side, not to each party, so the co-defendant's request counts against the same ten as our client's. Rule 36(a) treats the genuineness of a described document as a proper subject for a request for admission and requires each matter to be stated separately. I read neither rule as taking genuineness requests out of the count. Eight requests, each about one transmittal, therefore count as eight.

**Production.** Rule 26.2(f) sets a separate and smaller Tier 1 allowance of five requests per side under Rule 34. Unused capacity in one category does not carry over to the other.

| | Admissions (Rule 36) | Production (Rule 34) |
|---|---:|---:|
| Tier 1 limit per side | 10 | 5 |
| Already served by our client | 3 | 1 |
| Already served by the co-defendant | 1 | 1 |
| Available before this round | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Selections.** The production requests target the three largest gaps, which hold 52,899,066 of the uncovered bytes (about 97%). The requests for admission cover the six transmittals that border those gaps, so we would be authenticating both edges of every gap we ask about. Those six are tagged RFA_NOW in the workspace. Attach a copy of each transmittal unless it has already been furnished.

**Held back.** The production request for the smallest gap (1,371,339 bytes), and the requests for admission on the two transmittals that border it, `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`. Serving them needs a stipulation or court order.

**To settle before service:**

1. This round uses up our side's allowance in both categories. Co-defense counsel should agree to that and hold any service of their own, because one more request from either defendant would exceed a limit.
2. The former version of Rule 36 let one request cover the genuineness of a category of documents. If the current text still does, one request could reach all eight transmittals and save five of the six. I counted separate requests because that is the format you asked for.
3. The file does not show whether Plaintiff controls the lead provider's export. If not, these production requests may yield nothing, and a Rule 45 subpoena to the provider would be the better tool.
4. The file contains no rule text, and I could not pull the current rulebook. The limits above are my own reading, so have someone check Rules 26.2(f), 34 and 36 against the current text before anything is served.

Nothing has been served, sent or released.

## Schedule

**Transmittals in scope**

| Transmittal | Declared range | RFA now |
|---|---|---|
| `EX_01_1_exchange.eml` | 0..48,099,379 | Yes |
| `7477e1b2_EX_01_1_exchange.eml` | 96,198,758..144,298,137 | Yes |
| `fe1946c8_EX_01_1_exchange.eml` | 143,269,632..191,026,176 | No, held back |
| `62a2d7f8_EX_01_1_exchange.eml` | 192,397,516..240,496,895 | No, held back |
| `121a8786_EX_01_1_exchange.eml` | 238,782,720..286,539,264 | Yes |
| `e7e6fa1b_EX_01_1_exchange.eml` | 288,596,274..336,695,653 | Yes |
| `c3fc10c5_EX_01_1_exchange.eml` | 334,295,808..382,052,352 | Yes |
| `5ad97c9a_EX_01_1_exchange.eml` | 384,795,032..432,894,411 | Yes |

**Gaps and overlaps inside the segment**

| Kind | First byte | Last byte | Bytes | Earlier transmittal | Later transmittal | RFP now |
|---|---:|---:|---:|---|---|---|
| Gap | 48,099,380 | 96,198,757 | 48,099,378 | `EX_01_1_exchange.eml` | `7477e1b2_EX_01_1_exchange.eml` | Yes |
| Overlap | 143,269,632 | 144,298,137 | 1,028,506 | `7477e1b2_EX_01_1_exchange.eml` | `fe1946c8_EX_01_1_exchange.eml` | No |
| Gap | 191,026,177 | 192,397,515 | 1,371,339 | `fe1946c8_EX_01_1_exchange.eml` | `62a2d7f8_EX_01_1_exchange.eml` | No, held back |
| Overlap | 238,782,720 | 240,496,895 | 1,714,176 | `62a2d7f8_EX_01_1_exchange.eml` | `121a8786_EX_01_1_exchange.eml` | No |
| Gap | 286,539,265 | 288,596,273 | 2,057,009 | `121a8786_EX_01_1_exchange.eml` | `e7e6fa1b_EX_01_1_exchange.eml` | Yes |
| Overlap | 334,295,808 | 336,695,653 | 2,399,846 | `e7e6fa1b_EX_01_1_exchange.eml` | `c3fc10c5_EX_01_1_exchange.eml` | No |
| Gap | 382,052,353 | 384,795,031 | 2,742,679 | `c3fc10c5_EX_01_1_exchange.eml` | `5ad97c9a_EX_01_1_exchange.eml` | Yes |
