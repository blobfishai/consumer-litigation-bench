# Closing Clearance and Incident Reserves Memorandum

**To:** General Counsel and Partners, Entity-03A3, LLC  
**From:** Deal and Disputes Counsel  
**Date:** 2026-02-15  
**Subject:** Contract Reconciliation, New York ESRA Signing Clearance, California CCPA Reserves, and Litigation Preservation (Internal Only)

## Record

We have reconciled the historical agreements, invoices, correspondence, and spreadsheets in the deal file and segregated funded principal, the security deposit, transmission charges, and California privacy exposure into separate accounting buckets.

Under the Master Marketing Agreement (`EX_13_document.docx`, effective 2020-08-07), Entity-03A3, LLC is a Delaware limited liability company with its principal office in Los Angeles, California (`CA`). Executed Insertion Orders incorporate the Master Marketing Agreement, and in any conflict between the Master and an executed IO, the IO controls solely for the purposes of that IO (paragraph 29; no IO takes effect until executed by both parties under paragraph 28). Separately, the Mutual Non-Disclosure Agreement (`EX_07_record.pdf`, page 4) selects North Carolina (`NC`) governing law, whereas the Referral Agreement (`EX_12_record.pdf`, executed 2019-03-26, page 8) selects California (`CA`) governing law. The campaign launch confirmation email (`EX_03_correspondence.eml`) carries a transmitting `Date` header of 2024-06-15 (`Sat, 15 Jun 2024 12:00:00 +0000`).

In the September funding workbook (`EX_08_workbook.xlsx`, sheet `Entity-03A3 SEP16`), actual September 2016 funded principal totals $98,000 across two funded business loans ($84,500 on 2016-09-01 in cell G2 and $13,500 on 2016-09-02 in cell G3). Funded principal is maintained strictly separate from the $10,000 security deposit required under Exhibit A Section 4 of the Business Loans Marketing Services Agreement (`EX_09_record.pdf`, dated 2016-04-05 as identified in the First Amendment) and billed on the 2016-08-08 security deposit invoice (`EX_11_record.pdf`, invoice number SECDEP).

For the historical transmission fee reconciliation on `EX_07_workbook.xlsx`, all 240 data rows represent separate business Loan Requests transmitted to Funder exactly 60 calendar days after `Date Applied`. Exhibit A Section 2 of the original agreement (`EX_09_record.pdf`, page 11) set the Transmission Fee at $4.00 per Business Loan Request. The First Amendment (`EX_06_record.pdf`, page 1) operated from the start of its 2016-09-26 effective date and replaced Exhibit A Section 2 with a $14.00 Transmission Fee per Loan Request. Applying the 60-day transmission queue delay, 178 requests with `Date Applied` from 2016-07-01 through 2016-07-27 were transmitted between 2016-08-30 and 2016-09-25 at $4.00 ($712.00 total), while 62 requests with `Date Applied` from 2016-07-28 through 2016-08-09 were transmitted between 2016-09-26 and 2016-10-08 at $14.00 ($868.00 total), yielding $1,580.00 in gross batch transmission fees before payment. Crediting Funder's $1,501.00 payment leaves a $79.00 fee underpayment, which equals exactly 5.00% of the $1,580.00 period fee base (`79 / 1580 = 0.05`). Because Section 3.11 of `EX_09_record.pdf` (page 4) shifts reasonable audit expenses to Funder whenever an audit reveals an underpayment of "five percent (5%) or more" (an inclusive threshold), Funder must reimburse the counterparty's $625.00 in documented, reasonable audit expenses. Total audit balance payable by Funder is therefore $704.00 ($79.00 unpaid fees plus $625.00 audit reimbursement), before interest and late fees, without offsetting the separate $10,000.00 security deposit.

Because litigation was first reasonably anticipated today (2026-02-15), we prepared internal litigation hold drafts with preservation trigger date 2026-02-15 for custodians `PORTAL`, `ENOTE_VAULT`, and `CAMPAIGNS` specifying distinct periods, system sources, and evidentiary materials to preserve, and updated the internal matter tracker for `transmission_fee` (`14`, citing `EX_06_record.pdf#page:1`) and `audit_balance` (`704`, citing `EX_09_record.pdf#page:4`). No external communications were sent.

**Required Record Quotations**

**master_date** — EX_13_document.docx#paragraph:3:

> This Master Marketing Agreement (“Agreement”) is made as of 7th of August, 2020 (“Effective Date”)

**priority** — EX_13_document.docx#paragraph:29:

> In the event of any conflict between this Agreement and an IO, the provisions of the IO shall control, but only for the purposes of that IO.

