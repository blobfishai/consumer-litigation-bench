# Memorandum

**TO:** Litigation Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Sales Supervision Discovery — Good Cause Showing, Shift Control Evidence, and Meet-and-Confer Declaration Readiness (`histories` and `approvals` Demands)

## Executive Summary

We reviewed all six case exhibits (`EX_10_document.docx`, `32019dbf_EX_02_workbook.xlsx`, `EX_05_workbook.xlsx`, `EX_07_document.docx`, `EX_02_workbook.xlsx`, and `EX_12_workbook.xlsx`) to evaluate our motion to compel further responses under California Code of Civil Procedure section 2031.310 for two document demands: file-level redistribution histories for the REM reporting week (`histories`) and supervisory approvals during the May 11, 2024 sales shift (`approvals`).

1. **Good cause (`histories` vs. `approvals`):** Under CCP § 2031.310(b)(1), we have strong, document-backed specific facts supporting `histories`, combining written redistribution timelines (`EX_10_document.docx`) with confirmed—but incomplete and formula-corrupted—redistribution activity (`32019dbf_EX_02_workbook.xlsx`). Our good-cause showing for `approvals` is narrower: `EX_05_workbook.xlsx` establishes scheduled managerial coverage and a linked SFA commitment target on May 11, 2024, but none of the six exhibits establish that floor managers actually exercised transaction-level approval authority on that shift.
2. **Attributable management conduct:** On the current record, we **cannot attribute any actual transaction approvals, file overrides, or verified on-shift conduct** to the sole scheduled manager (`Party-19D1`) or anyone else on May 11, 2024. The number of transactions management actually approved on that shift is **indeterminate**.
3. **Meet-and-confer declaration readiness:** **No — we cannot finalize the declaration** as of February 20, 2026. Although counsel confirmed unsuccessful good-faith telephone negotiations over both demands (`histories` and `approvals`), counsel supplied no other conference history, leaving it indeterminate whether counsel discussed an informal discovery conference (`IDC`) as required under CCP § 2016.040(b), and we also need the factual specifics of the telephone negotiations to satisfy CCP § 2016.040(a).

---

## Good cause

Under California Code of Civil Procedure § 2031.310(b)(1), a motion to compel further responses to a document inspection demand must "set forth specific facts showing good cause justifying the discovery sought by the demand." Because the central merits dispute concerns how much control management exercised over individual sales files, both demands target directly relevant operational records, though the evidentiary foundation differs substantially between them.

### 1. Specific Facts Supporting the `histories` Demand

**Written pipeline and redistribution controls (`EX_10_document.docx`).** The SFA Pipeline Process establishes concrete, time-bounded rules governing when Senior Funding Advisors (SFAs) must follow up on pitched files and when management/REM intervenes to remove and redistribute files to another SFA. Under the **PA to Offer Sent** section (`paragraph:3`–`paragraph:6`), each SFA has a goal of 5–6 pitches per day and is subject to two core intervals:

| Policy Rule | PA-to-Offer Interval (Hours) |
| --- | --- |
| Follow-up | 48 |
| Noncontact | 72 |

Specifically, once a file is pitched, the client will either sign or the SFA must walk the client through the FEA and schedule a hard follow-up within **48 hours** (`paragraph:5`). Redistribution is triggered if the SFA fails to reach the client within **72 hours** or fails to leave sufficient notes with a hard follow-up (`paragraph:6`).

**Reconciling overlapping policy intervals.** `EX_10_document.docx` contains additional, stricter supervisory triggers that must be reconciled through file-level records:
- **Redistribution Daily Strategy (`paragraph:16`):** Any active file under `Agreement Party-E083` or `Pending Signature` aged more than **48 business hours (2 business days)** is subject to removal and redistribution to a new SFA unless a sufficient note and hard follow-up schedule are on file—a shorter window than the 72-hour noncontact threshold stated under PA to Offer Sent (`paragraph:6`).
- **Three-times-daily REM audits (`paragraph:17`):** REM reviews the `Agreement Party-E083`, `Pending Signature`, and `No LPOA` buckets every **9AM, 12PM, and 4PM** to identify files eligible for redistribution, check status, and issue reminders and eligibility deadlines to SFAs.
- **Additional handoff intervals:** At **Signed to LPOA** (`paragraph:11`), client unresponsiveness within **24 hours** triggers OTT assistance by another SFA; under **Send back** (`paragraph:19`), the first SFA must call within **6 business hours** after a send back is posted or REM may redistribute the file.

