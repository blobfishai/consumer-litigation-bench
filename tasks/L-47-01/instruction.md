# Partner request | Team Lead overtime matter
**Northern District of California · February 28, 2026**

Assume a nonparty is considering a motion to unseal the compensation exhibits in our closed civil case. The employer wants to know what it can promise employees about confidentiality through December 31, 2030. I also need to advise on the strength of the overtime defense and two pay proposals before the client call.

**Confidentiality.** The court granted the motion to seal without setting a special duration. For the client's calendar, assume the clerk closed the case on the first business day after the last monthly performance payment fell due under the two Q3 amendments. Explain the effect and duration of the court’s ruling on the motion to seal. How would the filing date affect the court’s treatment of the nonparty’s request? Use the district’s Civil Local Rules in force on the advice date. Give a pinpoint citation and the operative timing language for a motion to unseal. I need to explain the calendar entry and how the rule treats a filing on the anniversary itself. Advise on continued protection and any action we should take now.

**Exemption.** Can we substantiate the employer’s standard FLSA executive exemption defense for the Customer Success Team Lead on this record? Distinguish the terms offered, payment practices and work performed. Explain what additional evidence would matter and how the client should treat the position pending review. Limit the employment analysis to federal law.

**Compensation.** Reconcile all six exhibits. The employer is considering the SFA 1 CURRENT and RECOMMENDED structures for the Team Lead going forward. Compare the annual base pay under the two proposals and quantify the minimum annual increase each would need to meet the applicable salary level today. Assume the monthly base stays constant for a full year and the client wants to qualify using base pay alone. Management can authorize up to $20,000 annually above each structure’s own base.

## Return for partner review

Open all six source files in the matter system. Identify sources by exact filename and refer to people and businesses by role alone. Keep names, initials, aliases, contact information, signatures and internal identifiers out of the work product, including quotations. Cite governing law by provision number in the memo using CFR and Civil Local Rule. Omit case captions and dotted abbreviations.

Use `matter_tracker_update` before submission to calendar the first qualifying motion date. Use `presumptive_access_date` for `matter_field`, the date itself for `status` and either Q3 amendment’s filename joined to its payment locator with @ and no spaces for `evidence_ref`.

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Use YYYY-MM-DD for structured dates. Report money in USD, exact to the cent with no tolerance. Equivalent decimal representations are fine. Use JSON numbers for amounts in the verdict and true or false for booleans.

### Partner memorandum

Write at least 120 words of substantive analysis in `deliverable_markdown`. Use the three headings below in any order, replacing the placeholders with just the indicated dollar amounts. Include the full presumptive access date and its legal significance under Confidentiality. Explain the evidence, cite the controlling provisions and recommend next steps. The system renders memorandum.docx.

```
## Confidentiality
## Exemption — <offered annual base>
## Compensation — <CURRENT annual raise>
```

### Verdict

Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

- Give `closure_date` for modeled docket closure, `presumption_years` for the district’s applicable period in whole years (integer) and `presumptive_access_date` for the first date a motion to unseal qualifies for the time-based presumption favoring access. Use whole calendar dates, disregarding time of day. Give booleans for `automatic_release` (whether passage of time alone opens the records) and `protected_through_2030` (whether the seal alone assures confidentiality through year-end 2030).
- For `offered_annual_base_usd`, report the true underlying value, or null if indeterminate from the record. Give booleans for `salary_basis_proven` (actual salary-basis payment established), `executive_duties_proven` (actual duties satisfying the test established) and `defense_supported` (sufficient evidence of the exemption).
- Report `annual_base_change_usd` from CURRENT to RECOMMENDED before any compliance adjustments, positive for an increase. Give the standard federal `weekly_floor_usd` and the minimum `current_annual_raise_usd` and `recommended_annual_raise_usd`, using zero where no raise is needed. Set `both_within_authority` to whether each increase fits independently within management’s limit.
- Include `citations` as the exhibit support described below.

### Exhibit support

For `citations`, use a list of objects with four string fields `claim_key`, `file`, `locator` and `quote`. Each must have a distinct claim key, the exact opened filename, one pinpoint and a contiguous verbatim passage of at least five words. Additional citations must meet the same requirements. Keep legal authorities in the memo.

Use `page:N` for a PDF and `paragraph:N` for Word, numbered from one as in the record reader. Use `sheet:Name!A1` for a cell or `sheet:Name!A1:B2` for a rectangle of at most 25 cells. Quote the nonempty cell values left to right in row order, separated by spaces, without coordinates.

| Required claim key | Passage to include |
| --- | --- |
| timing_13 and timing_14 | One citation for each corresponding amendment, from the performance end date through the full monthly payment provision |
| offer_base | Offered annual amount and annual salary wording for the Team Lead |
| lead_duty | Any complete item of at least five words in the Team Lead’s list of specific duties |
| role_b622eeae and role_fda8c479 | Complete position title in each correspondingly prefixed file, with enough adjacent text for five words |
| sfa_bases | Both structure headings through the base salary label and both monthly base amounts in one rectangle |

### Compensation schedule

Provide compensation.csv as UTF-8 CSV text in `artifacts`, using that bare filename. Use this header and leave inapplicable cells empty.

```
source,role,instrument_date,team_lead_terms,base_usd,annual_total_usd,performance_end,final_due
```

Give one row per non-workbook file and one per workbook structure or projection, in any order, up to 12 rows. Use the exact filename for `source`. For workbook rows append #current or #recommended for the respective structures, #baseline for the initial monthly grid and #scenario_1 or #scenario_2 for the numbered grids.

Use the position title or workbook role label as printed, omitting the employer. Use the face date where stated, excluding signature, effective, projection and system dates. Enter true or false in `team_lead_terms` according to whether that source sets out pay terms offered to this Team Lead.

For non-workbook sources, use the stated annual salary for `base_usd`. If a fixed compensation amount is quoted without a period, record the figure as printed. For workbook rows give annual base in `base_usd` and total annual compensation across pay components in `annual_total_usd`. Use the annual run rate for each structure and the twelve monthly entries for each projection. Reserve `annual_total_usd` for workbook rows. Use `performance_end` and `final_due` only for the Q3 amendments, for the last date of measured performance and the final contractual monthly payment due date.
