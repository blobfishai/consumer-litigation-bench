# Forum Assessment — $10,000

**To the litigation partner · Training provider defense · February 20, 2026**

Four customers can pursue their full demands in separate Maine District Court small claims actions. Those demands total **$29,558.45**. Only **2023-01-23** would have to give up principal to use small claims.

The District Court can award money and order refunds. Maine raised the ceiling from $6,000 to $10,000 effective January 1, 2026, so the higher limit applies to these February filings. [14 M.R.S. § 7481](https://legislature.maine.gov/statutes/14/title14sec7481.html) and [P.L. 2025, ch. 261, §§ 1–2](https://legislature.maine.gov/ros/LawsOfMaine/breeze/Law/getDocById/?docId=119730).

Maine allows debt or damage up to $10,000 “exclusive of interest and costs.” That exclusion applies to interest before as well as after judgment. Each customer seeks 6% simple interest on the paid invoice, so only the invoice, including design, counts. **2023-01-09** qualifies because just $9,007.28 of its $10,089.63 demand counts. [14 M.R.S. § 7482](https://legislature.maine.gov/statutes/14/title14sec7482.html) and [§ 1602-B(1)–(2)](https://legislature.maine.gov/statutes/14/title14sec1602-B.html).

| Maine order | Invoice counted | Interest sought | Full demand | Fits in full? |
| --- | ---: | ---: | ---: | :---: |
| 2023-01-09 | $9,007.28 | $1,082.35 | $10,089.63 | Yes |
| 2023-01-23 | $13,087.52 | $1,572.65 | $14,660.17 | No |
| 2023-01-24 | $7,372.08 | $885.86 | $8,257.94 | Yes |
| 2023-02-22 | $8,918.16 | $1,071.65 | $9,989.81 | Yes |
| 2023-10-05 | $1,090.08 | $130.99 | $1,221.07 | Yes |

**One order spans two UTC dates.** Converting the audit timestamps to Maine time puts both db41acd85741d9ea (2,203.9 seconds) and c3361a9c881ac0cd (942.98 seconds) on 2023-01-23. The second timestamp falls at 20:01:05 EST, already January 24 UTC. Similarly, 2ff0587363034ee7 falls on 2023-01-24 at 20:15:46 EST despite its January 25 UTC date (each audit, line 13).

The 2023-01-23 customer seeks one refund for 3,146.88 seconds and one design fee. Splitting the sessions cannot preserve the excess. Reducing the claim to fit would sacrifice **$3,087.52** in principal. A judgment on the reduced claim bars suit for the balance, so preserving the full demand requires an ordinary civil action. [14 M.R.S. § 7485](https://legislature.maine.gov/statutes/14/title14sec7485.html).

**Calculation.** The six sessions total **9,243.78 seconds**. Under the client’s terms, each Maine date represents a different customer. I priced each order at $4.00 per second, including fractions, plus one $500 design fee. Simple interest equals the rounded invoice × 6% × 731/365, counting February 20, 2024 through February 19, 2026, including leap day. I rounded the invoice and then the interest half up to cents, with no other rounding. The five demands total **$44,218.62**, comprising $39,475.12 in invoices and $4,743.50 in interest (orders.csv). This assessment leaves the merits of cancellation and entitlement to interest open.

# Training Evidence — 6d9e2cb0653bdeac

**The provider can say its written materials ask trainees how to handle a hesitant caller.** In *Topics for Rebuttal Sessions*, the MINI VC exercise says the client will answer “with obvious hesitation” and asks how the trainee would respond. The prompt gives no model answer or session reference (6d9e2cb0653bdeac, ¶¶ 2, 4). Related passages script uncertainty about proceeding or waiting (¶¶ 22–23, 45–51). The other documents cover verification scheduling (1650a7afdd767938, ¶¶ 3, 7–13) and sending agreements (5c8346a29a7bf17b, ¶¶ 5, 10–18).

**We cannot yet substantiate a recorded demonstration.** The court may consider relevant, nonprivileged documents. [M.R.S.C.P. 6(b)](https://courts.maine.gov/rules/text/mrscp%202024-11-01.pdf#page=7). Each audit lists audio and video streams and reports that the original remains in a private vault. None provides playable content, dialogue or a link to the exercise (all six audits, lines 7–13).

**Collection priority.** All six audits are queued for native review. Preserve all six originals now. Start collection with the native MP4s for 2023-01-09 (89fdda00bb2333f1) and 2023-02-22 (7fa05794d77165ff), the two largest demands that fit in full. Then collect 2023-01-24 (2ff0587363034ee7) and 2023-10-05 (ad65197a4d16bb63). Obtain both 2023-01-23 files together for the largest overall claim. Document custody and match each original to its audit by timestamp, size and duration. Before repeating the provider’s statement, watch and listen for both the hesitant answer and a modeled response. Log their timecodes and preserve the surrounding exchange.