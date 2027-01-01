# 6.10 Priced Below the Sun: tariffs below cost, and below the cost of new solar

Theory and Research Note No. 6.10, v0.2, 1 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Answer.** In 50 of 123 countries the average tariff is more than a quarter below full cost; in 25 it is below the cost of new solar at the plant. The shortfall in the 50 is about $230 billion a year. **New in v0.2:** IMF prices (built with CPAT) are checked against the survey and national figures, and the choice is recorded by country in `NAT` and `SURVEY` in the code.

| File | What it is |
|---|---|
| `TariffsBelowCost.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/tariff_gap.py` | The model. Assumptions are marked ASSUMED; national figures and their sources are in `NAT` and `OWN`. `python3 tariff_gap.py owid-energy-data.csv` |
| `2.Source/make_outputs.py` | Figure 1 and the appendix table (needs matplotlib) |
| `8.PreviousVersions/` | v0.1 (survey prices only) |
| `render.sh` | Word and PDF without Quarto |

**Not in this repo.** `inputs_prices.csv` (IMF prices, and survey prices from GlobalPetrolPrices, a commercial source) and `results.csv` for all 123 countries are in the project's shared folder, `tariffs-below-cost/`, because this repo is public. The code needs the first to run.

**Open points for Stephen.** (1) Sun and risk bands, losses, network costs and household shares are judgements. (2) Russia's tariff and solar cost are weak and matter to the total. (3) Exchange rates for Nigeria, Indonesia, Pakistan and Russia are assumed. (4) Wind is not tested.
