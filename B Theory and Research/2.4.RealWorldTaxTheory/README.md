# 2.4 Real World Tax Theory

**Status:** Theory and Research Note No. 2.4, v0.1 (10 December 2026), with a 51-slide deck that covers all three parts of the series (notes 2.4, 2.5 and 2.6). New research awaiting Stephen's review; not on the website; not peer-reviewed. Joins `C Finance and Policy/2.OtherTaxAndFiscalPolicy/` once reviewed.

**Question.** What does tax theory, read against history and politics, say a good tax system looks like, and how do we get there?

**Answer.** Tax rent heavily and price harm at its damage, on bases that cannot leave (land at origin; consumption and profit at destination), and keep the system simple and progressive. The obstacles are avoidance, since capital was freed to move, and a transition whose losers are concentrated. Fix them with a simplified system (land and property taxes, a consumption-based cash-flow tax on profit, taxes on harm), introduced with no concentrated losers, good communication, and international norms that reward a race to the top.

## Files

| File | What |
|---|---|
| `RealWorldTaxTheory.qmd` | Master (v0.1) |
| `RealWorldTaxTheory.bib` | References, merged by `2.Source/merge_bib.py` from the six evidence bibliographies in `5.Notes/` and the bibliographies of papers 2.1 and 2.2; each entry keeps its verification note |
| `RealWorldTaxTheory.docx`, `.pdf` | Rendered in the house format (the PDF made from the Word file with LibreOffice, as Quarto is not installed in the cloud session) |
| `1.Presentation/slides.json`, `Slides-RealWorldTaxTheory.pptx`, `.pdf` | The 51-slide deck (v0.2, 10 December 2026: Part 1 as before, 17 new slides on Part 2 and 8 on Part 3, a three-part overview, dividers and a revised closing slide), built by `2.Source/build_deck.py` (the house `make_deck.py` theme plus section, cards, two-column, formula and native-chart slides) |
| `2.Source/us_top_rates.csv` | US top personal and corporate rates 1940–2025, checked year by year against IRS SOI and Tax Policy Center tables |
| `2.Source/make_figures.py`, `2.Source/figures/` | Figures 1 and 2 of the note |
| `5.Notes/EvidenceCheck-2026-12-10-*.md`, `.bib` | Six research passes: optimal tax (A1), Kalecki and the post-war US (A2), land and rent (B), Pigou, carbon and liability law (C), political economy and international (D), tax structure and outcomes (F). Items marked UNVERIFIED there are not relied on, or are flagged |

## Render

From this folder (as for note 3.4): pandoc with `H Writing Instructions/Scripts/Website/quarto-xref.lua`, the shimmed house filter `working-paper.lua`, `--citeproc --csl="../../E Website/chicago-author-date.csl"` and the house `reference.docx`; then `soffice --headless --convert-to pdf RealWorldTaxTheory.docx`. Deck: `python3 2.Source/build_deck.py 1.Presentation/slides.json 1.Presentation/Slides-RealWorldTaxTheory.pptx`.

## Open items for Stephen

- The deck runs to 51 slides at Stephen's request (house norm: about ten): slides 1 to 25 are Part 1, 26 to 42 Part 2 (the basis of tax, unilateral cooperation, the European Union, the climate parallel), 43 to 50 Part 3 (the transition), 51 the closing slide. The first version (26 slides, Part 1 only) is in `8.PreviousVersions/`. A ten-slide cut can be made from it.
- The closing slide now follows Part 3: it no longer recommends swaps and visible dividends without qualification, because the first pass of the catalogue found that they did not protect reforms on their own.
- "A 1978 OECD decision on capital and labour" was not found: the OECD capital code dates from 1961 and was extended to short-term flows in 1989; labour mobility was never in it. The note uses the 1979 UK, 1988 EC and 1989 OECD steps, and notes what happened in 1978 (floating rates legalized; reservations under the code peaked).
- Table 2 (economic and avoidance elasticities by base) is a qualitative ranking.
- Not yet verified at first hand (see `5.Notes/`): exact Economic Journal page numbers for Kalecki (1937), the Crossrail business rate supplement total, the OECD average corporate rate in the 1980s, and the latest status of the New York superfund appeal.
- The planning task file (`0A …/5-TaskContextAndProjectPlans.md`) was not updated, to avoid a planning push without the Google Sheet consistency check.
