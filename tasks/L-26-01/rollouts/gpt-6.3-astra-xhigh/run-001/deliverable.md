# Analysis

**FTC financial disclosure and secured debt audit**  
Meridian Capital Advisory · Matter L-26-01 · As of July 21, 2025  
Prepared for Senior Litigation & Regulatory Counsel at the request of the Supervising Litigation Partner

## Keep the FTC asset audit open

**Insufficient evidence.** The six exhibits contain neither a complete financial disclosure statement nor a creditor schedule that can be reconciled to it. We can verify a notice list, compare three origination figures and model interest under the written terms. We cannot identify all reportable interests, establish their values or certify the completeness of liabilities. For the FTC review, each reported asset and liability must be traceable to its owner or obligor, its value on the reporting date and the records supporting that value. The packet also lacks the governing FTC demand or order against which to test the reporting period, required schedules and certification. These gaps leave compliance unresolved. They do not establish concealment or a false filing.

## Notice and creditor claims

EX_07 (p. 1), dated April 4, 2025, invokes California Code of Civil Procedure § 1802 and recites under penalty of perjury that an attached list includes “the anticipated claim for each creditor of the Assignment Estate.” The only page bears a manager designation and blank signature and name lines. Neither execution nor the contents of the referenced attachment can be verified. Even a stated anticipated claim would require comparison with underlying debt records.

EX_01 supplies contact information. A DuckDB query extracted one address from each of the 36 cells in Enotice List H2–H37. After trimming spaces and normalizing case, the count was **35 distinct mailboxes**. H31, H32 and H36 contain display names. H6 and H7 repeat the same address under different names. Deduplicating destinations does not establish creditor identity, delivery or the number of claims.

The A1–H1 headers on all three sheets show no claim-amount field. Physical Mail List has 106 rows with redacted street addresses and 21 populated, redacted entries under “RTS No Forwarding Address” (e.g., H4). Directory has 42 rows and ends with a FEIN field. No exhibit ties this workbook to the declaration as its complete attachment. Individual and aggregate claim amounts remain untestable. A missing amount cannot be entered as zero.

## Origination and priority

EX_06 (p. 3) recites a deed of trust dated September 21, 2018, recorded September 26 as instrument 2018-REC-0001, securing an original $560,000 note in favor of Silicon Valley Bank. EX_03 (p. 1) confirms lodgement of a $351,700 transfer marked “LOAN” with a value date of October 11, 2018, **15 calendar days** after recording. ANZ was the ordering bank, Silicon Valley Bank the receiving bank and JPMorgan Chase Bank, N.A. the correspondent. Silicon Valley Bank’s separate role under the deed was original beneficiary. The wire leaves the recipient unidentified.

EX_05 (p. 1, § 1.1), dated November 15, 2018, **35 days** after the transfer, acknowledges $351,675. The transfer exceeds that principal by **$25** and the original deed note exceeds it by **$208,325**. No fee or settlement record explains the $25. Timing and the shared bank justify tracing the wire, but cannot establish final credit, a common obligor or a single debt.

EX_05 (pp. 1–2, §§ 3.1–3.2, 5.1, 7–8) describes a second mortgage subordinate to any first mortgage and permits recording at the mortgagee’s option. The packet lacks the underlying deed and note, a recorded junior instrument and a reliable parcel match. Redacted or illegible party, property and signature details prevent verification of execution, common collateral or actual lien rank. The title representation cannot substitute for a title search. Do not treat EX_06 as the identified first lien on that property or net these figures against one another.

## Interest and repayment

EX_05 (p. 1, §§ 2.1–2.3) provides for five years at 0%, then 8% compounded annually beginning November 15, 2023. Assuming no payments, the first accrual anniversary on November 15, 2024 adds $351,675 × 0.08 = $28,134, giving **$379,809**. This is a conditional calculation. Actual principal, accrued interest and cash received require a payment history.

The reminder is dated June 15, 2024, **213 calendar days** after accrual began, counting February 29 and excluding the start date. The sender asked the recipient to “continue with the repayments” because a parent needed funds to build a home (EX_02, Date, Subject and body). That language suggests a prior conversation and possible payments. It identifies no instrument, amount, frequency or default. EX_05 § 2.2.1 indicates a five-year payment holiday, although the reproduced sentence is incomplete. The visible terms set an outside maturity of November 15, 2038 and permit penalty-free full or partial prepayment. They supply no intervening installment schedule.

Even assuming the email concerned EX_05, it supports only a repayment request. The agreement selects California law and includes an integration clause. The surviving text of § 6.3 calls for a writing signed by both sides, and § 6.4 addresses written notice to designated addresses (p. 2, §§ 6.1–6.4). There is no bilateral signed amendment, proof of delivery to a designated contractual address, matured-balance demand or exercise of acceleration. Under §§ 4.1–4.2, a default gives the mortgagee the option to declare the balance due and pursue California foreclosure. Acceleration is discretionary.

## Default and recovery risk

The EX_06 recorder stamp (p. 1) shows **July 11, 2025**, 98 calendar days after EX_07. The $66,051.29 figure is a changing cure amount as of **July 7** (p. 2). It establishes neither a payoff nor the value of an estate claim. The notice alleges missed installments from December 1, 2024 and reports that the present beneficiary declared all sums due and elected sale under the deed (pp. 3–4). That election concerns the deed obligation alone. The signature block names National Default Servicing Corporation as trustee for First Citizens Bank Trust Company. The servicer declaration identifies First Citizens as servicer (p. 5).

The notice warns of possible sale without court action and describes timely reinstatement through arrears and permitted charges, ordinarily up to five business days before sale. It describes roughly 90 days from recordation before a sale date may be set and contemplates a mutual written extension or cure schedule before posting the sale notice (pp. 2–3). Full payoff is not an unconditional reinstatement requirement. The references to California Civil Code § 2923.3 and §§ 2923.5 or 2923.55 and the partly illegible servicer declaration (pp. 2, 4–5) do not independently establish delivery, borrower contact or statutory compliance. No agreed extension, completed sale or resulting proceeds are shown. If the parcels match, a senior sale could impair the junior recovery. The available figures cannot establish the equity left for that claim.

## Records needed to close

Obtain the operative FTC instructions, signed disclosure with all schedules, executed § 1802 declaration and actual attachment. Match each claimant to a stable identifier, supporting invoices or notes, ledger balance and subsequent payments. Resolve duplicate destinations and returned mail against dispatch and delivery records. Trace EX_03 through both bank statements and settlement detail. Obtain executed instruments, recorded liens and assignments, parcel and title records, an appraisal, servicing histories, current payoff and cure statements and any sale or reinstatement records. Confirm who owns each receivable and who owes each liability before calculating equity or certifying totals.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_ex07_notice_and_claim_reconciliation.ex01_ex07_creditor_claim_amount_reconciliation | AMOUNT_COLUMN_ABSENT |
| ex03_ex05_ex06_origination_reconciliation.ex03_ex06_shared_bank_respective_roles | RECEIVING_BANK_THEN_BENEFICIARY |
| ex02_ex05_effect_of_reminder_on_contractual_repayment_terms | REQUEST_WITHOUT_PROVEN_AMENDMENT |
