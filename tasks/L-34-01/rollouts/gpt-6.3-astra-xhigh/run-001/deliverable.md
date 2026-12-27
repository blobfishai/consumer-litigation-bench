# Analysis

**Meridian Capital Advisory | L-34-01 | 14 February 2025**  
**To Senior Litigation & Regulatory Counsel**  
**From Outside Defense and Regulatory Counsel**  
**Re Affiliate attribution and allocation of third-party fault**

**Recommendation.** Oppose any percentage allocation of fault to a named affiliate on these six exhibits. Preserve the transfer records for transaction-specific investigation. EX_03 correlates tracking identifiers with credit-repair transfers and, in some instances, a recorded signature. The record lacks a reliable link from a particular publisher and consumer communication to the signed transaction and resulting injury. The evidence supports transfer-level correlation only. The missing attribution evidence leaves both third-party fault and any defense based on an independent intervening act unresolved.

## What the transfer ledger establishes

EX_03 distinguishes Lead ID, Cake ID, Lead Source, qualification and signature (row 1). Column totals for rows 2–361 show 360 transfers. There are 360 distinct lead IDs, 359 populated and distinct CAKE IDs, 119 signed flags, 241 unsigned flags and 241 populated source entries spanning 22 labels. Qualification is recorded as Qualified on 177 rows, Not Qualified on 64 and blank on 119. A populated source is a generous proxy for possible attribution. Labels include organic traffic, and even a named source needs authentication.

Only rows 2–18 supply observed pairings. All 17 have CAKE IDs. The six signed rows (2, 6, 8, 9, 13 and 18) lack source, channel and qualification. All 11 unsigned rows have a source. Ten are qualified, with row 11 expressly marked Not Qualified. For example, row 3 links Party-14A2 to CAKE 7543E2C1 and an unsigned transfer. Row 18 links CAKE 1EE88AAC to a signature but supplies no source. Equal column totals cannot establish who occupies the same rows.

Using only column totals for rows 19–361 and treating all 343 pairings there as unknown yields three sharp bounds.

- **At least 118 signed transfers have CAKE IDs.** Only one of 360 rows lacks a CAKE ID. Assigning that gap to a signed row gives 119 + 359 − 360 = 118.
- **At most 113 transfers are both signed and sourced.** The observed overlap is zero. Of the remaining rows, 113 are signed and 230 have sources. All 113 signatures could fit among those 230. They could equally fit in the 113 remaining source blanks. The ceiling is 100 × 113 / 360 = **31.388889% of all transfers**. This is neither an observed signing rate nor a fault percentage.
- **At least 63 unsigned, qualified transfers have CAKE IDs.** The remaining counts are 230 unsigned, 167 qualified and 342 with IDs. Of the 167 qualified rows, at most 113 can be signed and one additional row can lack a CAKE ID. That leaves 53, plus the ten observed. Placing the missing ID on an unsigned qualified row attains this bound when all remaining signed rows are qualified. Each bound is evaluated separately.

## Chronology and corroboration

EX_03 contains 119 dated conversions but only 101 distinct timestamps, an excess of 18. Timestamp reuse alone cannot establish duplicate consumers. On each of the six observed signed rows the conversion timestamp equals the transfer timestamp and precedes origination. Row 18 supplies both the latest such conversion (2022-11-26) and the earliest signed origination (2025-01-24). The 790 calendar days between those dates are the shortest interval on any of the six signed rows. Row 2 lists an origination of 2025-02-17, beyond the review date. We counted the field as recorded without treating it as proof of a future event.

EX_07, July Tracker C2:C119, places the latest PA at 2024-07-13 16:31:18 (C117), 195 calendar days before that earliest signed origination. This measures separation between datasets. None of the 17 observed Lead IDs matches an Opportunity ID in the April through July trackers (columns J, K, J and F respectively). The common SFID prefix cannot bridge those distinct fields. July shows 118 Yes entries for Sign, 103 for LPOA and 98 for PMV. H117 records a signature while K117 anticipates LPOA follow-up. Blank milestones cannot establish failure. EX_02 tracks internal stages (SFA Name, F2:R2), and all eight score cells show errors, including the self-referential C6 on SFA Name and Rep-3603. Neither workbook equates a funding signature with a credit-repair conversion.

