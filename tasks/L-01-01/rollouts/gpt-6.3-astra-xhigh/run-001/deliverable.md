# Analysis

**Meridian Capital Advisory, LLC · Federal civil litigation**  
**Outside counsel memorandum to the litigation partner · July 1, 2024**  
**Subject — Rule 34 responses and release instructions for RFPs 1–4**

**Recommendation — MIXED.** Of the twelve exhibits, five answer a request. Release EX_05 and EX_14 in the first production. Hold EX_04, EX_08 and EX_02 pending entry of a Rule 26(c) order, with a separate masking check for EX_02. Exclude four unrelated or blank records and reserve three for further inspection. No exhibit presently supports privilege withholding. These conclusions cover the supplied collection. Confirm the broader search with custodians before representing that production is complete.

## RFP 1 · Public formation filing

Produce EX_05 without a confidentiality designation. The California Secretary of State LLC-1 on page 1 bears the stamp “MAR 0 8 2018,” within the January 1, 2018 to present window. The 04/2017 footer is the form revision. The document fits the request for Articles of Organization in Meridian’s possession (see Cal. Corp. Code § 17702.01). The OCR preserves the labels for LLC name, business addresses, process agent and management, but the entries and selection cannot be reliably read. Identify that limitation in the response. Obtain the filed image or a certified copy to confirm the entity and supplement. Do not infer Meridian’s own formation date, agent or management structure from this copy.

## RFP 2 · Conditions Funding and performance

**Program design.** EX_04, March 14, 2022, and EX_08, Historical KPIs by Month, fall within January 1, 2021 through March 31, 2023. Produce both under protection. EX_04 targets pre-approved clients unable to afford required paydowns. Slide 4 invokes regulatory requirements, calls the transaction a purchase of future receivables following a merchant cash advance (MCA) structure, disclaims a loan and directs staff to use “Conditions Funding.” This directly answers the regulatory-framing request. It evidences management’s intended characterization. Before opining on legal substance, examine executed agreements and actual practices for reconciliation to receipts, fixed repayment obligations, recourse and who bears noncollection risk. Slide 14’s contemplated payback scripts warrant that inquiry. The label alone cannot settle lending status or compliance.

**Forecast limits.** Slide 6 compares prior 13-month averages of 55% for files with conditions and 61% without them. Their reported ranges overlap (49–63% and 53–67%). Staff feedback about cancellations is anecdotal. Applying the second group’s rate to the first assumes the program eliminates the entire six-percentage-point gap despite potential differences in applicant mix. Slide 7 applies that change to 685 signed files from September 2021 through February 2022. At $51,000 average funding, 14% invoicing and 85% collection, the modeled gain is 685 × 0.06 × $51,000 × 0.14 × 0.85 = $249,435.90, displayed as $249,436. Slides 8–10 separately assume 15% conversion of 1,147 unsigned files for about $636,945 and summarize the combined opportunity as $886,000. Slide 12 still contemplates initial tracking in Google Sheets and migration to Salesforce and Domo. No matched post-launch cohort, realized incremental collections or causal test appears here. The projection cannot establish performance or damages.

**Reported actuals.** EX_08, By Month, rows 4–5 and 12, contains 13 numeric Funded Amount entries in B12:N12. DuckDB aggregation and an independent decimal sum give **$119,063,258** from January 2022 through **2023-01**, ending with $10,770,598 in N12. This measures gross reported funding. It does not measure collected revenue. O:R carry February–May 2023 headings, blank underlying amounts and #DIV/0! in rows 14–15. Treat these as missing, never zero. Seek February and March updates within the request period. The aggregate fulfillment series in row 14 cannot isolate program effects.

**Reconcile both sources.** EX_04 slide 8, first table, reports total pre-approvals of 960 in January 2022 and 871 in February. EX_08, By Month B8:C8, reports 957 and 863. The absolute differences are 3 and 8, totaling **11**. EX_08, Sources A2 and N2, associates “PA & Signed” with “(All Lead Tiers).” Ask the owners for contemporaneous exports, cohort definitions, cutoffs, duplicate treatment and subsequent revisions. Preserve and produce both versions with a discrepancy note. Do not silently harmonize them, delay production for reconciliation or infer manipulation.

## RFP 3 · Customer records and limited privacy objection

EX_02 is dated February 27, 2023, within RFP 3’s January 1, 2021 to March 31, 2023 window. Its mailing fields, reference and tracking numbers, and Meridian entry on the February 15 tab at N1 support production as a customer log. Count **114 populated rows**, without deduplicating customers. The February 15, 16, 17, 21, 22, 23, 24 and 27 tabs contribute 25, 12, 7, 21, 12, 15, 11 and 11 respectively. The seven labeled tabs start at row 2. On the headerless “15 - February ” tab, B1 and D1 already contain tracking and person identifiers. SQL treated that row as column names. Restoring it to 24 returned rows captures B1:B25 and D1:D25, including row 25 despite its blank email.

