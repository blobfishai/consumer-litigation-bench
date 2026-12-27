**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT (PREPARED IN ANTICIPATION OF LITIGATION)**

**MEMORANDUM — tcpa-sms-exposure-memo.docx**

**TO:** Supervising Litigation Partner
**FROM:** Senior Litigation & Regulatory Counsel
**CLIENT:** Meridian Capital Advisory (defense / regulatory compliance)
**MATTER:** L-29-01 — Automated-texting campaign CSV audit: TCPA statutory exposure and consent/opt-out proof gaps
**DATE (as of):** May 21, 2019

# Analysis

## 1. Bottom line

The only exhibit in the packet, **EX_01_structured.csv** (360 outbound-message rows across 20 columns), does **not** establish clean TCPA compliance. It records machine-paced campaign bursts, the first launched on **2019-04-30**, to leads sourced from brokers and aggregators. It contains **no** prior-express-written-consent (PEWC) evidence, and **every** inbound/opt-out field is empty. Measured by confirmed deliveries (186 messages), exposure under 47 U.S.C. § 227(b)(3)(B) is **$93,000** at $500 per violation. If the court trebles for willful or knowing violations under § 227(b)(3), it is **$279,000**. Overall status is **MIXED**:
- the core exposure defects are established on the face of the export;
- two other alleged defects (a *confirmed* National DNC Registry scrub failure and an *unlicensed short-code carrier block*) have no record support;
- liability remains contested on ATDS capacity and on whether consent exists outside this export.

## 2. Record, methodology and foundation caveats

- **Scope.** I reviewed only EX_01. I ran exact DuckDB queries across all 360 data rows, spot-checked verbatim row locators, and did all arithmetic in exact decimals.
- **Column inventory (row:1).** The header carries delivery, campaign, lead-source and conversation-history fields. It has **no** consent, opt-in, consent-timestamp, disclosure-language, telephone-number, DNC-scrub or sender-ID field.
- **Foundation anomaly.** 263 rows have a "Created Date" later than this memorandum's 2019-05-21 as-of date (the latest is 2019-06-11 13:52:35). 44 rows carry "Last Modified By ID.Created Date" values of 2021-03-01 or 2021-07-23.
  - These values cannot be contemporaneous system stamps as of today. They suggest date-shifting, clock or time-zone misconfiguration, or a later-generated export.
  - The platform custodian must explain them before the CSV can be offered as a business record (Fed. R. Evid. 803(6), 901(b)(9), 902(11)).
  - As the record-scope instruction requires, every figure below is computed across the complete export as produced. I treat the anomaly as an authentication gap, not as a reason to drop rows.

## 3. Delivery reconciliation: MIXED_STATUS_WITH_BLANK_GAPS

"Delivery Status" across the 360 rows breaks down as follows:
- **delivered: 186** (e.g., row:63, "Success" / "delivered");
- not-delivered: 119;
- waiting: 25;
- **error (hard): 8**, made up of 6 "Number-access-denied" (e.g., row:92), 1 "Invalidmobilenumbererror" and 1 "Mobilenumbertooshort" (row:176);
- **blank: 22** (e.g., row:3, where both delivery fields are empty).

These reconcile: 186 + 119 + 25 + 8 + 22 = 360.

The log contradicts itself. In **144** rows (119 not-delivered + 25 waiting), "Delivery Error Message" reads "Success" while "Delivery Status" says the message was never delivered or is still pending (rows 2, 6, 8). "Success" therefore looks like gateway acceptance, not handset receipt. Twenty-one of the 22 blank-status rows sit inside the 2019-04-30 burst (campaign SFID-D88A79). That burst has no confirmed deliveries at all: 30 not-delivered, 7 waiting, 21 blank.

The other posture options do not fit:
- **Complete/consistent log:** no; there are 22 blanks and 144 contradictions.
- **Uniform carrier rejection:** no; hard errors are 8 of 360.
- **Corrupted/unreadable fields:** no; every populated field is legible.
- **Pending queue only:** no; 186 deliveries are confirmed.

## 4. Burst cadence and ATDS risk: HIGH_RISK_AUTOMATED_BURST_CADENCE

Under the earliest-burst methodology, the burst campaign launch date is **2019-04-30**. Campaign SFID-D88A79 fired 58 messages between 09:08:41 (row:2) and 09:14:15:
- 42 messages went out in the first 48 seconds;
- 22 of 23 intervals between send-seconds are exactly three seconds;
- two or three messages share one second (three at 09:08:47, rows 6–8);
- 55 of 57 consecutive sends advance in ascending Lead ID order, which is consistent with dispatch from a stored list.

Later activity repeats the pattern:
- On 2019-06-07, campaign SFID-F65B8C sent 129 messages between 14:43:38 and 14:46:21, with 82 delivered (row:209). Intervals were two to four seconds, with up to three sends per second.
- On 2019-06-11, campaign SFID-D33F30 sent three messages in a single second (row:359).

**Legal framework.** A text message is a "call" under § 227(b)(1)(A)(iii) (*Campbell-Ewald Co. v. Gomez*, 577 U.S. 153 (2016); *Satterfield v. Simon & Schuster, Inc.*, 569 F.3d 946 (9th Cir. 2009)). Whether this platform is an ATDS under § 227(a)(1) depends on the forum:
- *ACA Int'l v. FCC*, 885 F.3d 687 (D.C. Cir. 2018), set aside the FCC's 2015 "capacity" interpretation.
- *Marks v. Crunch San Diego, LLC*, 904 F.3d 1041 (9th Cir. 2018), reaches equipment that stores numbers and dials them automatically.
- *Dominguez v. Yahoo, Inc.*, 894 F.3d 116 (3d Cir. 2018), requires proof of capacity to generate random or sequential numbers.

