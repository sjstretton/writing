"""Build the Real World Tax Theory deck from 1.Presentation/slides.json.

Usage (from the paper folder):
    python3 2.Source/build_deck.py 1.Presentation/slides.json 1.Presentation/Slides-RealWorldTaxTheory.pptx

It uses the house theme and helpers in
    H Writing Instructions/Writing Standards/templates/make_deck.py
and supports every house slide type (title, stats, points, figure, table, closing) with the same look.
Because this deck is longer than the house ten slides, it adds five types:

  {"type": "section", "number", "title", "message"}                         dark divider between parts
  {"type": "cards",   "title", "cards": [{"head", "text"}], "text", "source"}   two to six cards in a grid
  {"type": "twocol",  "title", "left": {"title", "items"}, "right": {...}, "source"}   light two-column comparison
  {"type": "formula", "title", "formula", "formula_note", "points", "source"}   an equation, then its reading
  {"type": "chart",   "title", "chart": {...}, "points", "caption", "source"}    a native, editable chart

Chart spec: {"kind": "line" | "stacked", "categories": [...], "series": [{"name", "values"}],
             "ymax", "yformat", "ytitle"}. "line" draws an XY line chart (numeric x axis); "stacked" a stacked column.

The "figure" slides show drawings from 1.Presentation/figures/deck/, which 2.Source/make_figures_whole.py makes in the
shape of a slide (see deck_set there). Redraw them before building if the catalogue's counts change.
"""
import importlib.util
import json
import sys
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

REPO = Path(__file__).resolve().parents[3]
_spec = importlib.util.spec_from_file_location(
    "make_deck", REPO / "H Writing Instructions" / "Writing Standards" / "templates" / "make_deck.py")
md = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(md)

box, text, light, dark, source, notes, lead_paras = md.box, md.text, md.light, md.dark, md.source, md.notes, md.lead_paras
DARK, INK, WHITE, PALE, GREEN, BLUE, LEAF, GREY = md.DARK, md.INK, md.WHITE, md.PALE, md.GREEN, md.BLUE, md.LEAF, md.GREY
HEAD, BODY, W, H = md.HEAD, md.BODY, md.W, md.H
RED = RGBColor(0xC6, 0x28, 0x28)   # accent4 in the house theme
GOLD = RGBColor(0xF2, 0xB7, 0x05)  # accent6
SERIES_COLORS = [GREEN, BLUE, RED, GOLD, GREY]


def style_axis_text(axis, size=10):
    axis.tick_labels.font.size = Pt(size)
    axis.tick_labels.font.name = BODY
    axis.tick_labels.font.color.rgb = GREY


