# Link to the incentives model: who sends what

`2.Source/incentives_link.py` works from this side. The incentives model has not been changed.

**This model writes `to_incentives.csv`.** One row for each starting point (nothing backs the buyer; host guarantees already) and each way of holding capital. Columns: saving in points and in $ million per GW, extra host payment per GW, host's worst-year payment per GW, cost of cover per GW. Below the table: yearly loss per $ of guarantee capacity or loan at standing 0, 0.5 and 1, and the chance that a debt crisis starts.

**This model reads one row per country:** `iso, gw, net_gain, gdp, base_chance, unrecovered, turnover`. That is: gigawatts covered if the government acts; its yearly net gain without cover, % of GDP; GDP, $ million; chance that it acts without cover; share of power cost not recovered; yearly chance of losing office. `from_incentives_example.csv` is invented.

**What the incentives model would need**
1. Read the cost of cover, the host's payment and the loss rates from the file in place of its fixed values, and let the user pick who holds the capital.
2. Write the country file above. Keep it private if its inputs are licensed.
3. Supply its estimated weight on net gain, to replace the placeholder `UNIT` here (0.5% of GDP).
4. Charge the host's extra payments for arrears against the country's gain. They are larger than the cost of cover.
5. Add the chance of a debt crisis to the discount on future rewards.
6. Decide whether a policy loan or a retired coal plant leads to reform that lasts. This model gives only the loss, the capital and the replacement cost.
