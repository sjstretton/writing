"""Figure 1 and the appendix table of note 6.10, from results.csv. Needs matplotlib."""
import csv, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = Path(__file__).parent; R = list(csv.DictReader(open(H/"results.csv"))); N = {"Democratic Republic of Congo": "DR Congo", "Trinidad and Tobago": "Trinidad & Tobago"}
X = [r for r in R if r["robust"] == "True"]; f = lambda r, k: float(r[k]); nm = lambda r: N.get(r["country"], r["country"])
X.sort(key=lambda r: f(r, "tariff")/f(r, "solar_plant"))
fig, ax = plt.subplots(figsize=(7, 8.2)); n = len(X); y = range(n)[::-1]
for i, r in zip(y, X): ax.plot([f(r, "tariff"), f(r, "cost")], [i, i], color="#cccccc", lw=2, zorder=1)
for k, c, m, l in (("cost", "#f47230", "s", "Full cost of supply now"), ("solar_plant", "#00b894", "D", "New solar, at the plant"), ("tariff", "#257de0", "o", "Average tariff")):
    ax.scatter([f(r, k) for r in X], list(y), s=42, color=c, marker=m, label=l, edgecolor="white", lw=1, zorder=3)
k = sum(r["below_plant"] == "True" for r in X); ax.axhline(n-k-.5, color="#666666", lw=.8, ls=(0, (4, 3)))
ax.text(22.3, n-k-.35, "above this line: tariff below solar at the plant", ha="right", va="bottom", fontsize=8, color="#666666")
ax.set_yticks(list(y), [nm(r) for r in X], fontsize=8.5); ax.set_xlim(0, 22.5); ax.set_ylim(-.7, n-.3); ax.set_xlabel("US cents per kWh", color="#666666")
ax.grid(axis="x", color="#eeeeee"); ax.set_axisbelow(True); ax.tick_params(length=0, colors="#191919")
for s in ax.spines.values(): s.set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(.45, 1.06), ncol=3, frameon=False, fontsize=8.5); fig.tight_layout(); fig.savefig(H/"figures/fig1-gap.png", dpi=200)
L = ["| Country | Tariff | Full cost | Gap | Solar | Delivered | $ billion |", "|:------------------------|----------:|----------:|---------:|----------:|------------:|------------:|"]
for r in sorted([r for r in R if r["robust"] == "True"], key=lambda r: -f(r, "gap")):
    b = "**" if r["below_plant"] == "True" else ""
    L.append(f'| {b}{nm(r)}{b} | {f(r,"tariff"):.1f} | {f(r,"cost"):.1f} | {100*f(r,"gap"):.0f}% | {f(r,"solar_plant"):.1f} | {f(r,"solar_delivered"):.1f} | {f(r,"gap_bn"):.1f} |')
(H/"table_countries.md").write_text("\n".join(L)+"\n")
