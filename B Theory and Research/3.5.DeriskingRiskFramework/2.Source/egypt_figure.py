"""Figure for the Egypt section: dollar value of the pound after inflation."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from egypt import real_index, m
INK, MUT, GRID, BLUE = "#191919", "#666666", "#e1e0d9", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT})
R = real_index(); y = list(R); base = sum(R.values())/len(R); v = [100*R[t]/base for t in y]
fig, ax = plt.subplots(figsize=(6.4, 2.9)); ax.plot(y, v, color=BLUE, lw=2)
for a, b, x, yy, ha in ((2000, 2003, 2002.4, 110, "left"), (2015, 2017, 2016.8, 128, "left"), (2021, 2024, 2025.7, 112, "right")):
    ax.axvspan(a, b, color="#f0efec", zorder=0); ax.text(x, yy, f"{100*(R[b]/R[a]-1):.0f}%".replace("-", "−"), fontsize=9, weight="bold", ha=ha)
ax.set_ylim(0, 160); ax.set_xlim(1990, 2026); ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_ylabel("Average 1990–2025 = 100", fontsize=8)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
fig.savefig(m.HERE/"figures/fig4-egypt-pound.png", dpi=200, bbox_inches="tight", facecolor="white")
