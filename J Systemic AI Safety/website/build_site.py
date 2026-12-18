"""Build the systemicaisafety.org static site from the report's master qmd.

Run from anywhere:  python build_site.py [--slides]

Needs pandoc. --slides also re-renders the briefing slide images, which needs
LibreOffice (soffice) and pdftoppm. The site is plain HTML in this folder:
upload the whole folder (except build_site.py, content/ and templates/) to any
static host.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent
PAPER = SITE.parent
MASTER = PAPER / "SystemicAISafety-Full.qmd"  # the site shows the full edition
PRES = PAPER / "1.Presentation"
FIG = PAPER / "2.Source" / "fig"
TEMPLATE = SITE / "templates" / "page.html"
DATE = "December 2026"

DOWNLOADS = ["SystemicAISafety.pdf", "SystemicAISafety-Full.pdf", "SystemicAISafety.docx",
             "SystemicAISafety-Briefing.pptx", "ShrinkingTheTarget.pdf", "ShrinkingTheTarget.docx"]


def split_master():
    text = MASTER.read_text(encoding="utf-8")
    _, yaml, body = text.split("---", 2)
    m = re.search(r"abstract: \|\n(.*?)\n(?=\w)", yaml, re.S)
    abstract = "\n".join(l[2:] for l in m.group(1).split("\n"))
    body = body.replace("](2.Source/fig/", "](assets/fig/")
    body = equations_to_svg(body)
    return abstract.strip(), body


EQDIR = SITE / "assets" / "eq"
TEX = r"""\documentclass[border=1pt,12pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{lmodern}\usepackage[T1]{fontenc}
\begin{document}$\displaystyle %s$\end{document}
"""


def equations_to_svg(md):
    """Replace each $$...$$ display equation with a pre-rendered SVG (no JavaScript, no CDN)."""
    import hashlib, html
    EQDIR.mkdir(parents=True, exist_ok=True)

    def one(m):
        tex = m.group(1).strip()
        key = hashlib.sha1(tex.encode()).hexdigest()[:12]
        svg = EQDIR / f"eq-{key}.svg"
        if not svg.exists():
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "e.tex").write_text(TEX % tex, encoding="utf-8")
                subprocess.run(["pdflatex", "-interaction=nonstopmode", "e.tex"], cwd=tmp, check=True, capture_output=True)
                subprocess.run(["pdftocairo", "-svg", "e.pdf", str(svg)], cwd=tmp, check=True)
        alt = html.escape(tex, quote=True)
        return f'\n```{{=html}}\n<p class="eq"><img src="assets/eq/{svg.name}" alt="{alt}"></p>\n```\n'

    return re.sub(r"\$\$(.+?)\$\$", one, md, flags=re.S)


def section(body, start, stop):
    """Text from the heading line starting with `start` up to the next line starting with `stop`."""
    a = body.index(start)
    b = body.index(stop, a + len(start))
    return body[a:b]


def pandoc(md, out, meta, toc=False, math=False):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(md)
        src = f.name
    args = ["pandoc", src, "-f", "markdown+pipe_tables+tex_math_dollars", "-t", "html5",
            "--template", str(TEMPLATE), "-o", str(SITE / out),
            "--metadata", f"filename={out}", "--metadata", f"date={DATE}",
            "--section-divs", "--wrap=none"]
    if toc:
        args += ["--toc", "--toc-depth=1", "-V", "layout=with-toc"]
    if math:
        args += ["--mathjax", "-V", "math=true"]
    for k, v in meta.items():
        args += ["-V", f"{k}={v}"]
    subprocess.run(args, check=True)
    Path(src).unlink()


def page_header(title, subtitle, links):
    lk = " · ".join(f'<a href="{h}">{t}</a>' for t, h in links)
    return (f'<header class="doc-head">\n<p class="kicker">Systemic AI Safety</p>\n'
            f'<h1 class="doc-title">{title}</h1>\n<p class="doc-sub">{subtitle}</p>\n'
            f'<p class="doc-meta">Stephen J. Stretton · {DATE} · {lk}</p>\n</header>\n\n')


def copy_assets():
    (SITE / "assets" / "fig").mkdir(parents=True, exist_ok=True)
    for f in FIG.glob("*.png"):
        shutil.copy2(f, SITE / "assets" / "fig" / f.name)
    (SITE / "downloads").mkdir(exist_ok=True)
    for name in DOWNLOADS:
        shutil.copy2(PRES / name, SITE / "downloads" / name)


def render_slides():
    out = SITE / "assets" / "slides"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*"):
        f.unlink()
    with tempfile.TemporaryDirectory() as tmp:
        deck = Path(tmp) / "deck.pptx"
        shutil.copy2(PRES / "SystemicAISafety-Briefing.pptx", deck)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(deck)],
                       check=True, capture_output=True)
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=82", "-scale-to-x", "1600",
                        "-scale-to-y", "-1", str(Path(tmp) / "deck.pdf"), str(out / "slide")], check=True)
    # slide titles for alt text and headings
    try:
        from pptx import Presentation
        titles = []
        for sl in Presentation(str(PRES / "SystemicAISafety-Briefing.pptx")).slides:
            t = sl.shapes.title.text if sl.shapes.title is not None else ""
            titles.append(t.strip())
        (out / "titles.json").write_text(json.dumps(titles, indent=1), encoding="utf-8")
    except ImportError:
        pass


def build():
    abstract, body = split_master()
    copy_assets()
    if "--slides" in sys.argv or not (SITE / "assets" / "slides").exists() or not any((SITE / "assets" / "slides").glob("*.jpg")):
        render_slides()

    nav = {k: "" for k in ["nav-home", "nav-report", "nav-recs", "nav-brief", "nav-res", "nav-about"]}

    # Home
    idx = (SITE / "content" / "index.md").read_text(encoding="utf-8")
    hero = ('<section class="hero"><div class="wrap">'
            '<p class="kicker">An independent threat assessment · December 2026</p>'
            '<h1>The intelligence explosion has started. The next 12–24 months decide whether it is governed.</h1>'
            '<p class="lede">AI now helps build its own successors, the best models are hidden inside the labs, '
            'and some points of no return have already passed. This report estimates the risks for 2027–28 '
            'and sets out four laws Congress should pass in 2027.</p>'
            '<p class="actions"><a class="button primary" href="report.html">Read the report</a>'
            '<a class="button" href="recommendations.html">The four laws</a>'
            '<a class="button" href="downloads/SystemicAISafety.pdf">Download PDF</a></p>'
            '</div></section>')
    pandoc(idx, "index.html", {**nav, "nav-home": "active", "hero": hero, "bodyclass": "home", "layout": "single"})

    # Report
    links = [("PDF", "downloads/SystemicAISafety.pdf"), ("Word", "downloads/SystemicAISafety.docx")]
    rep = ("---\npagetitle: \"Report\"\ndescription: \"Systemic AI Safety: A Threat Assessment — the full report.\"\n---\n\n"
           + '```{=html}\n' + page_header("Systemic AI Safety: A Threat Assessment",
                                          "Short-term event horizons, Congress and what to do now", links) + '```\n\n'
           + "# Abstract\n\n" + abstract + "\n\n" + body)
    pandoc(rep, "report.html", {**nav, "nav-report": "active", "bodyclass": "report"}, toc=True)

    # Recommendations: Chapter 18, then the legislative detail from Chapter 16
    ch18 = section(body, "# 18. Central recommendations", "# Annexes")
    leg = section(body, "## Legislative needs: what experts converge on", "# 17. What individuals")
    recs = ("---\npagetitle: \"Recommendations\"\ndescription: \"Four laws Congress should pass in 2027 to govern frontier AI, and the sixteen provisions behind them.\"\n---\n\n"
            + ch18.replace("# 18. Central recommendations for Congress", "# Four laws for Congress in 2027")
            + "\n\n# The detail behind the four laws\n\n" + leg.replace("## ", "## ", 1))
    recs += "\n\nThe full analysis of the politics, bills, members and NGOs is in [Chapter 16 of the report](report.html#what-congress-can-do).\n"
    pandoc(recs, "recommendations.html", {**nav, "nav-recs": "active", "bodyclass": "doc", "layout": "single"})

    # Resilience: Annex C (Shrinking the Target)
    annc = section(body, "# Annex C.", "# Annex D.")
    annc = annc.replace("# Annex C. Shrinking the Target: reducing the attack surface", "# Shrinking the Target")
    annc = re.sub(r"^## C(\d+)\. ", r"## \1. ", annc, flags=re.M)
    annc = annc.replace("In this annex:", "In this paper:").replace(" Also published as a stand-alone companion paper.", "")
    annc = annc.replace("This report", "The [main report](report.html)").replace("this report", "the [main report](report.html)")
    annc = re.sub(r"\bChapter (\d+)\b", r"Chapter \1 of the [report](report.html)", annc)
    res = ("---\npagetitle: \"Resilience\"\ndescription: \"Shrinking the Target: how a society can keep working when hostile actors use capable, uncontrolled AI against it.\"\n---\n\n"
           + annc + "\n\nAlso available as a stand-alone paper: [PDF](downloads/ShrinkingTheTarget.pdf) · [Word](downloads/ShrinkingTheTarget.docx).\n")
    pandoc(res, "resilience.html", {**nav, "nav-res": "active", "bodyclass": "doc", "layout": "single"})

    # Briefing: slide images
    sl = sorted((SITE / "assets" / "slides").glob("slide-*.jpg"))
    tf = SITE / "assets" / "slides" / "titles.json"
    titles = json.loads(tf.read_text(encoding="utf-8")) if tf.exists() else [""] * len(sl)
    parts = ["---\npagetitle: \"Briefing\"\ndescription: \"A national-security briefing on systemic AI risk, with the ask up front.\"\n---\n\n",
             "# The briefing\n\n**Slides 1–7 are the briefing: the ask, the numbers behind it and how the rest is organized.** "
             "Sections B to F are backup, each opening with its key message. "
             "[Download the PowerPoint](downloads/SystemicAISafety-Briefing.pptx).\n\n```{=html}\n<div class=\"slides\">\n"]
    for i, f in enumerate(sl):
        t = (titles[i] if i < len(titles) else "") or ("Title slide" if i == 0 else "")
        alt = (t or f"Slide {i+1}").replace('"', "&quot;")
        parts.append(f'<figure class="slide" id="slide-{i+1}"><img src="assets/slides/{f.name}" alt="{alt}" loading="lazy">'
                     f'<figcaption><span>{i+1}</span> {t}</figcaption></figure>\n')
    parts.append("</div>\n```\n")
    pandoc("".join(parts), "briefing.html", {**nav, "nav-brief": "active", "bodyclass": "briefing", "layout": "single"})

    # About, with the version history from Annex D
    about = (SITE / "content" / "about.md").read_text(encoding="utf-8")
    annd = section(body, "# Annex D.", "# Sources")
    annd = annd.replace("# Annex D. Version history", "## Version history")
    annd = re.sub(r'::: \{custom-style="Signpost"\}.*?:::\n', "", annd, flags=re.S)
    annd = re.sub(r"^## How the estimates changed", "### How the estimates changed", annd, flags=re.M)
    pandoc(about + "\n\n" + annd, "about.html", {**nav, "nav-about": "active", "bodyclass": "doc", "layout": "single"})

    # 404
    pandoc("---\npagetitle: \"Not found\"\ndescription: \"Page not found\"\n---\n\n# Page not found\n\n[Go to the home page](index.html).\n",
           "404.html", {**nav, "bodyclass": "doc", "layout": "single"})
    print("Built:", ", ".join(p.name for p in sorted(SITE.glob("*.html"))))


if __name__ == "__main__":
    build()
