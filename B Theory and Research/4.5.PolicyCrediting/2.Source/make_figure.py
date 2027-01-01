"""Figure 1, from belief_curve.csv (output of report_tests.py in the Sovereign Incentives Model). python3 make_figure.py"""
import csv
from pathlib import Path
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent; r = [[float(v) for v in x] for x in list(csv.reader(open(H/'belief_curve.csv')))[1:]]; x, a, b = zip(*r)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'text.color': '#222', 'axes.labelcolor': '#555', 'xtick.color': '#555', 'ytick.color': '#555'})
f, ax = plt.subplots(figsize=(6, 3.4)); ax.axhline(0, color='#888', lw=1); ax.axvline(5, color='#bbb', lw=1)
for y, c, n in ((a, '#257de0', 'Measured chance of\nlosing office'), (b, '#f47230', 'Leader who never\nexpects to lose office')):
    ax.plot(x, y, color=c, lw=2, marker='o', ms=5, mec='white', mew=1); ax.annotate(n, (50, y[-1]), xytext=(8, 0), textcoords='offset points', va='center')
ax.annotate('Belief is right', (5, 520), xytext=(5, 0), textcoords='offset points', va='center', color='#555')
ax.set(xlim=(0, 51), ylim=(-1000, 600), xlabel='Yearly chance of a scheme that leaders believe, %', ylabel='Extra cuts to 2050, Mt CO\u2082'); ax.grid(axis='y', color='#e8e8e8', lw=.8); ax.set_axisbelow(True)
ax.yaxis.set_major_formatter(lambda v, p: f'{v:,.0f}'.replace('-', '\u2212')); [ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; ax.tick_params(length=0)
f.savefig(H/'figures/fig1-belief.png', dpi=200, bbox_inches='tight')