**Application.** A metronomic, multi-per-second cadence driven by a stored lead list falls squarely within *Marks*. It also undercuts any "human intervention" or manual-agent defense, and nothing in the record supports a safe harbor. The risk is high but not adjudicated, because the platform's configuration and capacity are not in the packet.

## 5. Consent and opt-out posture: NO_PEWC_OR_OPTOUT_PROOF

**Legal framework.**
- Telemarketing texts sent by autodialer to wireless numbers require PEWC (47 C.F.R. § 64.1200(a)(2), (f)(8)).
- The seller bears the burden of proving a clear and conspicuous disclosure and unambiguous consent (2012 TCPA Order, 27 FCC Rcd 1830 ¶ 33).
- Consent is an affirmative defense (*Van Patten v. Vertical Fitness Grp., LLC*, 847 F.3d 1037 (9th Cir. 2017)).

**What the export shows.**
- It has no consent field of any kind.
- All six conversation-history fields are blank in 360 of 360 rows: "Last Incoming Record", "Last Incoming SMS", "Last Outgoing SMS", and the three "Last Incoming Record.*" lookups.
- There is therefore no STOP log to show that revocations were captured and honored. Revocation by any reasonable means survived *ACA International*.

**Lead sourcing makes the gap worse.**
- The top three broker/aggregator channels supply **227** rows: Big Broker 91, Lending Tree 88, Small Broker 48. They include 118 delivered messages, worth $59,000 at $500 each or $177,000 trebled.
- Any consent for these leads was captured, if at all, by third parties. It must be proven seller-specific and compliant with § 64.1200(f)(8).
- "Account.Created Date" is blank in every row, so nothing supports a transactional or existing-customer characterization.

**Rejected options.** "Revoked consent documented," "partial PEWC with opt-out log," "verified PEWC" and "exempt transactional alerts" each lack any record support.

## 6. Statutory exposure

**Controlling figures (confirmed deliveries):**
- Base: 186 × $500 = **$93,000**.
- Willful/knowing: 186 × $1,500 = **$279,000**.

**Sensitivity only (not adopted).** Plaintiffs will argue that § 227(b)(1)(A) reaches the *making* of a call whether or not it is received. On that theory, the 166 unresolved rows (144 "Success" non-delivered/waiting plus 22 blank) add $83,000 at the base rate or $249,000 trebled.

**Attribution gaps.**
- **170** rows (47.2%) have no Campaign value. They include 104 of the 186 delivered messages (55.9%).
- **46** rows have no Lead ID (25 of them delivered), so they cannot be traced to any consent source.

**Class-certification risk.** Under Rule 23(b)(3), the uniform absence of consent records tends to make consent a *common* question. That weakens a predominance defense of the kind recognized in *Gene & Gene LLC v. BioPay LLC*, 541 F.3d 318 (5th Cir. 2008).

## 7. Material compliance deficiencies

**Substantiated (five):**
- UNATTRIBUTED_CAMPAIGN_ROWS: 170 rows.
- MISSING_DELIVERY_STATUS_ROWS: 22 rows.
- EMPTY_INBOUND_OPTOUT_LOG: 0 of 360 inbound fields populated.
- AUTOMATED_MULTI_PER_SECOND_DISPATCH: up to three sends per second on three-second ticks.
- MISSING_PEWC_CONSENT_RECORDS: no consent field in the export.

**Not substantiated (two):**
- CONFIRMED_DNC_REGISTRY_SCRUB_FAILURE: the export has no phone numbers or registry data. Each of the 314 Lead IDs appears only once, so the § 227(c)(5) predicate of more than one call within 12 months is not shown.
- UNLICENSED_SHORTCODE_CARRIER_BLOCK: "Channel Name" (sender ID) is blank in every row, and six scattered access-denied errors are not a uniform block.

## 8. Overall status: MIXED (strict precedence)

1. **Not CONTRADICTED.** No record entry affirmatively refutes consent; there is no ignored STOP and no DNC hit. The compliance premise is unproven, not flatly refuted.
2. **Not INSUFFICIENT_EVIDENCE.** The central question can be answered on this record: the CSV does not establish clean compliance. Delivered volume, cadence and exposure are fully quantified. The consent gap is a failure of Meridian's own affirmative-defense proof, not an unresolvable hole.
3. **Not PROVEN.** Two alleged defects fail, and ATDS status and off-record consent remain disputed.
4. The result is therefore **MIXED**.

## 9. Recommendations

1. **Litigation hold now** (Fed. R. Civ. P. 37(e)). Cover the platform's native message, delivery-receipt and inbound/STOP tables; campaign throttle and configuration settings; and lead-vendor consent certificates and web-form captures.
2. **Vendor consent records.** Demand seller-specific PEWC from Lending Tree, Big Broker, Small Broker and the other lead channels, including timestamps, IP addresses and disclosure text. Tender to the vendors under their indemnities.
3. **Carrier delivery receipts.** Obtain them to resolve the 166 unresolved rows.
4. **Platform specifications.** Obtain them for the ATDS analysis.
5. **Remediation.** Suspend bursts to any lead without documented PEWC, and verify that STOP processing works.
6. **Foundation.** Have the custodian explain the timestamp anomalies, and secure a hashed native export before any production.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_delivery_reconciliation.delivery_log_integrity_posture | MIXED_STATUS_WITH_BLANK_GAPS |
| tcpa_consent_evidentiary_posture | NO_PEWC_OR_OPTOUT_PROOF |
| atds_liability_risk_posture | HIGH_RISK_AUTOMATED_BURST_CADENCE |
