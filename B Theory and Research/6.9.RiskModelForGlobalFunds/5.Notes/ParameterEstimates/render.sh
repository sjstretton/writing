#!/bin/sh
# House Word and PDF without Quarto, as for note 6.9. Run from this folder.
set -e
R="../../../.."; F="$R/H Writing Instructions/Scripts/Website"; EXT="$R/H Writing Instructions/Writing Standards/templates/_extensions/working-paper"
T=$(mktemp -d); python3 - "$R/B Theory and Research/render_docx.py" "$EXT" "$T" <<'P'
import re, sys
shim = re.search(r'SHIM = """(.*?)"""', open(sys.argv[1], encoding="utf-8").read(), re.S).group(1).replace("\\\\n", "\\n")
open(sys.argv[3]+"/wp.lua", "w").write(shim + open(sys.argv[2]+"/working-paper.lua", encoding="utf-8").read())
P
N=RiskParameterEstimates
pandoc $N.qmd -f markdown --lua-filter="$F/quarto-xref.lua" --lua-filter="$T/wp.lua" --citeproc --csl="$R/E Website/chicago-author-date.csl" --reference-doc="$EXT/reference.docx" -o $N.docx
soffice --headless --convert-to pdf $N.docx >/dev/null
