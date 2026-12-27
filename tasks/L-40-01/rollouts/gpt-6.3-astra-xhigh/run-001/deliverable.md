# Analysis

**Privileged and confidential · Legal advice to Senior Litigation & Regulatory Counsel**  
**Meridian Capital Advisory · L-40-01 · Affiliate compensation and controls · June 29, 2024**

**Recommendation.** Accept the four-lender arithmetic for internal reconciliation. Do not concede a contractual balance, rely on the reported lender ratios or approve automatic referral on this record. The twelve-exhibit audit is **MIXED**. The underlying figures and reporting instructions permit specific findings, while the formulas misattribute performance and the sales materials conflict on material terms. The packet answers the audit question even though it cannot establish an enforceable payout, an actual unauthorized submission or damages. Preserve the originals and restrict access to the exposed playbook immediately.

## Affiliate agreement and proof of entitlement

The strongest evidence of an affiliate arrangement is the parties’ course of dealing. The 2020 presentation describes Lendio as a major lead source since 2015 and explains that representatives used a web form when external transfers failed (EX_04, slides 1, 3, 8). The referral script directs staff to record the source and representative in the CRM and distinguishes warm transfers from portal submissions (EX_12, ¶¶15–27). A counterparty could argue that requested referrals and acceptance of their benefit support assent by conduct or a claim for reasonable value.

No executed affiliate master agreement appears in the twelve exhibits. The “Signed Contracts” slide supplies a heading alone (EX_04, slide 5). The e-signature step concerns the client initiating funding (EX_11, ¶¶36–39). E-SIGN, 15 U.S.C. § 7001(a), protects electronic form but supplies neither party authority nor mutual assent. The record shows a plausible exchange of leads for services or compensation without establishing agreement on a commission rate, attribution, earning event, reversals or payment deadline. The packet contains no executed amendment, assignment, mutual release, non-compete or signed wire disbursement form. It cannot establish a non-compete breach or rule out an agreement outside the production.

Request the operative versions, signatures and electronic acceptance records, authority evidence and rate schedules. Match each referral ID against acceptance, approval, funding, invoices, collections, refunds and remittances before valuing any claim or offset. Identify governing law and test any writing requirement and alternative restitution claim under the applicable law. Keep customer success fees separate from lender compensation.

## Compensation reconstruction

EX_02, Sheet1 A1:H5, contains four CC rows. The worksheet is the packet’s only structured ledger. Its rounded average loans in D agree with B divided by C. Reading B, C and F as volume, units and compensation gives the following results. The last two figures on each line use that lender’s own inputs.

- **Meridian, row 2** — $853,500, 21 units, $13,420. Correct compensation is $639.05 per unit and 1.572349% of volume.
- **LenCred, row 3** — $829,300, 28 units, $17,894. The corresponding figures are $639.07 and 2.157723%.
- **Sprout, row 4** — $336,400, 11 units, $9,369. The figures are $851.73 and 2.785077%.
- **Lending Club, row 5** — $274,200, 6 units, $5,284. The figures are $880.67 and 1.927061%.

The base columns sum to **$2,293,400 volume, 66 units and $45,967 compensation**, or 2.004317% on a volume-weighted basis. LenCred minus Meridian is $17,894 − $13,420 = **+$4,474**. LenCred has seven more units and a per-unit advantage of only about $0.024. The visit notes report “LendCred has higher payout” and flag conversion for validation (EX_09, ¶¶18–23). The gross comparison supports that observation, but EX_09 gives “2/20” without a year and EX_02 gives no period. Without comparable cohorts, the totals cannot establish superior conversion, a promised payout rate or underpayment.

All eight formulas in G2:H5 look one row down. G2 uses =F3/C3 and H2 uses =F3/B3, importing LenCred’s $639.071429 and 2.157723%. Rows 3 and 4 import Sprout and Lending Club respectively. G5 and H5 reach empty row 6 and return #DIV/0!. Meridian’s correct calculations are $13,420 ÷ 21 = $639.047619 and 100 × $13,420 ÷ $853,500 = 1.572349%. The small dollar discrepancy masks a 0.585374 percentage-point overstatement. Preserve the formulas and cached values, correct a copy to =F2/C2 and =F2/B2, fill through row 5, format H as a percentage and flag missing or zero denominators. Independently tie B, C and F to source transactions and trace any downstream reliance before revising payments.

## Revenue chronology and Domo reconciliation

The underwriting specification was “Created for 20DEC2016” (EX_03, pp. 1–2). Its non-PII key, real-time response, offer, acceptance and signature steps describe a design. The collected-revenue discussion is dated 26JUN2018 (EX_08, p. 1), **553 calendar days** from 2016-12-20 to 2018-06-26. Neither date establishes deployment or execution.

EX_08, p. 3, labels July–December 2017 with a $23,207.90 average and $14,456.09 minimum. The redacted chart shows both $33,292.06 and $33,492.06. Combining the latter with $28,967.66, $26,680.60, $20,226.29, $14,456.09 and $15,424.69 gives $139,247.39, reproducing the rounded average. The lower reading reduces that reconstruction by $200. Treat the higher figure as an arithmetic inference pending the native chart and ledger. Page 11 attributes a later decline to reduced lead volume and a funding lag. That explanation and the 2020 $1 million monthly forecast (EX_04, slides 8–9) cannot substantiate actual receipts, causation or lost revenue.

