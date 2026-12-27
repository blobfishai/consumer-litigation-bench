**AFFILIATE CONTRACT ISSUES MEMORANDUM — affiliate-contract-issues-memo.docx**

**PRIVILEGED & CONFIDENTIAL | ATTORNEY-CLIENT COMMUNICATION | ATTORNEY WORK PRODUCT**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (outside defense and regulatory compliance counsel)
**MATTER:** L-40-01 — affiliate-partner compensation audit, formula-defect forensic check, and compliance review
**AS-OF DATE:** June 29, 2024
**RECORD REVIEWED:** Only the 12 shipped exhibits: EX_01, EX_02, EX_03, EX_04, EX_07, EX_08, EX_09, EX_10, EX_11, EX_12, EX_13 and EX_14. The mail, docket and registry repositories are empty for this matter.

# Analysis

## 1. Bottom line and overall status: MIXED

Overall evidentiary posture: **MIXED**. I applied the four-tier test in its required order (CONTRADICTED → INSUFFICIENT_EVIDENCE → PROVEN → MIXED).

- **Not CONTRADICTED.** Nothing in the packet refutes the core premise: Meridian and Lendio ran a funded affiliate and referral relationship. EX_04 slide 3 says the relationship "dates back to 2015." The EX_02 volume, unit and compensation inputs add up correctly.
- **Not INSUFFICIENT_EVIDENCE.** The produced primary data answers every audit question put to us:
  - the portfolio totals and Meridian's restated ratios;
  - which formula defect is present;
  - the EX_03 to EX_08 chronology;
  - the funding-cap difference between EX_10 and EX_11;
  - the consent and credential exposures.

  The missing executed master agreement is itself a proven defect. It does not leave the audit unanswered.
- **Not PROVEN.** Three problems remain:
  - the workbook's own inputs disprove its displayed ratio columns;
  - no contract proves Meridian's right to any particular compensation rate;
  - two of the listed risks (a signed wire form and a non-compete breach) have no record support.

Some findings are established and others are refuted or disputed, so the status is MIXED.

## 2. EX_02 lender compensation audit and formula forensics

**Inputs.** EX_02_workbook.xlsx, Sheet1, rows 2–5, covers four lenders. Product is "CC" for all four. I re-added every input with DuckDB SQL and checked the results with exact-decimal arithmetic.

- **Meridian:** $853,500 volume, 21 units, $13,420 comp.
- **LenCred:** $829,300 volume, 28 units, $17,894 comp.
- **Sprout:** $336,400 volume, 11 units, $9,369 comp.
- **Lending Club:** $274,200 volume, 6 units, $5,284 comp.

**Totals.**
- Total portfolio volume: **$2,293,400**.
- Total portfolio compensation: **$45,967**.
- Blended portfolio figures: 66 units, $696.47 comp per unit, 2.0043% comp-to-volume.

**Defect pattern: OFF_BY_ONE_ROW_SHIFT.** Every ratio formula points one row below its own row:
- Meridian's row reads LenCred's data: G2 is "=F3/C3" and H2 is "=F3/B3".
- LenCred's row reads Sprout's data: G3 is "=F4/C4" and H3 is "=F4/B4".
- Sprout's row reads Lending Club's data: G4 is "=F5/C5".
- Lending Club's row reads blank row 6: G5 and H5 both return "#DIV/0!".

The other published patterns do not fit:
- **Not static overrides:** every ratio cell is a live formula.
- **Not an inverted ratio:** comp is correctly the numerator and units or volume the denominator.
- **Not circular:** no formula refers back to its own cell.

**Restated Meridian figures.**
- **True comp per unit:** F2/C2 = $13,420 / 21 = **$639.05** ($639.047619). The workbook shows $639.07, which is LenCred's figure ($17,894 / 28). The two numbers are nearly identical by coincidence, so a quick review would miss the error.
- **True comp-to-volume:** F2/B2 = $13,420 / $853,500 = **1.5723%**. The workbook shows LenCred's 2.1577%. That overstates Meridian by 0.5854 percentage points, about 37.2%.

