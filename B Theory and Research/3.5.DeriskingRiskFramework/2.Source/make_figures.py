"""Figures for note 3.5. Reads results.csv (run model.py first)."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
H = Path(__file__).resolve().parent
R = {r[0]: float(r[1]) for r in list(csv.reader(open(H/"results.csv")))[1:]}
INK, MUT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e1e0d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT,
                     "xtick.color": MUT, "ytick.color": MUT, "axes.edgecolor": GRID})

# Figure 1: structure
fig, ax = plt.subplots(figsize=(7.2, 4.3)); ax.set_xlim(-1, 101); ax.set_ylim(2, 60); ax.axis("off")
def box(x, y, w, h, t, s="", fc="#ffffff", ec=MUT):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=1))
    ax.text(x+w/2, y+h/2+(2 if s else 0), t, ha="center", va="center", weight="bold", fontsize=8)
    if s: ax.text(x+w/2, y+h/2-2.6, s, ha="center", va="center", fontsize=7.2, color=MUT)
def arr(a, b, t="", dx=0, dy=1.6, ls="-", ha="center"):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1, ls=ls, shrinkA=0, shrinkB=0))
    if t: ax.text((a[0]+b[0])/2+dx, (a[1]+b[1])/2+dy, t, ha=ha, fontsize=7.2, color=MUT)
box(0, 25, 22, 12, "State utilities", "ten countries")
box(38, 25, 24, 12, "Intermediary", "one standard contract", fc="#dcebfb", ec=BLUE)
box(78, 25, 22, 12, "Solar plants", "private developers")
box(0, 48, 22, 11, "Host governments", "counter-guarantee")
box(38, 48, 24, 11, "World Bank", "guarantee, 1 to 3 years", fc="#dcebfb", ec=BLUE)
box(78, 3, 22, 11, "Note holders", "after plants run")
box(38, 3, 24, 11, "Currency pool", "swaps, matched loans")
arr((22, 31), (38, 31), "pay in local\ncurrency", dy=1.3); arr((62, 31), (78, 31), "pays on time", dy=1.3)
arr((50, 48), (50, 37), "pays arrears", dx=1.2, dy=-.5, ha="left")
arr((22, 53.5), (38, 53.5), "must repay", dy=1.2)
arr((11, 48), (11, 37), "stands behind", dx=1.2, dy=-.5, ha="left", ls="--")
arr((50, 14), (50, 25), "fixes the currency", dx=1.2, dy=-.5, ha="left")
arr((89, 14), (89, 25), "refinance debt", dx=-1.2, dy=-.5, ha="right")
fig.savefig(H/"figures/fig1-structure.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close()

# Figure 2: annual expected losses, by risk and bearer
items = [("World Bank, credit loss\n(record of a preferred creditor)", R["MDB record (v=1): expected loss"], BLUE),
         ("Stand-alone fund, credit loss\n(no relationship)", R["no relationship (stand-alone fund): expected loss"], BLUE),
         ("Whoever holds the currency risk\n(local-currency contract)", R["local-currency: expected currency loss (intermediary bears)"], BLUE),
         ("Host governments, arrears paid\nunder the counter-guarantee", R["host: expected payments under the guarantee"], BLUE)]
fig, ax = plt.subplots(figsize=(6.6, 2.7))
for i, (l, v, c) in enumerate(items[::-1]):
    ax.barh(i, v, .5, color=c); ax.text(v+1, i, f"${v:.1f}m" if v < 20 else f"${v:.0f}m", va="center", fontsize=9)
ax.set_yticks(range(4), [x[0] for x in items[::-1]], fontsize=8); ax.tick_params(length=0)
ax.set_xlim(0, 78); ax.set_xlabel("Expected cost, $ million a year (simulated)"); ax.grid(axis="x", color=GRID, lw=.7); ax.set_axisbelow(True)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
fig.savefig(H/"figures/fig2-losses.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close()

# Figure 3: pooling
n = [1, 5, 10, 20]
cr = [R[f"{k} countries: cushion under uncovered notes"] for k in n]
fx = [R[f"local-currency: 99.5% currency loss, pool of {k}"] for k in n]
fig, ax = plt.subplots(figsize=(6.2, 3.1))
for y, c, l in ((fx, ORANGE, "Currency loss"), (cr, BLUE, "Credit loss, no guarantee")):
    ax.plot(n, y, color=c, lw=2, marker="o", ms=7, mec="white", mew=1.5); ax.text(20.5, y[-1], l, va="center", fontsize=8.5)
    for k, v in zip(n, y): ax.text(k, v+1, f"{v:.0f}", ha="center", fontsize=8)
ax.set_xlim(0, 27); ax.set_ylim(0, 22); ax.set_yticks([0, 5, 10, 15, 20]); ax.set_xticks(n); ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xlabel("Countries in the pool"); ax.set_ylabel("99.5% loss, % of contract value (simulated)", fontsize=8)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
fig.savefig(H/"figures/fig3-pooling.png", dpi=200, bbox_inches="tight", facecolor="white")
