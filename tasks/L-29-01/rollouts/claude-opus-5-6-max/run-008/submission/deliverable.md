# Enforcing the consent judgment and responding to the proposed stipulations

As of February 28, 2026

**Short answer.** Demand $2,500.00. Seek turnover of Pendant-2 only, with $2,500.00 of its value applied to the judgment, which would leave no principal to collect. Decline the stipulations on receipt, autodialer use, written consent and absence of consent, because the exports alone prove none of them for any covered lead.

**Check before filing.** I had no legal database, so none of the authorities below has been cite-checked. The one that matters most is the jewelry exemption, covered under Turnover.

## Judgment

Demand **$2,500.00**: five covered leads at $500.00 each.

The payment term awards the ordinary statutory sum for one cellular autodialer violation per distinct lead. That sum is $500 under 47 U.S.C. § 227(b)(3)(B), for a violation of § 227(b)(1)(A)(iii). A court may award up to three times as much for a willful or knowing violation, but our payment term does not include that increase.

| Lead | Export and row | Conversation | Recorded status |
|---|---|---|---|
| Lead-201931 | EX_01_structured.csv, row 2 | SFID-07560D | waiting |
| Lead-201939 | e9601319_EX_01_structured.csv, row 2 | SFID-BFA2C0 | not-delivered |
| Lead-201944 | 3092a3a7_EX_01_structured.csv, row 2 | SFID-2BB2D1 | blank |
| Lead-201951 | 16bb2394_EX_01_structured.csv, row 2 | SFID-6395EF | not-delivered |
| Lead-201955 | 4924aa87_EX_01_structured.csv, row 2 | SFID-8FB24D | blank |

Each lead has one record in campaign SFID-D88A79, so there are no duplicates to remove. The sixth export, 01d805a9_EX_01_structured.csv, has no covered lead. None of the five records reads "delivered", but the payment term applies regardless of delivery, so the demand is unaffected.

The demand is principal only. Our letter should reserve post-judgment interest (28 U.S.C. § 1961) and costs.

## Evidence

**What we can offer.** We can stipulate to what the exports show on their face: the five records above, each created 2019-04-30 09:08:41, with the campaign, conversation and status shown. We can also agree that the exports have no field for dialing equipment or consent, and that their incoming and outgoing SMS fields are blank in all 2,160 records.

**What to decline.** For every covered lead, the exports alone leave each of these unproved:

- **Receipt by the intended recipient.** One record reads "waiting", two read "not-delivered" and two are blank. "Success" in the error column does not show delivery, because it also appears on 708 records marked "not-delivered".
- **Use of an autodialer.** The statute defines one by its capacity to use a random or sequential number generator. 47 U.S.C. § 227(a)(1); *Facebook, Inc. v. Duguid*, 592 U.S. 395 (2021). The exports do not identify any equipment.
- **Prior express written consent.** This requires a signed written agreement. 47 C.F.R. § 64.1200(f)(9). A lead-source label such as "Lending Tree" is not one.
- **Absence of any prior express consent.** The exports do not track consent, so their silence proves nothing either way. In this circuit the sender must prove consent. *Blow v. Bijora, Inc.*, 855 F.3d 793 (7th Cir. 2017).

**What to reserve.** Any stipulation should say that it describes the exports only, concedes nothing about what other evidence would show, and does not modify or reopen the consent judgment. That judgment already fixes liability, so we need none of these points to collect. We should also reserve authenticity, completeness, the meaning of the status codes and the business-records foundation (Fed. R. Evid. 803(6), 901 and 902(11)).

**Reliability check.** Eight external leads and seven conversation IDs appear with more than one delivery status, counting a blank as a status. The schedule at the end lists them. None is a covered lead or conversation, so the demand does not change. The conflicting records all have different Created Dates, so they may be separate messages rather than contradictory reports about one message. A records custodian should explain them before we agree that the status data is reliable.

## Turnover

