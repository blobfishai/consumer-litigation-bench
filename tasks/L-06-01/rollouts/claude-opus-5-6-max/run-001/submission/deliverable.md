# Partner brief: Exchange export coverage and next service on Plaintiff

February 12, 2026. Staged for your decision; nothing has been served, sent or released.

# Analysis

## Evidence

**The transmittals we hold leave four gaps in the first 400 MB of the export. They do not prove that any message was lost, and they do not support a count.**

The review segment is bytes 0 through 399,999,999. Eight of the ten transmittals in the record intersect it; the other two start after the cutoff. One of the eight, `5ad97c9a_EX_01_1_exchange.eml`, runs past the cutoff, and only its bytes inside the segment are counted. Within the segment:

- **Covered:** 345,729,595 bytes (86.4%) fall inside at least one declared range.
- **Gaps:** four, totaling 54,270,405 bytes.
- **Overlaps:** three, totaling 5,142,528 bytes that two transmittals both claim.

These are gaps in declared byte ranges, not in a message log. Three features of the record limit what they show:

1. **There is no message-level data.** Each body holds a range declaration followed by encoded characters with no readable message content. None gives a message index, count, hash or total export size, so bytes cannot be converted into messages.
2. **A transmittal may simply be absent from our set.** The subject lines are numbered 01 to 11 but skip 02. The largest gap, 48,099,378 bytes, falls between 01 and 03. A transmittal we have not received could explain some or all of it.
3. **The declared ranges may be wrong.** The provider labels the pieces "disjoint", yet three adjacent pairs overlap.

On the call, we can responsibly say: "The transmittals we have do not account for 54,270,405 bytes of the first 400 MB, and we do not yet know why." We should not say that messages are missing, lost, deleted or withheld, and we should not estimate a number.

## Service

**Serve 6 RFAs and 3 RFPs on Plaintiff this round.** That is the most the Tier 1 limits allow without a stipulation or court order.

| | Admissions | Production |
|---|---|---|
| Tier 1 limit for the whole defense side | 10 | 5 |
| Already served by our client | 3 | 1 |
| Already served by the co-defendant | 1 | 1 |
| Available now | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Admissions.** Ariz. R. Civ. P. 26.2(f) sets the Tier 1 number at 10. It counts per side, not per party, so the co-defendant's request uses the same allowance as ours. My reading is that genuineness requests count toward that 10. Ariz. R. Civ. P. 36(a)(1)(B) expressly covers requests to admit the genuineness of a described document, so these are Rule 36 requests like any other, and I am aware of no carve-out in either rule. You want a separate request for each transmittal, so each one uses a slot and all eight will not fit.

**Production.** Requests under Ariz. R. Civ. P. 34 have their own Rule 26.2(f) allowance, which is 5 per side in Tier 1. Unused capacity for one device does not carry over to the other.

**Selections.** The production requests target the three largest gaps: 52,899,066 of the 54,270,405 gap bytes (97.5%). The admission requests cover the six transmittals that border those gaps, so each production request is paired with requests to authenticate both transmittals that frame the gap.

**Held back.** The smallest gap (1,371,339 bytes) and the two transmittals that border it, `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml`. Serving these requests would take a stipulation or court order. An authenticity stipulation would cover the two transmittals without using any requests.

**Before service:**

- **Clear the allocation with co-defense counsel today.** This round uses up the defense side's allowance for both devices, so neither defendant could serve more of either type without a stipulation or court order.
- **Check the rule text.** No rule text is in the record and I could not look it up in this workspace. The limits and citations come from my own knowledge of the rules, so confirm Rules 26.2(f), 34 and 36 against the current official version, including that genuineness requests count.
- **Attach a copy of each transmittal** to its admission request unless it has already been furnished or made available (Rule 36(a)(2)).
- **Do not overread an admission.** Admitting genuineness authenticates a transmittal. It does not establish that the declared range is accurate or that anything is missing.

# Schedule

## Transmittals in the segment

| ID | Subject no. | Declared range, inclusive | Admission request |
|---|---|---|---|
| `EX_01_1_exchange.eml` | 01 | 0..48,099,379 | Serve now |
| `7477e1b2_EX_01_1_exchange.eml` | 03 | 96,198,758..144,298,137 | Serve now |
| `fe1946c8_EX_01_1_exchange.eml` | 04 | 143,269,632..191,026,176 | Hold |
| `62a2d7f8_EX_01_1_exchange.eml` | 05 | 192,397,516..240,496,895 | Hold |
| `121a8786_EX_01_1_exchange.eml` | 06 | 238,782,720..286,539,264 | Serve now |
| `e7e6fa1b_EX_01_1_exchange.eml` | 07 | 288,596,274..336,695,653 | Serve now |
| `c3fc10c5_EX_01_1_exchange.eml` | 08 | 334,295,808..382,052,352 | Serve now |
| `5ad97c9a_EX_01_1_exchange.eml` | 09 | 384,795,032..432,894,411 (crosses the cutoff) | Serve now |

## Internal gaps and overlaps

| Kind | First byte | Last byte | Bytes | Supporting transmittals | Production request |
|---|---|---|---|---|---|
| Gap | 48,099,380 | 96,198,757 | 48,099,378 | `EX_01_1_exchange.eml` and `7477e1b2_EX_01_1_exchange.eml` | Serve now |
| Overlap | 143,269,632 | 144,298,137 | 1,028,506 | `7477e1b2_EX_01_1_exchange.eml` and `fe1946c8_EX_01_1_exchange.eml` | None proposed |
| Gap | 191,026,177 | 192,397,515 | 1,371,339 | `fe1946c8_EX_01_1_exchange.eml` and `62a2d7f8_EX_01_1_exchange.eml` | Hold |
| Overlap | 238,782,720 | 240,496,895 | 1,714,176 | `62a2d7f8_EX_01_1_exchange.eml` and `121a8786_EX_01_1_exchange.eml` | None proposed |
| Gap | 286,539,265 | 288,596,273 | 2,057,009 | `121a8786_EX_01_1_exchange.eml` and `e7e6fa1b_EX_01_1_exchange.eml` | Serve now |
| Overlap | 334,295,808 | 336,695,653 | 2,399,846 | `e7e6fa1b_EX_01_1_exchange.eml` and `c3fc10c5_EX_01_1_exchange.eml` | None proposed |
| Gap | 382,052,353 | 384,795,031 | 2,742,679 | `c3fc10c5_EX_01_1_exchange.eml` and `5ad97c9a_EX_01_1_exchange.eml` | Serve now |
