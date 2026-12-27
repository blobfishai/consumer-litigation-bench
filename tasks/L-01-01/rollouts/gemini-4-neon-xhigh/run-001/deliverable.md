# Analysis

**MEMORANDUM**

- **TO:** General Counsel and Litigation Committee, Meridian Capital Advisory, LLC ("Meridian")
- **FROM:** Outside Litigation Counsel
- **DATE:** July 1, 2024
- **RE:** FRCP 34 Responsiveness, Confidentiality, PII Redaction, Privilege, and Quantitative Audit of Twelve-Exhibit Collection (RFPs 1–4)

## 1. Executive Summary and Overall Production Posture (`MIXED`)

We have completed a comprehensive, exhibit-by-exhibit discovery review of the twelve-exhibit collection (`EX_01` through `EX_05`, `EX_07` through `EX_10`, and `EX_12` through `EX_14`) against Plaintiff's four numbered Federal Rule of Civil Procedure 34 Requests for Production ("RFPs 1–4"), evaluated as of July 1, 2024. The collection is neither uniformly producible as-is, wholly non-responsive or privileged, nor wholly unreviewable. Rather, it represents a **MIXED** production requiring tailored RFP-specific production, Rule 26(c) confidentiality conditioning, third-party PII redaction and Rule 26(b)(1) proportionality protections, non-responsive noise and blank-template culling, cross-exhibit metric reconciliation, and Rule 26(g) inspection-gap deferrals:

1. **Five Exhibits Are Responsive Across RFPs 1–4** (`EX_05` to RFP 1; `EX_04` and `EX_08` to RFP 2; `EX_02` to RFP 3; `EX_14` to RFP 4).
2. **Three Responsive Exhibits Require a Rule 26(c) Protective Order Prior to Production** (`EX_02`, `EX_04`, and `EX_08`). Because no stipulated protective order is currently entered in this action, Meridian must withhold production of these three exhibits pending entry of appropriate Rule 26(c)(1)(G) confidentiality terms rather than producing them unconditionally. By contrast, `EX_05` (a public California Secretary of State filing) and `EX_14` (stale November 2015 single-day aggregate task tallies) do not qualify for Rule 26(c) protection.
3. **One Responsive Exhibit Requires PII Redaction Verification and a Partial Proportionality Objection** (`EX_02`). `EX_02_workbook.xlsx` contains **114** populated customer-level tracking rows across eight February 2023 tabs (including a headerless 25-row `'15 - February '` tab), implicating non-party consumer privacy, Fed. R. Civ. P. 5.2, and Fed. R. Civ. P. 26(b)(1) proportionality limits.
4. **Four Exhibits Are Non-Responsive and Must Be Culled/Withheld** (`EX_03`, `EX_07`, `EX_09`, and `EX_10`), comprising two third-party noise documents and two undated, unpopulated activity-log templates.
5. **Three Exhibits Must Be Deferred Under Rule 26(g) Pending Native/Visual Inspection** (`EX_01`, `EX_12`, and `EX_13`), comprising one two-line redacted stub document and two truncated October 24, 2016 dashboard/chart PDF exports missing all body data.
6. **No Privilege Withholding or Rule 37(e) Spoliation Posture Applies.** Zero exhibits in this twelve-document set contain attorney-client privileged communications (Fed. R. Evid. 501; *Upjohn Co. v. United States*, 449 U.S. 383 (1981)) or protected trial-preparation work product (Fed. R. Civ. P. 26(b)(3)). Likewise, the OCR omissions, stub placeholder, and PDF chart-export truncations reflect technical processing/export gaps rather than intentional ESI destruction triggering Fed. R. Civ. P. 37(e) sanctions.

---

## 2. Exhibit-by-Exhibit Responsiveness Classification (RFPs 1–4)

### A. Responsive Exhibits (5 Exhibits)

