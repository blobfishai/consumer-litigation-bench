PRIVILEGED & CONFIDENTIAL — ATTORNEY–CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT

**contract-formation-liability-memo.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (defense and regulatory compliance)
**MATTER:** L-20-01 — Contract formation, automated onboarding timestamp reconciliation, consulting-fee billing audit
**AS OF:** June 29, 2024
**RECORD:** Closed-book packet EX_01–EX_07 only (four platform history extracts, two Funding Estimate Agreement forms, one blank credit application)

# Analysis

## A. Short answer

**Overall status: INSUFFICIENT_EVIDENCE.** The packet does not contain complete signed assent or version-linkage proof, so it cannot resolve contract formation or billing liability on the merits.

- **The two agreement forms are unsigned.** EX_02 was issued 11/24/2015 with a flat 8% fee. EX_03 was issued 9/15/2015 with tiered fees of 9.9%, 9.99% and 11.99%.
- **The four history extracts show no assent.** EX_01, EX_05, EX_06 and EX_07 contain only a "Document created" entry and a truncated "Document automatically" entry. None records a send, view, signature or completion event, a signer identity, or an IP address.
- **Face-of-document questions can be answered exactly.** These include dates, rates, grace periods and shared clauses.
- **The decisive question cannot.** The record does not show which version, if any, the counterparty adopted with intent to sign.

This is a missing-proof gap, not an affirmative refutation. No rejection, rescission or void notice appears, so CONTRADICTED does not apply, and the precedence rule puts INSUFFICIENT_EVIDENCE ahead of MIXED.

- **Assent/version linkage:** UNRESOLVED_ATTRIBUTION.
- **EX_03 upper-rate alignment:** COVENANT_ACKNOWLEDGEMENT.

## B. Governing standards

**Formation.** Both forms select Delaware law in Clause 11 (EX_02 p.2; EX_03 p.3).
- A contract requires intent to be bound, sufficiently definite terms and consideration: *Osborn ex rel. Osborn v. Kemp*, 991 A.2d 1153, 1158 (Del. 2010).
- Assent is judged by overt manifestation, not subjective intent: *Industrial America, Inc. v. Fulton Industries, Inc.*, 285 A.2d 412, 415 (Del. 1971).
- Where the offer prescribes the manner of acceptance, that manner must be followed: Restatement (Second) of Contracts § 60.
- An offer lapses at the time it specifies (§§ 36(1)(b), 41(1)). A late acceptance operates at most as a new offer (§ 70).

**Electronic assent.**
- E-SIGN bars denying legal effect solely because a record is electronic (15 U.S.C. § 7001(a)).
- But an "electronic signature" must be "executed or adopted by a person with the intent to sign the record" (§ 7006(5)).
- Records must be capable of accurate reproduction (§ 7001(e)).
- Delaware's UETA gives electronic signatures legal recognition (6 Del. C. § 12A-107). It attributes a signature only if it was "the act of the person," which may be shown through the efficacy of a security procedure (§ 12A-109(a)). The statute applies only where the parties agreed to transact electronically (§ 12A-105(b)).

**Proof.**
- System-generated audit trails must be authenticated as the output of a reliable process (Fed. R. Evid. 901(a), 901(b)(9), 902(13)).
- Contract content is proved by an original or qualifying duplicate (Fed. R. Evid. 1002–1004; the Delaware Rules of Evidence counterparts are materially identical).

**Construction and fee enforceability.**
- The contract is read as a whole without surplusage: *Elliott Assocs., L.P. v. Avatex Corp.*, 715 A.2d 843, 854 (Del. 1998).
- Specific terms control general ones: *DCV Holdings, Inc. v. ConAgra, Inc.*, 889 A.2d 954, 961 (Del. 2005); Restatement § 203(c).
- Ambiguity is construed against the drafter: *Norton v. K-Sea Transp. Partners L.P.*, 67 A.3d 354, 360 (Del. 2013); Restatement § 206.
- Liquidated sums must be a reasonable forecast, not a penalty: Restatement § 356(1); *Delaware Bay Surgical Servs., P.C. v. Swier*, 900 A.2d 646, 650 (Del. 2006).
- Contract interest is bounded by 6 Del. C. § 2301 where the deferral is a loan or forbearance.

## C. Assent and version linkage (EX_01, EX_02, EX_03, EX_05, EX_06, EX_07)

1. **No executed signature page.** EX_02 p.3 and EX_03 p.4 show "Name of Applicant: / Signature of Applicant: Date:" with every field blank.
   - Both forms make signature the contemplated mode of acceptance: "By signing this agreement" (EX_02 p.5) and "If agreement is signed" (Clause 16).
   - The only recurring mark is a two-letter "CA" legend on pp.1–5 of both forms. The record does not show whether it is an initialing mark, a form or jurisdiction code, or a template artifact.
   - The same legend appears on both competing versions, so even read as initials it cannot identify which version was adopted.
