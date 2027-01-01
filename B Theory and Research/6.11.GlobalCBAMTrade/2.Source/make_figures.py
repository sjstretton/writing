"""Figures for note 6.11. Reads by_origin.csv and phi_sweep.csv, which steel/paper_results.py in the project's model folder writes."""
import csv
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent
rd = lambda f: list(csv.DictReader(open(H/f)))
INK, MUT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e1e0d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK, "axes.edgecolor": GRID})
def clean(ax, axis):
    ax.grid(axis=axis, color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
NAME = dict(TUR="Türkiye", IND="India", CHN="China", KOR="Korea", RUS="Russia", UKR="Ukraine", VNM="Vietnam", TWN="Taiwan", GBR="United Kingdom", JPN="Japan", EGY="Egypt", IDN="Indonesia")
d = [r for r in rd("by_origin.csv") if r["origin"] in NAME]; d.sort(key=lambda r: float(r["charged_intensity_plant"])-float(r["average_intensity"]), reverse=True)
f, ax = plt.subplots(figsize=(7, 4)); clean(ax, "x")
for i, r in enumerate(d):
    a, c = float(r["average_intensity"]), float(r["charged_intensity_plant"]); ax.plot([a, c], [i, i], color="#bdbcb4", lw=2, zorder=1)
    ax.scatter(a, i, s=60, color=BLUE, edgecolor="white", lw=1.5, zorder=2, label="Average of the origin's steel" if i == 0 else None)
    ax.scatter(c, i, s=60, color=ORANGE, edgecolor="white", lw=1.5, zorder=3, label="Charged at the EU border, plant by plant" if i == 0 else None)
ax.set_yticks(range(len(d)), [NAME[r["origin"]] for r in d]); ax.set_xlim(.6, 2); ax.set_xlabel("Tonnes of CO₂ per tonne of steel")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(.45, 1), ncol=2, fontsize=8.5)
f.savefig(H/"figures/fig1-origins.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(f)
s = rd("phi_sweep.csv"); x = [100*float(r["flat_share"]) for r in s]
f, ax = plt.subplots(figsize=(7, 3.4)); clean(ax, "y")
for k, c, n in (("average_mt", BLUE, "At origin averages"), ("charged_mt", ORANGE, "As charged, plant by plant")):
    y = [float(r[k]) for r in s]; ax.plot(x, y, color=c, lw=2); ax.scatter([x[-1]], [y[-1]], s=40, color=c, zorder=3); ax.text(x[-1]+2, y[-1], f"{n}\n{y[-1]:.0f} Mt", va="center", fontsize=8.5)
ax.set_ylim(0, 62); ax.set_xlim(0, 101); ax.set_xlabel("Share of carbon flat steel orders that scrap-based steel can fill, percent"); ax.set_ylabel("CO₂ in EU steel imports, Mt")
f.savefig(H/"figures/fig2-product-mix.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(f)
