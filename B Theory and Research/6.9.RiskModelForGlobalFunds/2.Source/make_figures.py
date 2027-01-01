"""Figures for note 6.9. Reads results.csv (run run.py first)."""
import csv
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
H = Path(__file__).resolve().parent; (H/"figures").mkdir(exist_ok=True)
R = {r[0]: float(r[1]) for r in list(csv.reader(open(H/"results.csv")))[1:]}
INK, MUT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e1e0d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK, "axes.edgecolor": GRID})
save = lambda f, n: (f.savefig(H/"figures"/n, dpi=200, bbox_inches="tight", facecolor="white"), plt.close(f))

# 1. how the two models connect
f, ax = plt.subplots(figsize=(7.2, 3.1)); ax.set_xlim(0, 100); ax.set_ylim(0, 44); ax.axis("off")
def box(x, y, w, t, s, fc="#ffffff", ec=MUT):
    ax.add_patch(FancyBboxPatch((x, y), w, 13, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=1)); ax.text(x+w/2, y+8.6, t, ha="center", va="center", weight="bold", fontsize=8.4); ax.text(x+w/2, y+4.2, s, ha="center", va="center", fontsize=7.2, color=MUT)
def arr(a, b, t, x, y, ha="center"):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1, shrinkA=0, shrinkB=0)); ax.text(x, y, t, ha=ha, va="center", fontsize=7.2, color=MUT)
box(0, 29, 25, "Mechanism", "who pays, in what order"); box(37, 29, 26, "Risk model", "losses, capital, tariff", "#dcebfb", BLUE); box(75, 29, 25, "Value", "saving less public cost")
box(37, 1, 26, "Feasibility model", "limits on F1 to F4", "#fde7dc", ORANGE); box(75, 1, 25, "Policy mix", "best carbon price allowed")
arr((25, 35.5), (37, 35.5), "v, cover,\nlayers", 31, 39.6); arr((63, 35.5), (75, 35.5), "", 0, 0); arr((63, 7.5), (75, 7.5), "", 0, 0)
arr((54, 29), (54, 14), "tariff relief,\nhost payments", 55.5, 21.5, "left"); arr((46, 14), (46, 29), "cost recovery gap,\npolitical turnover", 44.5, 21.5, "right"); arr((87.5, 14), (87.5, 29), "", 0, 0)
save(f, "fig1-link.png")

# 2. capital against number of countries
f, axs = plt.subplots(1, 2, figsize=(7.4, 3.0)); ns = [1, 2, 5, 10, 20, 40]
for ax, key, t, top in zip(axs, ("counter-indemnified fund capital", "fund capital"), ("Counter-indemnified fund", "Ordinary fund (test)"), (190, 1050)):
    for k, c, lab in (("t4", ORANGE, "shocks strike together (t copula)"), ("Gaussian", BLUE, "standard (Gaussian copula)")):
        y = [R[f"{n} countries, {k}: {key}"] for n in ns]; ax.plot(range(6), y, color=c, lw=2, marker="o", ms=5, label=lab)
        for i in (3, 5): ax.annotate(f"{y[i]:,.0f}", (i, y[i]), xytext=(0, 7 if k == "t4" else -14), textcoords="offset points", ha="center", fontsize=8)
    ax.set_xticks(range(6), ns); ax.set_ylim(0, top); ax.set_xlabel("Countries sharing 10 gigawatts"); ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.set_title(t, fontsize=8.8, loc="left", color=INK); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
axs[0].set_ylabel("Capital, $ million"); axs[1].legend(frameon=False, loc="upper right", fontsize=7.5); f.tight_layout(w_pad=1.5); save(f, "fig2-capital.png")

