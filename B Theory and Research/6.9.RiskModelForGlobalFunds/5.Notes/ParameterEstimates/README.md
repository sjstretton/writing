# Parameter estimates for note 6.9

Estimates from public data for the assumed numbers in the risk model of note 6.9. Made in a separate thread; it changes none of the model's files. `RiskParameterEstimates.qmd` is the master; `sh render.sh` makes the Word and PDF.

| File in `2.Source/` | What it does |
|---|---|
| `crises.csv` | Currency crash years and debt crisis start:end years, 120 countries, to 2017 (Laeven and Valencia, Table 1). Checked by totals: 72 debt crises plus 3 in omitted countries = their 75 |
| `gems.json` | Development banks' yearly defaults and active borrowers (GEMs, October 2025) |
| `fx.txt`, `cpi.txt` | World Bank yearly exchange rates and inflation, 2014 to 2025 |
| `estimate.py` -> `estimates.json` | Crisis rates and correlations, with 90% ranges (`python3 estimate.py 400`) |
| `standing.py`, `crash_depth.py` | World Bank record against other creditors; depth and length of crashes |
| `rerun.py`, `breakeven.py` -> `rerun.json` | Note 6.9 with the new numbers. Argument: the folder holding `risk_engine.py` and `float_fund.py` |

Needs numpy and scipy. Events after 2017 and their sources are at the top of `estimate.py`. Sources were read as extracted text.
