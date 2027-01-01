# Memorandum

**TO:** Partner  
**FROM:** Litigation Associate  
**DATE:** February 20, 2026  
**RE:** Sales Supervision Discovery — Good Cause, Shift Control Evidence, and Meet-and-Confer Declaration Readiness (California Superior Court)

## Good cause

Under California Code of Civil Procedure section 2031.310(b)(1), a motion to compel further responses to inspection demands must set forth specific facts showing good cause justifying the discovery sought. Here, the six exhibits reviewed establish concrete, fact-specific good cause for both disputed demands—file-level redistribution histories for the REM reporting week (`histories`) and supervisory approvals during the May 11, 2024 sales shift (`approvals`)—because they show written file-control policies, partial aggregate redistribution activity, and structured shift-level supervision, while omitting the file-level and transaction-level records needed to test how management actually exercised control over individual sales files.

First, `EX_10_document.docx` (SFA Pipeline Process) establishes strict, time-bounded management rules governing Senior Funding Advisor (SFA) handling of individual files during the PA-to-Offer Sent stage (`paragraph:3`–`paragraph:6`). After pitching a file, the SFA must walk the client through the FEA and schedule a hard follow-up within **48 hours** (`paragraph:5`). If the SFA fails to reach the client within **72 hours**, or fails to leave sufficient notes with a hard follow-up, redistribution is triggered (`paragraph:6`).

| Policy Trigger | PA-to-Offer Interval (Hours) |
| --- | --- |
| Follow-up | 48 |
| Noncontact | 72 |

`EX_10_document.docx` also reflects additional oversight intervals that heighten the need for file-level histories. Under the Redistribution Daily Strategy (`paragraph:15`–`paragraph:19`), active files under Agreement `Party-E083` or Pending Signature exceeding **48 business hours (2 business days)** without sufficient notes and a scheduled hard follow-up are subject to removal and redistribution to a new SFA (`paragraph:16`)—creating an operational tension with the 72-hour noncontact threshold in `paragraph:6`. Moreover, REM is directed to audit the Agreement `Party-E083`, Pending Signature, and No LPOA buckets three times daily at **9AM, 12PM, and 4PM**, issuing reminders and redistribution eligibility times (`paragraph:17`), while post-send-back files may be redistributed after **6 business hours** (`paragraph:19`) and unresponsive post-signature files shift to OTT assistance within **24 hours** (`paragraph:11`). File-level redistribution histories (`histories`) are directly necessary to verify which trigger was applied, who authorized or overrode removals, and how closely REM policed individual SFA files.

Second, `32019dbf_EX_02_workbook.xlsx` (`Sheet3`, REM Performance Report) confirms that redistributions occurred in practice during the reporting week of January 9–13, 2023, while exposing major completeness and integrity gaps that only file-level histories can resolve. Reconciling the daily redistribution entries (`Sheet3!B15:H17`, extracted in `activity.csv`):

- **2023-01-09:** 2 Redistro Attempts, 2 Redistro Pitched, 2 Redistro Signed.
- **2023-01-10:** 1 Redistro Attempt, 1 Redistro Pitched, 0 Redistro Signed (recorded zero).
- **2023-01-11, 2023-01-12, and 2023-01-13:** All three redistribution measures are completely blank (as are all other manual daily counts across the sheet, including PAs [35 and 33], Signed [12 and 14], LPOAs [13 and 13], OTT, and SM metrics).

Across the two populated days, true recorded redistribution sums are **3** attempts, **3** pitches, and **2** signings—yet the workbook's Column I totals contain a pervasive two-row downward formula offset bug (`I15` sums `D17:H17` = 2 instead of 3; `I16` sums `D18:H18`; `I17` sums `D19:H19`), and the revenue/opportunity rows (`D18:H19`) compound `$3,500` twice by referencing `D19*3500` where `D19` is already `D17*3500`. Because the spreadsheet omits three of five reporting dates, contains broken roll-up formulas, and lacks file IDs, timestamps, or advisor assignments, plaintiff has strong specific facts showing good cause under section 2031.310(b)(1) to compel file-level redistribution histories (`histories`) for the full reporting week.

Third, specific facts also establish good cause for supervisory approvals during the May 11, 2024 shift (`approvals`). `EX_05_workbook.xlsx` (`11May2024`) places a dedicated shift manager (`Party-19D1`) on duty alongside 5 SFAs and 15 Funding Advisors, tying the manager's shift commitment cell (`O3`) directly to the aggregate SFA target (`=J16`, or 7 units), while `EX_02_workbook.xlsx` reflects Salesforce/Xero workflow infrastructure (`Increase Invoice Rate!C6`) and granular per-advisor conversion tracking. Because the shift schedule proves supervisory staffing and target roll-up without recording whether or how management reviewed, approved, or intervened in individual deals during that shift, `approvals` is directly justified to test actual managerial control.

## Control evidence

Review of `EX_05_workbook.xlsx` (`11May2024`) and the three contextual exhibits (`EX_07_document.docx`, `EX_02_workbook.xlsx`, and `EX_12_workbook.xlsx`) establishes strict evidentiary limits on what management conduct can currently be attributed to any individual on the May 11, 2024 shift.

On `11May2024`, only one redacted manager ID has scheduled hours: **`Party-19D1`**, scheduled from **7:45am to 4:15pm** (`11May2024!L3:N3`). Although `Party-E422` appears in `L16` beneath the Manager Name column, `Party-E422` has no start or end times and appears identically in the totals row of every section (`A18` for Funding Advisors, `G16` for SFAs, `L16` for Managers) and across all eight weekly tabs of `EX_05_workbook.xlsx` next to `=SUM(...)` formulas; it is a redacted totals-row label, not a scheduled manager.

