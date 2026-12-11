"""Figures for the whole paper (RealWorldTaxTheoryParts1to3) and for its summary, drawn in one style.

Run from the paper folder:   python3 2.Source/make_figures_whole.py
Output:                      2.Source/figures/whole/*.png  (300 dpi, drawn at the PDF's text width,
                             so that the type prints at its true size)
                             1.Presentation/figures/summary/*.png  (the summary's less tall versions)
                             1.Presentation/figures/deck/*.png     (slide-shaped versions for the deck)

rent, top-rates, floor, reverse-wealth-tax and outcomes redraw the figures of notes 2.4, 2.5 and 2.6.
argument, elasticity-map, rules-timeline, funnel, features and able-willing are new. They show rankings, dates and
counts that are already in the paper's text and tables (named at each figure); nothing here is new evidence.
If the catalogue of note 2.6 changes, update COUNTS, FAMILIES and FEATURES below from its catalogue_stats.md.

Colors: the house blue, then orange and aqua from the validated categorical palette. The three pass the
chart validator for color-blind separation and the normal-vision floor. Orange and aqua are below 3:1 on
white, so every series is also labeled directly and no figure depends on color alone.
"""
import csv
import math
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib import patheffects as pe
from matplotlib.patches import FancyBboxPatch, Rectangle

HERE = Path(__file__).resolve().parent
OUT = HERE / "figures" / "whole"
OUT.mkdir(parents=True, exist_ok=True)
FONTS = HERE.parents[2] / "H Writing Instructions" / "Writing Standards" / "templates" / "_extensions" / "working-paper" / "fonts"
for f in FONTS.glob("SourceSans3-*.ttf"):
    fm.fontManager.addfont(str(f))
FAMILY = "Source Sans 3" if any(f.name == "Source Sans 3" for f in fm.fontManager.ttflist) else "DejaVu Sans"

BLUE, ORANGE, AQUA = "#1a5490", "#f47230", "#00b894"
BLUE_L, BLUE_XL, TINT = "#8fb3d9", "#c9d9ea", "#f3f6fa"
INK, MUTED, GRID, RULE = "#1f2a37", "#5f6b7a", "#e3e8ee", "#c9d3df"
RED, RED_M, RED_L, GREY = "#9e3520", "#d96b45", "#f6c4ae", "#9aa3ad"
W = 6.2   # inches: the text width of the PDF

