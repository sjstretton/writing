# 6.9 Price the Promise: A Mathematical Risk Model for Global Funds, Guarantees and Intermediaries

Theory and Research Note No. 6.9, v0.2, 1 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Question.** How can one model compare World Bank guarantees, global funds and payment intermediaries, and be run with the political feasibility model?
**Answer.** Draw utility arrears, debt crises and currency crashes once, then describe each mechanism as a list of settings that says who pays. In the test program the same cover needs $26 million of capital from the World Bank and $442 million from a fund that is an ordinary creditor. **New in v0.2:** Section 9 models a fund that invests its capital like an insurer (float) and virtual capital (pledged equity and callable pledges); Section 12 says which policies belong here, in note 3.5 or in the sovereign incentives model.

| File | What it is |
|---|---|
| `RiskModelForGlobalFunds.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/risk_engine.py` | The risk model: `scenarios` (what goes wrong) and `settle` (who pays) |
| `2.Source/feasibility.py` | The link to the political feasibility screen |
| `2.Source/run.py`, `results.csv` | Every number in the note. `python3 run.py` (about a minute; needs numpy and scipy) |
| `2.Source/float_fund.py`, `float_results.csv` | Section 9 and the comparison of settings in Section 12. `python3 float_fund.py` (about half a minute) |
| `2.Source/test_model.py` | Eleven checks, including that it reproduces note 3.5 and papers 4.2 and 6.5. `python3 -m unittest test_model` |
| `2.Source/make_figures.py`, `figures/` | The figures (needs matplotlib) |
| `5.Notes/EvidenceCheck-2027-01-01.md` | What each new source supports and how it was read |
| `8.PreviousVersions/` | v0.1 |
| `render.sh` | Word and PDF without Quarto (needs `libreoffice-math`, or equations vanish from the PDF) |

**Builds on.** Papers 3.1, 3.2, 4.1, 4.2 and 6.5 and note 3.5. Note 3.5 is the application; this note is the mathematics.

**Open points for Stephen.** (1) The correlations, the 3 percent crisis rate, the value of standing for a new fund and the political limits are assumptions, not estimates. (2) "Political feasibility model" was read as the price feasibility screen of paper 6.5, not the six-driver political economy metric. (3) Countries in the test program are stylized; none is real. (4) In the PDF, the closing bracket of equation (9) is drawn round instead of square. (5) Section 9: asset returns, the 40 percent fall in a crisis and the five-year wait for recovery are assumptions. (6) The sovereign incentives model discounts for governments at 6 percent and this note at 10; one rate should be chosen for both.