**REM reporting week activity, reconciliation, and gaps (`32019dbf_EX_02_workbook.xlsx`).** `Sheet3` ("REM PERFORMANCE REPORT") covers the five-day reporting week of Monday, **2023-01-09** through Friday, **2023-01-13** (`D2:H2`). It confirms that redistributions actively occurred at the start of the week, while exposing severe completeness and calculation defects:

- **Recorded daily redistribution figures (`B15:H17`):**
  - `2023-01-09`: `2` Redistro Attempts, `2` Redistro Pitched, `2` Redistro Signed.
  - `2023-01-10`: `1` Redistro Attempt, `1` Redistro Pitched, and `0` Redistro Signed (an explicitly recorded zero, not a missing entry).
  - **Reporting-week gaps (`2023-01-11`, `2023-01-12`, and `2023-01-13`):** All three redistribution rows (`F15:H17`)—indeed, **all entered daily operational inputs** on the sheet (PAs, Scheduled, Signed, LPOAs, CS Live Transfers, OTT, and SM)—are completely **blank** for Wednesday, Thursday, and Friday.
- **Reconciled two-day totals vs. corrupted workbook formulas:** Summing the two populated days yields **3** Redistro Attempts (`2 + 1`), **3** Redistro Pitched (`2 + 1`), and **2** Redistro Signed (`2 + 0`), alongside 68 PAs (`35 + 33`), 26 Signed contracts (`12 + 14`), 26 LPOAs (`13 + 13`), and 6 OTT Attempts (`3 + 3`; 3 pitched, 0 signed). Every total formula in Column I is systematically shifted down by two rows and lacks cached values: `I15` (`Redistro Attempts` Total) reads `=SUM(D17:H17)` (summing `Redistro Signed` = 2 instead of 3), `I16` reads `=SUM(D18:H18)` (`Redisto Revenue`), and `I17` reads `=SUM(D19:H19)` (`Redisto Opportunity`). Multiple calculated rows (`D5:H5`, `F13:H13`, `D30:H30`) also contain circular references.
- **Why good cause is strong for `histories`:** Together, `EX_10_document.docx` and `32019dbf_EX_02_workbook.xlsx` prove that management maintained formal daily pipeline-review and redistribution rules and executed redistributions during the reporting week, yet produced only an aggregate, formula-broken summary with **60% of the reporting week (three of five days) completely missing** and zero file-level detail (no file IDs, original/receiving SFA identities, reassignment timestamps, REM reminder logs, or note-sufficiency determinations). Compelling file-level redistribution histories is directly necessary to test actual managerial control and reconcile which policy interval (72 hours vs. 48 business hours) governed removals.

### 2. Specific Facts Supporting the `approvals` Demand

For the `approvals` demand, `EX_05_workbook.xlsx` (`11May2024`) provides specific foundational facts showing that defendant ran a staffed Saturday sales shift on May 11, 2024 supervised by a dedicated manager (`Party-19D1`) whose commitment cell (`O3`) explicitly aggregated the five scheduled SFAs' 7-unit shift target (`=J16`), yet omitted actual outcomes and any supervisory approval records. However, because `EX_05_workbook.xlsx` shows only pre-shift planning—and `EX_07_document.docx` attributes contract "approval" confirmation to Client Services rather than sales floor managers—our good-cause showing for `approvals` is materially thinner than for `histories` unless supplemented with foundational facts (e.g., plaintiff's declaration or witness testimony) showing that shift managers in fact reviewed, approved, or overrode sales transactions during Saturday shifts.

---

## Control evidence

