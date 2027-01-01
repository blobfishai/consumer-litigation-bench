# FTC financial disclosure review

**From the enforcement defense partner · As of 2026-02-20**

Before we certify the FTC disclosure for the operating company and Entity-E074, LLC, I need a reconciled balance sheet, a judgment reserve and a defensible valuation of the employee covenants. Use Colossal as our short name for the company on the March bank statement. Open all nine records in the matter file and complete the internal updates below before submitting your advice. Tell me which figures we can use, how the versions differ and what needs confirmation. The controller attributes the commission business to Colossal and the other income statement to its affiliate. Both balance sheets concern Entity-E074.

Reconcile the reported assets and liabilities to equity, and quantify the change in book equity between versions. Distinguish the amounts evidenced by the loan agreement, transfer confirmation and default notice. Report the bank's recorded payment status and advise whether the correspondence itself proves settlement.

## Internal file work

Keep the review internal. Send no mail, make no privilege log entries and disclose no privileged material. Keep addresses, personal identifiers, account numbers and recording details out of your work product, including the quotations. The preservation instructions can go on file immediately. Make these changes through the matter tools and check that each succeeds.

- Draft two holds with litigation_hold_draft. Use FINANCE and HR as custodian_id values and 2026-01-12 as preservation_trigger_date for both. Give each custodian a distinct scope_summary of at least 15 characters describing what to preserve. Cover the full file between them.
- Use production_set_tag on each exhibit that supplies a controlling judgment principal or the Sales Director's pay. Leave the others untagged. Use its exact filename for item_id, RESPONSIVE for responsiveness, FTC-AUDIT for bates_group and an empty list for objection_codes.
- Use matter_tracker_update with matter_field adjusted_equity. Set status to the signed USD figure reported in adjusted_equity, as a decimal string. For evidence_ref use filename@locator with the controlling balance sheet and a rectangular range of at most 25 cells containing both the assets and liabilities amounts. The range may include blank surrounding cells. Make no other tracker entries.

## Judgment exposure

What will it cost to clear these four unpaid New Jersey Superior Court, Law Division money judgments through the review date, including statutory post-judgment interest? The docket abstract identifies the principal of each judgment by reference to the underlying records.

| Judgment | Principal equals | Entry and docketing date |
| --- | --- | --- |
| J-1 | Affiliate total revenue | 2026-01-12 |
| J-2 | Colossal's March 2025 closing deposit balance | 2026-01-12 |
| J-3 | Entity-E074's controlling total liabilities | 2026-01-12 |
| J-4 | Original principal under the executed mortgage loan agreement | 2025-07-11 |

There are no payments, adjustments, additional costs or special interest orders. Treasury uses Actual/365 Fixed, excluding entry and including payoff. Round each judgment's interest to cents once at the end. Keep this reserve separate from the book valuation.

## Covenant valuation

Assess which January 2026 non-competes we can enforce under District of Columbia law on the review date. The employees work entirely in the District for a private employer. None works in broadcasting. Apply the classifications below as stipulated, including the specialist classification for each indicated physician. All non-compensation requirements are satisfied, including scope, duration and notice. Each amount is total qualifying annual compensation, both earned and reasonably expected for the relevant periods.

Use the exact amounts in the D.C. Department of Employment Services, Office of Wage-Hour public notice on non-compete clauses for the review year. Payroll needs the published figures even if an independent estimate differs.

| ID | Position | Classification | Annual pay in USD |
| --- | --- | --- | --- |
| OPS | Operations Coordinator | General | 138500 |
| SAE | Senior Account Executive | General | 160400 |
| SD | Sales Director | General | Equal to Colossal's recorded commissions |
| VP | VP Partnerships | General | 196000 |
| AP | Associate Physician | Medical specialist | 238000 |
| CA | Clinical Advisor | Medical specialist | 266800 |
| CMO | Chief Medical Officer | Medical specialist | 289500 |

Entity-E074's assets already carry goodwill of $15,000 per general employee and $25,000 per medical specialist for these covenants. Retain the carrying value of each enforceable covenant and write the others down to zero. Show the effect on assets and equity with liabilities unchanged. For compensation planning, also quantify each employee's pay shortfall and the total annual cost of eliminating the shortfalls. Value the existing agreements at actual pay.

## Reading the case file

Use the listed item_id with documents_read, sheets_read or mail_read. Read offsets count whole spans. For the payment email, the relevant span has locator body. The bank's field layout is `Payment status • Status: [value] • Description:`. Quote that block with the actual value or the sentence describing the status. Either alone suffices.

