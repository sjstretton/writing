#!/bin/bash
# Render the joined paper without Quarto. Run from the paper folder: bash 2.Source/render_parts1to3.sh <path to shimmed working-paper.lua>
# The shim is the house filter working-paper.lua made to run under plain pandoc (see B Theory and Research/render_docx.py).
X=RealWorldTaxTheoryParts1to3
python3 2.Source/build_parts1to3.py
pandoc $X.qmd -f markdown --lua-filter="../../H Writing Instructions/Scripts/Website/quarto-xref.lua" \
  --lua-filter=2.Source/part-headings.lua --lua-filter="$1" --citeproc \
  --csl="../../E Website/chicago-author-date.csl" \
  --reference-doc="../../H Writing Instructions/Writing Standards/templates/_extensions/working-paper/reference.docx" \
  --resource-path=. -o $X.docx