### 1. Scheduled Staffing and Reconciled Commitments for May 11, 2024 (`EX_05_workbook.xlsx`)

On the `11May2024` tab of `EX_05_workbook.xlsx`, staffing is organized into three blocks:

- **Scheduled Manager (`L1:O3`):** **`Party-19D1`** is the **sole manager with scheduled hours** for the May 11, 2024 shift, scheduled from **`7:45am` to `4:15pm`** (8.5 hours), spanning both the Funding Advisor window (`7am`–`4pm`) and the SFA window (`8am`–`4pm`). `Party-19D1`'s commitment cell (`O3`) contains the formula `=J16`, setting the manager's shift target equal to the aggregate SFA commitment (**7 units**), and `O16` (`=SUM(O3:O15)`) totals `7`.
- **Reconciling `Party-E422` (not a manager):** Cell `L16` under Manager, `G16` under SFA, and `A18` under Funding Advisor all display `Party-E422` with **no scheduled start or end times**, adjacent to `=SUM(...)` summary formulas (`O16`, `J16`, `D18`, `E18`). Cross-checking all eight Saturday sheets in `EX_05_workbook.xlsx` (`11May2024` through `29June2024`) confirms that `Party-E422` appears in the identical summary row across all three staff blocks on every single date. `Party-E422` is therefore an over-redacted `"Total"` row label, not a second scheduled manager.
- **Scheduled SFAs and aggregate SFA commitments (`G3:J7`, `J16`):** Five SFAs were scheduled `8am`–`4pm`: `Party-5AD2` (`2`), `Party-86B8` (`1`), `Party-93F2` (`1`), `Party-5EDA` (`1`), and `Party-BF71` (`2`). Reconciling `J3:J7` confirms **`aggregate_sfa_commitments` = 7 units** (`2 + 1 + 1 + 1 + 2 = 7`, matching `J16 = SUM(J3:J15)` and `O3 = J16`).
- **Scheduled Funding Advisors (`A3:E17`):** Fifteen FAs were scheduled `7am`–`4pm`, with reconciled targets of **29 PA Commits** (`1 + 14 × 2`) and **15 Signed Commits** (`15 × 1`). Notably, the FA summary formulas in row 18 (`D18 = SUM(D3:D19)` and `E18 = SUM(E3:E19)`) contain circular self-references.

### 2. Evidentiary Limits and Attributable Conduct

We must strictly cabin what we argue to the Court from the May 11, 2024 sheet and the three background exhibits:

- **No attributable managerial approvals or on-shift conduct (`approval_count` = indeterminate):** `EX_05_workbook.xlsx` (`11May2024`) is strictly a **pre-shift staffing and target-commitment schedule**. Unlike later Saturday tabs starting on `25May2024` (which add `PA Actual` and SFA `Actual` columns), `11May2024` does not even track actual shift production. It does not establish whether `Party-19D1` actually worked the shift, whether any of the 7 committed SFA deals closed, or whether `Party-19D1` (or any other supervisor) reviewed, approved, rejected, or intervened in any individual transaction. Treating the 7-unit commitment target as 7 actual approvals—or assuming 0 approvals—would be unsupported; the true approval count is **indeterminate**.
- **Background exhibits (`context`) do not bridge the gap:**
  - `EX_07_document.docx` is a 2017 sales-rep monthly promotion policy for `Entity-03A3` (quarterly campaigns, Power Week, consistency clubs, and prizes such as a luxury watch selected by management). Crucially, it defines `"Approved Signed Contracts"` as contracts **"confirmed by Client Services as able to make their required pay-downs"** (`paragraph:3`–`paragraph:4`), pointing to Client Services—not sales floor managers—as the contract-confirmation actor.
  - `EX_02_workbook.xlsx` contains company-wide 2024 funnel economics (January actuals, 2024 budget, and $12mm EBITDA target) and fulfillment-initiative templates. It provides no May 11, 2024 shift data or Jan. 9–13, 2023 file histories, though `Increase Invoice Rate!C6` usefully identifies **`Salesforce`** and **`Xero`** as core operational systems.
  - `EX_12_workbook.xlsx` is a standalone Funding Advisor goal/commission calculator template for `Party-BE61` (referencing `"PHP XXK"` goals) with no relevance to managerial approvals or REM redistributions.

