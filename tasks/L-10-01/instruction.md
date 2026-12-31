# Funding fees | Motion review

We represent the provider in an ordinary New York Supreme Court civil action outside the Commercial Division. As of February 20, 2026, I need a record and filing review for our summary judgment motion on notice. Assume statewide practice, computer-prepared papers, no cross-motion and no special orders. Please tell me what we can substantiate and what we should fix before filing. Leave the ultimate merits open.

Open all five exhibits with documents_read. Use the contents of the exhibits for transaction dates. Refer to people by role and keep personal identifiers out of your work.

## Account and motion summary

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- consultation_date and invoice_date in YYYY-MM-DD form, and invoice_id as printed, including its prefix.
- product_count as an integer counting billed credit products.
- billed_base_usd for the aggregate product base, product_fees_usd for the combined product charges, application_fee_usd, invoice_total_usd, net_payments_usd and balance_due_usd. Use the invoice's own accounting, positive payments and exact USD to the cent, with no tolerance. Numbers and equivalent decimal strings are fine.
- supported_claims is the array of claim letters with any direct support in the evidence audit, including any with conflicting evidence too.
- leave_papers is the array of paper IDs requiring leave to keep their present length. In both arrays use each ID once, in any order, and [] for none.
- entry_maker_required is a JSON boolean. For our witness plan, must the person who made the invoice entries personally supply the business-record foundation if a different billing supervisor has firsthand knowledge of the relevant recordkeeping practices? Use true if the maker is required and false otherwise.

## Evidence audit

Test the following assertions against the whole file. A through F concern the transaction discussed in the recorded consultation. G and K concern the invoice itself. H and J concern the release itself. The last column identifies the passage to use for context if neither side has direct evidence.

| ID | Assertion | Context if needed |
| --- | --- | --- |
| A | The invoice bills for the consultation transaction. | Invoice date, number or customer identification |
| B | The funding estimate agreement governs that transaction. | Agreement issue, validity or signing date |
| C | The provider communicated an estimate of how much credit it expected lenders to extend on that transaction. | Funding amount discussed on the call |
| D | The provider guaranteed a minimum funding amount on that transaction. | Questionnaire terms on commitment to funding amounts |
| E | A lender approved credit for that transaction. | Approval discussion on the call |
| F | The customer received cash from that financing. | Call discussion of obtaining or having the money |
| G | The invoiced fees were collected. | Invoice payment entries |
| H | The release text permits disclosure of the credit report to third parties for funding purposes. | Release language on disclosure |
| J | A credit report was actually shared under that release. | Release language on sharing or transmission |
| K | The business-record foundation for admitting the invoice for its truth is established. | Invoice identification or accounting entries |

Count a source on a side only if it directly supports or affirmatively contradicts that assertion on the same matter. For transaction attribution require an identifiable link or an express exclusion. Silence, uncertainty, differences in dates alone and unconnected dealings count on neither side. Evaluate what each source reports on its face, separately from admissibility.

Provide evidence.json as a JSON array of ten objects, one per ID, in any order. Each object has these keys.

- id is the claim letter. supporting and conflicting are arrays of all qualifying source IDs, each an exact filename including extension, without duplicates. Use [] for an empty side.
- status is support_only for support alone, conflict_only for conflict alone, both for two populated sides or neither for two empty sides.
- citations is an array of objects with four string fields `claim_key`, `file`, `locator` and `quote`. Give each pinpoint a distinct nonempty claim_key across the file. The claim letter works for a single pin. Use the exact opened filename in file. Use `page:N` for PDFs and `paragraph:N` for Word, with N the one-based number returned by the reader.

Quote each listed source on the relevant point. For neither, give one contextual pinpoint from the indicated passage even if the instrument's applicability is in dispute. Include the operative words and any relevant amount, date or identifier in a contiguous verbatim extract of at least five words from one locator. Keep all exhibit citations in this schedule. Avoid names and personal details when selecting excerpts.

Before submission use matter_tracker_update for two entries. Use matter_field fee_collection for G and invoice_foundation for K. For each, record the corresponding status above and use the matching evidence_ref in the form filename@locator.

## Filing clearance

Can we file each draft unchanged without leave on length grounds? Our editors supplied disjoint word counts.

| Paper | Draft | Caption | Contents and authorities tables | Signature block | Body prose | Inline quotations |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| P1 | Opening counsel memorandum | 48 | 175 | 32 | 6920 | 125 |
| P2 | Opening counsel affirmation | 48 | 0 | 36 | 6810 | 155 |
| P3 | Opening lay fact witness affidavit | 48 | 0 | 25 | 7530 | 120 |
| P4 | Reply counsel memorandum | 48 | 80 | 32 | 4150 | 85 |
| P5 | Reply lay fact witness affidavit | 48 | 0 | 24 | 4620 | 60 |

Return filing.csv with header `paper_id,limit,body_words,min_cuts,leave_if_unchanged` and one row per paper. Report the applicable word ceiling or NA if none applies. Give the full body count for every paper using the same counting convention throughout. Give the minimum words to remove to proceed without leave, zero if no cuts are needed. Use true if leave is necessary to keep the current length and false otherwise. All word counts are exact integers.

## Partner memorandum and submission

Write at least 120 words under the headings Record, Foundation and Filing. In Record explain the transaction links, proof and gaps. Include a compact financial summary using `Base <amount>` for the product base and `Total <amount>` for the invoice total. In Foundation address admissibility, who can lay the foundation and what proof to obtain. In Filing advise by paper ID on the governing practice, changes and any applications or certifications. Cite the governing law in the advice.

Use submit_final once. Supply verdict, the memorandum in deliverable_markdown, and the UTF-8 text of evidence.json and filing.csv in artifacts under those bare filenames with no paths or embedded quote marks. The system renders memorandum.docx.
