# 2.6 Why Good Taxes Fail, and How Some Succeed

**Status:** Theory and Research Note No. 2.6, v0.1 (10 December 2026): a research program on tax transitions and a first catalogue of cases. Part 3 of *Real World Tax Theory* (note 2.4). New research awaiting Stephen's review; not on the website; not peer-reviewed. Number 2.5 is held for Part 2, on the basis of tax.

**Question.** Why do good taxes fail politically, and what did the ones that lasted do differently?

**Answer so far.** ANSWER-PLACEHOLDER

## Files

| File | What |
|---|---|
| `TaxTransitions.qmd` | Master of the note (v0.1): the question, the outcome funnel, sixteen hypotheses, the three-tier design, sixteen matched pairs, twelve UK case studies, first patterns, work packages. The blocks between `BEGIN GENERATED` and `END GENERATED` are written by the build script |
| `TaxTransitions.docx`, `.pdf` | The note in the house format |
| `CaseCatalogue.qmd`, `.docx`, `.pdf` | The catalogue as a document: every case, what happened and why. Generated: do not edit |
| `CaseCatalogue.xlsx` | The catalogue as a spreadsheet with filters: every coded field and the sources for each case |
| `TaxTransitions.bib` | References cited in the note |
| `2.Source/cases/*.jsonl` | **The master of the catalogue**: one file per research pass, one case per line. Edit these, then rebuild |
| `2.Source/build_catalogue.py` | Builds the CSV, the spreadsheet, the catalogue document, Figure 1, the statistics and the generated blocks of the note |
| `2.Source/CaseCatalogue.csv`, `catalogue_stats.md`, `figures/` | Built outputs: the dataset, the numbers quoted in the note, Figure 1 |
| `5.Notes/CodingBrief.md` | The brief given to each research pass: fields, outcome codes, hypothesis codes, rules |
| `5.Notes/*-notes.md`, `*.bib` | Each pass's notes (matched pairs, surprises, best sources, gaps) and bibliography |
| `5.Notes/Framework.bib` | The framework literature cited in the text |

## Build and render

From this folder:

```bash
python3 2.Source/build_catalogue.py
```

```bash
python3 ../2.4.RealWorldTaxTheory/2.Source/merge_bib.py TaxTransitions.qmd TaxTransitions.bib 5.Notes/Framework.bib 5.Notes/*.bib ../2.4.RealWorldTaxTheory/RealWorldTaxTheory.bib
```

Then render both `.qmd` files as for note 2.4: pandoc with `H Writing Instructions/Scripts/Website/quarto-xref.lua`, the shimmed house filter `working-paper.lua`, `--citeproc --csl="../../E Website/chicago-author-date.csl"` and the house `reference.docx`; then `soffice --headless --convert-to pdf`.

## Open items for Stephen

OPEN-PLACEHOLDER