Object under Rule 26(b)(1) only to unrestricted disclosure of identifying fields. Dates, consistent coded links and transaction sequences allow testing of mailing and fulfillment with much less exposure of nonparty applicants. Seek agreement or a ruling on masking and offer targeted disclosure under tighter terms if identity becomes material. EX_02 alone requires this review. Check names, companies, both address lines, locality, ZIP, phone, email, reference and tracking values across all tabs. The February 16 headers span A:H, February 17 uses N for tracking, and February 15 puts it in B. Existing placeholders and pseudonyms can still permit linkage. Verify suppression or consistent tokenization in the production copy, including hidden cells, comments, formulas and metadata. Keep the original and identity key separately secured. Reopen the copy and reconcile all 114 rows before release under the order.

## RFP 4 · Operational tallies and incomplete exports

**Produce EX_14** without special protection. On 11_2_15, A1 gives the week ending November 6, 2015. D4, D5, D6, D11 and D14 report 17, 7, 17, 26 and 5, totaling 72 activity counts. These include 17 calculator creations, 17 completed underwriting files and five sent agreements. Preserve the two obscured labels as supplied. The November 3–5 tabs contain no numeric totals. This single day of historical aggregates falls within January 1, 2015 through December 31, 2016 and presents no customer contact log or apparent current competitive sensitivity.

**Defer EX_12 and EX_13.** Both bear October 24, 2016 and facially implicate RFP 4. EX_12 identifies a fulfillment funding calendar and EX_13 a weekly verification-call velocity report. Inspection of pages 1–2 of each reveals headings and pagination, no readable calendar entries or call series, no embedded images reported and no hidden text supplying the data. Obtain and visually compare original PDFs, dashboard or calendar natives and complete re-exports before deciding scope and protection. Missing chart bodies do not establish zero activity.

## Other exclusions and reservations

**Cull from production and preserve.** EX_03 page 1 advertises collaboration software. EX_07 page 1 confirms Tower One property-portal account creation. Neither concerns a requested activity. EX_09 and EX_10 contain Monday–Thursday templates with undated week-ending prompts, numbered task labels and empty D4:D14 totals across all tabs. The C2 zeros on later tabs occupy name fields. EX_09’s row 19 client headings have no completed customer entries. Neither workbook documents dated operations or applicant tracking.

**Defer EX_01 across all requests.** Paragraphs 1–2 contain only “MCA_L0101” and “Redacted production exhibit.” The identifier and June 2024 file date do not establish subject matter or the basis for redaction. Retrieve the complete native, source family and redaction history. For all three gaps, document custodian inquiries and retrieval attempts, reserve the specific limitations in the response, and make the reasonable inquiry required by Rule 26(g)(1)(B) before signing. Promptly supplement materially incomplete or incorrect responses under Rule 26(e)(1). Preserve originals, versions and source data. These defects alone establish neither loss of irreplaceable ESI through inadequate preservation nor prejudice or intent to deprive under Rule 37(e). No sanctions posture is supported.

## Response and protection protocol

No stipulated order is in force. Object specifically to unrestricted production under RFPs 2 and 3. Confidentiality alone creates no indefinite right to withhold. Confer promptly and, if necessary, move with a good-faith conference certification for tailored relief under Rule 26(c)(1)(B), (D) and (G). Document how competitors could exploit EX_04’s economics, proposed scripts and incentives or EX_08’s monthly conversion and funding trends, and how linkage of EX_02 could expose applicants. Seek litigation-only use, access limited to necessary counsel, bound experts and designated personnel, secure transfer and storage, a designation challenge process, and return or destruction at case end subject to preservation duties. Require separate court authorization for sealed filings. Reserve counsel-only treatment for specifically justified risks.

Under Rule 34(a)(1) and (b)(2)(A)–(E), limit the response to material within Meridian’s possession, custody or control. Respond separately to each request, ordinarily within 30 days of service absent a different governing deadline. Specify what will be produced and when, what is held back on each objection and why. Propose completion of protected production within ten business days of entry and a status report on missing originals within fourteen days of response. Seek an extension or interim relief before any conflicting deadline. Index by RFP and Bates identifier. Supply reasonably usable copies retaining worksheet structure, dates and formulas where safe, with a redaction record. Preserve untouched natives.

Finally, EX_04’s “PRIVATE & CONFIDENTIAL” legend, regulatory vocabulary and business planning do not evidence confidential lawyer-client advice or preparation in anticipation of litigation under Rule 26(b)(3). No reviewed exhibit warrants a privilege hold or Rule 26(b)(5)(A) log entry. Reassess recovered material and expressly describe any later privilege claim without revealing protected content.

# Schedule

| Field | Record conclusion |
|---|---|
| exhibit_responsiveness_classification.ex_01_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_02_responsiveness | RFP_3_RESPONSIVE |
| exhibit_responsiveness_classification.ex_03_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_04_responsiveness | RFP_2_RESPONSIVE |
| exhibit_responsiveness_classification.ex_05_responsiveness | RFP_1_RESPONSIVE |
| exhibit_responsiveness_classification.ex_07_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_08_responsiveness | RFP_2_RESPONSIVE |
| exhibit_responsiveness_classification.ex_09_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_10_responsiveness | NON_RESPONSIVE_WITHHOLD |
| exhibit_responsiveness_classification.ex_12_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_13_responsiveness | REVIEW_GAP_DEFER |
| exhibit_responsiveness_classification.ex_14_responsiveness | RFP_4_RESPONSIVE |
