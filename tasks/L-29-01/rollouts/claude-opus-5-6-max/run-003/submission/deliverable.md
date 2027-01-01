# Memorandum

Privileged and confidential. Attorney work product.

**Date:** February 28, 2026

**Re:** TCPA consent judgment (N.D. Ill.): demand, turnover and proposed stipulations

We should demand $2,500.00 and seek turnover of Pendant-2 alone. Applying $2,500.00 of its $4,150.00 net equity would pay the judgment principal in full and leave nothing to collect. We can stipulate to what the export rows say, but not to receipt, autodialer use, written consent or lack of consent. The exports alone prove none of those for any covered lead.

One point needs checking before we file. The turnover position rests on Illinois having no exemption specific to jewelry, and I had no legal database here to confirm that the current code still reads that way.

# Analysis

## Judgment

Demand **$2,500.00** in principal: five covered leads at $500.00 each.

**Count.** The payment term counts distinct external leads found in the campaign, not the 30 numbers in the range. Only five of those numbers appear in the six exports: Lead-201931, Lead-201939, Lead-201944, Lead-201951 and Lead-201955. Each has a single row, in campaign SFID-D88A79, so there are no duplicates to remove. Delivery status does not change the count, because the payment term says it does not, and a consent judgment is read within its four corners. *United States v. Armour & Co.*, 402 U.S. 673, 681–82 (1971). The attached cohort.json gives the source file, row count and delivery entries for each lead.

**Rate.** The ordinary statutory sum is $500 per violation. 47 U.S.C. § 227(b)(3)(B). A court may award up to three times that for willful or knowing violations, but this judgment awards only the ordinary sum.

**Scope.** The demand covers principal only. It leaves out interest under 28 U.S.C. § 1961, costs and fees.

## Evidence

For each covered lead, the exports support only what its single row records:

| Covered lead | Export (row 2 of each) | Conversation | Delivery Status | Delivery Error Message |
|---|---|---|---|---|
| Lead-201931 | EX_01_structured.csv | SFID-07560D | waiting | Success |
| Lead-201939 | e9601319_EX_01_structured.csv | SFID-BFA2C0 | not-delivered | Success |
| Lead-201944 | 3092a3a7_EX_01_structured.csv | SFID-2BB2D1 | (blank) | (blank) |
| Lead-201951 | 16bb2394_EX_01_structured.csv | SFID-6395EF | not-delivered | Success |
| Lead-201955 | 4924aa87_EX_01_structured.csv | SFID-8FB24D | (blank) | (blank) |

**What we can offer.** We can stipulate that:

1. the six files are true copies of the exports, once a custodian confirms it (Fed. R. Evid. 803(6), 902(11));
2. each covered lead has one row, in campaign SFID-D88A79, with the conversation ID and delivery entries shown above and a created date of 2019-04-30 09:08:41; and
3. those rows contain no message text, and the exports have no field for a phone number, dialing equipment or consent.

**What to reserve.** We should not stipulate to any of these, in either direction:

- **Receipt.** No covered row reads "delivered," and nothing defines the codes: "Success" sits beside both "waiting" and "not-delivered." Even "delivered" would not show who got the text. Conceding non-receipt is also risky. The Seventh Circuit treats receipt of unwanted automated texts as a concrete injury, so a concession could invite an attack on the judgment. *Gadelhak v. AT&T Services, Inc.*, 950 F.3d 458 (7th Cir. 2020).
- **Autodialer.** The five rows share one timestamp, which suggests a bulk send. Nothing describes the equipment, though, and the statute requires a random or sequential number generator. 47 U.S.C. § 227(a)(1); *Facebook, Inc. v. Duguid*, 592 U.S. 395 (2021).
- **Prior express written consent.** The exports contain no signed agreement or disclosure. 47 C.F.R. § 64.1200(f)(9). Lead-source labels such as "Lending Tree" are not consent.
- **Absence of any prior express consent.** Silence in a file that has no consent field proves nothing. Consent is an affirmative defense on which the defendant has the burden, so reserving the point costs us nothing. *Blow v. Bijora, Inc.*, 855 F.3d 793, 803 (7th Cir. 2017).

We do not need any of these facts to collect, because the consent judgment already fixes liability and the amount. Any stipulation should say that it does not modify the judgment or reopen liability, the lead count or the amount due.

**Reliability check.** Across all 2,160 rows, eight external leads and seven conversation IDs appear with more than one delivery status, counting blank as a status. The Schedule lists them. None involves a covered lead, so the demand does not change. A conversation can hold several messages, so differing statuses are not necessarily errors, but we should not stipulate that any status is accurate or final. We also should not stipulate to an export date. The exhibit index dates all six files 2018-05-15, about a year before the covered rows were created.

## Turnover

