# Sales supervision discovery | February 20, 2026

We represent the plaintiff in California Superior Court. The parties dispute how much control management exercised over individual sales files. We're preparing a motion to compel further responses to two document demands, one for file-level redistribution histories for the REM reporting week (`histories`), the other for supervisory approvals during the May 11, 2024 sales shift (`approvals`). Counsel confirms unsuccessful good-faith telephone negotiations over both demands and supplies no other conference history.

As of 2026-02-20, what specific facts support each demand, what management conduct can we attribute to anyone on the shift, and can I finalize the meet-and-confer declaration? Review all six exhibits. Reconcile the figures, flag any gaps in the reporting week and tell me what to obtain next. Limit the procedural analysis to the statewide good cause showing and declaration requirements. Use only redacted identifiers.

## Submission

Call `submit_final` once with `verdict`, `deliverable_markdown` and `artifacts`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

### Verdict

- `after_pitch_hours` and `noncontact_hours` give the PA-to-offer intervals in whole hours for scheduling a hard follow-up after a pitch and for redistribution on failure to reach the client, respectively.
- `blank_activity_dates` is an array of unique REM reporting dates with all three redistribution measures blank, as YYYY-MM-DD strings. Use an empty array if there are none.
- `manager_ids` is an array of unique redacted manager IDs with scheduled hours for the specified shift. `aggregate_sfa_commitments` is the shift's total SFA commitment in units. `approval_count` is the number of transactions management actually approved on that shift. For this count, report the true underlying value, or null if indeterminate from the record. Use exact numbers throughout, with zero tolerance.
- `good_cause_authority` and `declaration_authority` give the respective pinpoints within the statute governing this motion. For each statutory pinpoint, give the California Code of Civil Procedure section number and parenthesized subdivision(s) as a string.
- `declaration_subjects` is an array with one object per mandatory subject under the statute defining the declaration's contents. Group demands governed by the same duty. Each object needs these fields.
  - `authority` gives the controlling pinpoint in that contents provision.
  - `subject` names the object of discussion using the statutory noun phrase or its standard acronym. Use `issues` for the discovery disputes.
  - `scope` is an array of the applicable demand keys for issue-specific coverage, or `["motion"]` for coverage of the motion as a whole.
  - `must_show_attempt` is a boolean indicating whether the statute requires facts showing a qualifying effort was made on that subject.
  - `conferred` records whether counsel actually discussed that subject. Use a boolean and report the true underlying value, or null if indeterminate from the record.
- `can_finalize_declaration` is a boolean indicating whether we can finalize the declaration on the present information.
- `brief_exhibits` is the memo's exhibit index. List all six files once each in an array of objects with `file` (exact filename) and `role`. The roles for Good cause are `policy` for the interval source and `activity` for the REM figures. The roles for Control evidence are `shift` for scheduled staffing and `context` for background material. Keep the index in the verdict.
- `citations` is an array of record pinpoints as specified below.

### Record pinpoints

Open each cited file using a read tool. Each citation needs a distinct `claim_key`, exact `file`, `locator` and contiguous verbatim `quote` of at least five words or numeric components (punctuation separates components). Use `paragraph:N` for a document paragraph and `sheet:Name!A1` or `sheet:Name!A1:B2` for a workbook cell or rectangle of at most 25 cells. Substitute the actual sheet name and coordinates. Read ranges across each row in order, separating nonempty values with spaces and omitting coordinates. Keep punctuation intact. Any additional citations follow the same rules.

Supply `follow_up` and `noncontact` for the respective policy phrases including the trigger and hours, `activity` for the redistribution block including all three metric labels and their daily entries in one range, and `staffing` for a scheduled manager ID with both shift times in one range.

### Activity schedule and partner memo

In `artifacts`, supply the bare filename activity.csv mapped to UTF-8 CSV text. Use the header `date,attempts,pitches,signings` with one row per REM reporting date (YYYY-MM-DD), redistribution counts only, no totals. Preserve missing observations as empty cells and recorded zeros as 0. Row and array order are immaterial.

In `deliverable_markdown`, write a partner memo of at least 120 words under the headings **Good cause**, **Control evidence** and **Filing readiness**. Address both demands, evidentiary limits, the governing duties and concrete next steps. In Good cause include a two-column Markdown table with outer pipes on each line, rows labeled `Follow-up` and `Noncontact` and the respective hours in the second column, in digits or words. In Control evidence identify the scheduled managers by ID. The system renders memorandum.docx.
