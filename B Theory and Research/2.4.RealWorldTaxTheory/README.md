# 2.4 Real World Tax Theory

**Status:** Theory and Research Note No. 2.4, v0.1 (10 December 2026). This folder also holds the whole paper (notes 2.4, 2.5 and 2.6 edited into one text, v0.2, 69 pages), a six-page summary of it, and a 59-slide deck that follows the whole paper and shows its results. New research awaiting Stephen's review; not on the website; not peer-reviewed. Joins `C Finance and Policy/2.OtherTaxAndFiscalPolicy/` once reviewed.

**Question.** What does tax theory, read against history and politics, say a good tax system looks like, and how do we get there?

**Answer.** Tax rent heavily and price harm at its damage, on bases that cannot leave (land at origin; consumption and profit at destination), and keep the system simple and progressive. The obstacles are avoidance, since capital was freed to move, and a transition whose losers are concentrated. Fix them with a simplified system (land and property taxes, a consumption-based cash-flow tax on profit, taxes on harm), introduced with no concentrated losers, good communication, and international norms that reward a race to the top.

## Files

| File | What |
|---|---|
| `RealWorldTaxTheory.qmd` | Master (v0.1) |
| `RealWorldTaxTheory.bib` | References, merged by `2.Source/merge_bib.py` from the six evidence bibliographies in `5.Notes/` and the bibliographies of papers 2.1 and 2.2; each entry keeps its verification note |
| `RealWorldTaxTheory.docx`, `.pdf` | Rendered in the house format (the PDF made from the Word file with LibreOffice, as Quarto is not installed in the cloud session) |
| `RealWorldTaxTheoryParts1to3.qmd` | **The whole paper, master (v0.2):** notes 2.4, 2.5 and 2.6 edited into one continuous text of about 24,000 words. One executive summary, one introduction, three sections (what to tax, who can collect it, how to get there), one set of conclusions and limits, one reference list, two annexes. Edited by hand from v0.2 on: a change to a note is not carried over |
| `RealWorldTaxTheoryParts1to3.pdf`, `.docx` | The whole paper, 69 pages. The PDF is typeset by Quarto and Typst in the house working-paper format, with a contents page, section openings, a key-points box at the head of each section and 10 figures |
| `RealWorldTaxTheoryParts1to3.bib` | Its references (266 entries, merged from the three notes) |
| `1.Presentation/Summary-RealWorldTaxTheory.qmd`, `.bib`, `.pdf`, `.docx` | **The summary (v0.1):** six pages, about 1,600 words and seven figures, with key messages, four headline numbers and a table of what each step rests on. Every number is taken from the whole paper |
| `2.Source/make_figures_whole.py`, `2.Source/figures/whole/`, `1.Presentation/figures/summary/`, `1.Presentation/figures/deck/` | All figures of the whole paper, the summary and the deck, drawn in one style (house fonts and colors). The summary's set is written beside it, some figures less tall. The deck's set of five is drawn in the shape of a slide, with larger type |
| `2.Source/keypoints.lua` | Filter used by both: key-points boxes, numbered message cards and headline numbers, with a plain form for Word |
| `8.PreviousVersions/RealWorldTaxTheoryParts1to3-v0.1.*`, `Parts1to3-v0.1-build/` | v0.1 of the whole paper (a mechanical join of the three notes, 62 pages) and the scripts that built it |
| `1.Presentation/slides.json`, `Slides-RealWorldTaxTheory.pptx`, `.pdf` | The 59-slide deck (v0.3, 11 December 2026), built by `2.Source/build_deck.py` (the house `make_deck.py` theme plus section, cards, two-column, formula and native-chart slides). v0.3 follows the whole paper: three steps and a conclusions section, the paper's section names, five of its figures (elasticity map, timeline of rules, reform funnel, outcomes by family, durable share by design feature), a slide of four headline numbers, a slide on how each family of taxes dies, and slides on the one design, the state of the evidence and next steps. v0.2 (51 slides) and v0.1 (26 slides) are in `8.PreviousVersions/` |
| `2.Source/us_top_rates.csv` | US top personal and corporate rates 1940–2025, checked year by year against IRS SOI and Tax Policy Center tables |
| `2.Source/make_figures.py`, `2.Source/figures/` | Figures 1 and 2 of note 2.4 |
| `5.Notes/EvidenceCheck-2026-12-10-*.md`, `.bib` | Six research passes: optimal tax (A1), Kalecki and the post-war US (A2), land and rent (B), Pigou, carbon and liability law (C), political economy and international (D), tax structure and outcomes (F). Items marked UNVERIFIED there are not relied on, or are flagged |

