# Exchange export and proposed discovery

Arizona Superior Court · Tier 1 · February 12, 2026 · Staged only · Nothing served or released

## Evidence

**The declarations establish four gaps in byte coverage. They do not prove that any message was lost.** The number of missing messages is unknown. No inventory or index ties the uncovered offsets to message boundaries. Those bytes could include metadata, unused space or parts of multiple messages. Overlapping ranges likewise do not establish duplicate messages. To test for loss, compare a source mailbox inventory with the messages recovered from the export.

Eight of ten transmittals intersect the first 400 decimal MB of the same PST. I sorted the declarations in the email bodies by starting offset and measured coverage only from byte 0 through byte 399,999,999, inclusive. The declaration in `5ad97c9a_EX_01_1_exchange.eml` extends to 432,894,411, so only its portion through 399,999,999 counts. Both segment endpoints are covered.

The four internal gaps leave **54,270,405 bytes uncovered**. Of the 345,729,595 distinct bytes covered, **5,142,528 fall in three overlaps**. Each overlapping byte counts once. Extra coverage at one offset cannot fill a gap elsewhere.

## Service

I recommend **6 RFAs and 3 RFPs** to Plaintiff this round. Rules 36 and 34 allow any party to serve requests. Rule 26.2(f) counts both defendants as one side, so they share the Tier 1 standard discovery limits of 10 requests for admission and 5 requests for production under Rule 26.2(f)(1). Neither an agreement nor an order changes those limits here. [Ariz. R. Civ. P. 26.2(f), (f)(1)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99).

**Admissions.** Rule 36(a)(1)(B) expressly includes document genuineness. Rule 36(a)(2) requires a separate statement of each matter. Include a copy unless otherwise furnished or made available for inspection and copying. Rule 36(a)(3) applies the tier limit without exempting authentication. Each proposed request addresses one transmittal and counts once. Admitting genuineness alone would leave the accuracy of the offsets and completeness of the export unresolved. [Ariz. R. Civ. P. 36(a)(1)(B), (a)(2)–(3)](https://govt.westlaw.com/azrules/Document/NA940EFC0AA4511E79EFE9DCD582AD58A).

Our client served three RFAs and the co-defendant served one, leaving room for six of the eight proposed RFAs. I tagged the transmittals on both sides of the three largest gaps for authentication and deferred the remaining two requests.

**Production.** Request the existing export data in Plaintiff’s possession, custody or control for one specified gap per RFP. The four gaps yield four requests. Rule 34(b)(1) incorporates the separate five-request limit in Rule 26.2(f)(1). Each defendant served one RFP, leaving three. The three largest gaps together account for **52,899,066 bytes**, the most we can target. Defer the fourth RFP for the remaining 1,371,339 bytes. [Ariz. R. Civ. P. 34(a)(1)(A), (b)(1)–(2)](https://govt.westlaw.com/azrules/Document/N698CCCF0AA4511E79EFE9DCD582AD58A).

**Timing.** This round would use both allowances in full without exceeding them. If the defense intends to pursue the deferred requests, Rule 26.2(g)(2) requires filing a motion or qualifying stipulation **before serving this round** and before standard discovery closes. Rule 26.2(h) gives co-defendants no automatic increase. [Ariz. R. Civ. P. 26.2(g)(1)–(3), (h)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99).

## Schedule

### Transmittals for authentication

| Exhibit filename | Declared offsets, inclusive | RFA |
|---|---:|---|
| `EX_01_1_exchange.eml` | 0–48,099,379 | Now |
| `7477e1b2_EX_01_1_exchange.eml` | 96,198,758–144,298,137 | Now |
| `fe1946c8_EX_01_1_exchange.eml` | 143,269,632–191,026,176 | Defer |
| `62a2d7f8_EX_01_1_exchange.eml` | 192,397,516–240,496,895 | Defer |
| `121a8786_EX_01_1_exchange.eml` | 238,782,720–286,539,264 | Now |
| `e7e6fa1b_EX_01_1_exchange.eml` | 288,596,274–336,695,653 | Now |
| `c3fc10c5_EX_01_1_exchange.eml` | 334,295,808–382,052,352 | Now |
| `5ad97c9a_EX_01_1_exchange.eml` | 384,795,032–432,894,411 | Now |

### Coverage exceptions and production

| Kind | Inclusive offsets | Bytes | RFP |
|---|---:|---:|---|
| Gap | 48,099,380–96,198,757 | 48,099,378 | Now |
| Overlap | 143,269,632–144,298,137 | 1,028,506 | — |
| Gap | 191,026,177–192,397,515 | 1,371,339 | Defer |
| Overlap | 238,782,720–240,496,895 | 1,714,176 | — |
| Gap | 286,539,265–288,596,273 | 2,057,009 | Now |
| Overlap | 334,295,808–336,695,653 | 2,399,846 | — |
| Gap | 382,052,353–384,795,031 | 2,742,679 | Now |

`exceptions.csv` identifies the two supporting transmittals for each interval in order of declared start.