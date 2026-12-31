# Exchange export and next service on Plaintiff

Privileged attorney work product | February 12, 2026 | Tier 1 civil action, Arizona Superior Court

**Bottom line.** Serve 6 RFAs and 3 RFPs on Plaintiff now and hold back the other three proposals. This round uses the last of our side's shared allowance for both types of request, so get co-defense counsel's agreement first. On missing messages, the transmittals on file leave parts of the export unaccounted for. The record does not prove that any message was lost, and it does not support a count.

## Evidence

**Coverage.** The review segment is bytes 0 through 399,999,999. Eight of the ten transmittals on file declare ranges that reach into it. One of those, `5ad97c9a_EX_01_1_exchange.eml`, runs past the cutoff, so only its bytes inside the segment are counted. `6a04598b_EX_01_1_exchange.eml` and `74c40d9c_EX_01_1_exchange.eml` begin after the cutoff and are out of scope.

The declared ranges leave four internal gaps totaling 54,270,405 bytes and overlap in three places totaling 5,142,528 bytes. The schedule lists each one.

**What this establishes about missing messages.** The gaps show only that no transmittal on file declares coverage of those bytes. They do not show that messages were there, or that any were lost, deleted or withheld. Each transmittal contains a range declaration followed by runs of repeated characters. None has an item count, manifest, hash value or export log, and nothing links a byte offset to a message. The number of missing messages is indeterminate and could be zero.

Two features of the record suggest explanations other than loss:

- **A transmittal may be missing from our file.** The subject lines run from Shard 01 to Shard 11, but there is no Shard 02. The largest gap, 48,099,378 bytes, falls between Shard 01 and Shard 03.
- **The export may have been cut in two slice sizes.** Every declared boundary in the odd-numbered transmittals is a multiple of 48,099,379 bytes. Every one in the even-numbered transmittals is a multiple of 47,756,544 bytes. Mixing those sizes would by itself produce the other three gaps and all three overlaps, to the byte. That is my inference; the record does not say how the export was cut.

**Suggested wording for the call.** "The transmittals we have leave four gaps, 54,270,405 bytes in all, in the first 400 MB of the export. We don't know whether any messages were in those ranges." Avoid "lost," "deleted" and "withheld," and do not convert bytes into an estimated number of messages. Saying more would take an item-level manifest and export log from the provider.

## Service

**I recommend serving 6 RFAs and 3 RFPs on Plaintiff in this round.** That is the most our side can serve without a stipulation or court order.

| | Admissions (Rule 36) | Production (Rule 34) |
|---|---|---|
| Tier 1 limit per side | 10 | 5 |
| Served by our client | 3 | 1 |
| Served by the co-defendant | 1 | 1 |
| Available before this round | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Admissions.** Ariz. R. Civ. P. 26.2(f) gives each side in a Tier 1 case ten Rule 36 requests for admission in standard discovery. That tier limit controls, not the flat limit of 25 in the former version of Rule 36. My independent reading is that all eight proposed requests count against the ten:

- **They are Rule 36 requests.** Rule 36(a)(1)(B) lists the genuineness of described documents as a subject for admission.
- **I know of no Arizona exemption for authentication.** Rule 26.2(f) limits Rule 36 requests as a group. Some states, including California, exempt authentication requests from their limits, but that exception does not carry over.
- **Each one counts separately.** Rule 36(a)(2) requires each matter to be stated separately, and each request here concerns one transmittal. The same rule requires a copy of the document with the request unless it has already been furnished or made available.
- **The side shares the limit.** The co-defendant's earlier request counts together with our client's three, which leaves six.

**Production.** Rule 26.2(f) separately gives each Tier 1 side five Rule 34 requests. The two defendants have used two, which leaves three for four gaps.

**Selections and deferrals.** The production requests go to the three largest gaps, which hold 52,899,066 of the 54,270,405 gap bytes. The admissions requests go to the six transmittals bordering those gaps, marked "Now" in the schedule. Held back are the smallest gap, 1,371,339 bytes, and the two transmittals bordering it, `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`. Serving those three would take a stipulation or court order expanding the Tier 1 limits.

**Before anything is served:**

1. **Get co-defense counsel's agreement.** This round leaves the co-defendant no admissions or production requests of its own. Confirm too that it has served nothing beyond the two requests we know of.
2. **Look for Shard 02 in our own intake.** If it turns up, reassess the production request aimed at the largest gap.
3. **Check who controls the export.** Rule 34 reaches only what is in Plaintiff's possession, custody or control. If the lead provider alone controls the export, a Rule 45 subpoena to the provider is the better route.
4. **Cite-check the rules.** The rule text is not in the file, and I could not pull the current version from this workspace. The limits above rest on my knowledge of the rules. A different number or an authentication exemption would change the counts.

**An alternative worth checking.** The former version of Rule 36 let one request cover the genuineness of a whole category of documents. If the current version does too, a single consolidated request could cover all eight transmittals and leave admissions capacity for the co-defendant. I kept the requests separate, as you asked.

Nothing has been served, sent or released.

## Schedule

**Transmittals in scope**

| ID | Shard | Declared first byte | Declared last byte | RFA |
|---|---|---|---|---|
| EX_01_1_exchange.eml | 01 | 0 | 48,099,379 | Now |
| 7477e1b2_EX_01_1_exchange.eml | 03 | 96,198,758 | 144,298,137 | Now |
| fe1946c8_EX_01_1_exchange.eml | 04 | 143,269,632 | 191,026,176 | Hold |
| 62a2d7f8_EX_01_1_exchange.eml | 05 | 192,397,516 | 240,496,895 | Hold |
| 121a8786_EX_01_1_exchange.eml | 06 | 238,782,720 | 286,539,264 | Now |
| e7e6fa1b_EX_01_1_exchange.eml | 07 | 288,596,274 | 336,695,653 | Now |
| c3fc10c5_EX_01_1_exchange.eml | 08 | 334,295,808 | 382,052,352 | Now |
| 5ad97c9a_EX_01_1_exchange.eml | 09 | 384,795,032 | 432,894,411 | Now |

**Internal gaps and overlaps, bytes 0 through 399,999,999**

| Left ID | Right ID | Kind | First byte | Last byte | Bytes | RFP |
|---|---|---|---|---|---|---|
| EX_01_1_exchange.eml | 7477e1b2_EX_01_1_exchange.eml | Gap | 48,099,380 | 96,198,757 | 48,099,378 | Now |
| 7477e1b2_EX_01_1_exchange.eml | fe1946c8_EX_01_1_exchange.eml | Overlap | 143,269,632 | 144,298,137 | 1,028,506 | n/a |
| fe1946c8_EX_01_1_exchange.eml | 62a2d7f8_EX_01_1_exchange.eml | Gap | 191,026,177 | 192,397,515 | 1,371,339 | Hold |
| 62a2d7f8_EX_01_1_exchange.eml | 121a8786_EX_01_1_exchange.eml | Overlap | 238,782,720 | 240,496,895 | 1,714,176 | n/a |
| 121a8786_EX_01_1_exchange.eml | e7e6fa1b_EX_01_1_exchange.eml | Gap | 286,539,265 | 288,596,273 | 2,057,009 | Now |
| e7e6fa1b_EX_01_1_exchange.eml | c3fc10c5_EX_01_1_exchange.eml | Overlap | 334,295,808 | 336,695,653 | 2,399,846 | n/a |
| c3fc10c5_EX_01_1_exchange.eml | 5ad97c9a_EX_01_1_exchange.eml | Gap | 382,052,353 | 384,795,031 | 2,742,679 | Now |
