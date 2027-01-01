"""Figure 1 and the appendix table of note 6.10, from results.csv. Needs matplotlib.

Prices that come from the commercial survey are left out of both, because this repo is public."""
import csv, sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = Path(__file__).parent; R = list(csv.DictReader(open(H/"results.csv"))); N = {"Democratic Republic of Congo": "DR Congo", "Trinidad and Tobago": "Trinidad & Tobago"}
X = [r for r in R if r["below_plant"] == "True"]; f = lambda r, k: float(r[k]); nm = lambda r: N.get(r["country"], r["country"])
X.sort(key=lambda r: f(r, "tariff")/f(r, "solar_plant"))
fig, ax = plt.subplots(figsize=(7, 6.6)); n = len(X); y = range(n)[::-1]
for i, r in zip(y, X): ax.plot([f(r, "tariff"), f(r, "cost")], [i, i], color="#cccccc", lw=2, zorder=1) if r["source"] != "survey" else None
for k, c, m, l in (("cost", "#f47230", "s", "Full cost of supply now"), ("solar_plant", "#00b894", "D", "New solar, at the plant"), ("tariff", "#257de0", "o", "Average tariff")):
    Q = [(f(r, k), i) for i, r in zip(y, X) if not (k == "tariff" and r["source"] == "survey")]
    ax.scatter([q[0] for q in Q], [q[1] for q in Q], s=42, color=c, marker=m, label=l, edgecolor="white", lw=1, zorder=3)
ax.set_yticks(list(y), [nm(r)+("" if r["all_prices_below_plant"] == "True" else " *") for r in X], fontsize=8.5); ax.set_xlim(0, 22.5); ax.set_ylim(-.7, n-.3); ax.set_xlabel("US cents per kWh", color="#666666")
ax.grid(axis="x", color="#eeeeee"); ax.set_axisbelow(True); ax.tick_params(length=0, colors="#191919")
for s in ax.spines.values(): s.set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(.45, 1.06), ncol=3, frameon=False, fontsize=8.5); fig.tight_layout(); fig.savefig(H/"figures/fig1-gap.png", dpi=200)
L = ["| Country | Price source | Tariff | Full cost | Gap | Solar | Delivered | $ billion |", "|:---------------------|:-------------|--------:|----------:|---------:|----------:|------------:|------------:|"]
for r in sorted([r for r in R if r["robust"] == "True"], key=lambda r: -f(r, "gap")):
    b = "**" if r["below_plant"] == "True" else ""
    L.append(f'| {b}{nm(r)}{b}{"" if r["both_costs"] == "True" else "†"} | {r["source"][:1].upper()+r["source"][1:]} | {"–" if r["source"] == "survey" else format(f(r,"tariff"), ".1f")} | {f(r,"cost"):.1f} | {100*f(r,"gap"):.0f}% | {f(r,"solar_plant"):.1f} | {f(r,"solar_delivered"):.1f} | {f(r,"gap_bn"):.1f} |')
(H/"table_countries.md").write_text("\n".join(L)+"\n")
