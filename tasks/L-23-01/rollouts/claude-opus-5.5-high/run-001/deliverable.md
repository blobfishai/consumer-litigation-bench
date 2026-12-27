**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — PREPARED IN ANTICIPATION OF LITIGATION**

**MEMORANDUM — restitution-offset-schedule.docx**

**To:** Meridian Capital Advisory, LLC — Office of the General Counsel / Litigation File
**From:** Defense Damages & Restitution Counsel
**Date:** November 4, 2024
**Re:** *FTC v. Meridian Capital Advisory, LLC* (complaint filed Nov. 4, 2024) — FTC Act § 19 (15 U.S.C. § 57b) consumer-redress exposure; audit of produced Cash Summary workbooks FIN_01_2021_11.xlsx and FIN_02_2021_12.xlsx

# Analysis

## A. Question presented and short answer

**Question.** Can net consumer injury, or a certifiable FTC Act § 19 restitution figure, be determined from the two produced monthly Cash Summary workbooks (FIN_01_2021_11.xlsx and FIN_02_2021_12.xlsx) alone as of November 4, 2024?

**Short answer: No — overall status INSUFFICIENT_EVIDENCE.** The workbooks are internally sound: each opening-to-closing roll-forward ties to the cent, and November's closing balance carries exactly into December. They also let us bracket core-business exposure for the November 4 – December 31, 2021 window. After a **$695,836.57** Column D non-core carve-out, core booked gross income is **$2,181,047.36**, the workbook-supported core net-cash ceiling is **$1,447,947.69**, and the stress-screen lower bound is **$988,137.93**. But the workbooks cannot certify *net* consumer injury, for four reasons:

1. The December Bad Debt Allowance (−$1,192,909.43) is an unallocated accrual reserve.
2. There is no refund, cancellation, or chargeback register.
3. Booked receivables are never reconciled to cash actually received.
4. There is no client-level record of funding obtained or value delivered.

Separately, nothing in the record establishes the § 19(a) predicate, without which no § 19(b) redress may be awarded. These are missing dispositive primary records, not refutations of the premise. The status is therefore INSUFFICIENT_EVIDENCE, not CONTRADICTED or MIXED.

## B. Record reviewed and method

The visible production consists of exactly two exhibits, each with a single "Cash Summary" worksheet:

- FIN_01_2021_11.xlsx ("For the period November 4, 2021 to November 30, 2021," `sheet:Cash Summary!A3`)
- FIN_02_2021_12.xlsx ("For the month ended December 31, 2021," `sheet:Cash Summary!A3`)

Full-text searches across every visible repository for "refund," "chargeback," and "receivable" returned no hits. The mail, docket, and registry repositories are empty. No complaint, trade regulation rule, cease-and-desist order, general ledger, bank statement, Square settlement report, AR subledger, or client file was produced. Every figure below was extracted cell by cell, re-aggregated in DuckDB SQL using the Column D core/non-core tag, and verified with exact-decimal arithmetic.

## C. Limitations window — 15 U.S.C. § 57b(d) (Section 19(d))

Section 19(d) provides that "[n]o action may be brought by the Commission under this section more than 3 years after the rule violation to which an action under subsection (a)(1) relates, or the unfair or deceptive act or practice to which an action under subsection (a)(2) relates." Counting back from the November 4, 2024 filing, the first timely day is November 4, 2021. That is exactly where FIN_01 begins ("Nov 4-Nov 30, 2021," `sheet:Cash Summary!B5`). The production was scoped to the limitations period; the November 4 start is not a calendar-month artifact.

**Controlling rule: USC_15_57B_D_THREE_YEAR_LIMITATIONS.** The alternatives do not govern:

- **28 U.S.C. § 2462 (five years).** It governs actions "for the enforcement of any civil fine, penalty, or forfeiture," such as civil-penalty claims under 15 U.S.C. §§ 45(l) or 45(m). It applies only "[e]xcept as otherwise provided by Act of Congress," and § 57b(d) is such an Act for compensatory redress. *Kokesh v. SEC*, 581 U.S. 455 (2017), treated SEC disgorgement as a § 2462 "penalty," but it does not import a five-year look-back into § 19.
- **Section 13(b), 15 U.S.C. § 53(b).** It has no express time bar. After *AMG Capital Management, LLC v. FTC*, 593 U.S. 67 (2021), however, it supports only injunctive relief, so it cannot be used to reach pre-November 4, 2021 receipts for monetary redress.
- **"Five-year repose."** No such provision exists in § 57b(d).