plt.rcParams.update({
    "font.family": FAMILY, "font.size": 8.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": RULE, "axes.labelcolor": MUTED, "axes.labelsize": 8.5, "xtick.color": MUTED,
    "ytick.color": MUTED, "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.linewidth": 0.8,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 3, "ytick.major.size": 0,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300, facecolor="white")
    plt.close(fig)
    print("wrote", (OUT / f"{name}.png").relative_to(HERE.parent))


def ygrid(ax):
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------- rent: the law of rent (illustrative)
def rent():
    fig, ax = plt.subplots(figsize=(W, 2.75))
    names = ["A\n(best land)", "B", "C", "D", "E\n(the margin)"]
    rents = [40, 30, 20, 10, 0]
    xs = range(5)
    ax.bar(xs, [60] * 5, width=0.6, color=BLUE_XL, edgecolor="white", linewidth=1.5)
    ax.bar(xs, rents, bottom=[60] * 5, width=0.6, color=BLUE, edgecolor="white", linewidth=1.5)
    for x, r in zip(xs, rents):
        if r:
            ax.text(x, 60 + r / 2, f"Rent {r}" if x == 0 else str(r), ha="center", va="center", color="white",
                    fontsize=8.5, fontweight="semibold")
        ax.text(x, 30, "60", ha="center", va="center", color=INK, fontsize=8.5)
    ax.text(4, 64, "No rent", ha="center", va="bottom", color=MUTED, fontsize=8.5)
    ax.text(4.52, 30, "Wages and normal profit:\nthe same on every plot,\nset by what the worst\nland in use can pay",
            ha="left", va="center", color=INK, fontsize=8.5, linespacing=1.25)
    ax.text(4.52, 80, "Rent: what better\nland yields above\nthe margin", ha="left", va="center", color=BLUE,
            fontsize=8.5, fontweight="semibold", linespacing=1.25)
    ax.set_xticks(list(xs), names)
    ax.set_xlim(-0.55, 6.1)
    ax.set_ylim(0, 108)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_ylabel("Output per plot (illustrative)")
    ax.set_xlabel("Five plots of equal size, worked with the same labor and capital", labelpad=6)
    ax.xaxis.set_label_coords(0.37, -0.2)
    ygrid(ax)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    save(fig, "rent")


# ---------------------------------------------------------------- top rates: United States, 1940-2025
def top_rates():
    rows = list(csv.DictReader(open(HERE / "us_top_rates.csv", encoding="utf-8")))
    yr = [int(r["year"]) for r in rows]
    fig, ax = plt.subplots(figsize=(W, 2.9))
    ax.step(yr, [float(r["top_individual_rate"]) for r in rows], where="post", color=BLUE, lw=2)
    ax.step(yr, [float(r["corporate_top_rate"]) for r in rows], where="post", color=ORANGE, lw=2)
    ax.text(1966.5, 84, "Top personal income tax rate", color=BLUE, fontsize=9, fontweight="semibold")
    ax.text(1953, 38, "Top corporate income tax rate", color="#b8501a", fontsize=9, fontweight="semibold")
    ax.set_ylim(0, 100)
    ax.set_xlim(1940, 2026)
    ax.set_xticks(range(1940, 2021, 10))
    ax.set_ylabel("Percent")
    ygrid(ax)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    save(fig, "top-rates")


# ---------------------------------------------------------------- elasticity map (the ranking of Table 2)
def elasticity_map(name="elasticity-map", height=3.6):
    fig, ax = plt.subplots(figsize=(W, height))
    ax.add_patch(Rectangle((-0.5, -0.5), 4.6, 1.85, color=TINT, zorder=0))
    ax.text(-0.38, 1.17, "Hard to avoid: these bases can carry high rates", ha="left", va="center", color=BLUE,
            fontsize=8.5, fontweight="semibold")
    # (x: economic elasticity, y: avoidance elasticity, label, dx, dy, ha, va)
    pts = [
        (0.0, 0.1, "Land value", 0.12, 0.0, "left", "center"),
        (1.5, 0.1, "Consumption at destination", 0.0, -0.2, "center", "top"),
        (3.0, 0.1, "Carbon, charged upstream\n(a high response is the aim)", 0.0, 0.2, "center", "bottom"),
        (1.0, 1.85, "Natural-resource rent", -0.12, 0.0, "right", "center"),
        (1.5, 2.15, "Labor income of residents", 0.12, 0.0, "left", "center"),
        (2.0, 3.0, "Corporate profit at source", 0.12, 0.0, "left", "center"),
        (2.0, 4.0, "Mobile financial wealth", 0.12, 0.0, "left", "center"),
    ]
    for x, y, label, dx, dy, ha, va in pts:
        low = y < 1
        ax.plot([x], [y], "o", ms=8, color=BLUE if low else ORANGE, mec="white", mew=1.5, zorder=3)
        ax.text(x + dx, y + dy, label, ha=ha, va=va, color=INK, fontsize=8.5, linespacing=1.2)
    ax.set_xlim(-0.5, 4.1)
    ax.set_ylim(-0.5, 4.5)
    ax.set_xticks([0, 1, 2, 3], ["None", "Low", "Medium", "High"])
    ax.set_yticks([0.1, 2, 3, 4], ["Low", "Medium", "High", "Very high"])
    ax.set_xlabel("Economic elasticity: how much real behavior changes")
    ax.set_ylabel("Avoidance elasticity:\nhow far the reported base moves")
    ax.grid(color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    fig.tight_layout()
    save(fig, name)


# ---------------------------------------------------------------- floor: a top-up rule moves a haven's best rate
def floor():
    s, m = 20.0, 0.15          # semi-elasticity of booked profit to the haven's own rate; the minimum rate
    ts = [i / 1000 for i in range(0, 301)]
    no_rule = [t * math.exp(-s * t) for t in ts]
    rule = [t * math.exp(-s * max(t, m)) for t in ts]
    peak = max(no_rule)
    no_rule = [100 * v / peak for v in no_rule]
    rule = [100 * v / peak for v in rule]
    fig, ax = plt.subplots(figsize=(W, 3.0))
    ax.plot([100 * t for t in ts], no_rule, color=BLUE, lw=2)
    ax.plot([100 * t for t in ts], rule, color=ORANGE, lw=2, ls=(0, (5, 2)))
    ax.plot([100 / s], [100], "o", color=BLUE, ms=7, mec="white", mew=1.5)
    ax.plot([100 * m], [rule[int(m * 1000)]], "o", color=ORANGE, ms=7, mec="white", mew=1.5)
    ax.text(6.3, 99, "No rule: revenue peaks at a rate of 5 percent", color=BLUE, fontsize=9, fontweight="semibold",
            va="center")
    ax.text(16.0, rule[int(m * 1000)] + 3, "With a top-up to 15 percent collected elsewhere:\nrevenue peaks at 15 percent",
            color="#b8501a", fontsize=9, fontweight="semibold", va="bottom", linespacing=1.25)
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 112)
    ax.set_xlabel("The low-tax jurisdiction's own rate (percent)")
    ax.set_ylabel("Its revenue (peak without the rule = 100)")
    ygrid(ax)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    save(fig, "floor")


# ---------------------------------------------------------------- reverse wealth tax (rate 1 percent, allowance $1 million)
def reverse_wealth_tax(name="reverse-wealth-tax", height=2.9):
    rate, a = 0.01, 1.0
    ws = [i / 10 for i in range(0, 101)]
    resident = [1000 * rate * max(0.0, w - a) for w in ws]
    fig, axes = plt.subplots(1, 2, figsize=(W, height), sharey=True)
    panels = (
        (axes[0], [0.0 for _ in ws], "Standard wealth tax", "taxed by where the owner lives",
         "Owner leaves:\npays nothing", (5.3, 7)),
        (axes[1], [1000 * rate * w for w in ws], "Reverse wealth tax", "taxed by where the asset sits",
         "Owner leaves: pays\n\\$10,000 more a year", (0.4, 76)),
    )
    for ax, leaver, title, sub, note, pos in panels:
        ax.plot(ws, resident, color=BLUE, lw=2)
        ax.plot(ws, leaver, color=ORANGE, lw=2, ls=(0, (5, 2)))
        ax.text(0, 1.13, title, transform=ax.transAxes, color=INK, fontsize=9.5, fontweight="semibold")
        ax.text(0, 1.04, sub, transform=ax.transAxes, color=MUTED, fontsize=8.5)
        ax.text(6.3, 36, "Resident", color=BLUE, fontsize=9, fontweight="semibold")
        ax.text(*pos, note, color="#b8501a", fontsize=9, fontweight="semibold", linespacing=1.25)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 105)
        ax.set_xticks([0, 2, 4, 6, 8, 10])
        ax.set_xlabel("Wealth held in the country (\\$ million)")
        ygrid(ax)
        ax.spines["left"].set_visible(False)
    axes[0].set_ylabel("Annual tax (\\$ thousand)")
    fig.tight_layout(rect=(0, 0, 1, 0.97), w_pad=2.0)
    save(fig, name)


