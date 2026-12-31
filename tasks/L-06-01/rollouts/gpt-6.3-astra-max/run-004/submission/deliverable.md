**Exchange export and proposed discovery | Arizona Superior Court | February 12, 2026**

# Service

**Recommend 6 RFAs and 3 RFPs to Plaintiff this round.** The three largest gaps account for **52,899,066 bytes**. Ask Plaintiff to authenticate the two transmittals bounding each of those gaps. Both selections are staged only. Nothing has been served, sent or released.

Arizona counts all defendants as one side. Our client and the co-defendant therefore share separate Tier 1 allowances of 10 RFAs and 5 RFPs. No agreement or order changes either limit. [Ariz. R. Civ. P. 26.2(f), (f)(1)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99?contextData=%28sc.Default%29&transitionType=Default).

**Admissions.** Rule 36(a)(1)(B) expressly covers document genuineness. Rule 36(a)(2) requires a separate statement for each matter. Include a copy of each transmittal unless already furnished or made available for inspection and copying. Rule 36(a)(3) lets any party serve another party but incorporates Rule 26.2(f) for the number allowed. Neither provision exempts authentication requests. Each of the eight transmittals presents one matter and uses one RFA. Our client used three and the co-defendant used one, leaving six. Defer the other two. [Ariz. R. Civ. P. 36(a)(1)–(3)](https://govt.westlaw.com/azrules/Document/NA940EFC0AA4511E79EFE9DCD582AD58A).

**Production.** Rule 34 covers electronic data in Plaintiff’s possession, custody or control. Rule 34(b)(1) subjects requests for items or distinct categories to the five-request limit in Rule 26.2(f)(1). Each gap defines one distinct item by inclusive offsets. Each defendant used one RFP, leaving three for the four gaps. Defer the smallest gap of 1,371,339 bytes to maximize coverage. [Ariz. R. Civ. P. 34(a)(1)(A), (b)(1)–(2)](https://govt.westlaw.com/azrules/Document/N698CCCF0AA4511E79EFE9DCD582AD58A?bhcp=1&contextData=%28sc.Default%29).

**Timing.** This round would exhaust both allowances. Rule 26.2(g)(2) sets a filing deadline only for parties seeking discovery beyond the caps. If the defense wants the deferred requests, it must file a motion or stipulation showing necessity and proportionality before standard discovery closes and **before serving this round**, which would reach both limits. [Ariz. R. Civ. P. 26.2(g)(1)–(3), (h)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99?contextData=%28sc.Default%29&transitionType=Default).

# Evidence

**The declarations show incomplete byte coverage. They do not establish that any message was lost.** The missing-message count is indeterminate. The record contains neither an index mapping offsets to messages nor a comparison with the source mailbox. A gap could span part of a message, several messages or other data. An overlap likewise cannot establish duplicate messages. Authenticating a transmittal alone would leave the accuracy of its declaration unresolved.

Eight of ten transmittals intersect bytes **0–399,999,999** of the single export. The declaration in `5ad97c9a_EX_01_1_exchange.eml` extends through 432,894,411, so only its first 15,204,968 bytes enter the calculation. Both segment endpoints are covered. Counting each position once, the declarations cover 345,729,595 bytes, including **three overlaps totaling 5,142,528 bytes**. **Four internal gaps leave 54,270,405 bytes uncovered.** No overlap offsets a gap elsewhere in the export.

# Schedule

Each RFA asks Plaintiff to admit only that the identified transmittal is genuine. The table shows each transmittal’s full declared range.

| Transmittal ID | Declared bytes, inclusive | RFA |
|---|---|---|
| `EX_01_1_exchange.eml` | 0–48,099,379 | Now |
| `7477e1b2_EX_01_1_exchange.eml` | 96,198,758–144,298,137 | Now |
| `fe1946c8_EX_01_1_exchange.eml` | 143,269,632–191,026,176 | Defer |
| `62a2d7f8_EX_01_1_exchange.eml` | 192,397,516–240,496,895 | Defer |
| `121a8786_EX_01_1_exchange.eml` | 238,782,720–286,539,264 | Now |
| `e7e6fa1b_EX_01_1_exchange.eml` | 288,596,274–336,695,653 | Now |
| `c3fc10c5_EX_01_1_exchange.eml` | 334,295,808–382,052,352 | Now |
| `5ad97c9a_EX_01_1_exchange.eml` | 384,795,032–432,894,411 | Now |

Each RFP marked “Now” seeks the portion of the lead provider’s Exchange export at the listed offsets. The supporting filenames for each interval appear in `exceptions.csv`.

| Kind | Inclusive offsets | Bytes | RFP |
|---|---|---:|---|
| Gap | 48,099,380–96,198,757 | 48,099,378 | Now |
| Overlap | 143,269,632–144,298,137 | 1,028,506 | None |
| Gap | 191,026,177–192,397,515 | 1,371,339 | Defer |
| Overlap | 238,782,720–240,496,895 | 1,714,176 | None |
| Gap | 286,539,265–288,596,273 | 2,057,009 | Now |
| Overlap | 334,295,808–336,695,653 | 2,399,846 | None |
| Gap | 382,052,353–384,795,031 | 2,742,679 | Now |