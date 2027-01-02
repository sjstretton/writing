# 6.9 Price the Promise: A Mathematical Risk Model for Global Funds, Guarantees and Intermediaries

Theory and Research Note No. 6.9, v0.8, 2 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Question.** How can one model compare World Bank guarantees, global funds and payment intermediaries, and be run with the political feasibility model?
**Answer.** Draw utility arrears, debt crises and currency crashes once, then describe each mechanism as a list of settings that says who pays. **New in v0.8:** cheap World Bank credit parked as collateral (Section 11.6), from note 3.6: payment accounts, separate or shared, alone or in front of a guarantee, and market loans with an account behind them. No earlier result changed. **New in v0.7:** the stand-in inputs are replaced. Governments' response to a gain is the incentives model's estimate (0.52% of GDP, tested from 0.35 to 1.29). The link runs on that model's 75 countries. Tariff gaps are by country where note 6.10 has them. **New in v0.6:** the main parameters are estimates from public records, not assumptions, and the World Bank's own loss record replaces the pooled one. Every number in the note was rerun. Section 16 compares the old and new numbers. **New in v0.5:** Section 11 tests carelessness caused by guarantees, and adds policy lending, reinsurance, contracts for difference, wind, grids, storage and coal retirement; Section 13 links the model to the incentives model. Section 10 is rerun with $166bn of World Bank loans, and hosts may now pay late outside a debt crisis. **New in v0.4:** the fund has World Bank standing by default, because the host's indemnity is owed to the Bank, which issues the guarantee; the fund absorbs the losses. It then needs $26 million of capital for 10 gigawatts, against $442 million for a fund on its own (now a test). Section 10 shows how far virtual capital can scale before it adds risk to the Bank or uses its capital, and under what conditions. **New in v0.3:** the central case of Section 9 is a fund of many solar plants under construction with guaranteed contracts, as Stephen asked; plants without a guaranteed contract are the test. **New in v0.2:** Section 9 models a fund that invests its capital like an insurer (float) and virtual capital (pledged equity and callable pledges); Section 15 says which policies belong here, in note 3.5 or in the sovereign incentives model.

| File | What it is |
|---|---|
| `RiskModelForGlobalFunds.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/risk_engine.py` | The risk model: `scenarios` (what goes wrong) and `settle` (who pays) |
| `2.Source/feasibility.py` | The link to the political feasibility screen |
| `2.Source/run.py`, `results.csv` | Every number in the note. `python3 run.py` (about a minute; needs numpy and scipy) |
| `2.Source/float_fund.py`, `float_results.csv` | Section 9 and the comparison of settings in Section 15. `python3 float_fund.py` (about half a minute) |
| `2.Source/scale.py`, `scale_results.csv` | Section 10: scaling and the World Bank's own loans. `python3 scale.py` (about half a minute) |
| `2.Source/extensions.py`, `extensions_results.csv` | Section 11. `python3 extensions.py` (under a minute) |
| `2.Source/accounts.py`, `accounts_results.csv` | Section 11.6. `python3 accounts.py` (about a minute) |
| `2.Source/country_gaps.py`, `country_gaps.csv`, `country_results.csv` | Section 12.1: tariff gaps by country, from note 6.10 |
| `2.Source/incentives_link.py`, `to_incentives.csv`, `link_results.csv` | Section 13; the file layout is in `5.Notes/IncentivesLink.md`. `link_results.csv` holds totals over 75 countries. **The country file is not here:** it draws on licensed CPAT results and must not be added to this public repo |
| `2.Source/from_incentives_example.csv` | Ten invented countries, only so that the code can be run without the private file. Not used in the note |
| `2.Source/parameters.py`, `parameter_results.csv` | Section 16: the main results under other parameters, including those used up to v0.5. `python3 parameters.py` (about two minutes) |
| `5.Notes/ParameterEstimates/` | Supplement with the estimates and their sources. Its `rerun.py` was written for the v0.5 code; `parameters.py` replaces it |
| `2.Source/test_model.py` | Twenty-four checks, including that it reproduces notes 3.5 and 3.6 and papers 4.2 and 6.5. `python3 -m unittest test_model` |
| `2.Source/make_figures.py`, `figures/` | The figures (needs matplotlib) |
| `5.Notes/EvidenceCheck-2027-01-01.md` | What each new source supports and how it was read |
| `8.PreviousVersions/` | v0.1 to v0.7 |
| `render.sh` | Word and PDF without Quarto (needs `libreoffice-math`, or equations vanish from the PDF) |

**Builds on.** Papers 3.1, 3.2, 4.1, 4.2 and 6.5 and note 3.5. Note 3.5 is the application; this note is the mathematics.

**Open points for Stephen.** (1) The link between arrears and debt crises, the 8 percent return on solar, how often refinancing markets shut, and the political limits are judgments or assumptions. The rest are estimates (Section 16). (2) "Political feasibility model" was read as the price feasibility screen of paper 6.5, not the six-driver political economy metric. (3) Countries in the test program are stylized; none is real. (4) In the PDF, the closing bracket of equation (9) is drawn round instead of square. (5) Section 9: the 10 percent return, the cost of a shut refinancing market, the spread of construction costs and the five-year wait for recovery are assumptions; the result depends most on the first two. (6) Political turnover is 5 percent a year here, meaning changes that end the lending relationship; the test at 16 percent, every change of leader, is in Section 5. (7) Section 10: the relationship value, its link to the saving, and $50 billion of Bank loans to the ten countries are assumptions.
