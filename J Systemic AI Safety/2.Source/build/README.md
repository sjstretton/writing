# Build pipeline for the report's Word and PDF files

These scripts built `1.Presentation/SystemicAISafety.docx` and `.pdf` in a cloud session, before the master `.qmd` existed. They are kept so the build can be repeated or checked. For new versions, edit the master `../../SystemicAISafety.qmd` and render it with the house tools.

Order (run in this folder, with `fig/` holding the figures from `../fig`):

1. `build2.py`: assembles `report_v2.md` from `orig.md` (version 1, exported from the first draft) and the chapters in `parts/`.
2. `review_fixes.py`, `standalone.py`, `edit_pass.py`, `leadbold.py`: the peer-review fixes, the self-standing edit, the concision edit and the bold key-message first sentences.
3. `eqtex.py report_v2.md report_v2_img.md rep`: renders each equation with pdflatex.
4. `make.sh report_v2_img.md "Systemic AI Safety v2.docx"`: pandoc with `reference.docx` (made by `style.py`), then `post.py` (tables, page breaks, keep rules) and LibreOffice for the PDF.
5. `orphans.py` and `pagerisk.py`: check for near-empty pages and chapter ends at risk of spilling.

`threat_surface.md` is the source of the stand-alone *Shrinking the Target* paper, built the same way.