def add_chart(s, c, x, y, w, h):
    kind = c["kind"]
    if kind == "line":
        data = XyChartData()
        for ser in c["series"]:
            sr = data.add_series(ser["name"])
            for xv, yv in zip(c["categories"], ser["values"]):
                if yv is not None:
                    sr.add_data_point(xv, yv)
        gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(x), Inches(y), Inches(w), Inches(h), data)
        ch = gf.chart
        xa = ch.category_axis
        xa.minimum_scale, xa.maximum_scale = c.get("xmin", min(c["categories"])), c.get("xmax", max(c["categories"]))
        xa.major_unit = c.get("xunit", 10)
        xa.has_major_gridlines = False
        xa.tick_labels.number_format, xa.tick_labels.number_format_is_linked = "0", False
        for i, plot_ser in enumerate(ch.plots[0].series):
            plot_ser.format.line.color.rgb = SERIES_COLORS[i % len(SERIES_COLORS)]
            plot_ser.format.line.width = Pt(2.25)
            plot_ser.smooth = False
    elif kind == "stacked":
        data = CategoryChartData()
        data.categories = c["categories"]
        for ser in c["series"]:
            data.add_series(ser["name"], ser["values"])
        gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, Inches(x), Inches(y), Inches(w), Inches(h), data)
        ch = gf.chart
        ch.plots[0].gap_width = 60
        colors = c.get("colors")
        for i, plot_ser in enumerate(ch.plots[0].series):
            col = RGBColor.from_string(colors[i]) if colors else SERIES_COLORS[i % len(SERIES_COLORS)]
            plot_ser.format.fill.solid()
            plot_ser.format.fill.fore_color.rgb = col
            if c.get("labels"):
                plot_ser.data_labels.show_value = True
                plot_ser.data_labels.position = XL_LABEL_POSITION.CENTER
                plot_ser.data_labels.font.size = Pt(10)
                plot_ser.data_labels.font.color.rgb = WHITE
        xa = ch.category_axis
        xa.has_major_gridlines = False
    else:
        raise SystemExit(f"unknown chart kind {kind}")
    style_axis_text(ch.category_axis)
    ya = ch.value_axis
    style_axis_text(ya)
    ya.has_major_gridlines = True
    ya.major_gridlines.format.line.color.rgb = RGBColor(0xD9, 0xDE, 0xD9)
    ya.major_gridlines.format.line.width = Pt(0.5)
    ya.format.line.fill.background()
    if "ymax" in c:
        ya.minimum_scale, ya.maximum_scale = 0, c["ymax"]
    if "yunit" in c:
        ya.major_unit = c["yunit"]
    if "yformat" in c:
        ya.tick_labels.number_format, ya.tick_labels.number_format_is_linked = c["yformat"], False
    if c.get("ytitle"):
        ya.has_title = True
        ya.axis_title.text_frame.text = c["ytitle"]
        r = ya.axis_title.text_frame.paragraphs[0].runs[0]
        r.font.size, r.font.name, r.font.bold, r.font.color.rgb = Pt(10), BODY, False, GREY
    ch.has_legend = len(c["series"]) > 1
    if ch.has_legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM
        ch.legend.include_in_layout = False
        ch.legend.font.size, ch.legend.font.name = Pt(10.5), BODY
    ch.font.name = BODY
    return gf