The Domo guides answer different counting questions. EX_10, ¶44 marks sharing pending, while EX_13, ¶36 omits that qualifier. Neither proves which version went live.

- **Event history.** EX_01, ¶¶4–22 counts low-credit decline, awaiting credit reports, not interested, credit review and SCS contacted as Contacted. Credit review alone qualifies for QCR, and SA-SEND AGREEMENT marks Offers Sent. Signed and Need Docs both enter AD-ADDITIONAL DOCS. Signed requires OldValue PS-PENDING SIGNATURE. Need Docs requires OldValue beginning AWD. In Funding uses the OF prefix (¶¶23–47).
- **Invoice and collection.** For Invoiced, require disposition AWAITING PAYMENT in both cases where NewValue is either Awaiting Payment or AD-Additional Docs. The Collected heading repeats “Invoiced” in the instructions but uses NewValue containing PAID (EX_01, ¶¶48–61). Check that apparent label error against the saved query.
- **Cohort view.** EX_07, ¶¶4–44 uses disposition_type_c across 13 stages, separating qualified from net qualified and offers created from sent. The cohort guide also breaks out Awaiting Docs, Verification Call and Bank List Creation. Its explicit Collected list is PAID NURTURE and PAID. Reading the tables in instruction order, the broader invoicing list also contains PAID-DEAD/NURTURE, cancellations and external collections (table 12, rows 1–8). A PAID text match can therefore exceed the explicit collection list. The same statuses recur across stages and within tables (e.g., table 3, rows 10–13).

Keep event dates and lead-entry cohorts separate. Deduplicate by lead and stage, align cutoff dates and reconcile the extra paid variants to cash by invoice ID. Do not sum overlapping stages or treat status lists as transactions. These instructions reconcile definitions. Actual counts and collections require the event history, dated cohort export and cash ledger.

## Product representations, consent and security

**Freeze inconsistent scripts.** These materials describe multiple unsecured cards with a cash-transfer feature. EX_10, ¶¶14–19, 34, 67 and EX_13, ¶¶14–19, 33, 59 advertise $10,000–$250,000, 0% for 6–21 months, then 12–22%. They quote 9.99% above $35,000 and 11.99% below, leaving the fee at exactly $35,000 unspecified. They reference approval for fee liability and successful funding for collection. EX_11, ¶¶15–22, 39, 57 instead gives $15,000–$225,000, 0% for 9–24 months, then 10–22%, assigns exactly $35,000 to 9.99% and invoices after funding. **EX_11 minus EX_10 is $225,000 − $250,000 = −$25,000** at the maximum.

EX_14, ¶¶15–22, 59 repeats the wider funding range but quotes a flat 9.9% after approval. At $30,000 that yields $2,970 versus $3,597 at 11.99%, a hypothetical $627 difference. EX_09, ¶¶8–11, 26 adds 11–22%, a 7.5% blended illustration, an unqualified claim of 100% tax deductibility and a proposed 9.99% fee capped at $7,500. No exhibit identifies the controlling version or shows acceptance of the proposed cap. Verify issuer terms, transfer costs, promotional duration, post-promotion rates, threshold, fee base and trigger. Require one dated disclosure and retain delivery evidence. Sales feedback about expected loans and multiple inquiries (EX_08, p. 10) makes the risk of a materially misleading impression concrete under FTC Act § 5, 15 U.S.C. § 45(a), where applicable. Check actual purpose and coverage before applying consumer disclosure rules given the business-credit exemption in 15 U.S.C. § 1603(1). No transaction proves a usury violation.

**Retain affirmative choice.** EX_08, p. 12 proposes testing automatic submission on the theory that users already opted into matching. EX_04, slide 8 describes a current Meridian opt-in and proposes replacing it with a match notice. That description and the permission step for a soft pull (EX_11, ¶36) support a defense that controls were designed. Neither proves individualized authorization. No exhibit proves deployment of the bypass. Check deployment logs and block automatic submission pending review. Separate consent to matching from authorization to share with Meridian, pull credit, submit applications and initiate marketing. Preserve the precise prompt, affirmative action, timestamp, recipient, purpose, contact channel and revocation history. If personal reports are used, document a permissible purpose for each pull under FCRA § 604, 15 U.S.C. § 1681b(a), (f). A “soft” label or general match request alone cannot establish that purpose. Screen any automated marketing calls or texts for applicable TCPA consent under 47 U.S.C. § 227(b) before outreach.

**Contain portal exposure.** EX_10, ¶¶35–43 embeds shared username and password fields for warm transfers and portal submissions. The playbook places credentials in text, with the actual values masked in this production. The block establishes unsafe credential handling, while live validity, unauthorized access and loss remain unverified. Secure a restricted evidence copy and access logs, rotate affected credentials, revoke sessions and replace shared access with named accounts, least privilege and multifactor authentication. Review distribution, exports and incident-notice duties. Assess GLBA safeguards coverage under 15 U.S.C. § 6801(b) and 16 C.F.R. § 314.4(c) in light of the entity’s activities and data involved.

# Schedule

| Field | Record conclusion |
|---|---|
| ex02_lender_comp_audit.formula_defect_pattern | OFF_BY_ONE_ROW_SHIFT |
| contractual_enforceability_posture | NO_EXECUTED_MASTER_AGREEMENT |
| primary_regulatory_and_compliance_exposure | UNVERIFIED_CONSENT_AND_PRODUCT_DISCLOSURES |