**Caveat.** The § 57b(d) proviso lets an (a)(2) action be brought "at any time before the expiration of one year after" a § 45(b) cease-and-desist order "becomes final." If the FTC proceeds under (a)(2) on a recently final order, the reach-back could differ. We must confirm the pleaded theory, and we should resist any continuing-violation argument.

**Defense implication.** FIN_01's Opening Balance of $44,035,354.71 (FIN_01 `sheet:Cash Summary!B34`) is accumulated pre-window cash. It is time-barred and in any event is not a measure of consumer injury. We should oppose any attempt to use it as a redress base or as a proxy for collections.

## D. Section 19(a) predicate

Monetary redress requires the FTC to prove one of two predicates:

- **§ 57b(a)(1):** a violation of a trade regulation rule "respecting unfair or deceptive acts or practices," other than an interpretive rule. This includes rules Congress has deemed § 18 rules; for example, the Telemarketing Sales Rule is treated as a § 57a rule under 15 U.S.C. § 6102(c).
- **§ 57b(a)(2):** an unfair or deceptive act covered by a final cease-and-desist order applicable to the defendant, plus proof that "a reasonable man would have known under the circumstances was dishonest or fraudulent." Under § 57b(c), the Commission's administrative findings may then be conclusive.

**Finding: RULE_VIOLATION_OR_FINAL_CEASE_AND_DESIST_DISHONEST_CONDUCT.** A standalone § 5 complaint does not satisfy § 19(a). Neither does a § 13(b) preliminary injunction or asset freeze, or a state AG referral with a consumer survey. The workbooks contain no evidence on either prong, so entitlement is unproven on this record.

## E. Section 19(b) remedial scope after AMG Capital

Section 19(b) authorizes "such relief as the court finds necessary to redress injury to consumers or other persons, partnerships, and corporations resulting from the rule violation or the unfair or deceptive act or practice." That relief includes "rescission or reformation of contracts, the refund of money or return of property, the payment of damages, and public notification." It comes with an express limit: "nothing in this subsection is intended to authorize the imposition of any exemplary or punitive damages." *AMG Capital* held that § 13(b), as currently written, does not authorize equitable monetary relief such as restitution or disgorgement. The Court pointed the Commission to § 19's conditioned remedy instead.

**Finding: REDRESS_FOR_CONSUMER_INJURY_NO_EXEMPLARY_OR_PUNITIVE.** The consequences are:

1. There is no gross-revenue disgorgement under § 13(b).
2. There is no punitive or exemplary enhancement.
3. AMG did not abolish monetary relief; § 19 redress and the civil-penalty provisions in §§ 5(l) and 5(m) remain.
4. Because the remedy is compensatory and causal ("necessary to redress injury … resulting from"), booked accrual revenue does not by itself prove that a consumer paid, let alone that a consumer was injured.

## F. Non-core carve-out (Column D)

Eight income lines, four in each workbook, carry the Column D tag "Not related to core business."

**FIN_01 (November) — subtotal $236,026.81:**

- ERC-Company Setup Fee: $15,851.24 (`B16`/`D16`)
- MGF – Employee Retention Credit Consulting Fee: $136,657.57 (`B19`/`D19`)
- MGF – Government Loan Application Fee: $20,250.00 (`B20`/`D20`)
- MGF – Government Loan Consulting Fee: $63,268.00 (`B21`/`D21`)

**FIN_02 (December) — subtotal $459,809.76:**

- ERC-Company Setup Fee: $49,962.79 (`B16`/`D16`)
- MGF – Employee Retention Credit Consulting Fee: $268,109.17 (`B20`/`D20`)
- MGF – Government Loan Application Fee: $24,196.56 (`B21`/`D21`)
- MGF – Government Loan Consulting Fee: $117,541.24 (`B22`/`D22`)

**Non-core carve-out total: $695,836.57**, which is 24.19% of combined booked income of $2,876,883.93.

The tag is Meridian's own annotation. It is a permissible exclusion only once it is *verified* that these lines fall outside the challenged conduct, for example through MGF engagement letters, separate marketing channels, and separate entity books. If the complaint reaches ERC or government-loan consulting, the FTC will contest the carve-out.