def make(spec_path, out):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    base = Path(spec_path).parent
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    prs.core_properties.author = "Stephen J. Stretton"
    prs.core_properties.title = spec["title"]

    series = spec["series"]
    for n, d in enumerate(spec["slides"], 1):
        t = d["type"]
        if d.get("part"):
            spec["series"] = series + " · " + d["part"]
        else:
            spec["series"] = series
        if t == "title":
            s = dark(prs, spec)
            text(s, 0.6, 0.55, 8.8, 1.4, d["title"], size=38, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.BOTTOM)
            text(s, 0.6, 1.98, 8.8, 0.6, d.get("subtitle", ""), size=16, color=LEAF)
            box(s, 0.6, 2.7, 1.2, 0.05, LEAF)
            text(s, 0.6, 2.88, 8.6, 1.55, d.get("message", ""), size=15, color=WHITE)
            text(s, 0.6, 4.55, 8.8, 0.4, d.get("author", ""), size=11, color=PALE)
        elif t == "section":
            s = dark(prs, spec)
            up = 0.45 if len(d["title"]) > 44 else 0.0     # a title of two lines starts higher, clear of the message
            text(s, 0.6, 1.0 - up, 1.6, 1.2, d["number"], size=60, color=LEAF, font=HEAD, anchor=MSO_ANCHOR.BOTTOM)
            text(s, 0.6, 2.25 - up, 8.8, 0.9 + up, d["title"], size=30, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.TOP)
            if d.get("message"):
                text(s, 0.6, 3.25, 8.6, 1.5, d["message"], size=15, color=PALE)
        elif t == "stats":
            s = light(prs, spec, n, d["title"])
            stats = d["stats"]
            cw = 9.1 / len(stats)
            for i, st in enumerate(stats):
                x = 0.45 + i * cw
                box(s, x + 0.05, 1.35, cw - 0.2, 1.85, PALE)
                text(s, x + 0.15, 1.45, cw - 0.4, 0.8, st["value"], size=30, color=GREEN, font=HEAD,
                     anchor=MSO_ANCHOR.MIDDLE)
                text(s, x + 0.15, 2.25, cw - 0.4, 0.95, st["label"], size=11.5, color=INK)
            if d.get("text"):
                text(s, 0.45, 3.4, 9.1, 1.45, d["text"], size=14)
            source(s, d.get("source"))
        elif t == "points":
            s = light(prs, spec, n, d["title"])
            pts = d["points"]
            size = d.get("size") or {1: 20, 2: 19, 3: 17, 4: 15.5}.get(len(pts), 14)
            text(s, 0.55, 1.35, 8.9, 3.5, lead_paras(pts, size), size=size, space=d.get("space", 12))
            source(s, d.get("source"))
        elif t == "cards":
            s = light(prs, spec, n, d["title"])
            cards = d["cards"]
            k = len(cards)
            cols = d.get("cols") or (k if k <= 3 else (2 if k == 4 else 3))
            rows = -(-k // cols)
            top, bottom = 1.32, (3.75 if d.get("text") else 4.82)
            gap = 0.2
            cw = (9.1 - gap * (cols - 1)) / cols
            ch = (bottom - top - gap * (rows - 1)) / rows
            hs = d.get("head_size", 14 if rows == 1 else 13)
            ts = d.get("text_size", 12 if rows == 1 else 11.5)
            for i, cd in enumerate(cards):
                r, c = divmod(i, cols)
                x, y = 0.45 + c * (cw + gap), top + r * (ch + gap)
                box(s, x, y, cw, ch, PALE)
                paras = [[(cd["head"], True)]]
                body = cd["text"] if isinstance(cd["text"], list) else [cd["text"]]
                tb = text(s, x + 0.12, y + 0.1, cw - 0.24, ch - 0.2, paras + body, size=ts, space=5)
                p0 = tb.text_frame.paragraphs[0]
                for run in p0.runs:
                    run.font.size, run.font.color.rgb, run.font.name = Pt(hs), (GREEN if not cd.get("alert") else RED), HEAD
            if d.get("text"):
                text(s, 0.45, 3.9, 9.1, 0.95, d["text"], size=13)
            source(s, d.get("source"))
        elif t == "twocol":
            s = light(prs, spec, n, d["title"])
            bh = 2.75 if d.get("text") else 3.5
            for x, col in ((0.45, d["left"]), (5.05, d["right"])):
                box(s, x, 1.32, 4.5, bh, PALE)
                text(s, x + 0.15, 1.4, 4.2, 0.4, col["title"], size=14,
                     color=RGBColor.from_string(col["color"]) if col.get("color") else GREEN, font=HEAD)
                text(s, x + 0.15, 1.82, 4.2, bh - 0.55, lead_paras(col["items"], 12), size=d.get("size", 12), space=6)
            if d.get("text"):
                text(s, 0.45, 4.15, 9.1, 0.75, d["text"], size=d.get("text_size", 12.5))
            source(s, d.get("source"))
        elif t == "formula":
            s = light(prs, spec, n, d["title"])
            box(s, 0.45, 1.3, 9.1, 1.05, PALE)
            text(s, 0.6, 1.33, 8.8, 0.62, d["formula"], size=24, color=DARK, font="Cambria Math", align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
            if d.get("formula_note"):
                text(s, 0.6, 1.93, 8.8, 0.4, d["formula_note"], size=10.5, color=GREY, align=PP_ALIGN.CENTER)
            text(s, 0.55, 2.5, 8.9, 2.4, lead_paras(d["points"], 13), size=d.get("size", 13), space=8)
            source(s, d.get("source"))
        elif t == "chart":
            s = light(prs, spec, n, d["title"])
            pts = d.get("points", [])
            cw = 5.9 if pts else 9.1
            chh = 3.2 if d.get("caption") else 3.5
            add_chart(s, d["chart"], 0.45, 1.3, cw, chh)
            if d.get("caption"):
                text(s, 0.45, 1.3 + chh + 0.02, cw, 0.4, d["caption"], size=9.5, color=GREY)
            if pts:
                text(s, 6.55, 1.35, 3.0, 3.5, lead_paras(pts, 12), size=d.get("size", 12), space=9)
            source(s, d.get("source"))
        elif t == "figure":
            s = light(prs, spec, n, d["title"])
            pts = d.get("points", [])
            fw = 5.9 if pts else 9.1
            pic = s.shapes.add_picture(str(base / d["image"]), Inches(0.45), Inches(1.3), width=Inches(fw))
            maxh = Inches(3.25 if d.get("caption") else 3.55)
            if pic.height > maxh:
                ratio = maxh / pic.height
                pic.height, pic.width = int(pic.height * ratio), int(pic.width * ratio)
            if d.get("caption"):
                text(s, 0.45, 1.3 + pic.height / 914400 + 0.05, fw, 0.5, d["caption"], size=9.5, color=GREY)
            if pts:
                text(s, 6.6, 1.35, 2.95, 3.5, lead_paras(pts, 12.5), size=12.5, space=10)
            source(s, d.get("source"))
        elif t == "table":
            s = light(prs, spec, n, d["title"])
            rows = [d["header"]] + d["rows"]
            nrow, ncol = len(rows), len(d["header"])
            rh = d.get("row_height") or min(0.42, 3.3 / nrow)
            fs = d.get("font_size", 12)
            hh = d.get("header_height", rh)
            tbl = s.shapes.add_table(nrow, ncol, Inches(0.45), Inches(1.32), Inches(9.1), Inches(hh + rh * (nrow - 1))).table
            widths = d.get("widths") or [9.1 / ncol] * ncol
            for j, wj in enumerate(widths):
                tbl.columns[j].width = Inches(wj)
            for i, row in enumerate(rows):
                tbl.rows[i].height = Inches(hh if i == 0 else rh)
                for j, val in enumerate(row):
                    c = tbl.cell(i, j)
                    c.fill.solid()
                    c.fill.fore_color.rgb = BLUE if i == 0 else (PALE if i % 2 == 0 else WHITE)
                    tf = c.text_frame
                    tf.word_wrap = True
                    tf.paragraphs[0].text = ""
                    r = tf.paragraphs[0].add_run()
                    r.text = str(val)
                    r.font.size = Pt(fs if i else fs - 0.5)
                    r.font.bold = i == 0 or j == 0
                    r.font.name = BODY
                    r.font.color.rgb = WHITE if i == 0 else INK
                    c.margin_top = c.margin_bottom = Inches(0.03)
                    c.margin_left = c.margin_right = Inches(0.06)
                    c.vertical_anchor = MSO_ANCHOR.MIDDLE
            if d.get("note"):
                text(s, 0.45, d.get("note_y", 1.42 + hh + rh * (nrow - 1)), 9.1, 0.6, d["note"], size=11.5)
            source(s, d.get("source"))
        elif t == "closing":
            s = dark(prs, spec)
            text(s, 0.6, 0.3, 8.8, 0.8, d["title"], size=24, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
            for x, col in ((0.6, d["left"]), (5.15, d["right"])):
                text(s, x, 1.2, 4.25, 0.4, col["title"], size=14, color=LEAF, font=HEAD)
                text(s, x, 1.65, 4.25, 3.4, lead_paras(col["items"], 12), size=d.get("size", 12), color=WHITE, space=8)
        else:
            raise SystemExit(f"unknown slide type {t}")
        notes(s, d)

    prs.save(out)
    print(f"wrote {out}: {len(spec['slides'])} slides")


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