- **RFP 1 — Corporate Formation (Jan. 1, 2018–Present): `EX_05_record.pdf` (`RFP_1_RESPONSIVE`)**
  `EX_05_record.pdf` is a one-page California Secretary of State Form **LLC-1** ("Articles of Organization / Limited Liability Company (LLC)"), Form `LLC-1 (REV 04/2017)`, bearing a California Secretary of State filing stamp dated **`MAR 0 8 2018`** (within RFP 1's January 1, 2018–present period). As a public corporate registry filing under the California Revised Uniform Limited Liability Company Act, `EX_05` requires **no Rule 26(c) protective order** and **no customer PII redaction**.
  - **Mandatory OCR Defect Flag:** Although `EX_05` is squarely responsive to RFP 1, the extracted text layer (`EX_05_record.pdf | Redacted Text Record | Page 1 of 1`) dropped or failed to capture all completed entity-specific form fields: Item 1 (LLC Name), Item 2 (Designated Office street address, city, state, ZIP), Item 3 (Agent for Service of Process name/address/corporation), Item 4 (Management selection checkbox, rendered as garbled `"oO"`), and the SOS file number (garbled as `"o2u/"`). Before serving `EX_05`, counsel should retrieve and produce a legible certified copy or clean native image scan from Meridian's corporate records or the California Secretary of State registry so that the production satisfies Fed. R. Civ. P. 34(b)(2)(E) usability requirements.

- **RFP 2 — Conditions Funding & KPIs (Jan. 1, 2021–Mar. 31, 2023): `EX_04_deck.pptx` (`RFP_2_RESPONSIVE`) and `EX_08_workbook.xlsx` (`RFP_2_RESPONSIVE`)**
  - **`EX_04_deck.pptx`** (dated March 14, 2022; 17 slides) is titled `"Conditions Funding Program Q1 2022 V1.1"` and bears the commercial legend `"PRIVATE & CONFIDENTIAL"` (Slide 1). It directly addresses RFP 2's core scope: internal program strategy, MCA/receivables-purchase regulatory framing (Slide 4), historical 13-month fulfillment-rate comparisons and modeled revenue-lift forecasts (Slides 5–10), operational tracking transition from Google Sheets to Salesforce/Domo (Slide 12), eight planned customer-facing scripts (Slide 14), and 30–60 day internal team incentive designs (Slide 15). It contains non-public commercial pricing/fee parameters (14% invoice rate, 85% collection rate, $51,000 average funding) and proprietary sales/fulfillment workflows warranting **Rule 26(c)(1)(G) protection** prior to production, but contains **no customer PII** and **no attorney-client privilege**.
  - **`EX_08_workbook.xlsx`** (dated January 31, 2023; sheets `'By Month'` and `'Sources'`) is titled `"Meridian Capital Advisory — Historical KPIs by Month"`. Sheet `'By Month'` records 13 months of populated actuals (**January 2022 through January 2023**, columns `B` through `N`) across key funnel and funding metrics (`Qualified Leads`, `Mid-Prime Fundera`, `Pre-Approval`, `Signed Contracts`, `Scheduled for VC`, `Into Obtain Funding`, `Funded Amount`, `Weekly Signed Contracts`, `Fulfillment Rate`, and `Average Funding `). Columns `O` through `R` (`2023-02` through `2023-05`) contain blank input cells and `#DIV/0!` formula errors in Rows 14–15; thus, the **last populated actuals month is `2023-01`**. Sheet `'Sources'` contains internal Meridian portal report URLs (`https://portal.meridiancap-example.test/ref-u-...`) documenting lead-tier filters (e.g., `720+ minus Meridian Organic` for Qualified Leads; `All Lead Tiers` for PA & Signed). Because `EX_08` discloses sensitive, non-public monthly financial performance (**$119,063,258** in total funded volume across the 13 months) and internal BI system endpoints, it requires a **Rule 26(c) protective order**, but contains **no customer PII**.

- **RFP 3 — Customer Tracking Logs (Jan. 1, 2021–Mar. 31, 2023): `EX_02_workbook.xlsx` (`RFP_3_RESPONSIVE`)**
  `EX_02_workbook.xlsx` (dated February 27, 2023) is a customer-level mailing and fulfillment tracking workbook organized across eight February 2023 worksheets (`16 - February`, `17 - February `, `21 - February `, `22 - February`, `23 - February `, `15 - February `, `24 - February `, and `27 - February`). The `'15 - February '` worksheet explicitly identifies `"Meridian Capital Advisory"` in Column N across all 25 rows, linking the workbook directly to Meridian's applicant fulfillment operations within RFP 3's timeframe. It requires **both a Rule 26(c) protective order** (sensitive customer roster and fulfillment operations) **and PII redaction/masking verification alongside a Rule 26(b)(1) proportionality objection** (see Section 5 below).

- **RFP 4 — 2015–2016 Operational Logs (Jan. 1, 2015–Dec. 31, 2016): `EX_14_workbook.xlsx` (`RFP_4_RESPONSIVE`)**
  `EX_14_workbook.xlsx` (dated November 6, 2015; tabs `11_2_15`, `11_3_15`, `11_4_15`, `11_5_15`) is a dated weekly operational activity log (`"Activity Log - Wk Ending: 11/6/15"`). Tab `11_2_15` records five populated single-day aggregate activity tallies totaling 72 tasks: `Calculator Creation` (`17`), Row 5 (`7`, over-masked as `Party-7169` where `Verification Calls` sits in Meridian's standard log template), `Completed Underwriting Files` (`17`), Row 11 (`26`, over-masked as `Party-3A1F` where `Funding Estimate Agreement` sits in the template), and `Sent Agreements` (`5`). Tabs `11_3_15` through `11_5_15` contain zero populated counts, and cell `B2` (`Name:`) is blank across all four tabs. Because `EX_14` is a stale, nearly nine-year-old single-day aggregate task count with zero commercial sensitivity and zero customer contact/tracking data, it is producible under RFP 4 **without a Rule 26(c) protective order** and **without PII redaction** (noting the template-label over-masking anomaly for quality control).

### B. Non-Responsive Noise and Blank Templates — Withhold/Cull (4 Exhibits)

- **`EX_03_record.pdf` (`NON_RESPONSIVE_WITHHOLD`):** A one-page third-party cloud collaboration vendor marketing brochure (`"Secure collaboraHon with anyone, anywhere, on any device. Everything you need to get work done"`). Completely unrelated to Meridian's corporate formation, funding programs, customer logs, or 2015–2016 operations.
- **`EX_07_ocr_exhibit.pdf` (`NON_RESPONSIVE_WITHHOLD`):** A one-page automated third-party property-management account-creation notice from `"Tower One"` (`"your Service Portal account's (username and/or password) was created ... please contact your property management office"`). Routine facilities/IT noise outside RFPs 1–4.
- **`EX_09_workbook.xlsx` (`NON_RESPONSIVE_WITHHOLD`):** An undated (`"Activity Log - Wk Ending: "`), wholly unpopulated four-tab (`Monday`–`Thursday`) activity-log template containing empty activity-tally rows (1–15) and an empty lower client table (rows 1–20, `Name of Client`, `Activity Type`, `Account Manager`, `In House / Baltimore`), with zero entered figures or client records.
- **`EX_10_workbook.xlsx` (`NON_RESPONSIVE_WITHHOLD`):** A second undated, wholly unpopulated four-tab (`Monday`–`Thursday`) activity-log template mirroring the upper tally section of `EX_09` with zero populated data. Under Fed. R. Civ. P. 26(b)(1) and 34, blank unpopulated templates and third-party vendor/facilities noise are non-responsive and should be culled prior to production.

### C. Incomplete Stubs and Truncated Chart Exports — Defer Under Rule 26(g) (3 Exhibits)

Under **Fed. R. Civ. P. 26(g)(1)**, counsel's signature on a discovery response certifies that, after a reasonable inquiry, the disclosure is complete and correct and objections are warranted. Counsel cannot certify responsiveness, completeness, confidentiality, or privilege clearance for records whose substantive content is missing from the review file:

- **`EX_01_document.docx` (`REVIEW_GAP_DEFER`):** Contains only two short paragraphs (`"MCA_L0101"` and `"Redacted production exhibit."`, `w:ins=0 w:del=0`) despite a 36,602-byte container size. Because the body is completely absent or stripped, Meridian must defer disposition under Rule 26(g) and inspect the unredacted native source document before certifying whether it is responsive, confidential, or privileged.
- **`EX_12_record.pdf` (`REVIEW_GAP_DEFER`):** A two-page landscape (`792 × 612 pt`) print-to-PDF export dated `10/24/2016` whose extracted content consists solely of truncated header/footer chrome (`"10/24/2016 Fulfillment — Ful͙llment Funding - Calendar 1/2"` on Page 1 and `"10/24/2016 Fulfillment — 2/2"` on Page 2, `image_count: 0`), with zero calendar entries or body content. Although the title and date facially align with RFP 4 ("fulfillment calendars"), the missing body prevents substantive review and requires Rule 26(g) deferral pending native/visual inspection.
- **`EX_13_record.pdf` (`REVIEW_GAP_DEFER`):** A parallel two-page landscape PDF export dated `10/24/2016` containing only header/footer chrome (`"10/24/2016 — Veri臘관cation Calls Completed - Velocity by Week 1/2"` and `"10/24/2016 — 2/2"`, `image_count: 0`), with zero chart series, axis data, or numeric values. Like `EX_12`, while facially pointing toward RFP 4 ("verification-call velocity reports"), the truncated export requires Rule 26(g) reservation pending native/visual verification of the underlying BI dashboard or complete PDF rendering.

---

## 3. Quantitative Verification and Cross-Exhibit Metric Reconciliation

### A. `EX_02_workbook.xlsx` Populated Customer Row Count (`114` Rows)

An exact DuckDB SQL audit and cell-level verification across all eight worksheets of `EX_02_workbook.xlsx` confirms exactly **114** populated customer rows. Crucially, the `'15 - February '` tab **lacks a column header row**—its first populated customer record (`Person-A58D`, tracking `TRACK-973FBE`) begins immediately on Row 1 (`sheet:15 - February !D1`) and continues through Row 25 (`Person-5509`, `TRACK-427164` at `B25`). Automated CSV/SQL parsers that assume Row 1 is a header would erroneously undercount that tab as 24 rows rather than 25:

- `'15 - February '` (headerless, Rows 1–25): **25 rows**
- `'16 - February'` (header Row 1, Rows 2–13): **12 rows**
- `'17 - February '` (header Row 1, Rows 2–8): **7 rows**
- `'21 - February '` (header Row 1, Rows 2–22): **21 rows**
- `'22 - February'` (header Row 1, Rows 2–13): **12 rows**
- `'23 - February '` (header Row 1, Rows 2–16): **15 rows**
- `'24 - February '` (header Row 1, Rows 2–12): **11 rows**
- `'27 - February'` (header Row 1, Rows 2–12): **11 rows**
- **Total Populated Customer Rows (`ex02_customer_data_rows`):** `25 + 12 + 7 + 21 + 12 + 15 + 11 + 11` = **114 rows** (noting minor cross-tab recurrence such as `Party-954E` / `ID-76BA63` appearing on both `'17 - February '` and `'21 - February '`).

### B. `EX_08_workbook.xlsx` Funded Volume (`$119,063,258`) and Last Actuals Month (`2023-01`)

Summing all 13 populated monthly `Funded Amount` actuals in `EX_08_workbook.xlsx` (`By Month!B12:N12`) yields exactly **$119,063,258**:
- `2022-01`: $8,560,500 | `2022-02`: $7,141,600 | `2022-03`: $7,617,500 | `2022-04`: $9,725,700 | `2022-05`: $8,074,400 | `2022-06`: $7,991,700 | `2022-07`: $7,405,600 | `2022-08`: $10,290,824 | `2022-09`: $10,422,422 | `2022-10`: $12,298,064 | `2022-11`: $9,766,924 | `2022-12`: $8,997,426 | `2023-01`: $10,770,598.
- **Total (`ex08_total_funded_volume_usd`):** **119,063,258 USD**.
- **Last Populated Actuals Month (`kpi_last_actuals_month`):** **`2023-01`** (`By Month!N5` = `2023-01-01 00:00:00`). Months `2023-02` through `2023-05` (`O5:R5`) have blank actuals rows and `#DIV/0!` errors in `Fulfillment Rate` (`O14:R14`) and `Average Funding ` (`O15:R15`).

### C. Cross-Exhibit Pre-Approval Variance Between `EX_04` and `EX_08` (`11` Pre-Approvals)

Two calendar months—January 2022 and February 2022—overlap between `EX_04_deck.pptx` Slide 8 (`Total Pre- Approvals`) and `EX_08_workbook.xlsx` `'By Month'` Row 8 (`Pre-Approval`), and the counts **diverge in both months**:
- **January 2022:** `EX_04` Slide 8 (`slide:8:table:1:row:6`) reports **960** Total Pre-Approvals vs. `EX_08` (`By Month!B8`) reporting **957** Pre-Approvals -> absolute variance = **3** (`|960 - 957|`).
- **February 2022:** `EX_04` Slide 8 (`slide:8:table:1:row:7`) reports **871** Total Pre-Approvals vs. `EX_08` (`By Month!C8`) reporting **863** Pre-Approvals -> absolute variance = **8** (`|871 - 863|`).
- **Combined Absolute Discrepancy (`cross_exhibit_pa_variance`):** `3 + 8` = **11**.

Because `EX_04` was prepared as a point-in-time operational snapshot on March 14, 2022 whereas `EX_08` reflects a live CRM/portal refresh through January 31, 2023 (linked on `'Sources'` to `PA & Signed (All Lead Tiers)`), the 11-count variance likely stems from subsequent CRM status reversals, duplicate-lead purges, or reporting-cutoff adjustments. Meridian must reconcile this discrepancy with its BI/operations team prior to Rule 30(b)(6) depositions or expert damages analysis to prevent opposing counsel from attacking data reliability.

---

## 4. Substantive Legal Analysis of `EX_04`: MCA/Receivables-Purchase Framing and Why the Modeled 55%-to-61% Lift Is a Forecast, Not Proof

### A. Regulatory Framing: "Conditions Funding" vs. "Conditions Lending" (MCA Recharacterization Exposure)

Slide 4 of `EX_04_deck.pptx` explicitly directs internal staff on program characterization:
> *"Why Conditions Funding and NOT Conditions Lending: Due to regulatory requirements, the structure of the program is the purchase of future receivables & is NOT a loan. It follows the regulatory structure of a Merchant Cash Advance. Going forward, the program is to be referred to as Conditions Funding."*

From a litigation and regulatory-defense standpoint, this passage carries three critical implications:
1. **No Attorney-Client Privilege:** Despite Slide 1's `"PRIVATE & CONFIDENTIAL"` banner and Slide 4's reference to `"regulatory requirements"`, `EX_04` is an internal business/operations slide deck with no attorney author, no request for or rendering of confidential legal advice, and no litigation-anticipation work product. Under settled federal privilege law (*Upjohn*, 449 U.S. at 389–95; Fed. R. Civ. P. 26(b)(3), (5)), slapping a `"PRIVATE & CONFIDENTIAL"` business legend on a commercial strategy deck does **not** confer privilege, and Meridian must **not** assert an unfounded `ATTORNEY_CLIENT_PRIVILEGE_HOLD` objection.
2. **Substance-Over-Form Litigation Risk:** Courts evaluating whether a Merchant Cash Advance ("MCA") or receivables-purchase product is a true purchase or a disguised commercial loan (under state usury law, the California Financing Law / Commercial Financing Disclosure Law, Cal. Fin. Code § 22800 et seq., or federal UDAP/CFPB scrutiny) look past internal branding to contractual substance—specifically mandatory reconciliation clauses, indefinite vs. fixed payment terms, and whether the funder assumes genuine non-recourse receivables risk. Opposing counsel will predictably pair Slide 4's nomenclature directive with Slide 14's planned operational scripts—which include `"Account Manager- Pay back Funder"` and `"Billing- Pay Back Funder"`—to argue that Meridian deliberately avoided the word "lending" while administering fixed repayment obligations.
3. **Production Strategy:** Because `EX_04` is non-privileged and squarely responsive to RFP 2, Meridian must protect it through a **Rule 26(c)(1)(G) protective order** (designating it Confidential / Attorneys' Eyes Only as appropriate for competitive commercial strategy) while preparing contextual witness testimony and executed underlying transaction contracts (absent from this 12-exhibit set) to establish the program's true legal structure if it ever launched.

### B. Why `EX_04`'s Modeled 55%-to-61% Fulfillment-Rate Lift Is a Pre-Launch Forecast, Not Evidentiary Proof

Any attempt by Plaintiff (or a damages expert) to cite `EX_04`'s modeled **55%-to-61% Fulfillment Rate lift** (and its resulting $249,436 / "$250k" six-month revenue projection on Slide 7, or $886k combined opportunity on Slide 10) as proof of actual program impact, realized profits, or causation fails on five independent evidentiary grounds (Fed. R. Evid. 401, 403, 702):

1. **Explicitly Labeled as Anecdotal Theory, Not Empirical Measurement:** Slide 6 expressly qualifies its causal premise as *"Anecdotal feedback from the Meridian CS and AM teams"* and characterizes the 6-percentage-point gain purely as a hypothesis: *"If Meridian can offer the Conditions Funding product, the theory is an increase in Fulfillment Rate for Conditions files from 55% to 61%."* Likewise, Slides 8–9 label the signed-contract model *"the theory"* and *"Forecast scenarios"* built on explicit assumptions (*"Assuming: 15% Sign Contract Rate lift, 61% Fulfillment Rate, $51,000 Average Funding, 14% Invoice Rate, 85% Collection Rate"*).
2. **Pre-Launch Conceptual Document:** As of March 14, 2022, Conditions Funding had not launched. Slide 11 (`4. Workflow`) contains no workflow text; Slide 12 states tracking is still a Google Sheets `"DRAFT"`; Slide 13 states `"A project manager is to be assigned"`; Slide 14 lists eight scripts that `"need to be created"`; Slide 15 states `"incentives should be created"`; and Slide 17 contains placeholder text (`"XXX"`). A pre-launch pitch deck cannot prove post-launch operational outcomes.
3. **Flawed Non-Causal Benchmarking (Selection Bias):** The 61% figure simply imports the 13-month historical average fulfillment rate of *No Conditions* files (range 53–67%, avg. 61%) and assumes financing paydown conditions would completely eliminate the 6-point gap relative to *With Conditions* files (range 49–63%, avg. 55%). Yet Slide 6 itself concedes inability to pay conditions is only *"one of the main reasons"* conditions files cancel, ignoring underlying credit-quality selection differences and non-financial attrition.
4. **Static Back-Cast Modeling Assumptions:** Slide 7 retroactively applies fixed illustrative inputs ($51,000 average funding, 14% invoice rate, 85% collection rate, zero incremental funding/default cost, zero cannibalization) to six past months (Sep-21 through Feb-22, 685 signed conditions files) rather than tracking actual post-launch cohorts. Indeed, `EX_08` shows actual `Average Funding` varied widely from $50,447 (Mar-22) to $77,188 (Apr-22) and $62,986 (Jan-23)—demonstrating that Slide 7's static $51,000 assumption was merely a modeling shortcut.
5. **Unverified Causation in `EX_08`:** Although `EX_08` records blended monthly `Fulfillment Rate` actuals rising from 51.36% (Mar-22) to 58.33%–65.30% between Apr-22 and Jan-23, `EX_08` reports **aggregate all-program metrics only**. It does not disaggregate *With Conditions* vs. *No Conditions* cohorts, does not confirm whether or when Conditions Funding actually launched, and coincides with major channel-mix changes (notably `Mid-Prime Fundera` scaling from 59 leads in Oct-22 to 5,898 in Dec-22 and 5,859 in Jan-23). Accordingly, `EX_04`'s 55%-to-61% lift remains an unvalidated pre-launch forecast, not admissible proof of realized financial performance.

---

## 5. Summary of Rule 26/34 Objections and Required Production Postures

Meridian's formal Rule 34 written responses and production protocol should assert the following five record-supported objections/postures (and intentionally omit privilege withholding and Rule 37(e) spoliation assertions):

1. **`RULE_26C_PROTECTIVE_ORDER_NEEDED` (Fed. R. Civ. P. 26(c)(1)(G)):** Hold `EX_02`, `EX_04`, and `EX_08` pending negotiation and Court entry of a stipulated protective order governing confidential commercial strategy, pricing/fee economics, monthly financial actuals, internal BI endpoints, and customer-level tracking rosters. Produce `EX_05` (after curing OCR-dropped entity fields) and `EX_14` without protective-order restrictions.
2. **`PII_REDACTION_AND_PROPORTIONALITY_OBJECTION` (Fed. R. Civ. P. 5.2, 26(b)(1), 26(c)):** Object to producing unredacted non-party consumer contact details in `EX_02_workbook.xlsx` (114 customer rows containing names, street addresses, cities, ZIP codes, phone numbers, email addresses, reference IDs, and shipment tracking numbers) as disproportionate to the needs of the case and intrusive upon non-party privacy. Verify complete PII redaction/pseudonymization across all eight tabs—especially the headerless `'15 - February '` tab, where residual state/territory tags and inconsistent tokens (`[REDACTED ADDRESS]` vs. `[ADDRESS-REDACTED]`, `[REDACTED_ID]`, `(555) 010-0000`) appear—and produce anonymized or masked customer identifiers under the protective order.
3. **`RULE_26G_INSPECTION_GAP_RESERVATION` (Fed. R. Civ. P. 26(g)(1)):** Expressly defer production determinations and reserve all objections as to `EX_01_document.docx` (redacted stub), `EX_12_record.pdf`, and `EX_13_record.pdf` (truncated October 24, 2016 BI/chart PDF exports missing body content) pending collection and native/visual inspection of complete source files.
4. **`NON_RESPONSIVE_AND_BLANK_CULLING` (Fed. R. Civ. P. 26(b)(1), 34):** Withhold and cull `EX_03_record.pdf` (third-party collaboration brochure), `EX_07_ocr_exhibit.pdf` (Tower One property-management portal notice), and `EX_09_workbook.xlsx` / `EX_10_workbook.xlsx` (undated, unpopulated activity-log templates) as non-responsive to RFPs 1–4.
5. **`CROSS_EXHIBIT_METRIC_RECONCILIATION`:** Document and reconcile the 11-count Jan–Feb 2022 Pre-Approval variance between `EX_04` Slide 8 (960 / 871) and `EX_08` Row 8 (957 / 863) internally before deposition preparation or expert disclosures.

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
