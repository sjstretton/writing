"""Print the report to PDF in the Claude Docs look of version 1.

    python make_pdf.py            # short edition -> ../../1.Presentation/SystemicAISafety.pdf
    python make_pdf.py --full     # full edition  -> ../../1.Presentation/SystemicAISafety-Full.pdf

Reads the master ../../SystemicAISafety.qmd. Needs pandoc, pdflatex and pdftocairo
(for the equations) and Playwright with Chromium (pip install playwright; playwright install chromium).
Every top-level section starts on a new page; the CSS keeps headings with what follows and
allows no single lines at the top or foot of a page.
"""
import hashlib, html, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
FULL = "--full" in sys.argv   # python make_pdf.py --full prints the full edition
MASTER = PAPER / ("SystemicAISafety-Full.qmd" if FULL else "SystemicAISafety.qmd")
OUT = PAPER / "1.Presentation" / ("SystemicAISafety-Full.pdf" if FULL else "SystemicAISafety.pdf")
EQ = HERE / "eq"
TEX = r"""\documentclass[border=1pt,11pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{lmodern}\usepackage[T1]{fontenc}
\begin{document}$\displaystyle %s$\end{document}
"""


def yaml_field(yaml, key):
    m = re.search(rf'^{key}:\s*"(.*?)"\s*$', yaml, re.M)
    return m.group(1) if m else ""


def equations(md):
    EQ.mkdir(exist_ok=True)

    def one(m):
        tex = m.group(1).strip()
        svg = EQ / f"eq-{hashlib.sha1(tex.encode()).hexdigest()[:12]}.svg"
        if not svg.exists():
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "e.tex").write_text(TEX % tex, encoding="utf-8")
                subprocess.run(["pdflatex", "-interaction=nonstopmode", "e.tex"], cwd=tmp, check=True, capture_output=True)
                subprocess.run(["pdftocairo", "-svg", "e.pdf", str(svg)], cwd=tmp, check=True)
        return f'\n```{{=html}}\n<p class="eq"><img src="eq/{svg.name}" alt="{html.escape(tex, quote=True)}"></p>\n```\n'

    return re.sub(r"\$\$(.+?)\$\$", one, md, flags=re.S)


def build_html():
    text = MASTER.read_text(encoding="utf-8")
    _, yaml, body = text.split("---", 2)
    title, subtitle, date = yaml_field(yaml, "title"), yaml_field(yaml, "subtitle"), yaml_field(yaml, "date")
    abstract = "\n".join(l[2:] for l in re.search(r"abstract: \|\n(.*?)\n(?=\w)", yaml, re.S).group(1).split("\n")).strip()

    # the title-page notes move into the title block
    disc = re.search(r"^\*(The views expressed.*?)\*\s*$", body, re.M)
    body = body.replace(disc.group(0), "", 1)
    dcl = re.search(r'::: \{custom-style="Disclosure"\}\n(.*?)\n:::\n', body, re.S)
    body = body.replace(dcl.group(0), "", 1)
    disclosure = dcl.group(1).replace("The views expressed are the author's own and do not represent those of any institution with which he is or has been affiliated. ", "")

    body = body.replace("](2.Source/fig/", "](../fig/")
    body = re.sub(r"^(# Annex A\..*)$", r"\1 {.nobreak}", body, count=1, flags=re.M)
    body = equations(body)
    md = f"# Abstract {{.first}}\n\n{abstract}\n\n{body}"

    frag = subprocess.run(["pandoc", "-f", "markdown+pipe_tables+tex_math_dollars", "-t", "html5", "--wrap=none", "--section-divs"],
                          input=md, capture_output=True, text=True, check=True).stdout
    frag = re.sub(r'data-custom-style="(\w+)"', r'class="\1"', frag)
    frag = re.sub(r"<colgroup>.*?</colgroup>", "", frag, flags=re.S)  # let columns size to their content
    # a paragraph that is only a bold label, or that ends in a colon, stays with what follows
    frag = re.sub(r"<p>(<strong>[^<]{0,90}</strong>)</p>", r'<p class="keep">\1</p>', frag)
    frag = re.sub(r"<p>((?:(?!</p>).){0,400}:)</p>", r'<p class="lead-in">\1</p>', frag)
    # sources in smaller type
    i = frag.find('<h1 id="sources"')
    if i > 0:
        frag = frag[:i] + '<div class="sources">' + frag[i:] + "</div>"

    by = f'<span class="chip">{date}</span><span class="dot">·</span><span class="chip">Stephen J. Stretton</span>'
    head = (f'<h1 class="doc-title" style="break-before:auto">{html.escape(title)}</h1>\n'
            f'<p class="doc-sub">{html.escape(subtitle)}</p>\n<p class="chips">{by}</p>\n'
            f'<p class="disclaimer">{html.escape(disc.group(1))}</p>\n'
            f'<p class="disclaimer">{html.escape(disclosure)}</p>\n')
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<link rel="stylesheet" href="print.css"></head><body>\n{head}\n{frag}\n</body></html>')
    out = HERE / "report.html"
    out.write_text(page, encoding="utf-8")
    return out


