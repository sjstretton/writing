"""Figures for note 2.5. Both are stylized: computed from the formulas in the text, not from data.

Run from the paper folder:  python3 2.Source/make_figures.py

Colors: slots 1 and 2 of the validated categorical palette (blue, orange); identity is also carried by
direct labels and line style, so neither figure depends on color alone.
"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#222222", "#666666", "#E3E3E3"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#999999", "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED})

# ---------------------------------------------------------------- Figure 1: the floor changes the best response
# A small jurisdiction books profit that is very sensitive to its own rate t (semi-elasticity S):
#   base without a floor   B(t) = exp(-S t)
#   with a top-up to m collected elsewhere, a firm pays max(t, m) wherever it books, so B = B(max(t, m)).
S, M = 20.0, 0.15
ts = [i / 1000 for i in range(0, 301)]
no_floor = [t * math.exp(-S * t) for t in ts]
with_floor = [t * math.exp(-S * max(t, M)) for t in ts]
peak = max(no_floor)
no_floor = [100 * v / peak for v in no_floor]
with_floor = [100 * v / peak for v in with_floor]

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot([100 * t for t in ts], no_floor, color=BLUE, lw=2)
ax.plot([100 * t for t in ts], with_floor, color=ORANGE, lw=2, ls=(0, (5, 2)))
t0 = 1 / S
ax.plot([100 * t0], [100], "o", color=BLUE, ms=7, mec="white", mew=1.5)
ax.plot([100 * M], [with_floor[int(M * 1000)]], "o", color=ORANGE, ms=7, mec="white", mew=1.5)
ax.annotate("No top-up rule:\nrevenue peaks at 5 percent", (100 * t0, 100), xytext=(8.5, 92), color=INK, fontsize=9)
ax.annotate("Top-up to 15 percent collected\nelsewhere: revenue peaks at 15 percent",
            (100 * M, with_floor[int(M * 1000)]), xytext=(16.2, 44), color=INK, fontsize=9)
ax.set_xlim(0, 30); ax.set_ylim(0, 112)
ax.set_xlabel("The low-tax jurisdiction's own rate (percent)")
ax.set_ylabel("Its revenue (peak without the rule = 100)")
ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig("2.Source/figures/fig1-floor.png", dpi=200)

# ---------------------------------------------------------------- Figure 2: standard and reverse wealth tax
# Rate 1 percent, allowance $1 million. x: wealth held in the country ($ million). y: annual tax ($ thousand).
RATE, A = 0.01, 1.0
ws = [i / 10 for i in range(0, 101)]
resident = [1000 * RATE * max(0.0, w - A) for w in ws]
leaver_standard = [0.0 for w in ws]
leaver_reverse = [1000 * RATE * w for w in ws]

fig, axes = plt.subplots(1, 2, figsize=(7, 3.4), sharey=True)
for ax, leaver, title, note, pos in (
        (axes[0], leaver_standard, "Standard wealth tax\n(by where the owner lives)", "Leaves: pays nothing", (4.3, 5)),
        (axes[1], leaver_reverse, "Reverse wealth tax\n(by where the asset sits)", "Leaves: pays\n\\$10,000 more", (1.5, 62))):
    ax.plot(ws, resident, color=BLUE, lw=2)
    ax.plot(ws, leaver, color=ORANGE, lw=2, ls=(0, (5, 2)))
    ax.set_title(title, fontsize=9.5, color=INK, loc="left")
    ax.text(5.6, 33, "Resident", color=INK, fontsize=9, rotation=0)
    ax.text(pos[0], pos[1], note, color=INK, fontsize=9)
    ax.set_xlim(0, 10); ax.set_ylim(-3, 105)
    ax.set_xlabel("Wealth held in the country (\\$ million)")
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
axes[0].set_ylabel("Annual tax (\\$ thousand)")
fig.tight_layout(); fig.savefig("2.Source/figures/fig2-reverse-wealth-tax.png", dpi=200)
print("ok")
