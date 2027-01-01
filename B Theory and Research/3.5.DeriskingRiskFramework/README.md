# 3.5 Lend the Standing, Not the Money: A Risk Framework for World Bank Derisking

Theory and Research Note No. 3.5, v0.6, 1 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Question.** How should the World Bank measure the risk of guaranteeing payments for clean power through an international intermediary modeled on SECI?
**Answer.** Count the risks jointly, value the lending relationship that gets guarantors repaid, name who holds the currency, and judge the program on capital and additional tonnes and not on expected loss alone. **New in v0.6 (Section 9):** by default the climate fund is treated as the World Bank, because the host's indemnity is owed to the Bank and the fund stands behind it; how virtual capital can grow behind the Bank without adding to its risk or using its capital, and the conditions. **Section 9 also covers** a climate insurer. Guarantee the power contract first; then a fund can own many solar plants and count them as its buffer; virtual capital; what the 2024 Trust plan needs at scale. The mathematics is in note 6.9. **Section 8:** how a lower cost of capital maps to power and carbon prices, what refinancing on a guaranteed contract returns to stage-one equity, whether that speeds building, and what it means for global incentives. **Section 7:** two-stage finance, securitization of future cash flows and the Climate Investment Trust (first proposed as the Climate Incentives Trust), from papers 3.2 and 4.2, in the same model. **Egypt (Section 14):** start with one year of cover, link the contract to inflation, and cover only plants that would not otherwise be built.

| File | What it is |
|---|---|
| `DeriskingRiskFramework.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/model.py`, `results.csv` | The simulation; prints and saves every number used. `python3 model.py` (about 20 seconds; needs numpy) |
| `2.Source/egypt.py`, `egypt_results.csv`, `egypt_figure.py` | The Egypt run (5 GW), its numbers and its figure |
| `2.Source/mechanisms.py`, `mechanisms_results.csv` | Section 7 and its Egypt case |
| `2.Source/equity.py`, `equity_results.csv` | Section 8 and its figure |
| `2.Source/scale.py`, `scale_results.csv` | Section 9: scales note 6.9's results to the Trust plan; fixed against floating debt |
| `2.Source/make_figures.py`, `figures/` | The first three figures (needs matplotlib) |
| `5.Notes/EvidenceCheck-2027-01-01.md` | What each new source says and how it was read |
| `8.PreviousVersions/` | v0.1 to v0.5 |
| `render.sh` | Word and PDF without Quarto |

**Open points for Stephen.** (1) The request's word "enisiokns" was read as "emissions". (2) The correlations, the 3 percent crisis rate and the currency crash process are assumptions. (3) Equation in text, not as a formula, because the PDF route here drops Word equations. (4) Egypt: the 5 GW size, the arrears rate and the correlations are assumptions; how much of Egypt's swap lines is drawn is unknown. (5) Section 7: the share of years with no refinancing market rests on an assumed global stop one year in 20. (6) Section 8: buyers' yields, lenders' cover, overruns and the three-year cycle are assumptions. (7) Section 9: results come from note 6.9 v0.4 and rest on a 10 percent return on solar under construction and on how costly a wait to sell is; the scaling assumes the same country mix at any size. The Bank's \$50 billion of loans to the ten countries is assumed too. (8) For the incentives model, not this note: sharing the Trust's profits among countries, shrinking rewards for late joiners, notional capitalized value, sustainability-linked lending, use-it-or-lose-it funds, rainforest rewards, release of accounts after 2050.
