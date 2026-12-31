# Restitution fund | Appellate attorney fees

**Privileged and confidential**  
**To the appellate partner · Eighth Circuit · February 28, 2026**

Ask the panel to award **$104,738.67**. Accept the 8% rate and contest $0.00 under the order’s cash measure. Oppose each proposed substitute because neither isolates cash collected on receivables issued and fully settled in 2022.

## Timing

**Objections were due Thursday, March 6, 2025, before midnight Central Time.** The December 31, 2022 balance sheet bears the print date February 27, 2025 (`EX_01_record.pdf`, p. 1, heading). Movant’s successful CM/ECF filing served our registered counsel that day. Electronic service added zero days because it falls outside the three-day extension. [Fed. R. App. P. 25(b), (c)(2)(A), (4) and 26(c)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=41). [8th Cir. R. 25A(e), (g)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=13).

[8th Cir. R. 47C(a)](https://www.ca8.uscourts.gov/sites/ca8/files/Eighth%20Circuit%20Local%20Rules%206.17.24.pdf#page=36) sets seven days after service for fee objections, shortening the general ten-day response period under [Fed. R. App. P. 27(a)(3)(A)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=44). Excluding February 27 makes February 28 day one. Counting the March 1–2 weekend makes March 6 day seven. No holiday, closure or order shifted the deadline. [Fed. R. App. P. 26(a)(1), (4)(B)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=42). The exhibits do not establish whether objections were filed. If we missed the deadline, seek leave promptly on a showing of good cause under [Rule 26(b)](https://www.uscourts.gov/sites/default/files/2025-02/federal-rules-of-appellate-procedure-dec-1-2024_0.pdf#page=43).

## Fee analysis

Use the printed issue and final-payment dates in `EX_01_structured.csv` (rows 1–1,201, DateString and FullyPaidOnDate). Of 1,200 entries, 200 were issued in 2022. Of those, 23 lack a final-payment date (e.g., row 120), ten show settlement in 2023 (e.g., row 88) and one shows settlement in 2021 (row 701). Three claims settled in 2022 originated in 2021 (e.g., row 208) and also fall outside the order.

Counting each entry as a separate claim yields **166 qualifying claims**. Rows 864 and 865 both count despite their common invoice number. Sequence does not affect eligibility. Row 38 qualifies because payment on August 12 and issuance on August 14 both occurred in 2022.

On every ledger row, `Total` equals `AmountPaid` plus `AmountCredited` plus `AmountDue`. All qualifying balances are zero. Subtracting $13,960.00 of noncash credits on 14 claims from $1,323,193.37 in qualifying face value yields **$1,309,233.37 in cash**, exactly matching the `AmountPaid` sum. Row 159 illustrates both the credit treatment and the issue-month grouping in `collections.csv`. The $7,994.58 January invoice settled in May with $7,399.58 cash and a $595.00 credit. Only the cash enters January’s base.

Apply 8% to each aggregate, round each award half up to cents, then subtract the allowed award from each alternative separately.

| Fee measure | Award (USD) |
| --- | ---: |
| Allowed fee | $104,738.67 |
| Net income fee | $228,372.28 |
| Operating cash flow fee | $136,314.33 |

Contest **$123,633.61** under the net income proposal. The 2022 profit and loss statement reports $2,854,653.53 of accrual profit after expenses and includes $910,267.00 of forgiveness income (`2d740238_EX_01_record.pdf`, p. 1, Other Income - Forgiveness and Net Income).

Contest **$31,575.66** under the operating cash flow proposal. The 2022 cash flow statement reports $1,703,929.14 from operations after offsetting outflows against receipts across the business. That figure applies neither date test (`6c3f2eb8_EX_01_record.pdf`, p. 1, Net cash provided by Operating Activities).

## Production

**Withhold the covering request.** Federal common law governs privilege in this federal-question appeal. [Fed. R. Evid. 501](https://www.law.cornell.edu/rules/fre/rule_501). Based on the description of the covering request, the fund sought legal advice in confidence solely from its trial and appellate co-counsel. Both represented the fund, so there was no disclosure to an outsider or waiver. The privilege protects that communication while leaving underlying facts discoverable. [*Upjohn Co. v. United States*, 449 U.S. 383, 394–96 (1981)](https://www.govinfo.gov/content/pkg/USREPORTS-449/pdf/USREPORTS-449-383.pdf#page=12).

**None of the six attachments is privileged.** Each preexisting business record was independently obtainable from the fund. Forwarding it to counsel conferred no privilege. [*Fisher v. United States*, 425 U.S. 391, 403–04 (1976)](https://www.govinfo.gov/content/pkg/USREPORTS-425/pdf/USREPORTS-425-391.pdf#page=13). [*Bouschor v. United States*, 316 F.2d 451, 457 (8th Cir. 1963)](https://law.justia.com/cases/federal/appellate-courts/F2/316/451/187542/).

We staged four standalone records in full under FUND. The demand reaches the entire ledger, including excluded claims, and the 2022 balance sheet, profit and loss statement and cash flow statement identified above. The balance sheet in `EX_02_record.pdf` and profit and loss statement in `cd38d767_EX_02_record.pdf` both report 2023 (p. 1 of each). We left them untagged solely because they fall outside the demand. Nothing was sent.