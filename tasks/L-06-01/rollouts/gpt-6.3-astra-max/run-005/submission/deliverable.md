# Evidence

**Exchange export review · Arizona Superior Court · February 12, 2026**

Eight of ten transmittals intersect the first 400 decimal MB of the lead provider’s Exchange export. I compared the ranges in the message bodies against bytes 0–399,999,999 inclusive, counting each affected byte once. `5ad97c9a_EX_01_1_exchange.eml` extends through byte 432,894,411. I included that transmittal and stopped the calculation at 399,999,999.

The declarations cover 345,729,595 distinct bytes. **Four internal gaps leave 54,270,405 bytes unaccounted for.** Three overlaps cover 5,142,528 bytes twice. Both ends of the segment are covered.

**Actual message loss is unproven.** A gap could reflect an absent transmittal. The declarations supply no message boundaries or source inventory, and repeated offsets do not establish duplicate messages. We cannot say whether any messages are missing or give a count, including zero. To test for loss, reconcile message identifiers in the complete PST with a source mailbox inventory.

# Service

I recommend 6 RFAs and 3 RFPs to Plaintiff this round. The selected RFPs target the three largest gaps, totaling **52,899,066 bytes**. I tagged the six transmittals flanking those gaps for separate authentication. Nothing has been served, sent or released.

Rule 26.2(f) groups defendants together. Under Rule 26.2(f)(1), the defense shares two independent Tier 1 allowances of 10 RFAs and 5 RFPs. No agreement or order changes those limits. [Ariz. R. Civ. P. 26.2(f)(1)](https://rulesforum.azcourts.gov/DesktopModules/ActiveForums/viewer.aspx?attachmentid=5495&moduleid=23621&portalid=229#page=56)

**Admissions.** Rule 36(a)(1)(B) expressly covers document genuineness. Paragraph (a)(2) requires a separate statement of each matter and a copy unless otherwise furnished or made available for inspection and copying. Rule 36(a)(3) permits any party to serve requests and incorporates Rule 26.2(f) without exempting authentication. Each transmittal counts as one matter even though all concern one export. Authenticating it would leave the accuracy of its declaration open. [Ariz. R. Civ. P. 36(a)(1)–(3)](https://rulesforum.azcourts.gov/DesktopModules/ActiveForums/viewer.aspx?attachmentid=5495&moduleid=23621&portalid=229#page=77)

Our client served three RFAs and the co-defendant served one. That leaves six of ten. Defer two of the eight proposed RFAs.

**Production.** Rule 34(b)(1) separately applies Rule 26.2(f) to items or distinct categories. Each gap identifies one discrete range of electronically stored information. Limit each request to the specified bytes of the existing export in Plaintiff’s possession, custody or control. [Ariz. R. Civ. P. 34(a)(1)(A), (b)(1)–(2)](https://rulesforum.azcourts.gov/DesktopModules/ActiveForums/viewer.aspx?attachmentid=5495&moduleid=23621&portalid=229#page=72)

Each defendant used one of the five RFPs, leaving three for four gaps. Defer the smallest gap of 1,371,339 bytes.

**Timing.** This round reaches both limits. Rule 26.2(g)(2) sets the filing deadline for seeking extra discovery under (g)(1) and leaves the full standard allowance available. To pursue the deferred requests, the defense would need to file the required motion or stipulation before serving this round and before standard discovery closes. [Ariz. R. Civ. P. 26.2(g)–(h)](https://rulesforum.azcourts.gov/DesktopModules/ActiveForums/viewer.aspx?attachmentid=5495&moduleid=23621&portalid=229#page=57)

# Schedule

## Transmittals and authentication

| Exhibit filename | Full declared range | RFA |
|---|---:|---|
| `EX_01_1_exchange.eml` | 0–48,099,379 | Now |
| `7477e1b2_EX_01_1_exchange.eml` | 96,198,758–144,298,137 | Now |
| `fe1946c8_EX_01_1_exchange.eml` | 143,269,632–191,026,176 | Defer |
| `62a2d7f8_EX_01_1_exchange.eml` | 192,397,516–240,496,895 | Defer |
| `121a8786_EX_01_1_exchange.eml` | 238,782,720–286,539,264 | Now |
| `e7e6fa1b_EX_01_1_exchange.eml` | 288,596,274–336,695,653 | Now |
| `c3fc10c5_EX_01_1_exchange.eml` | 334,295,808–382,052,352 | Now |
| `5ad97c9a_EX_01_1_exchange.eml` | 384,795,032–432,894,411 | Now |

## Coverage exceptions and production

| Inclusive byte offsets | Kind | Bytes | RFP |
|---|---|---:|---|
| 48,099,380–96,198,757 | Gap | 48,099,378 | Now |
| 143,269,632–144,298,137 | Overlap | 1,028,506 | None |
| 191,026,177–192,397,515 | Gap | 1,371,339 | Defer |
| 238,782,720–240,496,895 | Overlap | 1,714,176 | None |
| 286,539,265–288,596,273 | Gap | 2,057,009 | Now |
| 334,295,808–336,695,653 | Overlap | 2,399,846 | None |
| 382,052,353–384,795,031 | Gap | 2,742,679 | Now |

`exceptions.csv` identifies the two supporting transmittals for each interval.