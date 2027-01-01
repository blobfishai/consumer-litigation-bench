# Memorandum: Collection strategy and proposed stipulations

**Date:** February 28, 2026

**Re:** Enforcing the consent judgment (N.D. Ill.) and answering opposing counsel's stipulation request

**Bottom line.** Demand $2,500.00 in judgment principal. Seek turnover of Pendant-2 only and apply $2,500.00 of its net sale value to the judgment, which leaves a balance of $0.00. We can stipulate to what the five covered records say. We should not stipulate either way on receipt, autodialer use or consent, because the exports alone prove none of them for any covered lead.

# Judgment

We should demand **$2,500.00**: five covered leads at $500.00 each, judgment principal only.

The six exports show five distinct external leads between Lead-201930 and Lead-201959 in campaign SFID-D88A79. Each has a single record, on row 2 of a different export. No lead in that range appears outside the campaign. The payment term applies regardless of delivery, so the statuses below do not change the count.

| Lead | Export | Conversation | Delivery Status | Delivery Error Message |
|---|---|---|---|---|
| Lead-201931 | EX_01_structured.csv | SFID-07560D | waiting | Success |
| Lead-201939 | e9601319_EX_01_structured.csv | SFID-BFA2C0 | not-delivered | Success |
| Lead-201944 | 3092a3a7_EX_01_structured.csv | SFID-2BB2D1 | (blank) | (blank) |
| Lead-201951 | 16bb2394_EX_01_structured.csv | SFID-6395EF | not-delivered | Success |
| Lead-201955 | 4924aa87_EX_01_structured.csv | SFID-8FB24D | (blank) | (blank) |

The $500.00 rate is the statutory sum for each violation under 47 U.S.C. § 227(b)(3)(B). The underlying rule, § 227(b)(1)(A)(iii), restricts autodialed calls to cell phones, and a text counts as a call. *Campbell-Ewald Co. v. Gomez*, 577 U.S. 153, 156 (2016). Awards above that sum, up to $1,500 per violation, require a willful or knowing violation and fall outside the payment term as you described it. The demand should state that postjudgment interest (28 U.S.C. § 1961) and costs are excluded but not waived.

The consent judgment was not in the file I reviewed. Please compare this count and rate with its exact wording before the demand goes out.

# Evidence

**What we can offer.** We can stipulate that the five records exist and say what the table above shows, and that each has a created time of 2019-04-30 09:08:41. First confirm who generated the exports and that our copies are true and complete. The stipulation should state that it does not modify the payment term, reopen liability or concede any point reserved below.

**What to reserve.** For every covered lead, the exports alone leave these four points unproved:

- **Receipt by the intended recipient.** No covered record is marked delivered. The entries do not prove non-receipt either, since one is still "waiting" and two are blank. "Success" in the error column is not proof of delivery: across the exports it also appears on 708 records marked not-delivered and 144 marked waiting. The exports contain no recipient phone number, message text or reply.
- **Autodialer use.** No field identifies the sending equipment. An autodialer must be able to store or produce numbers using a random or sequential number generator. *Facebook, Inc. v. Duguid*, 592 U.S. 395 (2021). The identical created times suggest a batch send, which is not the same thing.
- **Prior express written consent.** That takes a signed agreement with specific disclosures. 47 C.F.R. § 64.1200(f)(9). No field records one. The Lead.Channel entries, such as "Lending Tree", name a lead source and nothing more.
- **Absence of any consent.** The exports have no consent field, and silence does not prove that consent was never given. Consent is the caller's burden. *Blow v. Bijora, Inc.*, 855 F.3d 793, 803 (7th Cir. 2017).

We do not need any of these points to collect. The payment term already fixes what is owed for each lead, and a supplementary proceeding asks only whether there are assets to apply to the judgment. *Schak v. Blom*, 334 Ill. App. 3d 129, 133 (1st Dist. 2002). Equally, we should not present the judgment as proof of these facts, because a consent judgment ordinarily does not decide issues that were never litigated. *Arizona v. California*, 530 U.S. 392, 414 (2000).

