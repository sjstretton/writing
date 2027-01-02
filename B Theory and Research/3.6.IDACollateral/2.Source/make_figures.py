"""Figures for note 3.6. python3 make_figures.py (reads results.csv for figure 2)."""
import csv, collateral as C, numpy as np
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent; (H/"figures").mkdir(exist_ok=True); R = {r[0]: float(r[1]) for r in list(csv.reader(open(H/"results.csv")))[1:]}
INK, MUT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e1e0d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK, "axes.edgecolor": GRID})
def clean(ax):
    ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
def save(f, n): f.tight_layout(); f.savefig(H/"figures"/n, dpi=200, facecolor="white"); plt.close(f)

f, ax = plt.subplots(figsize=(6.6, 3.5)); c = np.linspace(0, 250, 26)
for use, col, ls in (("loss", ORANGE, "-"), ("claim", BLUE, "-"), ("spend", MUT, "--")): ax.plot(c, [C.saving(500, x, C.IBRD, use) for x in c], color=col, lw=2, ls=ls)
ax.text(118, 104, "Parked: account pays\nthe lenders' loss", ha="right"); ax.text(252, 41, "Parked: account\npays down the loan\n(solid), or spent on\nreplacing market\ndebt (dashed)", va="center")
ax.plot([200], [70], "o", ms=8, color=INK); ax.text(207, 72, "World Bank estimate\nfor Kenya: \\$70m", va="center")
ax.set_xlim(0, 325); ax.set_xticks(range(0, 251, 50)); ax.set_ylim(0, 130); ax.set_xlabel(r"Credit behind a \$500 million market loan, \$ million", loc="left"); ax.set_ylabel("Saving, present value, $ million"); clean(ax); save(f, "fig1-kenya.png")

f, ax = plt.subplots(figsize=(6.6, 3.2)); g = [.1, .25, .5, .75, 1., 1.25, 1.5, 2.]
for k, col, xy in (("pooled", ORANGE, (.6, 103)), ("separate", BLUE, (.9, 72))):
    ax.plot([0]+g, [0]+[R[f"C: {k} accounts, {y} years: share of investors' risk charge removed"] for y in g], color=col, lw=2, marker="o", ms=5); ax.text(*xy, {"pooled": "One account for ten countries", "separate": "A separate account in each country"}[k])
ax.axhline(R["C: guarantee, 3 years: share of investors' risk charge removed"], color=MUT, lw=1, ls="--"); ax.text(.02, 97, "Three-year\nguarantee", color=MUT, va="bottom")
ax.set_ylim(0, 116); ax.set_yticks(range(0, 101, 25)); ax.set_xlim(0, 2.05); ax.set_xlabel("Money in the account, in years of contract payments per country"); ax.set_ylabel("Payment risk removed, %"); clean(ax); save(f, "fig2-solar.png")