## Routing and performance

EX_01 ¶¶14–22, 25–30 and 33–48 describe ReDistro or OTT at several stages and place handoff to client services at Mini VC passage. EX_06 ¶¶17–20 supply the specific Offer Sent to Sign rule. If the original call ends without a signed funding estimate agreement, the advisor must hard-schedule follow-up within 72 hours. Failure to schedule triggers immediate OTT under ¶19. **After 72 hours, an unsigned file without a hard appointment requires immediate reassignment to another advisor.** Continuing OTT alone cannot satisfy ¶20.

At the earlier PA-to-offer stage, EX_06 ¶¶12–16 allow 48 hours for a signature or hard follow-up. If neither occurs, the file goes to OTT. If a follow-up leaves the file unsigned, the advisor must redistribute it. The general policy for specified active files older than 48 business hours (two business days) makes them eligible for redistribution unless the file contains both a sufficient note and a hard follow-up schedule (¶30). A note alone does not permit retention. These are internal instructions. They establish neither actual compliance on any transfer nor authority over an outside publisher.

EX_04 p. 1 preserves underlying terms except as expressly changed and gives the addendum priority on conflict. Same-day submission depends on timely client documents and availability. Each bank controls when funds arrive. Submission alone does not discharge all service duties. The three-times-fee credit-line increase condition makes only that service free if unmet. It provides no package-wide refund. The standalone Builder projection of $50,000–$100,000 within six months assumes coaching participation and extensive use of approved funding.

The Complete package costs $2,080 − $295 = $1,785 and the Builder package costs $4,575 − $595 = $3,980. Adding Builder therefore costs $2,195. Standalone Builder at $2,495 exceeds that increment by **$300**. The redacted test addendum has damaged signature text and an incomplete “8 business” phrase. It cannot establish a precise processing deadline or any particular transferee’s assent, payment or damages.

## FTC Act § 5 and litigation position

Under 15 U.S.C. § 45(a), assess whether the overall impression of a representation, omission or practice in commerce would likely mislead a reasonable consumer on a material point. Speed, expected funding and fee relief could affect purchase decisions. The “Same Day Funding” headline warrants scrutiny even with the bank-timing qualification. The packet does not establish which version a consumer saw, the prominence of qualifications or who made the pitch. Any unfairness theory also requires substantial actual or likely injury that consumers could not reasonably avoid and that countervailing benefits to consumers or competition do not outweigh (§ 45(n)).

Section 5 supplies no formula for apportioning fault by referral volume. Investigate whether Meridian made, supplied or directed a misleading claim itself. For agency, identify the particular speaker, the scope of authority Meridian conferred or held out to consumers, and any right to control the challenged conduct. For ratification, look for adoption with knowledge of the material facts. The internal rules prescribe supervision of advisors. No exhibit ties a publisher to those instructions or shows shared control over the transaction. A conversion entry alone establishes neither knowing adoption of a pitch nor a break in the causal chain.

The 17 observed rows have no demonstrated sampling basis. Under Fed. R. Evid. 702, challenge any extrapolation from the arithmetic bounds to fault unless the proponent establishes sufficient facts and a reliable method applied to link exposure, speaker and outcome. For Fed. R. Civ. P. 23(b)(3), these records cannot establish by common proof which representations consumers received or whether exposure and injury can be resolved across the proposed population.

Seek native CAKE event logs and publisher mappings, a verified Lead ID-to-Opportunity ID crosswalk, timestamp definitions and edit histories. Obtain executed affiliate terms, creative approvals, actual ads and calls, complaints and responses, then reconcile signed agreements with bank, fee and refund records by transaction. Until then, reserve judgment on liability and the amount of any loss.

# Schedule

| Field | Record conclusion |
|---|---|
| unsigned_offer_hard_appointment_offer_stage_deadline_rule | MANDATORY_REASSIGNMENT |
| supported_scope_of_affiliate_attribution | TRANSFER_LEVEL_CORRELATION |