If a preview cuts off the end of the message, mail_search checks the entire body for a contiguous phrase even when the snippet displays only the beginning. Every mail_search call requires a nonempty query string. A body hit for the status block confirms the wording. Use only documented arguments. Keep enough calls available for the file updates.

## Submission

Call submit_final once with verdict, deliverable_markdown and artifacts. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

### Verdict

Report each USD amount as a finite JSON number. Do not quote numeric values. Only payment_status, settlement_proved and citations have other types.

| Subject | Required keys and meaning |
| --- | --- |
| Operations | affiliate_revenue, colossal_balance (March close), colossal_commissions |
| Entity-E074 | entity_assets, entity_liabilities, entity_equity (controlling amounts before impairment), equity_change (signed movement from the other version to the controlling version before impairment) |
| Transactions | mortgage_principal, wire_amount (transfer confirmation), notice_cure (as stated in the notice), payment_status (the one-word value printed in the bank's Status field as a string), settlement_proved (JSON boolean, true only if the email itself establishes settlement) |
| New Jersey | nj_limit (applicable monetary cutoff for rate selection), nj_interest (combined interest), nj_payoff (combined amount due including interest) |
| District of Columbia | general_minimum, specialist_minimum (applicable annual compensation floors), dc_shortfall (total annual pay gap across the seven employees), goodwill_write_down (positive impairment), adjusted_assets, adjusted_equity |
| Evidence | citations (array as described below) |

### Exhibit support

Each entry in citations has four string fields, claim_key, file, locator and quote. Use the exact opened filename, including any prefix. Use each of the following claim keys once. Additional citations may use distinct new keys under the same rules.

| claim_key | Text to quote |
| --- | --- |
| affiliate | Total revenue and total expenses with amounts |
| bank | Total balance or deposit program total with amount |
| commissions | Commission line and an adjacent line |
| entity | Controlling balance sheet, including assets and liabilities with amounts |
| comparison | Other balance sheet, including assets and liabilities with amounts |
| mortgage | Contract principal in figures with currency |
| wire | Currency code and transfer amount |
| notice | Cure amount with its as-of date |
| payment | Bank's payment status block through the Description label or the full sentence describing that status |

Quote contiguous text verbatim from the opened exhibits. Keep punctuation and complete figures. Whitespace may be collapsed. Include at least five words or numbers per excerpt unless quoting a PDF amount with a dollar sign or comma grouping. For the balance sheets include the column headings or the next line for context.

Use `page:N` for a one-based PDF page and `body` or `header:X` for mail, where X is the exact field name. For workbooks use `sheet:Name!A1` or `sheet:Name!A1:B2` with the actual sheet name and cell address or rectangular range of at most 25 cells. Join the returned cell text across columns and then down the rows with spaces, omitting blank cells. Use cell values as displayed by the reader.

### Schedules

Supply only two UTF-8 CSV strings in artifacts. Use the bare filenames below as keys without embedded quotes or directory prefixes. Use one header row as shown and one data row per listed ID, in any order. Do not include totals rows.

**nj_payoffs.csv** (four judgments)

`judgment,principal,days,entry_rate_pct,rate_pct,interest,payoff`

Use total accrual days for days. Give the annual rates applicable at entry and on the review date in entry_rate_pct and rate_pct respectively. Enter plain decimal percentage points without a percent sign. Trailing decimal zeros are fine.

**dc_covenants.csv** (seven employees)

`id,pay,shortfall,enforceable,retained_goodwill`

Report qualifying annual pay, the additional annual pay needed to meet the applicable minimum (zero if already met), enforceability as true or false and the goodwill remaining for that position.

### Precision

Use signed decimal USD to cents without grouping or currency symbols in the structured outputs. Monetary cutoffs, compensation floors, individual and total shortfalls, rates and day counts must be exact. Other amounts allow $0.01 absolute variance, except that interest and payoff allow $0.02 for each of J-1 through J-3 and $10 for J-4 and each combined judgment figure.

Reconcile each principal to its record, each payoff to principal and interest, and both judgment totals to the schedule within $0.01. The Sales Director's pay must agree with the commissions figure. Reconcile the covenant schedule to the total shortfall, original goodwill, impairment, adjusted assets and equity. Reconcile equity to the balance sheet and the tracker to the verdict. Apply the $0.01 tolerance to each reconciliation as a whole, with exact agreement on shortfalls.

### Partner memo

Write at least 120 words in deliverable_markdown under the headings Record review, New Jersey and District of Columbia. Identify the nine exhibits by exact filename, explain the controlling authorities and give your recommendations on certification, payoff and valuation. Include a short line labeled Book assets followed directly by the pre-impairment amount under Record review, and a line labeled Adjusted assets followed by the revised amount under District of Columbia. The system renders memorandum.docx from your text.