---

## Filing readiness

### 1. Statewide Meet-and-Confer Declaration Requirements (as of February 20, 2026)

Limiting our procedural analysis to statewide California Code of Civil Procedure requirements, a motion to compel further responses under **CCP § 2031.310** requires both a good-cause showing under **§ 2031.310(b)(1)** and "a meet and confer declaration under Section 2016.040" under **§ 2031.310(b)(2)**. As of **February 20, 2026**, **CCP § 2016.040** imposes two distinct mandatory declaration subjects:

1. **Disputed discovery issues (`CCP § 2016.040(a)` — scope: `["histories", "approvals"]`):** The declaration must state **facts showing a reasonable and good faith attempt at an informal resolution** of each issue presented by the motion (`must_show_attempt: true`). Counsel confirmed unsuccessful good-faith telephone negotiations covering both demands (`conferred: true`), which establishes that substantive discussions occurred, though the declaration itself must recite the concrete factual particulars of those calls rather than a bare legal conclusion.
2. **Informal discovery conference (`CCP § 2016.040(b)` — scope: `["motion"]`):** For the motion as a whole, the declaration must also address whether the parties discussed an **informal discovery conference (IDC)**. Unlike § 2016.040(a), this provision does not require facts showing a qualifying effort/attempt (`must_show_attempt: false`), but it is still a **mandatory subject** that must be stated accurately under penalty of perjury. Because counsel supplied **no other conference history**, whether counsel discussed an IDC is **indeterminate (`conferred: null`)**.

**Conclusion on filing readiness:** **We cannot finalize the meet-and-confer declaration on the present information (`can_finalize_declaration: false`).** Filing without confirming and stating whether counsel discussed an IDC violates CCP § 2016.040(b), and filing without concrete factual details of the telephone negotiations risks an insufficient showing under CCP § 2016.040(a).

### 2. Concrete Next Steps (What to Obtain Next)

**Immediate procedural steps to make the declaration filing-ready:**
1. **Confirm IDC conference history immediately:** Ask trial counsel whether an informal discovery conference (`IDC`) was discussed during the telephone negotiations. If it was discussed, document the date, participants, and outcome under CCP § 2016.040(b). If it was not discussed, conduct a brief follow-up conference (by phone or written correspondence) with opposing counsel specifically addressing whether the parties will request or agree to an IDC before finalizing the declaration.
2. **Collect factual particulars of the telephone negotiations:** Obtain the dates, participating attorneys, specific objections and narrowing proposals exchanged for both `histories` and `approvals`, and the basis for impasse so the declaration states concrete facts satisfying CCP § 2016.040(a).

**Substantive records and foundation to obtain next (via compulsion and follow-up discovery):**
3. **For `histories` (Jan. 9–13, 2023 REM week):** Compel native CRM/`Salesforce` file-ownership and field-history audit logs for all active files during `2023-01-09` through `2023-01-13` (specifically capturing the blank days `2023-01-11` through `2023-01-13`), including file IDs, original and receiving SFA IDs, pitch/FEA/follow-up timestamps, note-sufficiency entries, 9AM/12PM/4PM REM review logs, reminder messages, and an uncorrupted native version of the REM performance workbook.
4. **For `approvals` (May 11, 2024 shift):** First shore up our CCP § 2031.310(b)(1) foundation with a client or percipient-witness declaration explaining whether floor managers like `Party-19D1` exercised deal-approval, exception, or override authority (as distinguished from Client Services' pay-down confirmation in `EX_07_document.docx`). Then compel May 11, 2024 `Salesforce` approval/override audit trails, actual closing/production logs for the 5 scheduled SFAs and 15 FAs, timekeeping/badge/CRM login logs verifying `Party-19D1`'s actual attendance, and shift-day manager emails or chat directives.