## Render

From this folder (as for note 3.4): pandoc with `H Writing Instructions/Scripts/Website/quarto-xref.lua`, the shimmed house filter `working-paper.lua`, `--citeproc --csl="../../E Website/chicago-author-date.csl"` and the house `reference.docx`; then `soffice --headless --convert-to pdf RealWorldTaxTheory.docx`. Deck: `python3 2.Source/build_deck.py 1.Presentation/slides.json 1.Presentation/Slides-RealWorldTaxTheory.pptx`, then `soffice --headless --convert-to pdf` on the `.pptx` (with the export option `UseLosslessCompression`, so that the figures stay sharp). The deck's figures come from `make_figures_whole.py` (below).

Whole paper and summary: Quarto in the house format. Copy `H Writing Instructions/Writing Standards/templates/_extensions/working-paper` into `_extensions/` beside the master, then `quarto render RealWorldTaxTheoryParts1to3.qmd --to working-paper-typst` and `--to working-paper-docx` (the same for `1.Presentation/Summary-RealWorldTaxTheory.qmd`). The house script `render_pdfs.py` also works but writes an anonymous PDF while `ANONYMOUS = True`. Figures first, if a number changes: `python3 2.Source/make_figures_whole.py`. Quarto installs in a cloud session with `pip install quarto-cli`.

## Open items for Stephen

- The whole paper is now one edited text (v0.2), and notes 2.4, 2.5 and 2.6 remain as they were. The two will drift apart unless one is retired: decide whether the notes or the whole paper is the version to keep, and its number, series line and file name (`RealWorldTaxTheoryParts1to3` is kept from v0.1).
- The summary is named `Summary-RealWorldTaxTheory` and not `Brief-RealWorldTaxTheory`, because the website scripts would take a file of that name for the policy brief of note 2.4 and make it that note's page. Rename it if that is wanted.
- Layout choices made in the two masters and not in the house format: section openings, the contents page, key-points boxes and message cards (`2.Source/keypoints.lua` and a short Typst block at the top of each master). The summary uses second-level headings and floating figures so that it fits six pages.
- House format, for a later fix: a table longer than a page runs off the page in the PDF, because Quarto wraps each table in a figure that does not break. The whole paper corrects this for itself (first Typst block of its master); the same rule belongs in `typst-template.typ` if other papers have long tables.
- In the Word files the equations are Word equations. They show in Word; LibreOffice leaves them blank when it converts to PDF, which is one reason the PDFs are now typeset directly.
- The deck runs to 59 slides (house norm: about ten; the length is at Stephen's request): slides 1 to 4 are the overview, 5 to 27 what to tax, 28 to 45 who can collect it, 46 to 55 how to get there (the catalogue's first-pass results), 56 to 58 the conclusions and 59 the closing slide. Earlier versions are in `8.PreviousVersions/`. A ten-slide cut can be made from it.
- The deck shows the catalogue's percentages as first-pass results, with the caveat on the divider (slide 46), in the source lines and in the speaker notes. They should not be quoted as findings until the catalogue is rebuilt from systematic lists and coded twice.
- The deck was checked as a PDF made by LibreOffice, not in PowerPoint. Its five new figures are pictures (the older charts are native and can be edited in PowerPoint); to change one, edit `2.Source/make_figures_whole.py` and rebuild.
- The closing slide follows the third step: it no longer recommends swaps and visible dividends without qualification, because the first pass of the catalogue found that they did not protect reforms on their own.
- "A 1978 OECD decision on capital and labour" was not found: the OECD capital code dates from 1961 and was extended to short-term flows in 1989; labour mobility was never in it. The note uses the 1979 UK, 1988 EC and 1989 OECD steps, and notes what happened in 1978 (floating rates legalized; reservations under the code peaked).
- Table 2 (economic and avoidance elasticities by base) is a qualitative ranking.
- Not yet verified at first hand (see `5.Notes/`): exact Economic Journal page numbers for Kalecki (1937), the Crossrail business rate supplement total, the OECD average corporate rate in the 1980s, and the latest status of the New York superfund appeal.
- The planning task file (`0A …/5-TaskContextAndProjectPlans.md`) was not updated, to avoid a planning push without the Google Sheet consistency check.