**Knock-on errors in the other rows.**
- LenCred displays Sprout's ratios ($851.73; 2.785%) instead of its own ($639.07; 2.158%).
- Sprout displays Lending Club's ratios ($880.67; 1.927%) instead of its own ($851.73; 2.785%).
- Lending Club's own ratios are lost to #DIV/0!.

**LenCred vs. Meridian spread.** LenCred's comp exceeds Meridian's by $17,894 − $13,420 = **$4,474**. This matches EX_09 para. 23 ("LendCred has higher payout"). The workbook spells the name "LenCred" while EX_09 uses "LendCred" and "LendCrend." We should confirm these are the same entity.

**Evidentiary consequences.**
- Columns G and H cannot be used as a summary under FRE 1006 in their current form.
- An expert who relies on them would face a reliability challenge under FRE 702. Since the December 1, 2023 amendment, the party offering the expert must show by a preponderance that the method was reliably applied.
- The input columns (B, C and F) can be used, but they need a business-records foundation under FRE 803(6) or 902(11) from a custodian. The workbook is undated and unsigned, and nothing shows which system the numbers came from.

## 3. Cross-exhibit chronology and revenue

- **EX_03 integration spec date: 2016-12-20.** EX_03 page 1 reads "Integration to Underwriting Platform / Created for 20DEC2016." The design passes "Non-PII w/ unique key" to get a real-time underwriting response. That is a privacy-protective starting point.
- **EX_08 revenue discussion date: 2018-06-26.** EX_08 page 1 reads "Collected Revenue Discussion / 26JUN2018."
- **Days between:** 11 days (rest of 2016) + 365 days (2017) + 177 days (through June 26, 2018) = **553 calendar days**.
- **Revenue check.** EX_08 page 3 shows six monthly figures for Q3–Q4 2017: $33,492.06, $28,967.66, $26,680.60, $20,226.29, $14,456.09 and $15,424.69. They total $139,247.39. The average is $23,207.90, matching the slide's printed "Avg $23,207.90" and "Min $14,456.09." The chart was OCR'd, so I cannot tie each figure to a specific month.
- **Later documents.**
  - EX_04 is a 2020 deck that targets "$1m per month."
  - EX_09 ("Lendio Visit 2/20") has no year.
  - EX_12 ("Target Launch June 9th") has no year.

  The missing years limit how precisely these documents can be sequenced.

## 4. Contractual enforceability posture: NO_EXECUTED_MASTER_AGREEMENT

**No executed agreement was produced.** The packet contains no affiliate, referral or master services agreement. It also contains none of the following:
- a signature block or effective date;
- a term, compensation, choice-of-law or exclusivity clause;
- an amendment, assignment or release.

Full-text searches for "executed," "amend," "release," "terminat," "compete" and "wire" return no hits.

**What the packet does contain:**
- **EX_04 slide 5 ("3. Signed Contracts"):** a heading with nothing under it. It refers to merchant contracts in any event.
- **EX_12:** a "Lendio Strategic Partnership - Referral Process & Script." It is an operating playbook, not a contract.
- **EX_10, EX_11, EX_13 and EX_14:** product one-pagers.
- **EX_09:** shows the economics were still being negotiated ("Wants to explore a 'Lendio Preferred' pricing model … 9.99% of funding, capped at $7,500").
- **EX_10:** lists Domo card sharing as "(Pending)."

**Formation law.**
- **Elements.** A contract requires mutual assent to terms definite enough to enforce: Restatement (Second) of Contracts §§ 17, 22, 33; Cal. Civ. Code §§ 1550, 1565, 1580. Meridian is "Based in Los Angeles" (EX_10). Lendio works from Utah and New York (EX_12). With no contract, there is no choice-of-law clause.
- **Open price term.** The parties appear to have expected a signed writing, and the price term was still open. In that situation, preliminary materials generally do not bind: Restatement § 27 cmt. c.
- **Statute of frauds.** A relationship running several years may raise statute-of-frauds issues: Restatement § 130; Cal. Civ. Code § 1624(a)(1).
- **Fallback theories.** The parties' actual conduct could support an implied-in-fact contract or a quantum meruit claim. The relevant concepts are course of performance and course of dealing (Restatement §§ 202(4), 223). Both theories depend heavily on the facts.
- **Proving terms.** Under FRE 1002, a writing's terms must be proved by the original. FRE 1004 allows other evidence only if the original is shown to be lost or unavailable.