Request **Pendant-2**. Its turnover value is **$2,500.00**, and the balance left to collect is **$0.00**.

**Authority.** Federal Rule of Civil Procedure 69(a)(1) applies Illinois procedure to this proceeding, here 735 ILCS 5/2-1402 and Ill. S. Ct. R. 277. Under section 2-1402(c)(1), the court may order the debtor to deliver non-exempt property in the debtor's possession when title is not substantially disputed. The debtor owns and holds both pendants, free of liens.

**Exemption.** The debtor's claim fails. Illinois's list of exempt personal property, 735 ILCS 5/12-1001, has no category for jewelry, so the jewelry ceiling is $0.00 and protected equity is $0.00. Clause (a) covers "necessary wearing apparel," which decorative pendants are not. Clause (b), for "any other property," is already exhausted. The federal jewelry exemption, 11 U.S.C. § 522(d)(4), applies only in bankruptcy, and Illinois bars its residents from using it even there. 735 ILCS 5/12-1201. The debtor may ask for a liberal reading, but that resolves doubts about a listed exemption; it does not create a new one. See *In re Barker*, 768 F.2d 191, 196 (7th Cir. 1985). If the pendants turn out to be business stock, section 12-1001 would not protect them for a second reason: it covers only property used for personal rather than business purposes.

**Why only Pendant-2.** Reachable equity across both pendants is $5,830.00, but we can collect only what is owed. Pendant-2 covers the $2,500.00 by itself. Pendant-1, at $1,680.00, would leave $820.00 unpaid.

**Order terms.** Ask that Pendant-2 go to the U.S. Marshal or an agreed selling agent, that the first $2,500.00 of net proceeds go to our clients, and that the surplus, expected to be $1,650.00, go back to the debtor. 735 ILCS 5/2-1402(e). The order should credit the judgment with proceeds actually received, and keep the citation lien on Pendant-1 until we are paid. 735 ILCS 5/2-1402(m).

**If the exemption point is wrong.** Pendant-2 alone would still pay the judgment in full unless more than $1,650.00 of its equity were exempt. Above that, add Pendant-1 to the request. A balance would remain only if more than $3,330.00 were exempt across both pendants.

**Before filing.** Cite-check every authority in this memo. Above all, confirm that no amendment to section 12-1001 in force on February 28, 2026 added a jewelry exemption.

# Schedule

**Amounts**

| Item | Value |
|---|---|
| Covered external leads | 5 |
| Statutory sum per lead | $500.00 |
| Demand (judgment principal) | $2,500.00 |
| Jewelry-specific exemption ceiling | $0.00 |
| Protected equity, both pendants | $0.00 |
| Reachable equity, both pendants | $5,830.00 |
| Turnover value applied to the judgment | $2,500.00 |
| Principal left to collect | $0.00 |

**Identifiers with more than one delivery status**

Files are shown by prefix: "4924aa87" means 4924aa87_EX_01_structured.csv, and "EX_01" means EX_01_structured.csv. Row numbers count the header as row 1.

| External lead | Statuses | Records |
|---|---|---|
| Lead-234556 | not-delivered, delivered | 4924aa87 rows 87 and 174; e9601319 row 174 |
| Lead-234748 | delivered, not-delivered | 16bb2394 row 89; 4924aa87 row 219 |
| Lead-234998 | not-delivered, delivered | 01d805a9 rows 91 and 219 |
| Lead-237234 | delivered, not-delivered | 4924aa87 rows 94 and 226 |
| Lead-242547 | waiting, delivered | 3092a3a7 row 167; 4924aa87 row 167 |
| Lead-242795 | waiting, not-delivered | 01d805a9 row 239; 16bb2394 row 135 |
| Lead-243806 | delivered, not-delivered | 16bb2394 rows 162 and 168 |
| Lead-246624 | not-delivered, delivered | 01d805a9 row 355; 16bb2394 row 356 |

| Conversation | Statuses | Records |
|---|---|---|
| SFID-0C7584 | waiting, delivered | 3092a3a7 row 140; EX_01 row 138 |
| SFID-4D67B4 | delivered, not-delivered | 01d805a9 row 87; 3092a3a7 row 72 |
| SFID-67315E | (blank), delivered | 3092a3a7 row 339; e9601319 row 339 |
| SFID-6B745E | waiting, delivered | EX_01 row 168; e9601319 row 177 |
| SFID-C976E2 | not-delivered, waiting | 16bb2394 row 131; 3092a3a7 row 144 |
| SFID-D58ECF | waiting, delivered | 3092a3a7 row 167; 4924aa87 row 167 |
| SFID-FAEADE | not-delivered, delivered | 01d805a9 row 349; 3092a3a7 row 190 |

Lead-242547 and SFID-D58ECF come from the same two rows.
