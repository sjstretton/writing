"""Figures for note 2.4. Run from the paper folder: python3 2.Source/make_figures.py"""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

GREEN, BLUE, GREY = "#2E7D32", "#1F4E79", "#6B7B6E"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

rows = list(csv.DictReader(open("2.Source/us_top_rates.csv")))
yr = [int(r["year"]) for r in rows]
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.step(yr, [float(r["top_individual_rate"]) for r in rows], where="post", color=GREEN, lw=2, label="Top personal income tax rate")
ax.step(yr, [float(r["corporate_top_rate"]) for r in rows], where="post", color=BLUE, lw=2, label="Top corporate income tax rate")
ax.set_ylim(0, 100); ax.set_xlim(1940, 2025); ax.set_ylabel("Percent"); ax.grid(axis="y", color="#DDDDDD", lw=0.6)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout(); fig.savefig("2.Source/figures/fig1-us-top-rates.png", dpi=200)

fig, ax = plt.subplots(figsize=(7, 3.2))
plots = ["A (best)", "B", "C", "D", "E (margin)"]
ax.bar(plots, [60] * 5, color=BLUE, label="Wages and normal profit (set at the margin)")
ax.bar(plots, [40, 30, 20, 10, 0], bottom=[60] * 5, color=GREEN, label="Rent")
ax.set_ylabel("Output per acre (illustrative)"); ax.set_ylim(0, 115); ax.legend(frameon=False, loc="upper right")
fig.tight_layout(); fig.savefig("2.Source/figures/fig2-ricardian-rent.png", dpi=200)
print("ok")
