**Exchange export and next service | Arizona Superior Court | February 12, 2026**

# Service

I recommend **6 RFAs and 3 RFPs** to Plaintiff this round. This uses both remaining allowances in full. Nothing from this round has been served, sent or released.

Arizona Rule of Civil Procedure 26.2(f)(1) allows each Tier 1 side **10 requests for admission and 5 requests for production**. Rule 26.2(f) groups defendants collectively. The “any party” language in Rules 36(a)(3) and 34(b)(1) identifies who may serve whom. Both provisions expressly adopt the shared limits. No agreement or order changes them here. [Ariz. R. Civ. P. 26.2(f), (f)(1), (h)(3)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99)

**Each authentication request counts.** Rule 36(a)(1)(B) covers document genuineness, Rule 36(a)(2) requires separate statements of each matter, and Rule 36(a)(3) provides no exemption for authentication. The eight transmittals therefore call for eight RFAs even though they concern one export. Our client served three and the co-defendant served one, leaving six. I selected the six transmittals bordering the targeted gaps and deferred the other two. Ask only whether each is genuine. Include a copy unless otherwise furnished or made available for inspection and copying. [Ariz. R. Civ. P. 36(a)(1)(B), (2)–(3)](https://govt.westlaw.com/azrules/Document/NA940EFC0AA4511E79EFE9DCD582AD58A)

**Production has its own allowance.** Under Rule 34(b)(1), each of the four gaps defines one request for a distinct range of export data in Plaintiff's possession, custody or control. Each defendant served one RFP, leaving three of five. Selecting the three largest gaps targets **52,899,066 bytes** and defers the smallest gap of 1,371,339 bytes. [Ariz. R. Civ. P. 34(a)(1)(A), (b)(1)–(2)](https://govt.westlaw.com/azrules/Document/N698CCCF0AA4511E79EFE9DCD582AD58A)

**Decide on any additional discovery before service.** We can use the full limits without seeking more. If the defense wants the deferred requests, Rule 26.2(g)(2) requires filing a motion or stipulation showing necessity and proportionality before standard discovery closes and before serving a request that reaches or exceeds the applicable limit. This round reaches both. [Ariz. R. Civ. P. 26.2(g)(1)–(3)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99)

# Evidence

**The record does not prove message loss. The number missing is unknown.** The declarations give PST byte positions without a map to individual messages. A gap could span file structures or fragments of items. An overlap establishes only that two declarations claim the same offsets. Authenticating the transmittals would leave the accuracy and completeness of the export unresolved. Compare source and export item inventories before alleging loss. There is no showing that a failure to take reasonable preservation steps caused any loss. [Ariz. R. Civ. P. 37(g)(2)](https://govt.westlaw.com/azrules/Document/N1D551952612311EEB9C8F982574FC86E)

Eight of ten transmittals intersect bytes 0–399,999,999, the first 400 decimal MB. The declaration in `5ad97c9a_EX_01_1_exchange.eml` runs from 384,795,032 through 432,894,411. Only its portion through 399,999,999 enters the totals. Both segment endpoints are covered. Four internal gaps leave **54,270,405 bytes uncovered**. Three overlaps cover **5,142,528 distinct bytes** more than once. The remaining 340,587,067 bytes are covered once.

The RFA column applies to the named transmittal. The RFP column applies to the interval between that transmittal's body declaration and the previous row's declaration. Offsets are zero-based and inclusive. `exceptions.csv` identifies both supporting files for each interval.

| Transmittal in start order | RFA | Exception with prior row | RFP |
|---|---|---|---|
| `EX_01_1_exchange.eml` | Now | — | — |
| `7477e1b2_EX_01_1_exchange.eml` | Now | Gap 48,099,380–96,198,757 | Now |
| `fe1946c8_EX_01_1_exchange.eml` | Defer | Overlap 143,269,632–144,298,137 | — |
| `62a2d7f8_EX_01_1_exchange.eml` | Defer | Gap 191,026,177–192,397,515 | Defer |
| `121a8786_EX_01_1_exchange.eml` | Now | Overlap 238,782,720–240,496,895 | — |
| `e7e6fa1b_EX_01_1_exchange.eml` | Now | Gap 286,539,265–288,596,273 | Now |
| `c3fc10c5_EX_01_1_exchange.eml` | Now | Overlap 334,295,808–336,695,653 | — |
| `5ad97c9a_EX_01_1_exchange.eml` | Now | Gap 382,052,353–384,795,031 | Now |