# 3.6 Make the Account Pay the Loss: World Bank credits as invested collateral

Theory and Research Note No. 3.6, v0.1, 2 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Question.** When is it better to invest a cheap World Bank credit and pledge it as collateral than to spend it?
**Answer.** When lenders credit the account against their losses. If it only pays down their claim, parking and spending save the same. Recent deals in Rwanda and Kenya are the examples; solar payment accounts are the application.

| File | What it is |
|---|---|
| `IDACollateral.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/collateral.py`, `results.csv` | Every number. `python3 collateral.py` (about 20 seconds; numpy, scipy). Part C imports `risk_engine.py` from note 6.9, so rerun it if 6.9 changes |
| `2.Source/test_collateral.py` | Eight checks, including both propositions' limits and agreement with note 6.9. `python3 -m unittest test_collateral` |
| `2.Source/make_figures.py`, `figures/` | The figures (matplotlib) |
| `5.Notes/EvidenceCheck-2027-01-02.md` | What each source supports and how it was read |
| `render.sh` | Word and PDF without Quarto |

**Open points for Stephen.** (1) Kenya's account terms, loan length and rate are not public; the result turns on how the account pays. (2) That IBRD money, not IDA money, funds Kenya's large account is inferred from matching amounts. (3) The 12.5 percent yield on Rwanda's account is assumed. (4) That a guarantee uses a quarter of its value in IDA allocation comes from one secondary source.
