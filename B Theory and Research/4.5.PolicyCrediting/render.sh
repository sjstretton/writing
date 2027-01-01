#!/bin/sh
# House Word and PDF without Quarto (as for note 3.5). Run from this folder.
set -e
F="../../H Writing Instructions/Scripts/Website"; EXT="../../H Writing Instructions/Writing Standards/templates/_extensions/working-paper"
T=$(mktemp -d); python3 - "$EXT" "$T" <<'P'
import re, sys
src = open("../render_docx.py", encoding="utf-8").read()
shim = re.search(r'SHIM = """(.*?)"""', src, re.S).group(1).replace("\\\\n", "\\n")
open(sys.argv[2]+"/wp.lua", "w").write(shim + open(sys.argv[1]+"/working-paper.lua", encoding="utf-8").read())
P
N=PolicyCrediting
to_docx() { pandoc "$1" -f markdown --lua-filter="$F/quarto-xref.lua" --lua-filter="$T/wp.lua" --reference-doc="$EXT/reference.docx" -o "$2"; }
to_docx $N.qmd $N.docx
# PDF: equations as pictures, because this LibreOffice may lack its Math module. Needs matplotlib (PY=python with it).
mkdir "$T/pdf"; ${PY:-python3} 2.Source/pdf_equations.py $N.qmd "$T/$N.qmd" "$T/pdf"
to_docx "$T/$N.qmd" "$T/$N.docx"; soffice --headless --convert-to pdf "$T/$N.docx" >/dev/null
