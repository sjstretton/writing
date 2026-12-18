# Print build: the report PDF in the Claude Docs style

`make_pdf.py` prints `1.Presentation/SystemicAISafety.pdf` from the master `SystemicAISafety.qmd`, in the look of version 1 (exported from Claude Docs): a light serif for the title and headings (Source Serif 4), a clean sans for the text (Inter), grey date and author chips under the title, thin grey table rules, and "n / N" page numbers.

- Every top-level section starts on a new page; Annex A shares the Annexes page.
- Headings, signposts, bold labels and lead-in lines stay with what follows; table rows and figures never split; no paragraph leaves fewer than three lines at the top or foot of a page.
- If a section would run a few lines onto a new page, the script tightens that section's spacing a step at a time (up to three steps), or loosens it if tightening cannot pull it back, and prints again until no section ends on a near-empty page.

Run `python make_pdf.py` here. Needs pandoc, pdflatex and pdftocairo (equations, cached in `eq/`), and Playwright with Chromium. The fonts in `fonts/` are under the SIL Open Font License (see the OFL files). The Word file in `1.Presentation` still comes from the pipeline in `../build/`.
