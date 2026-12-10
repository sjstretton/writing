set -e
IN=$1; OUT=$2
pandoc "$IN" -o "$OUT" --reference-doc=reference.docx -f markdown+pipe_tables+tex_math_dollars
python3 post.py "$OUT"
zip -d "$OUT" '*/' >/dev/null 2>&1 || true
soffice --headless --convert-to pdf "$OUT" >/dev/null 2>&1