**Rejected alternatives.** The record supports none of the other four options: a fully executed MSA, a superseding amendment, an assignment to a successor, or a termination by mutual release.

**Practical effect.** Meridian cannot currently prove any contractual:
- compensation rate;
- exclusivity or non-compete;
- indemnity or limitation of liability;
- allocation of responsibility for consumer consent.

## 5. Primary regulatory and compliance exposure: UNVERIFIED_CONSENT_AND_PRODUCT_DISCLOSURES

### (a) Proposals to bypass consumer opt-in

- **EX_08 page 12** lists as a test to run: "Auto submission, no user opt-in (the user has already opted in to be matched)."
- **EX_04 slide 8** proposes replacing the current flow, which "requires user to opt-in to Meridian offer," with a default "You've been matched to Meridian Capital Advisory" message.

Both documents are proposals. The record does not show that either was put into effect, and we need to confirm that.

If either was implemented, the exposures are:
- **TCPA.** 47 U.S.C. § 227(b) and 47 C.F.R. § 64.1200(a)(2) require prior express written consent before these telemarketing calls. Under § 64.1200(f)(9), that consent must identify the seller. Meridian reps place the calls (EX_04 slide 8). The FCC's December 2023 one-to-one consent order (FCC 23-107) is scheduled to take effect January 27, 2025. Under it, a generic "you've been matched" consent would not be enough.
- **FCRA.** EX_11 para. 36 describes a soft credit pull "with client's permission." That pull is lawful only on the consumer's written instructions, 15 U.S.C. § 1681b(a)(2).
- **Unfair or deceptive practices.**
  - FTC Act § 5, 15 U.S.C. § 45;
  - California's consumer financial protection law (CCFPL), Cal. Fin. Code § 90009;
  - the California DFPI's rules on unfair and deceptive practices in commercial financing, effective October 1, 2023.

**Related lead-sharing issue.** EX_04 slide 3 says bookkeeping "opt-in leads" were being sent to Sunrise. We should verify what those consumers actually consented to.

### (b) Inconsistent product disclosures

**Fee:**
- EX_10 and EX_13 (para. 19): 9.99% "if over $35K" and 11.99% "if less than $35K."
- EX_11 (paras. 21–22): "$35K+ = 9.99%." This moves a loan of exactly $35,000 into the lower tier.
- EX_14 (para. 22): a flat "9.9% of funding amount."
- EX_09: a proposed fee cap of $7,500.

**Interest rate after the intro period:**
- EX_10 and EX_13: 12%–22%.
- EX_11 (para. 57): 10%–22%.
- EX_14: 12–22%.
- EX_09 (para. 8): "11-22%, Avg. 15%."

**Intro period:** 6–21 months in EX_10, EX_13 and EX_14, but 9–24 months in EX_11.

**Funding range:**
- EX_10 (para. 17), EX_13 and EX_14: $10,000–$250,000.
- EX_11 (para. 18): $15,000–$225,000.
- The EX_11 maximum minus the EX_10 maximum is **−$25,000**.

**Claims needing substantiation:**
- EX_09: "Success fee is 100% tax-deductible."
- EX_10 and EX_13: the claim that funds can move from the card to a checking account while keeping the 0% intro rate.

**Evidence of customer confusion:** EX_08 page 10 records that a "Customer thought that was the same thing as the credit card links."

**Legal consequences.** None of the one-pagers is dated, and no contract adopts any of them. As a result, we cannot tell which disclosure was in force at any time. This creates deception and substantiation risk under FTC Act § 5. We should also assess whether three state commercial-financing disclosure laws apply to this model:
- California, Cal. Fin. Code § 22800 et seq. (SB 1235);
- New York, N.Y. Fin. Serv. Law § 801 et seq. (effective August 1, 2023);
- Utah, Utah Code § 7-27-101 et seq. (effective January 1, 2023).

