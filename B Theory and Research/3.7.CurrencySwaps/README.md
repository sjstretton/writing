# 3.7 Borrow the Market, Not the Currency: Currency Swaps for Clean Power

Theory and Research Note No. 3.7, v0.2, 1 January 2027. New research awaiting Stephen's review; not peer-reviewed; not on the site. Public sources only.

**Question.** How far can currency swaps let other developing countries use India's and China's solar and capital markets?
**Answer.** Use each kind of swap for its own job. A development bank raises rupees or renminbi, a South-South window at TCX swaps them for the life of the loan, and a capped, disclosed central bank line covers months. For 10 GW: about $1.5bn of first-loss capital and a $260m line.

| File | What it is |
|---|---|
| `CurrencySwaps.qmd` (master), `.bib`, `.docx`, `.pdf` | The note |
| `2.Source/build_fx.py`, `fx_annual.csv` | Annual exchange rates, 14 countries, 1999-2023 |
| `2.Source/swap_pool.py`, `results.csv` | The simulation; every simulated number (a few seconds; numpy) |
| `2.Source/funding_mix.py`, `mix_results.csv` | New in v0.2: lending in six currencies and mixes of them |
| `2.Source/make_figures.py`, `figures/` | The two figures (matplotlib) |
| `5.Notes/EvidenceCheck-2027-01-01.md` | What each source says and how it was read |
| `8.PreviousVersions/` | v0.1 |
| `render.sh` | Word and PDF without Quarto |

**Number.** 3.5 is on branch `claude/project-thread-jmsimk`. 3.6 is left free for the paper on central banks and the final debt, which note 3.5 announces.

**Open points for Stephen.** (1) "TXO fund" is TCX (confirmed). (2) "Access without issues" was read as: borrow from, buy from and invest in India's or China's market while a pool holds the currency risk. (3) Whether Indian rules let rupee bond proceeds be used abroad, and whether the 2015 RBI swap rule still stands, need a lawyer. (4) Stephen confirmed the 12 countries on 1 January 2027. (5) Pool losses here are about twice those in note 3.5, which assumed milder crashes; the two should be aligned when 3.5 is next revised. (6) Kenya's published saving of $215m is larger than a halved interest rate explains.
