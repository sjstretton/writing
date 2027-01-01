# 6.10 Priced Below the Sun: tariffs below cost, and below the cost of new solar

Theory and Research Note No. 6.10, v0.1, 1 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Answer.** In 34 of 89 countries the average tariff is more than a quarter below full cost; in 19 it is below the cost of new solar at the plant. The shortfall is about $200 billion a year.

| File | What it is |
|---|---|
| `TariffsBelowCost.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/tariff_gap.py` | The model. Assumptions are marked ASSUMED; national figures and their sources are in `NAT` and `OWN`. `python3 tariff_gap.py owid-energy-data.csv` |
| `2.Source/make_outputs.py` | Figure 1 and the appendix table (needs matplotlib) |
| `render.sh` | Word and PDF without Quarto |

**Not in this repo.** `inputs_prices.csv` (survey prices from GlobalPetrolPrices, a commercial source) and `results.csv` for all 89 countries are in the project's shared folder, `tariffs-below-cost/`, because this repo is public. The code needs the first to run.

**Open points for Stephen.** (1) Sun and risk bands, losses, network costs and household shares are judgements; his CPAT data could replace the prices and several of these. (2) Iran's tariff (0.3 cents) is assumed. (3) Exchange rates for Nigeria, Indonesia and Pakistan are assumed. (4) Wind is not tested.