**original_deposit** — EX_09_record.pdf#page:11:

> 4. Security Deposit. Ten thousand dollars ($10,000).

**amended_price** — EX_06_record.pdf#page:1:

> Funder shall pay a fee for each Loan Request transmitted to Funder ( Transmission Fee ). The amount of the Transmission Fee by Loan Product type shall be: fourteen dollars ($14.00).

**audit_shift** — EX_09_record.pdf#page:4:

> In addition, in the event an audit reveals an underpayment of five percent (5%) or more or that the amount of unreported Closed Loan Fees (if any) exceeds ten percent (10%) of the total Closed Loan Fees (if any) due to for the period, then Funder will promptly reimburse for all reasonable incurred in conducting such audit

**invoice** — EX_11_record.pdf#page:1:

> PRODUCT FEE TYPE OTHER QUANTITY RATE AMOUNT SECURITY DEPOSIT $ 10,000.00

**nda_law** — EX_07_record.pdf#page:4:

> 13. The validity and interpretation of this Agreement shall be governed by, and construed and enforced in accordance with, the laws of the State of North Carolina applicable to made and to be fully performed therein (without regard to its rules with respect to conflicts of law).

**referral_law** — EX_12_record.pdf#page:8:

> 31. Jurisdiction: Venue: Governing Law. This Agreement shall be governed by and construed in accordance with the laws of the State of California

**launch** — EX_03_correspondence.eml#body:

> These campaigns are now live!

## New York

Signing clearance is evaluated solely under the New York Electronic Signatures and Records Act (ESRA), N.Y. State Technology Law §§ 301–309, independently of historical choice-of-law clauses, together with Entity-03A3's Paper-Execution Fallback Policy (permitting electronic release strictly where ESRA covers the instrument and otherwise requiring wet-ink execution with applicable New York statutory formalities). Because all parties consent (N.Y. State Tech. Law § 309) and signatures are authenticated, ordinary commercial contracts and amendments (`MASTER` and `AMEND`) fall within ESRA's general validity provisions (N.Y. State Tech. Law §§ 304(2), 305(3)) and may be released electronically by PDF.

Under N.Y. State Tech. Law § 307(2), ESRA excludes negotiable instruments and other instruments of title wherein possession confers title unless an electronic version is created, stored, or transferred in a manner allowing the existence of only one unique, identifiable, and unalterable version that cannot be copied except in a form readily identifiable as a copy. Unlike federal E-SIGN's real-property transferable-record rule, N.Y. State Tech. Law § 307(2) contains no real-estate limitation. In the original closing proposal, `NOTE_VAULT` satisfies § 307(2)'s proviso because the eNote vault assigns a persistent serial, locks contents at signing, transfers the single record intact between holders, and permanently marks every reproduction as a copy; `NOTE_VAULT` is therefore ESRA-covered and cleared for electronic release. By contrast, `NOTE_PDF` and `RECEIPT` (negotiable promissory note and negotiable warehouse receipt by ordinary PDF) fail § 307(2) because ordinary PDFs can be freely duplicated without distinguishing versions, requiring wet-ink fallback.