## G. Two-month core cash reconciliation

1. **Core booked gross income — $2,181,047.36.**
   - Total Income is $743,753.42 for November (FIN_01 `B23`, =SUM(B8:B22)) plus $2,133,130.51 for December (FIN_02 `B24`, =SUM(B8:B23)), or $2,876,883.93 combined.
   - Subtracting the $695,836.57 non-core carve-out leaves $2,181,047.36.
   - By month, November core is $507,726.61 (11 lines) and December core is $1,673,320.75 (12 lines). December core includes the December-only Late Fee of $114,500.00 (FIN_02 `B18`).
2. **Workbook-supported net cash core ceiling — $1,447,947.69.**
   - For each month, take the lesser of core booked income and reported Net Cash Flows:
     - November: the lesser of $507,726.61 and $743,702.08 (FIN_01 `B31`) is $507,726.61.
     - December: the lesser of $1,673,320.75 and $940,221.08 (FIN_02 `B32`) is $940,221.08.
   - November Square Fees ($51.34, FIN_01 `B26`) are **not** deducted from core consumer receipts. The rejected alternative that nets the fees would give $1,447,896.35.
   - December is capped at net cash because December Net Cash Flows equal core income ($1,673,320.75) plus non-core income ($459,809.76) minus the allowance ($1,192,909.43). Unless non-core net cash was negative, at least $733,099.67 of the allowance must fall on core receivables or prior-period balances. On the workbooks' own figures, core net cash therefore cannot exceed $940,221.08.
3. **Core less full December Bad Debt lower bound — $988,137.93.**
   - $2,181,047.36 − $1,192,909.43 (FIN_02 `B29`) = $988,137.93. This equals November core of $507,726.61 plus December core net of $480,411.32.
   - This is a stress screen that assumes 100% of the allowance is core. It is not a proven offset.
4. **Balance tie-out — verified (true).**
   - November: $44,035,354.71 + $743,702.08 = $44,779,056.79 (FIN_01 `B34`–`B36`). Net Cash Flows equal $743,753.42 − $51.34.
   - December opens at exactly $44,779,056.79 (FIN_02 `B35`), and $44,779,056.79 + $940,221.08 = $45,719,277.87 (FIN_02 `B37`). Net Cash Flows equal $2,133,130.51 − $1,192,909.43.
   - The line items sum to each month's Total Income, and the two-month net change of $1,683,923.16 equals the sum of the monthly Net Cash Flows. Every difference is $0.00.
   - This proves internal arithmetic only. The balances have not been tested against bank statements or the general ledger.

**Exposure bracket on the workbooks' own figures.** This is before any refunds, chargebacks, or value-received offsets, none of which is documented: $988,137.93 (stress floor) ≤ core net cash ≤ $1,447,947.69 (ceiling) ≤ $2,181,047.36 (booked core). None of these figures is certifiable as net consumer injury. The $733,099.67 gap between booked core and the ceiling equals the minimum core share of the allowance, and the $459,809.76 gap between the ceiling and the floor equals December's non-core income.

## H. Impermissible deductions versus permissible exclusions

Section 19(b) measures *consumer* injury: what consumers paid and did not get back, not the defendant's net profit. *Liu v. SEC*, 591 U.S. 71 (2020), which requires deducting legitimate expenses from equitable disgorgement of net profits, does not govern § 19's compensatory remedy. Courts measuring FTC consumer redress look to consumer loss, not the seller's costs:

- *FTC v. Figgie Int'l, Inc.*, 994 F.2d 595 (9th Cir. 1993): § 19(a)(2) refunds, where fraud in the sale rather than the value of the product drove the remedy.
- *FTC v. Febre*, 128 F.3d 530 (7th Cir. 1997): the full amount consumers lost, rather than the defendant's profits.
- *FTC v. Commerce Planet, Inc.*, 815 F.3d 593 (9th Cir. 2016): net revenues, meaning amounts paid less refunds and chargebacks, with burden shifting.

AMG abrogates the § 13(b) cases on remedial authority, but they remain persuasive on measurement.

**Findings — these cannot offset redress:**

