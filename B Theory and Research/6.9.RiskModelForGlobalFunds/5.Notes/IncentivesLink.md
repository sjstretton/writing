# Link to the incentives model: who sends what

`2.Source/incentives_link.py` works from this side. The incentives model's `risk_link.py` (private repo) works from the other, and has built points 1 to 5 below.

**This model writes `to_incentives.csv`.** One row for each starting point (nothing backs the buyer; host guarantees already) and each way of holding capital. Columns: saving in points and in $ million per GW, extra host payment per GW, host's worst-year payment per GW, cost of cover per GW. Below the table: yearly loss per $ of guarantee capacity or loan at standing 0, 0.5 and 1, and the chance that a debt crisis starts.

**This model reads one row per country:** `iso, gw, net_gain, gdp, base_chance, unrecovered, turnover`. That is: gigawatts covered if the government acts; its yearly net gain without cover, % of GDP; GDP, $ million; chance that it acts without cover; share of power cost not recovered; yearly chance of losing office. The real file covers 75 countries and draws on licensed CPAT results. Keep it out of this repo; run `python3 incentives_link.py <file>`, which saves totals only, in `link_results.csv`. `from_incentives_example.csv` is invented and only shows the layout. Where `country_gaps.csv` has a country's gap on its own costs (note 6.10), it replaces `unrecovered`, which compares IMF prices with full cost.

**What the incentives model needed**
1. Read the cost of cover, the host's payment and the loss rates from the file in place of its fixed values, and let the user pick who holds the capital.
2. Write the country file above. Keep it private if its inputs are licensed.
3. Supply its estimated weight on net gain, for `UNIT` here. Done: 0.52% of GDP, from its comprehensive version, which also makes `base_chance`. Its simple version gives 0.56% (0.35 to 1.29). Change `UNIT` if the file is made with another version.
4. Charge the host's extra payments for arrears against the country's gain. They are larger than the cost of cover.
5. Add the chance of a debt crisis to the discount on future rewards.
6. Decide whether a policy loan or a retired coal plant leads to reform that lasts. This model gives only the loss, the capital and the replacement cost.
