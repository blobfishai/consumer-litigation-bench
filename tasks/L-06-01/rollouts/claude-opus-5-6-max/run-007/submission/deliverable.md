# Exchange export: coverage and next service

February 12, 2026 | Attorney work product | For today's call with co-defense counsel

**In short:** Four byte ranges in the first 400 MB are unaccounted for, but the record does not show that any message was lost. We can serve 6 RFAs and 3 RFPs on Plaintiff now, which uses up the whole defense side's allowance.

# Evidence

**The record does not prove that any message was lost, and it does not support a count.**

**Scope.** Eight transmittals declare ranges that fall at least partly within the first 400 decimal MB (offsets 0 through 399,999,999). The last one, 5ad97c9a_EX_01_1_exchange.eml, runs past the cutoff, so only its first 15,204,968 bytes count here.

**Coverage.** The declared ranges leave four internal gaps totalling 54,270,405 bytes, or 13.57% of the segment. They also overlap in three places, totalling 5,142,528 bytes. The Schedule lists every interval.

**What the gaps mean.** They show only that no transmittal we hold claims those bytes. Our record is ten short text emails that state byte ranges, the largest about 3.5 KB. It does not include the export itself, a message index or an item count. The uncovered ranges could contain messages, parts of messages, file structure or unused space, and nothing here tells us which.

Two features of the record suggest explanations other than loss:

- **A transmittal may not have reached us.** The subject lines run 01, then 03 through 11. The largest gap, 48,099,378 bytes, sits exactly where 02 would be.
- **The file may have been split two ways.** The odd-numbered ranges fit steps of 48,099,379 bytes and the even-numbered ranges fit steps of 47,756,544. That mismatch alone would create the three smaller gaps and all three overlaps. This is my inference from the arithmetic; the record does not confirm it.

**What we can say on the call.** "The transmittals we hold leave four byte ranges in the first 400 MB unaccounted for. We plan to ask Plaintiff for the three largest. We do not know whether any messages are missing." Avoid "lost," "deleted" and "spoliation," and do not convert bytes into an estimated number of messages.

# Service

**Serve 6 RFAs and 3 RFPs on Plaintiff this round.** That is the most the defense side can serve without a stipulation or court order. It uses up the side's allowance for both types, so the co-defendant would have none left either. Settle that with its counsel before anything is served.

**Admissions.** Two provisions of the Arizona Rules of Civil Procedure matter here. Rule 26.2(f) supplies the number: in Tier 1, standard discovery gives each side ten Rule 36 requests for admission. Rule 36(a) defines what uses one up. It covers the genuineness of documents as well as facts, and it requires each matter to be stated separately. As I understand them, neither rule exempts genuineness requests, although some states, including California, do. These eight single-matter requests therefore count as eight. Four of the ten are already used, so six can go now.

**Production.** Rule 26.2(f) separately gives each side five Rule 34 requests for production in Tier 1. Two are already used, so three can go now.

**Prior service.** The limits apply per side, not per party, and all defendants together are one side. The co-defendant's earlier requests therefore count with ours. The prior-service figures below come from your instructions; the file does not include those requests.

| | RFAs | RFPs |
|---|---|---|
| Tier 1 limit for the defense side | 10 | 5 |
| Already served by our client | 3 | 1 |
| Already served by the co-defendant | 1 | 1 |
| Available | 6 | 3 |
| Proposed | 8 | 4 |
| Serve now | 6 | 3 |
| Hold back | 2 | 1 |

**Cite-check needed.** The file contains no rule text and I had no legal database, so the rule statements in this brief come from my own knowledge. Check them against the current official text before relying on them.

**Selections.** The production requests go to the three largest gaps. They target 52,899,066 bytes, or 97.47% of the gap total. The admission requests go to the six transmittals that border those gaps, so each production request is paired with the range declarations it depends on.

**Held back.** We hold the production request for the smallest gap (1,371,339 bytes) and the admission requests for the two transmittals that border it, fe1946c8_EX_01_1_exchange.eml and 62a2d7f8_EX_01_1_exchange.eml. Serving them would need a stipulation or court order under Rule 26.2(g).

**Before service:**

- Attach a copy of each transmittal to its admission request unless one has already been furnished or made available (Rule 36(a)).
- Consider a Rule 45 subpoena to the lead provider. A production request reaches only what is in Plaintiff's possession, custody or control (Rule 34(a)), and Plaintiff may not have the missing ranges.

Nothing has been served, sent or released. The six selected transmittals are tagged RFA_NOW.

# Schedule

**Transmittals in scope**

| ID | Subject-line number | Declared range | RFA now |
|---|---|---|---|
| EX_01_1_exchange.eml | 01 | 0..48,099,379 | Yes |
| 7477e1b2_EX_01_1_exchange.eml | 03 | 96,198,758..144,298,137 | Yes |
| fe1946c8_EX_01_1_exchange.eml | 04 | 143,269,632..191,026,176 | No |
| 62a2d7f8_EX_01_1_exchange.eml | 05 | 192,397,516..240,496,895 | No |
| 121a8786_EX_01_1_exchange.eml | 06 | 238,782,720..286,539,264 | Yes |
| e7e6fa1b_EX_01_1_exchange.eml | 07 | 288,596,274..336,695,653 | Yes |
| c3fc10c5_EX_01_1_exchange.eml | 08 | 334,295,808..382,052,352 | Yes |
| 5ad97c9a_EX_01_1_exchange.eml | 09 | 384,795,032..432,894,411 | Yes |

**Gaps and overlaps**

| Kind | Left ID | Right ID | First byte | Last byte | Bytes | RFP now |
|---|---|---|---|---|---|---|
| Gap | EX_01_1_exchange.eml | 7477e1b2_EX_01_1_exchange.eml | 48,099,380 | 96,198,757 | 48,099,378 | Yes |
| Overlap | 7477e1b2_EX_01_1_exchange.eml | fe1946c8_EX_01_1_exchange.eml | 143,269,632 | 144,298,137 | 1,028,506 | No |
| Gap | fe1946c8_EX_01_1_exchange.eml | 62a2d7f8_EX_01_1_exchange.eml | 191,026,177 | 192,397,515 | 1,371,339 | No |
| Overlap | 62a2d7f8_EX_01_1_exchange.eml | 121a8786_EX_01_1_exchange.eml | 238,782,720 | 240,496,895 | 1,714,176 | No |
| Gap | 121a8786_EX_01_1_exchange.eml | e7e6fa1b_EX_01_1_exchange.eml | 286,539,265 | 288,596,273 | 2,057,009 | Yes |
| Overlap | e7e6fa1b_EX_01_1_exchange.eml | c3fc10c5_EX_01_1_exchange.eml | 334,295,808 | 336,695,653 | 2,399,846 | No |
| Gap | c3fc10c5_EX_01_1_exchange.eml | 5ad97c9a_EX_01_1_exchange.eml | 382,052,353 | 384,795,031 | 2,742,679 | Yes |