2. **No signing event in any history.** EX_01, EX_05, EX_06 and EX_07 each list only "Document created by Underwriting Department" and "Document automatically" (event verb truncated), followed by a May 2019 timestamp.
   - "Status:" and "IP address:" are blank.
   - The Transaction ID is blank (EX_01, EX_06, EX_07) or "[REDACTED-ID]" (EX_05).
   - Nothing attributes an electronic signature to any person under 15 U.S.C. § 7006(5) or 6 Del. C. § 12A-109.
3. **The histories do not map one-to-one onto the instruments.**
   - **EX_01** carries the only document title: "8 percent fee_ Funding Estimate Agreement_Edita[ble contract] … Continued V13". It matches EX_02's 8% economics but was created 2015-11-25 1:53:07 AM, after EX_02's 11/24/2015 issue date.
   - **EX_07** was created 2015-11-24 5:18:47 PM, on EX_02's issue date, but is untitled. Two histories thus compete for one instrument, and neither shows assent.
   - **EX_01 vs. EX_07 timing.** EX_01 was created 30,860 seconds (8h 34m 20s) after EX_07, yet their 2019 automatic entries are 165 seconds apart, a difference of **30,695 seconds**. Near-identical entries for records created hours apart point to a batch system process, not an act by either party.
   - **EX_05** was created 2015-09-15 6:09:20 PM, EX_03's issue date, but its redacted ID prevents a match.
   - **EX_06** was created 2016-04-06 and matches no produced instrument.
     - Its automatic entry (2019-05-07 12:31:05 PM) is **62,352 seconds** after the latest automatic entry among histories created on an EX_02 or EX_03 issue date. That latest entry is EX_07's, at 2019-05-06 7:11:53 PM.
     - EX_01 is excluded from that comparison because, as displayed, it was created on 11/25.
     - Taken together, the four "automatic" entries form one record-wide 2019 sweep lasting 82,911 seconds (23h 01m 51s), from EX_05 at 1:29:14 PM on 5/6 to EX_06 on 5/7.
   - **Approval date.** EX_02's "Approved by" field reads 10/28/2015, 27 days before its own issue date, which suggests template carry-over.
   - **Version divergence.** The forms differ beyond price:
     - EX_02 alone has the 21-day collection sentence, the liquidation-fee sentence and the no-card-closure acknowledgement.
     - EX_03 alone offers the $1,499 business-plan service.
   - **Appendix A** (counterparty identity and client maximum funding amount) is redacted in full in both forms (p.6).
   - **Time zones.** The extracts were printed 2024-05-29/30 with no time-zone legend. A UTC offset might explain EX_01's 11/25 date, but the record does not establish one.
4. **Doctrinal result.** UNRESOLVED_ATTRIBUTION is the only supportable category.
   - **CONTEMPORANEOUS_ACCEPTANCE fails.** There is no contemporaneous signature.
   - **SUBSTITUTED_TERMS fails.** Clause 10's merger language ("supersedes any prior written or oral …") would let a later-signed EX_02 displace EX_03, but neither form is signed.
   - **DEFERRED_RATIFICATION fails.** No invoice, payment, approval or other performance appears.
   - **DOCUMENTED_REJECTION fails.** No rejection is recorded.

## D. Offer windows and the Clause 16 credit-refresh trigger

Clause 16 of both forms provides: "If agreement is signed, 7 or more days after issuance, Client agrees to re-enroll or maintain access to their credit" (EX_02 p.2; EX_03 p.3).

- **EX_02.** Issued 11/24/2015; "Offer Valid Until: 12/01/2015" (p.5).
  - The first refresh-triggering signing date is **2015-12-01**, **0** days after the offer expires.
  - A signature on the last valid day would be timely but would trigger the refresh duty.
- **EX_03.** Issued 9/15/2015; valid until 9/18/2015 (p.1).
  - The first refresh-triggering signing date is **2015-09-22**, **4** days after the offer lapsed.
  - Any EX_03 signing that triggers Clause 16 is therefore a post-lapse acceptance. Under Restatement §§ 41 and 70 it would at most be a counter-offer requiring Meridian's acceptance, and the record shows none.
- **Window comparison.** The offer windows are 7 days (EX_02) and 3 days (EX_03), a difference of **4** days.

The missing signing date therefore controls both timeliness and the refresh obligation.

## E. Consulting-rate reconciliation

- **EX_02** is internally consistent at a flat 8% (Clause 2, p.1; acknowledgement, p.3; fee box, p.5).
- **EX_03 is internally inconsistent on the upper rate.**
  - The estimate (p.1) reads "above $35,001 … 9.9%" and "below $35,000 … 11.99%".
  - Clause 2 (p.2) and the Client Acknowledgement (p.4) both state 9.99% above $35,001 and 11.99% below $35,000.
  - The covenant and acknowledgement coincide; the estimate diverges. The result is **COVENANT_ACKNOWLEDGEMENT**, with the acknowledgement **9 basis points** above the estimate.
