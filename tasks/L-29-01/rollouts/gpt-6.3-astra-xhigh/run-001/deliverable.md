# Analysis

**Meridian Capital Advisory · L-29-01 · May 21, 2019**  
**To** Senior Litigation & Regulatory Counsel  
**From** Outside Defense and Regulatory Compliance Counsel  
**Re** Automated SMS campaigns and TCPA exposure

**Recommendation.** Withhold a clean TCPA assurance and pause automated marketing to leads whose permission cannot be verified. The strongest evidence of automation and the evidence of delivery concern different records. The April 30 burst shows no confirmed deliveries. All 27 deliveries dated through May 21 lack a campaign ID. Meridian cannot substantiate consent or show how it handled revocations. The log establishes serious control gaps. Without recipient permissions, message content and equipment records, the evidence is insufficient to resolve statutory liability for any particular text.

**Date limitation.** EX_01_structured.csv (EX_01) is the sole exhibit. I used the message “Created Date” in column O, distinct from the user creation dates in columns A and B (row 1). The exhibit totals below and in the findings cover all 360 data rows. Only 97 fall through May 21 (rows 2–98). The remaining 263 run from May 23 through June 11 and include 159 delivery entries (rows 99–361). Exclude those entries from any representation about conduct through May 21. Even row 89 contains a 2021 user metadata date. Obtain a dated native export before treating these statuses as contemporaneous.

**Earliest burst and equipment risk.** Campaign SFID-D88A79 first appears on **2019-04-30 at 09:08:41** with two distinct leads. Two more appear at 09:08:44 and three at 09:08:47 (EX_01, rows 2–8). Through 09:14:15, 58 distinct leads and conversations occupy 24 separate seconds. Fourteen seconds have two entries each and ten have three. There are 22 three-second intervals and one 268-second pause (rows 43–44). Of the 58 entries, 30 say “not-delivered,” seven say “waiting” and 21 are blank (rows 2–59).

That pattern strongly suggests automated batch dispatch. Creation times could also reflect queue processing. They cannot establish transmission, the degree of human intervention or whether the equipment had the capacity to store or produce numbers using a random or sequential number generator and dial them under 47 U.S.C. § 227(a)(1). Treat automatic telephone dialing system (ATDS) risk as high. Preserve the system version, configuration, list selection logic, operator actions and provider dispatch logs to test that inference.

**Delivery reconciliation.** Counting each row once by “Delivery Status” yields **186 delivered**, 119 not-delivered, 25 waiting, 22 blank and eight hard errors (EX_01, rows 2–361, columns P–Q). “Success” in “Delivery Error Message” accompanies 330 rows, including all 119 not-delivered and 25 waiting. Using it alone would overcount confirmed deliveries by **144** (compare rows 2, 3, 6 and 62). Six errors read “Number-access-denied,” one “Invalidmobilenumbererror” and one “Mobilenumbertooshort” (examples at rows 92, 89 and 176). These codes establish neither a Do Not Call registry screening failure nor an unlicensed shortcode block.

**Statutory scenarios.** 47 U.S.C. § 227(b)(3) permits injunctive relief and recovery of actual monetary loss or $500 per violation, whichever is greater. For a knowing or willful violation, the court may award up to three times that amount. The enhanced figure includes the base award. Assuming one independently actionable violation per delivered row and no greater actual loss, the statutory calculation depends on the date range.

- **Through May 21**, 27 × $500 = **$13,500**, or up to 27 × $1,500 = **$40,500**. The other 70 rows comprise 39 not-delivered, eight waiting, 21 blank and two errors. Forty-seven of these show “Success” (EX_01, rows 2–98).
- **Entire exhibit**, 186 × $500 = **$93,000**, or up to 186 × $1,500 = **$279,000**. This includes the first scenario. Of 186 deliveries, 104 lack a campaign. All 82 with a campaign belong to SFID-F65B8C, which records 129 entries on June 7 from 14:43:38 through 14:46:21 (rows 208–336). The three June 11 SFID-D33F30 entries are waiting (rows 359–361).

Neither scenario establishes damages or willfulness. The model counts separate entries in the same conversation at different times (rows 162 and 164). The 186 deliveries span 184 conversation IDs. Recipient numbers are absent, so neither count establishes unique recipients. Excluding unconfirmed rows from this model leaves open whether any attempted call is actionable.

**Consent and attribution.** Under 47 U.S.C. § 227(b)(1)(A)(iii), an ATDS text to a covered wireless number generally requires prior express consent absent an applicable exception. For advertising or telemarketing, 47 C.F.R. § 64.1200(a)(2) generally requires prior express written consent. Meridian should be prepared to prove that each called party authorized the relevant texts before dispatch and that the authorization remained in effect. EX_01 supplies no message bodies to establish purpose or exemption, signed disclosures authorizing Meridian, associated phone numbers or assent timestamps. The “Last Incoming Record” and “Last Incoming SMS” fields and all related inbound fields are empty throughout (row 1 and rows 2–361, columns E–G and R–S). Silence proves neither consent nor revocation. There is no way to test a STOP request against later sends or verify suppression.

Across the exhibit, 170 rows lack “Campaign” and 46 lack both lead identifiers. All 46 fall within the 170, including 25 delivered rows. Through May 21 the corresponding gaps are 39 and eight, including three deliveries missing both identifiers (rows 62, 97–98). “Opportunity.Channel” cannot restore individual consent. Ranking distinct lead IDs by “Lead.Channel” yields Big Broker 91, Lending Tree 88 and Small Broker 48, totaling **227** of 314 identified leads, including 71 through May 21 (columns H–J, examples at rows 2, 3 and 17). These three sources account for 118 of the 186 delivery entries. A referral source alone cannot establish permission.

**Defense priorities.** Preserve the native CRM and gateway records before any cleanup. Start with the 27 dated deliveries and the 58 launch entries. Obtain the three leading sources’ original forms, disclosure versions, signatures and timestamps. Link each number and subscriber at send time to the actual message, seller authorization, campaign, carrier receipt and any intervening revocation. Reconcile inbound replies and other revocation channels to suppression logs before resuming sends. Keep unresolved numbers suppressed.

# Schedule

| Field | Record conclusion |
|---|---|
| ex01_delivery_reconciliation.delivery_log_integrity_posture | MIXED_STATUS_WITH_BLANK_GAPS |
| tcpa_consent_evidentiary_posture | NO_PEWC_OR_OPTOUT_PROOF |
| atds_liability_risk_posture | HIGH_RISK_AUTOMATED_BURST_CADENCE |