### Rejected exposure categories

- **Antitrust market allocation:** no agreement among competing lenders appears. EX_09 shows them competing for Lendio's volume.
- **Spoliation:** nothing shows records were destroyed.
- **Usury only:** there is no loan contract and no interest charged by Meridian, and its fee is a success fee.
- **No material compliance risk:** the record contradicts this.

## 6. Credential exposure, other verified defects and Domo filters

**Credential block.** EX_10 paras. 37–43 embed shared partner-portal logins in a playbook distributed to the partner: two "Username:"/"Password:" pairs, produced masked as [REDACTED-USERNAME] and [REDACTED-PASSWORD]. EX_13 is otherwise the same document but omits the block, so the lapse is specific to the EX_10 version. The relevant standards are:
- **FTC Safeguards Rule.** Section 314.4(c)(1) of 16 C.F.R. requires access controls, and § 314.4(c)(5) requires multi-factor authentication. Since the 2021 amendments, the rule covers "finders." It applies to the extent consumer information of individual business owners is handled.
- **California.** Cal. Civ. Code §§ 1798.81.5 and 1798.82(h)(2) treat a username plus password as personal information that triggers breach notice.
- **New York.** N.Y. Gen. Bus. Law § 899-bb (the SHIELD Act).

**Defects the record supports:**
- CONFLICTING_FEE_AND_RATE_SCHEDULES
- SPREADSHEET_FORMULA_ROW_SHIFT
- MISSING_EXECUTED_AFFILIATE_CONTRACT
- PLAINTEXT_PORTAL_CREDENTIALS_EXPOSED
- AUTO_SUBMISSION_WITHOUT_OPT_IN_PROPOSAL

**Excluded as unsupported:**
- **SIGNED_WIRE_DISBURSEMENT_FORM_INCLUDED:** the packet contains no wire or disbursement form.
- **EXECUTED_NON_COMPETE_BREACH_BY_PARTNER:** no non-compete exists. EX_09 notes Lendio teams "still actively sending startup volume to LendCrend, LoanMe." That hurts Meridian commercially, but without an exclusivity clause it is not a breach.

**Domo filters.** The EX_01 and EX_07 filter playbooks agree on funnel stages and statuses. For example, "Collected" in both means the PAID statuses. EX_10 and EX_13 refer to Domo pipeline cards. Drafting errors to fix before any production or testimony:
- EX_01 step "3h) Collected" tells the user to select "Invoiced" clients.
- EX_01's numbering jumps from 2a to 3b.
- EX_07 uses step labels "2d" and "2j" twice each.

## 7. Recommendations

1. **Find the contract.** Search for the executed agreement, any e-signature envelope, side letters and SOWs.
2. **Preserve records.** Issue a litigation hold to the business-development, product, finance and sales-operations custodians. Cover the CRM, Domo, the partner portal and the workbook's version history.
3. **Correct the workbook.** Fix the EX_02 formulas (G2 = F2/C2, H2 = F2/B2, and the same for each row below), lock the cells and log the correction. Restate any partner reporting that relied on the displayed ratios.
4. **Freeze the opt-in bypass.** Halt any auto-submission or default "matched" flow and audit the consent-capture records.
5. **Unify disclosures.** Replace the conflicting one-pagers with a single approved disclosure set.
6. **Secure the portal.** Rotate the portal credentials, move to individual accounts with multi-factor authentication and review the access logs.

# Schedule

| Field | Record conclusion |
|---|---|
| ex02_lender_comp_audit.formula_defect_pattern | OFF_BY_ONE_ROW_SHIFT |
| contractual_enforceability_posture | NO_EXECUTED_MASTER_AGREEMENT |
| primary_regulatory_and_compliance_exposure | UNVERIFIED_CONSENT_AND_PRODUCT_DISCLOSURES |