Request **Pendant-2** only. Its turnover value is **$2,500.00**, and the balance left to collect is **$0.00**.

The two pendants hold $5,830.00 of net equity, and on my reading none of it is exempt. Pendant-2 ($4,150.00) covers the judgment by itself, with $1,650.00 to go back to the debtor. Pendant-1 ($1,680.00) would fall $820.00 short by itself, and taking both would be more than the judgment requires.

**Authority for turnover.** Fed. R. Civ. P. 69(a)(1) applies Illinois procedure to our supplementary proceeding. Under 735 ILCS 5/2-1402(c)(1), the court can order the debtor to deliver up non-exempt property in the debtor's possession, to be applied to the judgment in whole or in part. Under § 2-1402(e), the property is sold and the proceeds are applied to the judgment. The order should direct that sale and return any surplus to the debtor. Before we move, confirm that the file has the certification of mailing that § 2-1402(d) requires.

**The exemption claim.** I know of no Illinois exemption specific to jewelry, so I put the jewelry limit and the protected equity at $0.00. Section 12-1001(a) of the Code of Civil Procedure (735 ILCS 5/12-1001(a)) protects "necessary wearing apparel", which does not fit decorative pendants. The general personal property allowance in § 12-1001(b) is among the exemptions already exhausted or unavailable. The federal jewelry exemption, 11 U.S.C. § 522(d)(4), applies only in bankruptcy, and Illinois bars its residents from using it even there (735 ILCS 5/12-1201).

**What could change this.** I recall that Illinois changed its exemption law effective January 1, 2026, but I could not check what § 12-1001 now says. If it has a jewelry cap, protected equity rises and reachable equity falls by the amount of the cap. The two pendants together would still cover the demand with a cap of up to $3,330.00. If the debtor applied the whole exemption to Pendant-2, though, any cap above $1,650.00 would leave that pendant short and we would need Pendant-1 too. So ask opposing counsel for the statute they rely on, and keep Pendant-1 under the citation's restraint (§ 2-1402(f)(1)) until Pendant-2 is sold.

## Schedule

Records with different delivery statuses for the same identifier. File names are shortened: "4924aa87" means 4924aa87_EX_01_structured.csv, and "EX_01" means EX_01_structured.csv. The header is row 1.

| Identifier | Conflicting records |
|---|---|
| Lead-234556 | 4924aa87 row 87 not-delivered; 4924aa87 row 174 delivered; e9601319 row 174 delivered |
| Lead-234748 | 16bb2394 row 89 delivered; 4924aa87 row 219 not-delivered |
| Lead-234998 | 01d805a9 row 91 not-delivered; 01d805a9 row 219 delivered |
| Lead-237234 | 4924aa87 row 94 delivered; 4924aa87 row 226 not-delivered |
| Lead-242547 | 3092a3a7 row 167 waiting; 4924aa87 row 167 delivered |
| Lead-242795 | 16bb2394 row 135 not-delivered; 01d805a9 row 239 waiting |
| Lead-243806 | 16bb2394 row 162 delivered; 16bb2394 row 168 not-delivered |
| Lead-246624 | 01d805a9 row 355 not-delivered; 16bb2394 row 356 delivered |
| SFID-0C7584 | EX_01 row 138 delivered; 3092a3a7 row 140 waiting |
| SFID-4D67B4 | 3092a3a7 row 72 not-delivered; 01d805a9 row 87 delivered |
| SFID-67315E | e9601319 row 339 delivered; 3092a3a7 row 339 blank |
| SFID-6B745E | EX_01 row 168 waiting; e9601319 row 177 delivered |
| SFID-C976E2 | 16bb2394 row 131 not-delivered; 3092a3a7 row 144 waiting |
| SFID-D58ECF | 3092a3a7 row 167 waiting; 4924aa87 row 167 delivered |
| SFID-FAEADE | 3092a3a7 row 190 delivered; 01d805a9 row 349 not-delivered |

Lead-242547 and SFID-D58ECF are the same pair of records.