FIT = {}  # section id -> spacing step (negative = tighter, positive = looser)
STEPS = {-1: "fit-t1", -2: "fit-t2", -3: "fit-t3", 1: "fit-l1", 2: "fit-l2"}


def apply_fit(src):
    page = src.read_text(encoding="utf-8")
    page = re.sub(r' data-fit="[^"]*"', "", page)
    for sid, step in FIT.items():
        page = page.replace(f'<section id="{sid}" class="level1', f'<section id="{sid}" data-fit="{STEPS[step]}" class="level1', 1)
    src.write_text(page, encoding="utf-8")


def spills(pdf):
    """Last pages of a section filled less than a quarter of the way down: (page, section id)."""
    bbox = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
    pages = re.split(r"<page ", bbox)[1:]
    imgs = subprocess.run(["pdfimages", "-list", str(pdf)], capture_output=True, text=True).stdout.split("\n")[2:]
    img_pages = {int(l.split()[0]) for l in imgs if l.strip()}
    heads = re.findall(r'<section id="([^"]+)" (?:data-fit="[^"]*" )?class="level1[^"]*">\s*<h1[^>]*>(.*?)</h1>', (HERE / "report.html").read_text(encoding="utf-8"), re.S)
    heads = [(sid, "".join(re.sub(r"<[^>]+>", "", t).split())[:16]) for sid, t in heads]
    info = []
    for pg in pages:
        h = float(re.search(r'height="([\d.]+)"', pg).group(1))
        words = re.findall(r'yMax="([\d.]+)">([^<]*)</word>', pg)
        words = [(float(y), w) for y, w in words if float(y) < h - 40]  # drop the page number
        first = "".join(w for _, w in words[:12])
        start = next((sid for sid, t in heads if first.startswith(t)), None)
        joined = "".join(w for _, w in words)
        last_seen = None
        for sid, t in heads:
            if t and t in joined:
                last_seen = sid
        fill = max((y for y, _ in words), default=0) / h
        info.append((start, fill, last_seen))
    cur, out = None, []
    for n, (start, fill, seen) in enumerate(info, 1):
        cur = seen or start or cur
        nxt_start = info[n][0] if n < len(info) else "end"
        if nxt_start and not start and fill < 0.28 and n not in img_pages and cur:
            out.append((n, cur))
    return out


def print_pdf(src):
    from playwright.sync_api import sync_playwright
    footer = ('<div style="width:100%;font-family:Inter,Helvetica,sans-serif;font-size:7pt;color:#8a8984;'
              'text-align:right;padding:0 0.75in 0 0"><span class="pageNumber"></span> / <span class="totalPages"></span></div>')
    with sync_playwright() as p:
        kw = {}
        exe = Path("/usr/bin/google-chrome")
        if exe.exists():
            kw["executable_path"] = str(exe)
        b = p.chromium.launch(**kw)
        pg = b.new_page()
        pg.goto(src.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(OUT), prefer_css_page_size=True, print_background=True, display_header_footer=True,
               header_template="<div></div>", footer_template=footer)
        b.close()
    print("Wrote", OUT)


if __name__ == "__main__":
    src = build_html()
    for rnd in range(8):
        apply_fit(src)
        print_pdf(src)
        bad = spills(OUT)
        bad = [(n, sid) for n, sid in bad if sid not in ("sources",)]
        if not bad:
            break
        for n, sid in bad:
            step = FIT.get(sid, 0)
            # tighten first; if that runs out, loosen so the last page fills instead
            FIT[sid] = step - 1 if step <= 0 and step > -3 else (1 if step == -3 else min(step + 1, 2))
        print("round", rnd + 1, "spills:", bad, "->", FIT)
    else:
        print("WARNING: spills remain:", bad)