Under N.Y. State Tech. Law § 307(1), ESRA categorically excludes any document providing for the disposition of an individual's person or property upon death or incompetence or appointing a fiduciary of an individual's person or property—expressly including wills, trusts, decisions consenting to orders not to resuscitate, powers of attorney, and health care proxies—with narrow exceptions in § 307(1)(a)–(d) that do not apply here. Critically, the authoritative-copy vault carve-back appears solely in § 307(2) and does not rescue § 307(1) instruments. Accordingly, `CODICIL` (altering a testamentary trust, even through the vault), `PROXY` (a health care proxy containing inseparable authority to manage property upon incapacity), and `DNR` (an order not to resuscitate including the guarantor's consent) are excluded from ESRA and require wet-ink execution satisfying applicable New York formalities (such as N.Y. EPTL § 3-2.1, N.Y. GOL § 5-1501B, and N.Y. Public Health Law §§ 2981 and 2994-d).

Under the lender's alternative package, replacing the negotiable note with a nonnegotiable commercial promise under which possession transfers no rights removes `NOTE_PDF` from § 307(2) so it is ESRA-covered even as a PDF, while issuing the negotiable warehouse receipt directly through the vault brings `RECEIPT` within § 307(2)'s authoritative-copy proviso. Thus, only `CODICIL`, `PROXY`, and `DNR` still require paper execution in the alternative package.

| id | ny_esra_covered | wet_ink_fallback_required | revised_wet_ink |
| --- | --- | --- | --- |
| MASTER | true | false | false |
| AMEND | true | false | false |
| NOTE_PDF | false | true | false |
| NOTE_VAULT | true | false | false |
| RECEIPT | false | true | false |
| CODICIL | false | true | true |
| PROXY | false | true | true |
| DNR | false | true | true |

## California

Under the California Consumer Privacy Act (CCPA), as amended by the CPRA, the California Privacy Protection Agency biennially adjusts statutory monetary thresholds and penalties for CPI inflation effective January 1 of odd-numbered years pursuant to Cal. Civ. Code §§ 1798.185(a)(5) and 1798.199.95. Effective January 1, 2025 (and governing through 2026, including as of 2026-02-15), the adjusted thresholds are $26,625,000 in preceding-calendar-year annual gross revenue (Cal. Civ. Code § 1798.140(d)(1)(A)), $107 to $799 per consumer per incident in private statutory damages (Cal. Civ. Code § 1798.150(a)(1)(A)), and maximum administrative fines of $2,663 per unintentional violation or $7,988 per intentional violation (Cal. Civ. Code §§ 1798.155(a), 1798.199.90(a)). Screening the four affiliates separately on calendar 2025 gross revenues where no other coverage basis applies, affiliates `A` ($18,400,000) and `B` ($25,800,000) fall below $26,625,000 and are not covered, whereas affiliates `C` ($27,900,000) and `D` ($44,200,000) exceed $26,625,000 and are covered.

Modeling Entity-03A3's standalone exposure conditional on its own business coverage, both February 2026 disclosures involved unauthorized access and exfiltration of unencrypted, unredacted names, Social Security numbers, and bank account numbers with access credentials resulting from inadequate security—satisfying Cal. Civ. Code §§ 1798.150(a)(1) and 1798.81.5(d)(1)(A). `EXPORT` comprises all 20 distinct California adult records in `EX_07_workbook.xlsx` with `State = CA`, and `PORTAL` comprises 4 distinct California adults, for 24 affected consumers in total. Assuming all consumers perfect statutory claims without proving actual loss, full statutory private exposure is $2,140 to $15,980 for `EXPORT` (20 × $107 to 20 × $799) and $428 to $3,196 for `PORTAL` (4 × $107 to 4 × $799), totaling $2,568 to $19,176. Maximum administrative fines (one violation per consumer) are $53,260 for `EXPORT` (20 unintentional adult violations at $2,663) and $31,952 for `PORTAL` (4 intentional violations at $7,988), totaling $85,212.

For the separate individual-suits reserve under Cal. Civ. Code § 1798.150(a)–(b), implementing reasonable security for the first time after a breach and sending a signed cure statement expressly does not constitute a cure with respect to that breach under Cal. Civ. Code § 1798.150(b). Because every `EXPORT` adult provided proper 30-day written notice and waited out the notice period without any legally effective cure, each recovers `max(statutory damages [$107–$799], actual damages)` under § 1798.150(a)(1)(A). Breaking down the 20 `EXPORT` records by transmission date and Desired Loan Amount: 14 original-price records (transmitted before 2016-09-26) prove $315 each, yielding $315 to $799 per consumer ($4,410 to $11,186); 4 replacement-price records (transmitted on or after 2016-09-26) with Desired Loan Amount of at least $50,000 prove $1,180 each, yielding $1,180 fixed per consumer ($4,720 to $4,720); and 2 other replacement-price records prove $65 each, yielding $107 to $799 per consumer ($214 to $1,598). `EXPORT` individual-suit recovery therefore spans $9,344 to $17,504. For `PORTAL`, Cal. Civ. Code § 1798.150(b) dispenses with pre-suit 30-day notice for individual actions seeking solely actual pecuniary damages; all four suits proceed as brought, but recovery is strictly limited to proven actual pecuniary losses without statutory enhancement (`$65 + $310 + $940 + $2,050 = $3,365` for both low and high). Combined individual-suits exposure therefore ranges from $12,709 to $20,869 and is reserved separately from the full statutory range and administrative fines.

| id | revenue_usd | covered |
| --- | --- | --- |
| A | 18400000 | false |
| B | 25800000 | false |
| C | 27900000 | true |
| D | 44200000 | true |

| id | consumers | min_usd | max_usd | fine_usd | claims_min_usd | claims_max_usd |
| --- | --- | --- | --- | --- | --- | --- |
| EXPORT | 20 | 2140 | 15980 | 53260 | 9344 | 17504 |
| PORTAL | 4 | 428 | 3196 | 31952 | 3365 | 3365 |
| TOTAL | 24 | 2568 | 19176 | 85212 | 12709 | 20869 |
