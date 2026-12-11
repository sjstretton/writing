# 2.6 Why Good Taxes Fail, and How Some Succeed

**Status:** Theory and Research Note No. 2.6, v0.1 (10 December 2026): a research program on tax transitions and a first catalogue of cases. Part 3 of *Real World Tax Theory* (note 2.4). New research awaiting Stephen's review; not on the website; not peer-reviewed. Part 2, on the basis of tax, is note 2.5. Slides for this note are in the deck of note 2.4 (slides 46 to 55 of v0.3).

**Question.** Why do good taxes fail politically, and what did the ones that lasted do differently?

**Answer so far.** First pass only, on 584 cases coded once (210 from the UK, 76 other countries). About half of the reforms that governments tried did not last. What separates the ones that lasted is visibility (66 percent durable where the cost was withheld or embedded, 28 percent where it came as a bill or at the pump), administrative readiness (55 against 12 percent) and cross-party process (82 percent, against 40 for a manifesto promise). Swaps and dividends did no better than pure additions, and households with a visible loss stopped more reforms than organized industries did. These are patterns to test, and the note says so: half the cases are unchecked and all were coded with the outcome in view.

## Files

| File | What |
|---|---|
| `TaxTransitions.qmd` | Master of the note (v0.1, about 9,000 words, 22 pages): the question, the outcome funnel, sixteen hypotheses and seven added by the first pass, the three-tier design, sixteen matched pairs, twelve UK case studies, first patterns, work packages. The blocks between `BEGIN GENERATED` and `END GENERATED` are written by the build script |
| `TaxTransitions.docx`, `.pdf` | The note in the house format |
| `CaseCatalogue.qmd`, `.docx`, `.pdf` | The catalogue as a document: every case, what happened and why. Generated: do not edit |
| `CaseCatalogue.xlsx` | The catalogue as a spreadsheet with filters: every coded field and the sources for each case |
| `TaxTransitions.bib` | References cited in the note |
| `2.Source/cases/*.jsonl` | **The master of the catalogue**: one file per research pass, one case per line. Edit these, then rebuild |
| `2.Source/build_catalogue.py` | Builds the CSV, the spreadsheet, the catalogue document, Figure 1, the statistics and the generated blocks of the note |
| `2.Source/CaseCatalogue.csv`, `catalogue_stats.md`, `figures/` | Built outputs: the dataset, the numbers quoted in the note, Figure 1 |
| `5.Notes/CodingBrief.md` | The brief given to each research pass: fields, outcome codes, hypothesis codes, rules |
| `5.Notes/agents/*-notes.md`, `*.bib` | Each pass's notes (matched pairs, surprises, best sources, gaps) and bibliography. Eight passes: UK and international, for each of the four families. The notes hold more than the note uses, including candidate pairs and corrections to the usual accounts |
| `2.Source/overrides.json` | Editorial changes applied at build time: ten cases dropped because two passes coded the same reform, one field corrected |
| `5.Notes/Framework.bib` | The framework literature cited in the text |

## Build and render

From this folder:

```bash
python3 2.Source/build_catalogue.py
```

```bash
python3 ../2.4.RealWorldTaxTheory/2.Source/merge_bib.py TaxTransitions.qmd TaxTransitions.bib 5.Notes/Framework.bib 5.Notes/agents/*.bib ../2.4.RealWorldTaxTheory/RealWorldTaxTheory.bib
```

Then render both `.qmd` files. With Quarto, use the house script (`H Writing Instructions/Scripts/Website/render_pdfs.py <file>.qmd --docx`). Without it, as for note 2.4: pandoc with `H Writing Instructions/Scripts/Website/quarto-xref.lua` (for the table, figure and section references), the shimmed house filter `working-paper.lua` (see `B Theory and Research/render_docx.py`), `--citeproc --csl="../../E Website/chicago-author-date.csl"` and the house `reference.docx`; then `soffice --headless --convert-to pdf`. The files here were made the second way.

## Open items for Stephen

1. **Number and title.** Filed as 2.6; Part 2 (the basis of tax) is note 2.5. The title is mine; the subtitle marks it as Part 3 of *Real World Tax Theory*.
2. **Half the catalogue is unchecked.** The research ran into the account's usage limit and then the search limit. Of 584 cases, 129 were checked against a source, 175 partly, and 280 rest on the coder's knowledge. The catalogue marks each (dagger, double dagger) and the spreadsheet has a `status` column. The least secure are the international benefits and VAT cases (91 of 114 rows from memory). No count should be quoted outside until the second pass.
3. **The codes were assigned with the outcome in view.** The administration and salience codes are the most exposed. The note says this in its limits section; the remedy (two coders, systematic lists of cases) is work package 1.
4. **Recent events were taken from search results, not from primary documents:** the fuel duty postponements of May and October 2026, the removal of the two-child limit (April 2026), the farm relief concessions (November and December 2025), California's and Washington's 2026 votes, France's suspension of its pension reform, Germany's replacement of Bürgergeld, Japan's food-rate bill. Check before quoting.
5. **Cabral and Hoxby (2012).** The NBER abstract contains two sentences with opposite signs. The note follows the paper's stated conclusion (where the tax is less visible, rates are higher and revolts fewer). Read the paper before this goes further.
6. **Choices to confirm:** the sixteen pairs (Table 4 in the note), the twelve UK case studies, and whether the comparison family should grow beyond VAT and comprehensive reforms. The catalogue marks 38 UK cases as candidates for a full study.
7. **Not done:** no deck of its own (slides 46 to 55 of the deck in `../2.4.RealWorldTaxTheory/1.Presentation/` cover this part); no website entry; the dataset is not published; the planning file (`0A …/5-TaskContextAndProjectPlans.md`) was not touched.
8. **A finding that bears on *Plucked!*.** The rule from Part 1 ("no concentrated losers") looks incomplete: in this pass, visible household losses stopped more reforms than organized sectors did, and revenue-neutral swaps did not protect a reform unless the same household saw both sides on the same day.
9. **Whole paper.** This note is also Section 4 of the whole paper (`../2.4.RealWorldTaxTheory/RealWorldTaxTheoryParts1to3.qmd`, v0.2, with a six-page summary). That paper is now edited by hand: a change here, or to the catalogue counts, is not carried over to it or to its figures.
