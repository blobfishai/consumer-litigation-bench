**Exchange export and proposed discovery | Arizona Superior Court | February 12, 2026**

# Evidence

**The declarations leave 54,270,405 bytes uncovered across four internal gaps.** Three overlaps account for 5,142,528 bytes. The ranges cover 345,729,595 distinct bytes, including the overlaps. Both ends of the segment are covered.

Eight of the ten transmittals intersect the first 400 decimal MB of the lead provider’s single export. I used zero-based, inclusive offsets 0–399,999,999 and counted each affected byte once. The declaration in `5ad97c9a_EX_01_1_exchange.eml` runs from 384,795,032 through 432,894,411. Only its portion through 399,999,999 enters the totals.

**Actual message loss is unproven. The missing-message count is indeterminate.** A gap means no reviewed declaration covers those offsets. The declarations neither verify what bytes were delivered nor map offsets to message boundaries or IDs. An overlap likewise cannot establish duplicate messages. Before asserting an omission, compare the source message inventory with the messages recovered from a validated export.

# Service

**I recommend 6 RFAs and 3 RFPs to Plaintiff this round.** Defer 2 RFAs and 1 RFP. The selections are staged only. Nothing has been served, sent or released.

Under [Ariz. R. Civ. P. 26.2(f)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99), the defendants share one allowance per discovery device. Rule 26.2(f)(1) allows each side 10 RFAs and 5 RFPs in Tier 1. Rules 36 and 34 identify who may serve whom. Neither gives each defendant a fresh allowance. No agreement or order changes these limits.

Rule 36(a)(1)(B) permits requests to admit document genuineness. Rule 36(a)(2) requires each matter to be stated separately. Include a copy of each transmittal unless it is otherwise furnished or made available for inspection and copying. [Rule 36(a)(3)](https://govt.westlaw.com/azrules/Document/NA940EFC0AA4511E79EFE9DCD582AD58A) incorporates the tier limit without exempting authentication. Each of the eight proposed RFAs counts once. Our client served three on Plaintiff and the co-defendant served one, leaving six. Use those six to authenticate both transmittals bordering each selected gap. An admission of genuineness alone would establish neither the accuracy of the offsets nor the completeness of the export.

Under Rule 34(a)(1)(A), seek existing export data in Plaintiff’s possession, custody or control. [Rule 34(b)(1)](https://govt.westlaw.com/azrules/Document/N698CCCF0AA4511E79EFE9DCD582AD58A) applies the separate production limit to items or distinct categories. Each of the four gaps defines one item by its precise offsets. Each defendant has served one RFP on Plaintiff, leaving three. The three largest gaps total **52,899,066 bytes**. Defer the smallest gap and the two RFAs for its bordering transmittals.

This round would exhaust both limits. [Rule 26.2(g)(1)–(3)](https://govt.westlaw.com/azrules/Document/N4D910DE2FC9511EAB906DA74343AEA99) sets a deadline for seeking additional discovery. If counsel wants to pursue the deferred requests, file a compliant stipulation or motion before standard discovery closes and before serving the request that reaches or exceeds the relevant cap.

# Schedule

In `exceptions.csv`, each row names the two supporting transmittals. Only the six files on rows marked `true` carry the `RFA_NOW` tag.

| Inclusive byte range | Finding | Bytes | RFP |
|---|---|---:|---|
| 48,099,380–96,198,757 | Gap | 48,099,378 | Request now |
| 143,269,632–144,298,137 | Overlap | 1,028,506 | None |
| 191,026,177–192,397,515 | Gap | 1,371,339 | Defer |
| 238,782,720–240,496,895 | Overlap | 1,714,176 | None |
| 286,539,265–288,596,273 | Gap | 2,057,009 | Request now |
| 334,295,808–336,695,653 | Overlap | 2,399,846 | None |
| 382,052,353–384,795,031 | Gap | 2,742,679 | Request now |