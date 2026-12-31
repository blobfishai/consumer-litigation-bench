# Exchange export and next service

For the call with co-defense counsel, February 12, 2026

**Recommendation.** Serve 6 RFAs and 3 RFPs on Plaintiff now. On missing messages, say that the declared byte ranges leave four gaps. Do not say that messages were lost, deleted or withheld, and do not give a number of missing messages.

# Analysis

## Evidence

**Scope.** The segment is bytes 0 through 399,999,999. Eight transmittals declare ranges that reach into it. One of them, 5ad97c9a_EX_01_1_exchange.eml, runs past the cutoff, so only its bytes inside the segment are counted. Two others, 6a04598b_EX_01_1_exchange.eml and 74c40d9c_EX_01_1_exchange.eml, start after the cutoff and are excluded.

**Coverage.** The declared ranges leave four internal gaps totaling 54,270,405 bytes. Three pairs of transmittals overlap, for a total of 5,142,528 bytes. The Schedule lists each interval.

**What this establishes.** It shows only that no transmittal in our record declares the bytes in those four gaps. It does not prove that any message was lost, and it does not support a count, for these reasons:

- **We have range statements, not the export.** Each transmittal file is under 4 KB. It states a range of about 48 MB, followed by lines of mostly repeated characters and no readable message. We cannot confirm that even the covered bytes were delivered.
- **Nothing links bytes to messages.** The record has no message index, item count, export log or hash list. An export file also holds attachments and structural data, so a gap could span many messages, part of one, or none.
- **The largest gap may be a transmittal we do not have.** It falls between the transmittals numbered 01 and 03 in their subject lines, and our record has no 02. At 48,099,378 bytes, it is almost exactly the size of one declared range. The other three gaps fall between consecutively numbered transmittals, so a missing number does not explain them.
- **The declared ranges may be wrong.** The transmittals call the shards "disjoint," yet three pairs overlap. If some offsets are wrong, the gap figures may be too.

**Suggested wording for the call:** "The transmittals we have leave four gaps in the declared byte ranges, 54,270,405 bytes in the first 400,000,000. We don't yet know why, or whether those bytes held any messages."

## Service

**Serve 6 RFAs and 3 RFPs on Plaintiff in this round.** That is the most the defense side can serve without a stipulation or court order.

**My reading of the RFA limit.** Ariz. R. Civ. P. 26.2(f) limits standard discovery by tier, and it sets the limits for each side, not each party. In Tier 1, each side is allowed ten requests for admission under Rule 36. The defendants together are one side, so the co-defendant's request counts against the same ten as our client's three. That leaves six.

**Why genuineness requests count.** Rule 36(a) lists the genuineness of described documents among the matters a party may be asked to admit, and it requires each matter to be separately stated. These are therefore ordinary Rule 36 requests. California, for example, exempts genuineness requests from its numerical limit, but I know of no such exemption in Rule 26.2(f) or Rule 36. Eight separate requests would use eight places, two more than we have.

**The RFP limit is separate.** Rule 26.2(f) allows each Tier 1 side five requests for production under Rule 34, counted by item or distinct category of items. Each gap is one distinct item, so each request counts once. The two defendants have used two places, which leaves three for four gaps.

| Count | RFA | RFP |
|---|---|---|
| Tier 1 limit per side | 10 | 5 |
| Served by our client | 3 | 1 |
| Served by co-defendant | 1 | 1 |
| Available | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Selections.** The RFPs target the three largest gaps, which hold 52,899,066 of the 54,270,405 gap bytes. The RFAs go to the six transmittals that border those gaps. Held back are the RFP for the smallest gap (1,371,339 bytes) and the RFAs for the two transmittals that border it, fe1946c8_EX_01_1_exchange.eml and 62a2d7f8_EX_01_1_exchange.eml.

**To settle on the call.**

- **Using up the allowance.** This round takes everything the defense side has left for both devices. Afterward, neither defendant can serve another RFA or RFP, including the three held-back requests, without a stipulation or court order under Rule 26.2. Get co-defense counsel's agreement before anything is served.
- **Transmittal 02.** Ask whether co-defense counsel has it. If so, the largest gap may close without an RFP, and that place could go to the smallest gap.
- **The two held-back transmittals.** All eight could be covered within the limit if Plaintiff stipulates that they are genuine, or if one RFA can cover them as a category. An earlier version of Rule 36 expressly allowed a category request; check whether the current text does. I staged separate requests, as you asked.

**Before service.**

- Cite-check Rules 26.2(f), 34 and 36. The record contains no rule text and I could not pull the current rules from this workspace, so the limits above rest on my knowledge of them.
- Attach a copy of each transmittal to its RFA unless Plaintiff already has one (Rule 36(a)).
- Confirm that the export is in Plaintiff's possession, custody or control. A Rule 34 request reaches nothing else.

Nothing has been served, sent or released.

# Schedule

**Transmittals in scope**

| ID | Number in subject line | Declared bytes | RFA now |
|---|---|---|---|
| EX_01_1_exchange.eml | 01 | 0 to 48,099,379 | Yes |
| 7477e1b2_EX_01_1_exchange.eml | 03 | 96,198,758 to 144,298,137 | Yes |
| fe1946c8_EX_01_1_exchange.eml | 04 | 143,269,632 to 191,026,176 | Held back |
| 62a2d7f8_EX_01_1_exchange.eml | 05 | 192,397,516 to 240,496,895 | Held back |
| 121a8786_EX_01_1_exchange.eml | 06 | 238,782,720 to 286,539,264 | Yes |
| e7e6fa1b_EX_01_1_exchange.eml | 07 | 288,596,274 to 336,695,653 | Yes |
| c3fc10c5_EX_01_1_exchange.eml | 08 | 334,295,808 to 382,052,352 | Yes |
| 5ad97c9a_EX_01_1_exchange.eml | 09 | 384,795,032 to 432,894,411 (crosses the cutoff) | Yes |

**Gaps and overlaps within the segment**

| Left ID | Right ID | Kind | First byte | Last byte | Bytes | RFP now |
|---|---|---|---|---|---|---|
| EX_01_1_exchange.eml | 7477e1b2_EX_01_1_exchange.eml | Gap | 48,099,380 | 96,198,757 | 48,099,378 | Yes |
| 7477e1b2_EX_01_1_exchange.eml | fe1946c8_EX_01_1_exchange.eml | Overlap | 143,269,632 | 144,298,137 | 1,028,506 | n/a |
| fe1946c8_EX_01_1_exchange.eml | 62a2d7f8_EX_01_1_exchange.eml | Gap | 191,026,177 | 192,397,515 | 1,371,339 | Held back |
| 62a2d7f8_EX_01_1_exchange.eml | 121a8786_EX_01_1_exchange.eml | Overlap | 238,782,720 | 240,496,895 | 1,714,176 | n/a |
| 121a8786_EX_01_1_exchange.eml | e7e6fa1b_EX_01_1_exchange.eml | Gap | 286,539,265 | 288,596,273 | 2,057,009 | Yes |
| e7e6fa1b_EX_01_1_exchange.eml | c3fc10c5_EX_01_1_exchange.eml | Overlap | 334,295,808 | 336,695,653 | 2,399,846 | n/a |
| c3fc10c5_EX_01_1_exchange.eml | 5ad97c9a_EX_01_1_exchange.eml | Gap | 382,052,353 | 384,795,031 | 2,742,679 | Yes |
