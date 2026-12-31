# Exchange export and next service on Plaintiff

Privileged and confidential. Attorney work product. February 12, 2026.

**Recommendation.** Serve 6 RFAs and 3 RFPs on Plaintiff now, and hold back the other three proposed requests. This uses everything the defense side has left under Tier 1, so co-defense counsel should agree first. On missing messages, say only that the transmittals we hold leave some byte ranges uncovered. The record does not prove that any message was lost, and it does not support a count.

# Analysis

## Evidence

**Coverage.** The segment runs from byte 0 through byte 399,999,999. Eight of the ten transmittals on file declare ranges that reach into it. One of the eight, `5ad97c9a_EX_01_1_exchange.eml`, crosses the cutoff, so only its bytes inside the segment are counted. The other two, `6a04598b_EX_01_1_exchange.eml` and `74c40d9c_EX_01_1_exchange.eml`, begin after the cutoff and are excluded.

Inside the segment, the declared ranges leave four gaps totaling 54,270,405 bytes, about 13.6% of the segment. They overlap in three places totaling 5,142,528 bytes. The Schedule lists each interval.

**What this establishes about missing messages.** A gap means that no transmittal we hold declares those bytes. That is not proof of actual loss, for three reasons:

- **Bytes do not convert to messages.** Each transmittal has a declared range followed by strings of repeated characters. None has an item count, message index, hash value or export log. A gap could hold many messages, part of one, or none.
- **The largest gap may be a missing transmittal.** The subject lines go from Shard 01 to Shard 03, and the largest gap (48,099,378 bytes, 88.6% of the total) falls between those two. There may be a Shard 02 that we were not sent or did not log.
- **The declarations are not fully reliable.** Every range is labeled "Disjoint", yet three pairs overlap within the segment.

**Suggested wording for the call.** "The transmittals we hold leave four byte ranges uncovered in the first 400 MB. We do not know whether those ranges contain messages, and we are preparing requests to find out." Avoid "lost", "deleted" and "withheld", and do not give a number of messages.

## Service

**Serve 6 RFAs and 3 RFPs on Plaintiff in this round.** That is the most we can serve without an agreement or a court order.

| | Admissions | Production |
|---|---|---|
| Tier 1 limit per side | 10 | 5 |
| Served by our client | 3 | 1 |
| Served by the co-defendant | 1 | 1 |
| Left before this round | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Admissions.** Ariz. R. Civ. P. 26.2(f) sets the standard discovery limits by tier. For Tier 1 it allows ten requests for admission per side, and all defendants together are one side. Our client's three and the co-defendant's one therefore leave six.

The genuineness requests count toward the ten. Rule 36(a) makes the genuineness of a described document a proper subject for a request for admission and requires each matter to be separately stated. Rule 26.2(f) limits Rule 36 requests without an exception for genuineness. California and Nevada do have that exception, so co-defense counsel may raise it, but I know of none in Arizona. Eight separate requests need eight places, and six are left. Each request also needs a copy of its transmittal unless one has already been furnished.

**Production.** Rule 26.2(f) sets a separate Tier 1 limit of five Rule 34 requests per side. Two have been served, which leaves three for four gaps. Unused room under one limit cannot be moved to the other.

**Selections.** The production requests target the three largest gaps: 52,899,066 bytes, or 97.5% of the gap total. The admissions cover the six transmittals that border those gaps:

- `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml`
- `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml`
- `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml`

An admission that a transmittal is genuine would not prove that its declared range is accurate.

**Held back.** The smallest gap (1,371,339 bytes) and the two transmittals that border it, `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`, must wait for an agreement or a court order. The co-defendant cannot serve them for us, because both defendants share the same limit.

**An alternative to separate admissions.** Arizona's Rule 36 has long let one request address the genuineness of a whole category of documents. If the current text still does, one request could cover all eight transmittals and leave five admissions in reserve for the defense side.

**Before service**

1. Agree with co-defense counsel to use the side's remaining requests, and confirm that they have served only the one of each.
2. Search our own intake for Shard 02. If it turns up, the largest gap may close or shrink, and its production request could go to the held-back gap instead.
3. Check Rules 26.2(f), 34 and 36 against the current text. The file has no copy of the rules, so I worked from my knowledge of them.
4. Confirm that Plaintiff has the export. Rule 34 reaches only what is in Plaintiff's possession, custody or control. If only the lead provider holds it, we would need a Rule 45 subpoena.

The six transmittals are tagged for admissions, and the production selections are marked in the Schedule. Nothing has been served, sent or released.

# Schedule

| Between these transmittals | Kind | Byte range, inclusive | Bytes | RFP now |
|---|---|---|---|---|
| `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml` | Gap | 48,099,380 to 96,198,757 | 48,099,378 | Yes |
| `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml` | Overlap | 143,269,632 to 144,298,137 | 1,028,506 | No |
| `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml` | Gap | 191,026,177 to 192,397,515 | 1,371,339 | No, held back |
| `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml` | Overlap | 238,782,720 to 240,496,895 | 1,714,176 | No |
| `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml` | Gap | 286,539,265 to 288,596,273 | 2,057,009 | Yes |
| `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml` | Overlap | 334,295,808 to 336,695,653 | 2,399,846 | No |
| `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml` | Gap | 382,052,353 to 384,795,031 | 2,742,679 | Yes |