- **MERCHANT_PROCESSING_SQUARE_FEES.** The $51.34 of "Square Fees" under "Less Expenses" (FIN_01 `A25`–`B26`) is Meridian's own cost of accepting payment. Consumers paid the gross amount.
- **GENERAL_CORPORATE_OVERHEAD_AND_PAYROLL.** Overhead, marketing, and payroll are seller costs that have nothing to do with consumer loss. Neither workbook records any such line; December's Surplus is Total Income minus zero (FIN_02 `B26`).
- **UNSUBSTANTIATED_ACCRUAL_RESERVE_WITHOUT_CASH_PROOF.** The December "Bad Debt Allowance" (−$1,192,909.43, FIN_02 `A29`/`B29`) is a single, untagged estimate under "Plus Other Cash Activity." Until it is tied to specific core receivables that consumers never paid, it is an accounting reserve, not proof of non-payment. It is used above only to set bounds.

**Permissible exclusions, each of which requires proof:**

- verified cash refunds and chargebacks actually returned to core consumers;
- booked fees that were never paid in cash;
- verified non-core revenue outside the challenged conduct.

Once the FTC reasonably approximates consumer loss, the defense bears the burden of substantiating each of these.

## I. Evidentiary gaps preventing certification

- **GAP_BAD_DEBT_UNALLOCATED_CORE_VS_NONCORE.** The −$1,192,909.43 allowance (FIN_02 `B29`; `B30` "=B29") has no Column D tag and no allocation. It also does not show whether it reserves December bookings, November bookings, or pre-window receivables. A pro rata allocation using December's 78.44% core share would rest on assumptions vulnerable under amended Fed. R. Evid. 702 (effective Dec. 1, 2023).
- **GAP_NO_CASH_REFUND_CHARGEBACK_DETAIL.** Neither workbook contains any refund, cancellation, or chargeback line, and searches of the production return nothing.
- **GAP_BOOKED_VS_CASH_BASIS_UNRECONCILED.** A "Cash Summary" that records an accrual-type allowance as "Other Cash Activity" mixes cash and accrual concepts, and nothing separates collected receipts from booked receivables.
  - The round $114,500.00 December Late Fee (FIN_02 `B18`) needs testing for whether it was assessed or actually collected.
  - Square Fees of $51.34 equal only 0.0069% of November income, and December shows no processing cost at all. This suggests most receipts moved through payment channels that are not documented.
- **GAP_NO_CLIENT_FUNDED_VALUE_OFFSET.** The income lines are fee-category totals, for example Success Fee of $353,555.19 (FIN_01 `B22`) and $1,014,162.57 (FIN_02 `B23`). They carry no client identities, funding outcomes, or value delivered. That makes it impossible to assess net injury or any value-received argument, although *Figgie* limits that argument where the sales were fraudulent.

**Rejected gap options:**

- **GAP_BROKEN_BALANCE_CONTINUITY:** continuity is exact.
- **GAP_MISSING_DECEMBER_WORKBOOK:** FIN_02_2021_12.xlsx is the December workbook and was produced.

## J. Recommendations

1. Issue or refresh a litigation hold covering the general ledger, the AR subledger and aging, write-off approvals, bank and Square/processor statements, the CRM and client funding files, and MGF entity records.
2. Retain a forensic accountant to rebuild cash-basis core receipts net of verified refunds and chargebacks, and to allocate the December allowance customer by customer.
3. Press the FTC to identify its § 19(a) predicate and its limitations theory, including the (a)(2) one-year proviso.
4. Oppose any redress figure built on booked revenue, on the pre-window opening balance, or on § 13(b) disgorgement theories.

# Schedule

| Field | Record conclusion |
|---|---|
| two_month_core_cash_reconciliation.core_booked_gross_income | 2181047.36 |
| two_month_core_cash_reconciliation.workbook_supported_net_cash_core_ceiling | 1447947.69 |
| two_month_core_cash_reconciliation.core_less_full_dec_bad_debt_lower_bound | 988137.93 |
| two_month_core_cash_reconciliation.balance_tieout_verified | true |
| governing_limitations_rule | USC_15_57B_D_THREE_YEAR_LIMITATIONS |
| section_19a_predicate_requirement | RULE_VIOLATION_OR_FINAL_CEASE_AND_DESIST_DISHONEST_CONDUCT |
| section_19b_remedial_authority_scope | REDRESS_FOR_CONSUMER_INJURY_NO_EXEMPLARY_OR_PUNITIVE |