# ---------------------------------------------------------------- rules that spread, 2010-2028 (dates from the text of Section 3)
def rules_timeline(name="rules-timeline", height=4.9):
    # (year, label, side: 1 above the line or -1 below, alignment)
    lanes = [
        ("Value-added tax where the buyer is", "About 175 countries have a VAT", [
            (2015, "EU: digital services taxed\nwhere the customer is", 1, "center"),
            (2018, "US states may tax\nremote sellers", -1, "center"),
            (2021, "EU: all distance sales,\nthrough a one-stop shop", 1, "center")]),
        ("Reporting of bank accounts", "171 million accounts exchanged in 2024", [
            (2010, "US law: report, or lose\n30 percent of US payments", 1, "left"),
            (2014, "OECD common\nstandard", -1, "center"),
            (2017, "Automatic\nexchange begins", 1, "center"),
            (2024, "116 jurisdictions\nexchange", -1, "center")]),
        ("Minimum tax on profit", "50 domestic top-up taxes by May 2026", [
            (2021.8, "Agreement on\n15 percent", 1, "right"),
            (2022.95, "EU directive", -1, "center"),
            (2024, "Ireland and Switzerland\nraise their rates", 1, "left"),
            (2026.05, "US groups exempt\nfrom the backstop", -1, "center")]),
        ("Carbon priced at the border", "The United Kingdom links its system from 2028", [
            (2023.4, "EU regulation", 1, "center"),
            (2026.0, "In full force", -1, "center"),
            (2027.7, "First payment", 1, "center")]),
    ]
    fig, ax = plt.subplots(figsize=(W, height))
    gap = 1.5
    for i, (lane, result, events) in enumerate(lanes):
        y = (len(lanes) - 1 - i) * gap
        ax.plot([2009.3, 2028.9], [y, y], color=RULE, lw=1.2, zorder=1)
        ax.text(2009.3, y + 0.62, lane, color=BLUE, fontsize=9, fontweight="semibold", va="bottom")
        ax.text(2028.9, y + 0.62, result, color=MUTED, fontsize=8, va="bottom", ha="right", style="italic")
        for x, label, side, ha in events:
            ax.plot([x], [y], "o", ms=7, color=BLUE, mec="white", mew=1.5, zorder=3)
            dx = {"center": 0, "left": -0.25, "right": 0.25}[ha]
            ax.text(x + dx, y + side * 0.11, label, ha=ha, va="bottom" if side > 0 else "top", color=INK,
                    fontsize=7.8, linespacing=1.15)
    ax.set_xlim(2009.0, 2029.2)
    ax.set_ylim(-0.62, (len(lanes) - 1) * gap + 0.95)
    ax.set_xticks(range(2010, 2029, 2))
    ax.set_yticks([])
    for s in ("left", "top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    save(fig, name)


def rules_timeline_deck(name="rules-timeline", height=2.5):
    """The same four rules and dates as rules_timeline, laid out for a slide: the name of each rule sits to the left of
    its line and every label is one line."""
    # (year, label, side: 1 above the line or -1 below, alignment)
    lanes = [
        ("VAT where the buyer is", "About 175 countries have a VAT", [
            (2015, "EU: digital services", 1, "center"),
            (2018, "US states: remote sellers", -1, "center"),
            (2021, "EU: one-stop shop", 1, "center")]),
        ("Reporting of bank accounts", "171 million accounts in 2024", [
            (2010, "US reporting law", 1, "left"),
            (2014, "OECD standard", -1, "center"),
            (2017, "Exchange begins", 1, "center"),
            (2024, "116 jurisdictions", -1, "center")]),
        ("Minimum tax on profit", "50 domestic top-up taxes", [
            (2021.8, "15 percent agreed", -1, "right"),
            (2022.95, "EU directive", 1, "right"),
            (2024, "Ireland, Switzerland at 15%", 1, "left"),
            (2026.05, "US groups exempt", -1, "center")]),
        ("Carbon priced at the border", "UK links its system from 2028", [
            (2023.4, "EU regulation", 1, "center"),
            (2026.0, "In full force", -1, "center"),
            (2027.7, "First payment", 1, "center")]),
    ]
    fig = plt.figure(figsize=(W, height))
    ax = fig.add_axes([0.3, 0.115, 0.69, 0.875])
    for i, (lane, result, events) in enumerate(lanes):
        y = len(lanes) - 1 - i
        ax.plot([2009.3, 2029.0], [y, y], color=RULE, lw=1.2, zorder=1)
        ax.text(-0.42, y + 0.04, lane, color=BLUE, fontsize=9, fontweight="semibold", va="bottom",
                transform=ax.get_yaxis_transform())
        ax.text(-0.42, y - 0.06, result, color=MUTED, fontsize=8, va="top", style="italic",
                transform=ax.get_yaxis_transform())
        for x, label, side, ha in events:
            ax.plot([x], [y], "o", ms=7, color=BLUE, mec="white", mew=1.5, zorder=3)
            dx = {"center": 0, "left": -0.25, "right": 0.25}[ha]
            ax.text(x + dx, y + side * 0.13, label, ha=ha, va="bottom" if side > 0 else "top", color=INK,
                    fontsize=7.8)
    ax.set_xlim(2009.0, 2029.4)
    ax.set_ylim(-0.5, len(lanes) - 0.52)
    ax.set_xticks(range(2010, 2029, 2))
    ax.set_yticks([])
    for sp in ("left", "top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    save(fig, name)


# ---------------------------------------------------------------- the catalogue (counts as in the tables of Section 4)
COUNTS = {"D": 217, "E": 52, "R": 116, "N": 26, "W": 91, "X": 36, "T": 46}       # all 584 cases
FAMILIES = [   # family, D, E, R, N, W, X, T
    ("Progressive taxes", 35, 10, 29, 4, 23, 6, 10),
    ("Land and rent", 51, 15, 36, 5, 13, 12, 13),
    ("Fuel and other harms", 48, 17, 29, 11, 22, 4, 17),
    ("Integrated benefits", 61, 9, 17, 5, 26, 11, 3),
    ("Comparison group (VAT)", 22, 1, 5, 1, 7, 3, 3),
]
FEATURES = [   # group, [(label, cases, percent coded durable)], among the 502 cases tried whose fate is known
    ("How the payment is made", [("Withheld from pay or built into a price", 151, 66),
                                 ("Sent as a bill, or paid at the pump", 232, 28)]),
    ("Who lost", [("Many households, loss hidden", 75, 71), ("An organized sector", 134, 42),
                  ("Many households, loss visible", 132, 28)]),
    ("Administration", [("Ready to deliver", 329, 55), ("Partly ready", 122, 24), ("Not ready", 51, 12)]),
    ("Mandate", [("Agreed across parties", 60, 82), ("Promised in a manifesto", 98, 40),
                 ("Sprung as a surprise", 55, 27)]),
    ("Packaging", [("Swap: another tax cut, or revenue returned", 98, 44), ("A pure new burden", 254, 43)]),
]
AVERAGE = 43


def funnel(name="funnel", height=2.9):
    c = COUNTS
    total = sum(c.values())
    attempted = total - c["X"]
    enacted = attempted - c["W"]
    effect = enacted - c["N"]
    in_force = effect - c["R"]
    working = in_force - c["E"]          # durable, plus those too early to tell
    stages = [
        ("Recommended or proposed", total, 0, ""),
        ("Attempted by a government", attempted, c["X"], f"{c['X']} never attempted"),
        ("Enacted", enacted, c["W"], f"{c['W']} withdrawn or defeated"),
        ("Took effect", effect, c["N"], f"{c['N']} never implemented"),
        ("Still in force", in_force, c["R"], f"{c['R']} reversed"),
        ("Working as designed", working, c["E"], f"{c['E']} eroded"),
    ]
    fig, ax = plt.subplots(figsize=(W, height))
    for i, (stage, n, lost, note) in enumerate(stages):
        y = len(stages) - 1 - i
        last = i == len(stages) - 1
        if last:
            ax.barh(y, c["D"], height=0.6, color=BLUE, edgecolor="white", linewidth=1.5)
            ax.barh(y, c["T"], left=c["D"], height=0.6, color=BLUE_L, edgecolor="white", linewidth=1.5)
            ax.text(c["D"] - 8, y, f"{c['D']} durable", ha="right", va="center", color="white", fontsize=8.5,
                    fontweight="semibold")
            ax.text(c["D"] + c["T"] / 2, y, f"{c['T']}", ha="center", va="center", color=INK, fontsize=8)
        else:
            ax.barh(y, n, height=0.6, color=BLUE, edgecolor="white", linewidth=1.5)
            ax.text(n - 8, y, str(n), ha="right", va="center", color="white", fontsize=8.5, fontweight="semibold")
        if lost:
            ax.barh(y, lost, left=n, height=0.6, color=RED_L, edgecolor="white", linewidth=1.5)
            ax.text(n + lost + 8, y, note, ha="left", va="center", color=RED, fontsize=8.5)
        ax.text(-10, y, stage, ha="right", va="center", color=INK, fontsize=8.5)
    ax.text(c["D"] + c["T"] / 2, -0.62, "too early to tell", ha="center", va="center", color=MUTED, fontsize=8)
    ax.set_xlim(-190, 640)
    ax.set_ylim(-0.9, len(stages) - 0.45)
    ax.axis("off")
    fig.tight_layout(pad=0.3)
    save(fig, name)


def outcomes(name="outcomes", height=3.0):
    order = [("Durable", BLUE), ("Eroded", BLUE_L), ("Reversed", RED), ("Never implemented", RED_M),
             ("Withdrawn or defeated", RED_L), ("Not attempted", GREY)]
    fig, ax = plt.subplots(figsize=(W, height))
    for i, row in enumerate(FAMILIES):
        y = len(FAMILIES) - 1 - i
        left = 0
        for (label, col), v in zip(order, row[1:7]):
            ax.barh(y, v, left=left, height=0.58, color=col, edgecolor="white", linewidth=1.5)
            if v >= 9:
                dark = col in (BLUE, RED, RED_M, GREY)
                ax.text(left + v / 2, y, str(v), ha="center", va="center", fontsize=8,
                        color="white" if dark else INK)
            left += v
        t = row[7]
        ax.text(left + 2, y, f"{left}   (+{t} too early to tell)", va="center", fontsize=8, color=MUTED)
        ax.text(-3, y, row[0], ha="right", va="center", fontsize=8.5, color=INK)
    ax.set_xlim(0, 178)
    ax.set_ylim(-0.6, len(FAMILIES) - 0.4)
    ax.set_yticks([])
    ax.set_xlabel("Number of cases")
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    handles = [Rectangle((0, 0), 1, 1, color=col) for _, col in order]
    ax.legend(handles, [l for l, _ in order], ncol=3, loc="upper center", bbox_to_anchor=(0.42, -0.2),
              frameon=False, fontsize=8, handlelength=1.1, handleheight=1.0, columnspacing=1.6, labelcolor=INK)
    fig.tight_layout()
    save(fig, name)


def features(name="features", groups=None, height=None, left=0.5):
    groups = groups or [g for g, _ in FEATURES]
    data = [(g, rows) for g, rows in FEATURES if g in groups]
    n_rows = sum(len(r) for _, r in data) + len(data) * 0.75
    fig, ax = plt.subplots(figsize=(W, height or (0.5 + 0.27 * n_rows)))
    y = 0.0
    ticks = []
    for g, rows in data:
        ax.text(-(left - 0.0247) / (0.985 - left), y, g, ha="left", va="center", fontsize=8.5, fontweight="semibold",
                color=BLUE, transform=ax.get_yaxis_transform())
        y -= 0.85
        for label, cases, pct in rows:
            ax.barh(y, pct, height=0.62, color=BLUE, edgecolor="white", linewidth=1.5)
            ax.text(pct + 1.2, y, f"{pct}%", va="center", ha="left", fontsize=8.5, color=INK, fontweight="semibold",
                    path_effects=[pe.withStroke(linewidth=2.5, foreground="white")])
            ax.text(-1.5, y, label, va="center", ha="right", fontsize=8.5, color=INK)
            ax.text(113, y, f"{cases} cases", va="center", ha="right", fontsize=7.5, color=MUTED)
            ticks.append(y)
            y -= 1.0
        y -= 0.1
    top, bottom = 0.6, y + 0.55
    ax.plot([AVERAGE, AVERAGE], [bottom, top - 0.9], color=ORANGE, lw=1.2, ls=(0, (4, 2)), zorder=0)
    ax.text(AVERAGE, bottom - 0.15, f"All reforms tried: {AVERAGE}%", ha="center", va="top", fontsize=8,
            color="#b8501a", fontweight="semibold")
    ax.set_xlim(0, 113)
    ax.set_ylim(bottom - 1.0, top)
    ax.set_yticks([])
    ax.set_xticks([])
    for s in ("left", "bottom"):
        ax.spines[s].set_visible(False)
    fig.subplots_adjust(left=left, right=0.985, top=0.99, bottom=0.01)
    save(fig, name)


# ---------------------------------------------------------------- the argument in three steps (overview)
def argument():
    fig, ax = plt.subplots(figsize=(W, 3.1))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    steps = [
        ("STEP 1  ·  SECTION 2", "What to tax", "Rent and harm, on bases that cannot leave",
         ["Land, natural resources and market power", "Carbon, congestion and other harms",
          "A simple, progressive system"]),
        ("STEP 2  ·  SECTION 3", "Who can collect it", "A government that is able and willing",
         ["Tax each base by residence, source or destination, whichever holds it",
          "A reverse wealth tax on land and other fixed assets",
          "Rules that one jurisdiction starts and others gain by copying"]),
        ("STEP 3  ·  SECTION 4", "How to get there", "Reforms that households do not meet as a bill",
         ["No visible cash loss on the first day", "An administration that is ready",
          "Agreement across parties"]),
    ]
    links = ["but the\nbase can\nleave", "and reform\nhas to\nsurvive"]
    w, gap, top, head = 27.5, 8.75, 98, 23
    for i, (label, title, answer, bullets) in enumerate(steps):
        x = i * (w + gap)
        ax.add_patch(FancyBboxPatch((x, 2), w, top - 2, boxstyle="round,pad=0,rounding_size=1.2", fc=TINT, ec="none"))
        ax.add_patch(FancyBboxPatch((x, top - head), w, head, boxstyle="round,pad=0,rounding_size=1.2", fc=BLUE, ec="none"))
        ax.add_patch(Rectangle((x, top - head), w, 4, fc=BLUE, ec="none"))
        ax.text(x + 2, top - 6.5, label, color="#c9d9ea", fontsize=6.8, fontweight="semibold", va="center")
        ax.text(x + 2, top - 15.5, title, color="white", fontsize=12, fontweight="semibold", va="center")
        ty = top - head - 6
        lines = textwrap.wrap(answer, 27)
        ax.text(x + 2, ty, "\n".join(lines), color=BLUE, fontsize=8.8, fontweight="semibold", va="top", linespacing=0.95)
        ty -= 5.4 * len(lines) + 3.4
        for b in bullets:
            lines = textwrap.wrap(b, 27)
            ax.text(x + 2, ty, "•", color=MUTED, fontsize=8.3, va="top")
            ax.text(x + 4.2, ty, "\n".join(lines), color=INK, fontsize=8.3, va="top", linespacing=0.95)
            ty -= 5.0 * len(lines) + 2.4
        if i < 2:
            cx = x + w + gap / 2
            ax.annotate("", xy=(cx + 3.3, top - head / 2), xytext=(cx - 3.3, top - head / 2),
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, mutation_scale=11))
            ax.text(cx, top - head - 6, links[i], color=MUTED, fontsize=7.6, ha="center", va="top", style="italic",
                    linespacing=0.95)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    save(fig, "argument")


# ---------------------------------------------------------------- able and willing (the four cases of Table 5)
def able_willing():
    fig, ax = plt.subplots(figsize=(W, 3.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    cells = {
        (0, 1): ("Able and willing: the tax works", BLUE, "white",
                 ["Land, taxed by the jurisdiction where it lies", "VAT, charged where the buyer is",
                  "Norway's 78 percent tax on petroleum profit", "Fuel duty at the pump"]),
        (1, 1): ("Able but unwilling", TINT, INK,
                 ["Ireland went to court to avoid receiving €13 billion from Apple",
                  "A haven that books another country's profit", "England still taxes homes on 1991 values"]),
        (0, 0): ("Willing but unable", TINT, INK,
                 ["A country that taxes the worldwide wealth of residents who can leave",
                  "A country that taxes at source the profit a multinational books elsewhere"]),
        (1, 0): ("Neither: nothing is collected", "#e9edf2", INK,
                 ["Fuel for international shipping and aviation",
                  "Offshore accounts, before automatic exchange began in 2017"]),
    }
    x0, y0, w, h, pad = 9, 2, 44.5, 44, 1.2
    for (cx, cy), (title, fill, ink, lines) in cells.items():
        x, y = x0 + cx * (w + pad), y0 + cy * (h + pad)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fill, ec="none"))
        ax.text(x + 2.5, y + h - 5, title, color=ink if fill == BLUE else BLUE, fontsize=9.5, fontweight="semibold",
                va="center")
        ty = y + h - 12.5
        for line in lines:
            wrapped = textwrap.wrap(line, 46)
            ax.text(x + 2.5, ty, "•", color=ink, fontsize=8.5, va="top")
            ax.text(x + 5, ty, "\n".join(wrapped), color=ink, fontsize=8.5, va="top", linespacing=1.2)
            ty -= 4.7 * len(wrapped) + 2.0
    ax.text(x0 + w / 2, 96.5, "The government is willing", ha="center", color=MUTED, fontsize=8.5)
    ax.text(x0 + w + pad + w / 2, 96.5, "The government is unwilling", ha="center", color=MUTED, fontsize=8.5)
    ax.text(4.5, y0 + h + pad + h / 2, "Able to collect", rotation=90, ha="center", va="center", color=MUTED, fontsize=8.5)
    ax.text(4.5, y0 + h / 2, "Unable to collect", rotation=90, ha="center", va="center", color=MUTED, fontsize=8.5)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    save(fig, "able-willing")


# ---------------------------------------------------------------- the figures of the short summary
SUMMARY = HERE.parent / "1.Presentation" / "figures" / "summary"
SUMMARY_FIGURES = ["argument", "elasticity-map", "able-willing", "reverse-wealth-tax", "rules-timeline", "funnel",
                   "features"]


def summary_set():
    """The summary (1.Presentation/Summary-RealWorldTaxTheory.qmd) uses the same drawings as the paper, some of them
    less tall so that seven fit in six pages. They are written beside the summary because the PDF typesetter reads
    images only from the document's own folder."""
    import shutil
    global OUT
    paper, OUT = OUT, SUMMARY
    SUMMARY.mkdir(parents=True, exist_ok=True)
    elasticity_map(height=3.1)
    reverse_wealth_tax(height=2.75)
    rules_timeline(height=4.6)
    funnel(height=2.45)
    features(height=3.85)
    OUT = paper
    for name in ("argument", "able-willing"):
        shutil.copyfile(OUT / f"{name}.png", SUMMARY / f"{name}.png")


# ---------------------------------------------------------------- the figures of the slide deck
DECK = HERE.parent / "1.Presentation" / "figures" / "deck"


def deck_set():
    """The deck (1.Presentation/slides.json) shows five of the drawings across a full slide. They are drawn 6.5 inches
    wide and about 2.5 high and placed 9.1 inches wide, so 8.5 point type shows at about 12 point. The type is Carlito,
    which has the metrics of the deck's Calibri, and the shaded band takes the deck's pale green."""
    global OUT, W, TINT
    paper = (OUT, W, TINT)
    OUT, W, TINT = DECK, 6.5, "#EEF3EE"
    DECK.mkdir(parents=True, exist_ok=True)
    family = "Carlito" if any(f.name == "Carlito" for f in fm.fontManager.ttflist) else FAMILY
    with plt.rc_context({"font.family": family}):
        elasticity_map(height=2.5)
        rules_timeline_deck(height=2.5)
        funnel(height=2.3)
        outcomes(height=2.5)
        features(groups=[g for g, _ in FEATURES if g != "Packaging"], height=2.5, left=0.4)
    OUT, W, TINT = paper


if __name__ == "__main__":
    argument()
    rent()
    top_rates()
    elasticity_map()
    floor()
    reverse_wealth_tax()
    rules_timeline()
    funnel()
    outcomes()
    features()
    able_willing()
    summary_set()
    deck_set()
