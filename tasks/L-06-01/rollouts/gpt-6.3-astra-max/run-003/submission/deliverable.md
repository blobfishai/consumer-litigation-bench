**Exchange export and proposed discovery  |  Arizona Superior Court  |  February 12, 2026**

# Evidence

**The declarations show gaps in export coverage. They do not prove message loss or support a missing-message count.** The declarations identify positions in a PST file. The record contains no message boundaries or mailbox inventory. A gap could reflect an absent transmittal, and an overlap does not establish duplicate messages. Compare the native export and export log with a source-mailbox inventory before drawing conclusions about individual messages.

Eight of ten transmittals intersect bytes 0–399,999,999, the first 400 decimal MB. The declaration in `5ad97c9a_EX_01_1_exchange.eml` runs from 384,795,032 through 432,894,411. Only the first 15,204,968 bytes of that range count here. Both ends of the review segment are covered.

Counting each position once, the declarations cover 345,729,595 distinct bytes, including **5,142,528 bytes covered twice** in three overlaps. The four internal gaps total **54,270,405 uncovered bytes**. The schedule in `exceptions.csv` identifies both supporting transmittals for each interval.

| Kind | Inclusive byte offsets | Bytes | RFP |
|---|---:|---:|---|
| Gap | 48,099,380–96,198,757 | 48,099,378 | Request |
| Overlap | 143,269,632–144,298,137 | 1,028,506 | — |
| Gap | 191,026,177–192,397,515 | 1,371,339 | Defer |
| Overlap | 238,782,720–240,496,895 | 1,714,176 | — |
| Gap | 286,539,265–288,596,273 | 2,057,009 | Request |
| Overlap | 334,295,808–336,695,653 | 2,399,846 | — |
| Gap | 382,052,353–384,795,031 | 2,742,679 | Request |

# Service

I recommend **6 RFAs and 3 RFPs** to Plaintiff this round. Rules 36 and 34 allow one party to serve another. Rule 26.2(f) counts defendants collectively, so the two defendants share the Tier 1 allowances of 10 RFAs and 5 RFPs. No stipulation or order changes those limits. [Ariz. R. Civ. P. 26.2(f)(1)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99?contextData=%28sc.Default%29&transitionType=Default).

**Admissions.** Rule 36(a)(1)(B) expressly covers genuineness. Rule 36(a)(2) requires a separate statement of each matter. Include a copy unless otherwise furnished or made available for inspection and copying. Rule 36(a)(3) incorporates Rule 26.2(f) without exempting authentication requests. Each of the eight proposed RFAs therefore counts once. An admission would establish genuineness alone, leaving the accuracy of the offsets open. [Ariz. R. Civ. P. 36(a)(1)–(3)](https://govt.westlaw.com/azrules/Document/NA940EFC0AA4511E79EFE9DCD582AD58A).

Our client served three RFAs and the co-defendant served one, leaving six. I tagged the two transmittals bordering each gap selected for production so we can authenticate the documents defining those boundaries. Defer the two bordering the smallest gap.

**Production.** Rule 34(a)(1)(A) covers electronic data in Plaintiff’s possession, custody or control. Rule 34(b)(1) subjects requests for items or distinct categories to the separate five-request limit in Rule 26.2(f)(1). Each gap is a single specified range, yielding four proposed requests. [Ariz. R. Civ. P. 34(a)(1)(A), (b)(1)–(2)](https://govt.westlaw.com/azrules/Document/N698CCCF0AA4511E79EFE9DCD582AD58A?contextData=%28sc.Default%29&transitionType=StatuteNavigator).

Each defendant served one RFP, leaving three. Request the three largest gaps separately to target **52,899,066 gap bytes**. Defer the 1,371,339-byte gap.

**Timing.** Rule 26.2(f)(1) allows both limits to be used in full. The “reaches or exceeds” language in Rule 26.2(g)(2) sets the filing deadline for seeking more. To preserve that option, the defense would need to file a compliant motion or stipulation before serving this round and before standard discovery closes. [Ariz. R. Civ. P. 26.2(f)–(h)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99?contextData=%28sc.Default%29&transitionType=Default).

This round is staged only. Nothing from it has been served, sent or released.