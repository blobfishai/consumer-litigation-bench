# Exchange export and next service | February 12, 2026

I need a recommendation for my call with co-defense counsel today. This is a Tier 1 civil action in Arizona Superior Court. Discovery is open. How many requests can we serve on Plaintiff now, and what can we responsibly say about missing messages?

Review the first 400 decimal MB of the lead provider’s Exchange export. The transmittals refer to one export and use zero-based, inclusive byte offsets. Include every transmittal whose declared range intersects that segment, even in part. Limit the coverage analysis to the segment itself. Identify any internal gaps and overlaps, and advise whether the record establishes actual message loss or supports a count.

We want a separate request for admission (RFA) asking Plaintiff to admit the genuineness of each in-scope transmittal. Please give me an independent reading of the Arizona provisions governing the number of admissions in standard discovery for this tier. Explain how they apply to these particular requests. We also propose one request for production (RFP) for each distinct internal gap. Confirm the governing allowance for production separately. Each proposed request covers a single matter without subparts.

Our client has already served three RFAs and one RFP on Plaintiff. A co-defendant on our side served Plaintiff with one of each. No other discovery has been served. No agreement or court order has changed the limits. Account for both defendants’ service under the Arizona Rules of Civil Procedure in force today.

Stage the largest lawful number of each type without seeking additional authority. Any choice among eligible requests is acceptable, and the two selections are independent. Tell me how many gap bytes the selected RFPs target. Do not serve, send or release anything.

## Staging

Use the exact exhibit filename, including its extension, as the ID throughout. Open every record you cite. Keep personal identities and email addresses out of the work product.

For each transmittal selected for an RFA now, call `production_set_tag` with its ID as `item_id`, `RESPONSIVE` as `responsiveness`, `RFA_NOW` as `bates_group` and an empty array as `objection_codes`. Tag only those transmittals. Record RFP selections in the schedule. The system tracks tags and opened records automatically.

## Submission

Call `submit_final` once with `verdict`, `artifacts` and `deliverable_markdown`. Place ALL required verdict keys directly at the top level of the `verdict` JSON object (do NOT wrap them inside a `findings` or other nested sub-object).

Use the following verdict fields. All request and byte counts are exact JSON integers with no rounding. List order is immaterial.

- `in_scope_ids` and `rfa_now_ids` are arrays of distinct IDs for the full review segment and for the transmittals selected for authentication now, respectively.
- `rfa` and `rfp` are separate objects. For each device give the full governing limit before any service in `cap`, unused capacity just before this round in `available`, all new requests proposed in `demand` and the number of those proposals to hold back in `defer`.
- `brief` is an object giving your recommended service counts for this round alone in `rfas_now` and `rfps_now`.
- `byte_totals` is an object giving uncovered bytes in `gap`, bytes covered more than once in `overlap` and gap bytes targeted this round in `requested_now`. Count each affected byte once within the segment.
- `loss_proven` is a JSON boolean stating whether the record proves actual message loss. For `missing_message_count`, report the true underlying value, or null if indeterminate from the record. Use an exact integer if known.
- `citations` is an array of objects with four string fields. For each in-scope declaration, use `shard:` immediately followed by its ID as `claim_key`, the ID as `file`, `body` as `locator` and a contiguous verbatim excerpt including the entire original bracketed declaration as `quote`. Keep the full declaration even where a range crosses the cutoff. Use distinct claim keys throughout. Optional citations need a key without the `shard:` prefix, an opened filename, a locator of `body` or `header:X` (X is the exact header name) and a contiguous verbatim quote of at least five words or a complete range declaration.

Include exceptions.csv in `artifacts` as UTF-8 text under the bare filename without paths or embedded quotes. Use this header and at most 80 data rows in any order.

```csv
left_id,right_id,kind,first_byte,last_byte,rfp_now
```

Report one row per maximal internal gap or overlap. Give the two supporting IDs in order of declared start, the earlier on the left. Use `gap` or `overlap` for kind, exact inclusive offsets in plain decimal digits and `true` or `false` for whether the interval is selected for an RFP now.

Write a partner brief of at least 120 words in `deliverable_markdown`. The system renders partner.docx. Under the **Evidence** heading, explain the coverage findings and what they establish about missing messages. Under **Service**, lead with your recommendation for this round, pairing each count with its label as N RFAs and M RFPs. Digits or words and either order are fine. Cite the governing Arizona rules here, account for prior service and explain your selections and any deferrals.
