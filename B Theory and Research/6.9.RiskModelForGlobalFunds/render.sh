#!/bin/sh
# House Word and PDF without Quarto (as for note 3.5). The PDF needs libreoffice-math for the equations. Run from this folder.
set -e
F="../../H Writing Instructions/Scripts/Website"; EXT="../../H Writing Instructions/Writing Standards/templates/_extensions/working-paper"
T=$(mktemp -d); python3 - "$EXT" "$T" <<'P'
import re, sys
src = open("../render_docx.py", encoding="utf-8").read()
shim = re.search(r'SHIM = """(.*?)"""', src, re.S).group(1).replace("\\\\n", "\\n")
open(sys.argv[2]+"/wp.lua", "w").write(shim + open(sys.argv[1]+"/working-paper.lua", encoding="utf-8").read())
P
N=RiskModelForGlobalFunds
pandoc $N.qmd -f markdown --lua-filter="$F/quarto-xref.lua" --lua-filter="$T/wp.lua" --citeproc --csl="../../E Website/chicago-author-date.csl" --reference-doc="$EXT/reference.docx" -o $N.docx
soffice --headless --convert-to pdf $N.docx >/dev/null
