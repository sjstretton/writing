"""Figure for the ten-country section: what the guarantee saves against what the host pays. Run countries.py first."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent
R = {(a, b): float(c) for a, b, c in list(csv.reader(open(H/"countries_results.csv")))[1:]}
INK, MUT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e1e0d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK})
P = "inputs and host: "; N = sorted((k[0][len(P):] for k in R if k[0].startswith(P) and k[1] == "host"), key=lambda n: R[P+n, "host"]/R[P+n, "payment"])
fig, ax = plt.subplots(figsize=(6.4, 3.9)); h = .36
for i, n in enumerate(N[::-1]):
    for k, dy, c in (("saving", .19, BLUE), ("host", -.19, ORANGE)):
        v = 100*R[P+n, k]/R[P+n, "payment"]; ax.barh(i+dy, v, h, color=c, label={"saving": "Saved by the guarantee", "host": "Paid by the host for its utility"}[k] if i == 0 else None)
        ax.text(v+.7, i+dy, f"{v:.0f}", va="center", fontsize=8)
ax.set_yticks(range(10), N[::-1]); ax.tick_params(length=0); ax.set_xlabel("Percent of contract payments, expected", fontsize=8)
ax.xaxis.grid(True, color=GRID, lw=.7); ax.set_axisbelow(True); ax.set_xlim(0, 68); ax.legend(frameon=False, fontsize=8, loc="center right")
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
fig.savefig(H/"figures/fig6-countries.png", dpi=200, bbox_inches="tight", facecolor="white")