Reconciling the shift commitments on `11May2024`:

- **SFAs (5 scheduled, 8am–4pm):** `Party-5AD2` (2), `Party-86B8` (1), `Party-93F2` (1), `Party-5EDA` (1), and `Party-BF71` (2). The aggregate SFA commitment is exactly **7 units** (`J16 = =SUM(J3:J15)`).
- **Manager (`Party-19D1`, 7:45am–4:15pm):** Cell `O3` (`Commitment`) is literally the formula `=J16` (**7 units**), and `O16` sums `O3:O15` (**7 units**). Thus, the manager's figure merely mirrors the SFAs' combined target.
- **Funding Advisors (15 scheduled, 7am–4pm):** `Party-C4E5D017` (1 PA / 1 Signed) plus 14 advisors each at 2 PA / 1 Signed, totaling **29 PA commits** and **15 Signed commits** across `D3:E17` (noting a self-referential circular formula error in `D18 = =SUM(D3:D19)` and `E18 = =SUM(E3:E19)`).

Crucially, **zero actual transaction approvals or supervisory actions can be attributed to `Party-19D1` (or any other manager) on the current record.** Unlike later weekly tabs in `EX_05_workbook.xlsx` (such as `08June2024`, which added `PA Actual` and `Actual` columns for FAs and SFAs, though still without manager approval fields), `11May2024` records only prospective scheduled shifts and commitment quotas. It does not prove that `Party-19D1` worked the shift, signed off on any deals, overrode pricing/terms, or exercised transaction-level authority. Accordingly, the actual May 11, 2024 supervisory approval count is **indeterminate (`null`)**, and counsel must not conflate the 7-unit commitment roll-up in `O3` with seven approved transactions.

The three background exhibits reinforce these limits without filling the evidentiary gap:

- `EX_07_document.docx` (Entity-03A3 2017 Sales Contract / monthly promotion rules) defines "Approved Signed Contracts" as contracts *"confirmed by Client Services as able to make their required pay-downs"* (`paragraph:4`), attributing pay-down confirmation to Client Services rather than a shift sales manager, while referencing management discretion only for selecting the `#1` campaign luxury watch (`paragraph:19`).
- `EX_02_workbook.xlsx` (`Funnel Economics` and `Ful. Strategy & Initiatives`) documents company-wide KPI targets (January actuals of 8,416 qualified leads, 13% lead-to-PA, 25.6% PA-to-signed, 52 Client Services headcount, and $12mm EBITDA goals) and productivity benchmarks, showing top-down performance modeling but no shift-level approvals.
- `EX_12_workbook.xlsx` (`Template (FA)` for `Party-BE61`) reflects structured daily-to-yearly quotas and commission formulas for an individual Funding Advisor, providing general performance-tracking context but no May 11, 2024 supervision data.

## Filing readiness

As of February 20, 2026, **you cannot finalize the meet-and-confer declaration on the present information.**

Under California Code of Civil Procedure section 2031.310(b)(2), a motion to compel further responses to document demands must be accompanied by a meet-and-confer declaration complying with Code of Civil Procedure section 2016.040. As of February 20, 2026, section 2016.040 imposes two distinct mandatory declaration duties:

1. **Discovery issues (`CCP § 2016.040(a)`):** Covering both disputed demands (`histories` and `approvals`), the declaration must state specific facts showing a reasonable and good faith attempt at an informal resolution of each issue presented by the motion (`must_show_attempt: true`). Counsel has confirmed unsuccessful good-faith telephone negotiations over both demands (`conferred: true`), so this substantive subject has been conferred upon, though the declaration must set out the concrete dates, participants, and positions rather than a conclusory summary.
2. **Informal discovery conference (`CCP § 2016.040(b)`):** Covering the motion as a whole (`motion`), the declaration must address whether the parties discussed an **informal discovery conference (IDC)**. Unlike subdivision (a), subdivision (b) addresses discussion of an IDC rather than requiring facts showing a reasonable and good faith attempt at informal resolution (`must_show_attempt: false`). Because counsel supplied no conference history beyond the unsuccessful telephone negotiations over the two demands, whether counsel actually discussed an IDC is **indeterminate (`null`)**.

Without confirming whether an IDC was discussed—and conferring on an IDC if it was not—counsel cannot truthfully execute a declaration compliant with section 2016.040(a)–(b).

### Concrete next steps

1. **Complete the meet-and-confer record before finalizing the declaration:** Confirm with counsel whether an informal discovery conference (IDC) was discussed during the telephone negotiations; if not, promptly confer with opposing counsel regarding an IDC and document the date, participants, and each side's position alongside the detailed factual chronology of the negotiations over `histories` and `approvals`.
2. **Obtain missing REM and redistribution records:** In addition to pressing `histories` for January 9–13, 2023 (including CRM/Salesforce audit logs, assignment/reassignment timestamps, REM 9AM/12PM/4PM bucket snapshots, and explanation of the blank entries for January 11–13, 2023), obtain complete REM performance reports bridging the temporal gap between January 2023 and May–June 2024 and clarify whether the 72-hour noncontact rule or 48-business-hour Redistribution Daily Strategy controlled in practice.
3. **Obtain primary May 11, 2024 shift and approval records:** Alongside `approvals`, request `Party-19D1`'s actual timekeeping/login records for May 11, 2024, actual FA/SFA shift output logs (comparable to the `Actual` columns tracked by June 8, 2024), CRM/Salesforce approval, override, and escalation logs, Client Services pay-down confirmation records (to distinguish Client Services approvals under `EX_07_document.docx` from sales-manager approvals), and shift-day communications (email, chat, or text) involving `Party-19D1` and the five scheduled SFAs.