- **Tier gap.** Approvals of $35,000.00–$35,001.00 inclusive fall in neither tier. That is **101** whole-cent values (3,500,000–3,500,100 cents). Under § 206 and *Norton*, both the gap and the 9.9%/9.99% conflict are likely construed against Meridian as drafter.
- **Lower-tier version sensitivity.** At EX_02's $30,000 floor:
  - EX_03 Clause 2 yields $3,597.00 (11.99%).
  - EX_02 yields $2,400.00 (8%).
  - Difference: **$1,197.00**.
- **Upper-tier sensitivity.** At EX_02's $45,000 ceiling, uncapped:
  - Clause 2 yields $4,495.50 (9.99%).
  - The estimate yields $4,455.00 (9.9%).
  - Difference: **$40.50**.
- **Why "uncapped" matters.** Clause 5 bars invoicing above 120% of the Funding Amount or the Appendix A maximum, "whichever is greater." For EX_03 the 120% figure is $42,000, and the Appendix A maximum is redacted, so the capped figure cannot be computed.

## F. Billing exposure at the common range floor

- **Grace periods.** Clause 4 imposes a flat $250 fee for payment "not received within a 3 day grace period from issuance of invoice" in EX_02 (p.1). EX_03 (p.2) allows 7 days.
- **Common floor.** The overlap of $30,000–$45,000 and $15,000–$35,000 is $30,000–$35,000, so the floor is $30,000.
- **Exposure on the first day after the 3-day grace.** Interest, the $249 application fee, optional services and collection costs are excluded.
  - EX_02: $2,400 + $250 = $2,650.
  - EX_03: $3,597 + $0, because its grace period is still running.
  - EX_03 minus EX_02: **$947.00**.

**Enforceability risks.**
- **Late fee.** Grace runs from *issuance*, but payment is due "upon receipt of invoice," and neither form specifies an invoice-delivery method. A mailed invoice could therefore pass EX_02's 3-day grace before it arrives, which creates penalty exposure under § 356 and *Swier*.
- **Interest.** The clause sets the "greater of" 1.5% per month "or the maximum amount permitted by law." It cannot lawfully exceed the statutory ceiling.
- **Upfront fees.** "NO UPFRONT FEES" sits beside a "$249-" application and underwriting fee (EX_02 p.5; EX_03 p.1). A claimant or regulator could exploit that inconsistency.

## G. Shared express billing and enforcement terms

Four terms appear verbatim in both forms (EX_02 p.1; EX_03 p.2):
- **SUPPLEMENTAL_BILLING.** Clause 4 permits additional invoices for delayed approvals.
- **SHORTFALL_FEES.** Clause 5 keeps the client liable for fees on actual funding below the range.
- **ENFORCEMENT_FORBEARANCE.** Clause 8 provides that "no delay or omission in the enforcement of payment … shall affect the liability of the Client."
- **CANCELLATION_SURVIVAL.** Clause 9 preserves fees on approvals submitted before cancellation.

Four candidate terms are excluded:
- **COLLECTION_WAIT.** The 21-day third-party-collection sentence appears only in EX_02.
- **RECEIPT_GRACE.** Both grace periods run from issuance, not receipt.
- **CLIENT_CEILING.** The cap is the greater of two measures, and the client figure is redacted.
- **LOWER_INTEREST.** Both forms specify the greater measure.

These shared terms bind only if assent to one form is proved.

## H. EX_04 guarantor rule

- EX_04 (pp.2–3) requires guarantors holding at least 51% in aggregate, and every stockholder at 20% or more must guarantee.
- Non-guarantors may therefore hold at most 49% in aggregate, each below 20%.
- Since 49/20 = 2.45, at least **3** non-guarantor stockholders are needed to hold that maximum.
- EX_04 is a blank, unsigned form with no link to EX_02 or EX_03, so it supports no guaranty liability.

## I. Recommendations

1. **Preserve the platform record.** Issue preservation notices covering:
   - the e-signature platform's native event logs (sent, viewed, signed and completed events; IP addresses; authentication; certificates of completion);
   - envelope and transaction IDs;
   - the "8 percent fee … V13" template lineage;
   - the May 2019 automated-process logs.
2. **Authenticate the extracts.** Obtain a Fed. R. Evid. 902(13) custodian certification explaining the time-zone basis and the truncated "automatically" event.
3. **Fill the redactions.** Obtain the unredacted Appendix A and the EX_05 transaction ID under a protective order.
4. **Test ratification.** Collect invoices, approvals and payment ledgers.
5. **Hold back on fees.** Assert no late fee or interest until the operative version is fixed. Evaluate conceding the lower EX_03 upper rate and the gap band.
6. **Run a regulatory screen.** Review the upfront-fee wording and the "CA" legend under applicable credit-services and advance-fee rules.

# Schedule

| Field | Record conclusion |
|---|---|
| ex02_ex03_consulting_rate_reconciliation.ex03_upper_rate_textual_alignment | COVENANT_ACKNOWLEDGEMENT |
| ex01_ex02_ex03_ex05_ex06_ex07_assent_and_version_linkage | UNRESOLVED_ATTRIBUTION |