# 3. net value of each mechanism against two starting points
names = [("Counter-indemnified fund, pledged accounts", "Counter-indemnified, pledged accounts"), ("Counter-indemnified fund, future-flow account", "Counter-indemnified, future flows"), ("Counter-indemnified fund", "Counter-indemnified fund, 3 years"), ("World Bank guarantee, 1 year", "Counter-indemnified fund, 1 year"), ("Future-flow account", "Ordinary fund, future flows"), ("Fund with pledged trust accounts", "Ordinary fund, pledged accounts"), ("Fund, first loss under notes", "First loss under notes"), ("Fund, ordinary creditor", "Ordinary fund"), ("Fund, no host indemnity", "No indemnity")]
f, axs = plt.subplots(1, 2, figsize=(7.4, 3.5), sharey=True)
for ax, ref, t in zip(axs, ("no backing", "host guarantee"), ("Where nothing backs the utility", "Where the host already guarantees it")):
    y = [R[f"{n}: net value against {ref}"] for n, _ in names]; ax.barh(range(len(y)), y, height=.55, color=[BLUE]*4+[ORANGE]*5); ax.axvline(0, color=MUT, lw=.8)
    for i, v in enumerate(y): ax.text(v+(4 if v >= 0 else -4), i, f"{v:+.0f}".replace("-", "−"), va="center", ha="left" if v >= 0 else "right", fontsize=8)
    ax.set_title(t, fontsize=8.8, loc="left", color=INK); ax.set_xlim((-75, 140) if ref == "no backing" else (-175, 45)); ax.set_xticks([]); ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
axs[0].set_yticks(range(len(names)), [l for _, l in names]); axs[0].invert_yaxis(); f.tight_layout(w_pad=1); save(f, "fig3-value.png")

# 4. what a dollar of each layer of virtual capital replaces
V = {r[0]: float(r[1]) for r in list(csv.reader(open(H/"float_results.csv")))[1:]}
rows = [("Cash paid in", 1.0), ("Callable, 2% chance of refusal", V["v=1, callable, chance of refusal 2%: cash replaced per $ pledged, first half"]), ("Callable, 10% chance of refusal", V["v=1, callable, chance of refusal 10%: cash replaced per $ pledged, first half"])]
for n, l in (("solar being built, guaranteed contracts", "Solar, contracts guaranteed"), ("clean power, insured countries", "Solar, contracts not guaranteed"), ("world equity", "World equity")):
    rows += [(l+", returns kept", V[f"v=1, {n}: cash replaced per $, returns kept, first half"]), (l+", returns paid out", V[f"v=1, {n}: cash replaced per $ pledged, first half"])]
f, ax = plt.subplots(figsize=(7.2, 3.1)); ax.barh(range(len(rows)), [v for _, v in rows], height=.58, color=[ORANGE if "paid out" in l else BLUE for l, _ in rows])
for i, (_, v) in enumerate(rows): ax.text(v+.012, i, f"{100*v:.0f} cents", va="center", fontsize=8)
ax.set_yticks(range(len(rows)), [l for l, _ in rows]); ax.invert_yaxis(); ax.set_xticks([]); ax.set_xlim(0, 1.6); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
save(f, "fig4-virtual.png")

# 5. a fund that absorbs the strain on the Bank's own loans, against the 20 percent capital rule
Z = {r[0]: float(r[1]) for r in list(csv.reader(open(H/"scale_results.csv")))[1:]}
cs = [("full value", "2.1 points or more"), ("saving of 1.4 points", "1.4 points"), ("host would guarantee anyway", "0.2 points (host guarantees anyway)"), ("cover adds nothing the host would miss", "nothing")]
a, b = [Z[f"{c}, 50 GW: fund in solar"] for c, _ in cs], [Z[f"{c}, 50 GW: fund in solar that absorbs the strain too"] for c, _ in cs]; rule = Z["full value, 50 GW: capital at 20% of the amount covered"]
f, ax = plt.subplots(figsize=(7.2, 2.6)); ax.barh(range(4), a, height=.5, color=BLUE, label="losses on the guarantees"); ax.barh(range(4), [y-x for x, y in zip(a, b)], left=a, height=.5, color=ORANGE, edgecolor="white", lw=1, label="added losses on the Bank's own loans")
for i, v in enumerate(b): ax.text(v+25, i, f"{v:,.0f}", va="center", fontsize=8)
ax.axvline(rule, color=INK, lw=1.2, ls=(0, (4, 3))); ax.text(rule-25, 2.15, f"20% of the amount\ncovered: {rule:,.0f}", ha="right", va="center", fontsize=8)
ax.set_yticks(range(4), [l for _, l in cs]); ax.set_ylabel("What the cover saves\non the cost of capital"); ax.invert_yaxis(); ax.set_xlim(0, 2750); ax.set_xticks([]); ax.tick_params(length=0); ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(.93, 1.0), fontsize=8)
for s in ax.spines.values(): s.set_visible(False)
save(f, "fig5-scale.png")