**Reliability check.** Across all 2,160 records, seven conversations and eight external leads carry more than one delivery status, counting blank as a status. None is a covered conversation or covered lead. The tables identify each export by the prefix before "_EX_01_structured.csv"; "EX_01" is the export with no prefix.

| Conversation | Conflicting records |
|---|---|
| SFID-0C7584 | delivered (EX_01, row 138); waiting (3092a3a7, row 140) |
| SFID-4D67B4 | delivered (01d805a9, row 87); not-delivered (3092a3a7, row 72) |
| SFID-67315E | blank (3092a3a7, row 339); delivered (e9601319, row 339) |
| SFID-6B745E | waiting (EX_01, row 168); delivered (e9601319, row 177) |
| SFID-C976E2 | not-delivered (16bb2394, row 131); waiting (3092a3a7, row 144) |
| SFID-D58ECF | waiting (3092a3a7, row 167); delivered (4924aa87, row 167) |
| SFID-FAEADE | not-delivered (01d805a9, row 349); delivered (3092a3a7, row 190) |

| External lead | Conflicting records |
|---|---|
| Lead-234556 | not-delivered (4924aa87, row 87); delivered (4924aa87, row 174; e9601319, row 174) |
| Lead-234748 | delivered (16bb2394, row 89); not-delivered (4924aa87, row 219) |
| Lead-234998 | not-delivered (01d805a9, row 91); delivered (01d805a9, row 219) |
| Lead-237234 | delivered (4924aa87, row 94); not-delivered (4924aa87, row 226) |
| Lead-242547 | waiting (3092a3a7, row 167); delivered (4924aa87, row 167) |
| Lead-242795 | waiting (01d805a9, row 239); not-delivered (16bb2394, row 135) |
| Lead-243806 | delivered (16bb2394, row 162); not-delivered (16bb2394, row 168) |
| Lead-246624 | not-delivered (01d805a9, row 355); delivered (16bb2394, row 356) |

The conflicting records have different created times, and six of the eight lead conflicts involve different conversation IDs, so some may be separate messages rather than errors. Until someone explains them, we should not stipulate that the status column is accurate or final.

# Turnover

Request **Pendant-2 only**. Its turnover value is **$2,500.00**, the amount to apply to the judgment, and the balance left to collect is **$0.00**.

**Authority for the order.** Federal Rule of Civil Procedure 69(a)(1) applies Illinois procedure to enforcement here. Under 735 ILCS 5/2-1402(c)(1), the court can order the debtor to deliver property in their possession to satisfy the judgment when their title is not substantially disputed. Section 2-1402(e) covers the sale. The debtor owns and holds both pendants free of liens, so those conditions are met.

**No jewelry exemption applies.** Illinois law also governs exemptions, and its list of exempt personal property, 735 ILCS 5/12-1001, has no jewelry category. The statutory ceiling is therefore $0.00, protected equity is $0.00, and the whole $5,830.00 in the two pendants is reachable. The debtor may cite the $2,125 jewelry exemption in the Bankruptcy Code, 11 U.S.C. § 522(d)(4). It does not help: this is not a bankruptcy case, and Illinois residents cannot use that list even in one. 735 ILCS 5/12-1201. The Illinois categories that might otherwise reach a pendant, such as necessary wearing apparel or the general allowance for other property, are exhausted or unavailable on your facts.

**Why one pendant.** Pendant-1, at $1,680.00, cannot pay the judgment alone. Pendant-2, at $4,150.00, pays it in full and leaves $1,650.00 to return to the debtor. Seeking both would take more than we are owed. The order should reserve our right to Pendant-1 if Pendant-2 nets less than $2,500.00.

**Check before filing.** I had no legal database for this assignment, so please have every citation checked. Start with the current text of § 12-1001, because an amendment adding jewelry protection would change the protected and reachable figures. The request itself would hold unless that protection exceeded $3,330.00 in total: if the debtor kept Pendant-1 as exempt property, Pendant-2 would still yield the full $2,500.00.