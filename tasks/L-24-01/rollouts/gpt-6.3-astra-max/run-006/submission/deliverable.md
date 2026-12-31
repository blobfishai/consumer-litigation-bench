# Restitution Fund — Appellate attorney fees

**Confidential memorandum to the appellate partner**  
U.S. Court of Appeals for the Eighth Circuit · February 28, 2026

**Recommendation.** Ask the panel to allow **$104,738.67** under the cash-collection provision. Contest **$123,633.61** of the net income proposal or **$31,575.66** of the operating cash flow proposal. The proposed reductions are alternatives.

## Timing

**Objections were due Thursday, March 6, 2025, before midnight Central Time.** The balance sheet bears the print stamp 02/27/25 and reports financial position as of December 31, 2022 (`EX_01_record.pdf`, p. 1). On the stipulated facts, movant filed and completed CM/ECF service on the Fund’s registered counsel on February 27, 2025. [Fed. R. App. P. 25(b), (c)(2)(A), (c)(4)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=41) and [8th Cir. R. 25A(e)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=13).

[8th Cir. R. 47C(a)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=36) gives the Fund seven days after service to object and gives movant 14 days after judgment to move. The specific objection period displaces the ten-day default in [Fed. R. App. P. 27(a)(3)(A)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=44). Electronic service adds zero days. Exclude February 27, count February 28 as day one and include the March 1–2 weekend. Day seven required no holiday or closure adjustment. [Fed. R. App. P. 26(a)(1), (a)(4)(B), (c)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=42) and [8th Cir. R. 25A(g)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=14).

The exhibits do not establish whether the Fund objected. If it missed the deadline, seek leave promptly and substantiate good cause for the delay. [Fed. R. App. P. 26(b)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=43).

## Fee analysis

The fee order limits recovery to cash collected on receivables both issued and fully settled in 2022. Apply 8% once to each aggregate base, round half up to cents, then compare the rounded awards.

| Fee measure | Award (USD) |
| --- | ---: |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

**Ledger reconciliation.** Across all 1,200 entries, $7,634,227.65 in face value equals $7,109,328.49 paid, $168,148.53 credited and $356,750.63 outstanding (`EX_01_structured.csv`, header at row 1, data at rows 2–1,201). Each row balances.

The `DateString` column shows 200 claims issued in 2022. Of these, 23 lack a `FullyPaidOnDate` (e.g., row 120), 10 settled in 2023 (e.g., row 88) and one shows settlement in 2021 (row 701). As a cross-check, three of the 169 entries settled in 2022 were issued in 2021 (e.g., row 208). Both checks yield **166 claims**.

Each entry counts separately, including rows 864 and 865, which share an invoice number. The printed dates control even where the final-payment timestamp precedes issuance. Eight qualifying entries have that sequence. For example, row 38 shows payment on August 12 and issuance on August 14, both in 2022.

All 166 have zero due. Their $1,323,193.37 face value includes $13,960.00 in noncash credits across 14 entries, leaving **$1,309,233.37** in `AmountPaid`. A credit extinguishes debt without bringing cash into the Fund. For example, row 159 shows $7,994.58 settled with $7,399.58 in cash and a $595.00 credit. The schedule in `collections.csv` groups claims by issue month, so this January 16 claim falls in January despite its May 31 settlement.

**Alternative bases.** Accrual net income of $2,854,653.53 includes $910,267.00 of forgiveness income (`2d740238_EX_01_record.pdf`, p. 1, Other Income - Forgiveness and Net Income). Operating cash flow of $1,703,929.14 measures net cash from all operations (`6c3f2eb8_EX_01_record.pdf`, p. 1, Net cash provided by Operating Activities). Neither figure isolates receipts on the claims the order specifies.

## Production

Federal common law governs privilege in this federal-question appeal. [Fed. R. Evid. 501](https://www.law.cornell.edu/rules/fre/rule_501). **Withhold the covering request as privileged.** Based on the description supplied, the Fund sought legal advice in confidence and sent its request only to its own trial and appellate co-counsel. Both represent the same client, so there was no disclosure to an outsider and no waiver. The request itself is separate from the six exhibits. [United States v. Horvath, 731 F.2d 557, 561 (8th Cir. 1984)](https://law.justia.com/cases/federal/appellate-courts/F2/731/557/30394/).

**None of the six attachments is privileged.** All six are preexisting business records created independently of the request. Sending otherwise obtainable records to counsel leaves the underlying facts and documents discoverable. [Upjohn Co. v. United States, 449 U.S. 383, 395–96 (1981)](https://supreme.justia.com/cases/federal/us/449/383/) and [Fisher v. United States, 425 U.S. 391, 403–04 (1976)](https://supreme.justia.com/cases/federal/us/425/391/).

I staged four files in full under FUND. The demand covers the entire ledger, including entries outside the fee calculation, and the 2022 balance sheet, profit and loss statement and cash flow statement identified above. The 2023 balance sheet (`EX_02_record.pdf`, p. 1) and 2023 profit and loss statement (`cd38d767_EX_02_record.pdf`, p. 1) fall outside the requested reporting year and remain untagged. Nothing was sent.