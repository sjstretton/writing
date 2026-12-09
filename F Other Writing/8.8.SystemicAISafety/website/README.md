# systemicaisafety.org

The static website for *Systemic AI Safety: A Threat Assessment*. Plain HTML and CSS, no JavaScript, no external fonts or scripts. It deploys to any static host.

| Page | Built from |
|---|---|
| `index.html` | `content/index.md` |
| `report.html` | the master, `../SystemicAISafety.qmd` (whole report, with contents sidebar) |
| `recommendations.html` | the master: Chapter 18, then the legislative detail from Chapter 16 |
| `resilience.html` | the master: Annex C, *Shrinking the Target* |
| `briefing.html` | slide images rendered from `../1.Presentation/SystemicAISafety-Briefing.pptx` |
| `about.html` | `content/about.md`, then the version history (Annex D) from the master |

## Rebuild

```
python build_site.py            # pages, figures, equations and downloads
python build_site.py --slides   # also re-render the slide images (needs LibreOffice and pdftoppm)
```

Needs pandoc and, for new equations, pdflatex and pdftocairo. The script copies the figures from `../2.Source/fig`, the downloads from `../1.Presentation`, and renders each display equation to an SVG in `assets/eq`.

## Deploy

Upload everything in this folder except `build_site.py`, `content/`, `templates/` and this README. `CNAME` is there for GitHub Pages; other hosts ignore it. Nothing in this folder registers the domain or points it at a host: that is done with the domain registrar.
