"""Political feasibility side of note 6.9.

Starts from the PriceFeasibility screen of paper 6.5 (2.Source/pricing_screen.py: limits F1 to F3
on a carbon tax and a feebate), and adds what a financial mechanism changes: the tariff, incumbents'
output and the host's guarantee payments. Limits are illustrative: no data set gives them.
"""
import csv, math
from pathlib import Path
import numpy as np
from scipy.stats import norm

# paper 6.5's stylized power sector
S_MAX, TAU_SW, E_AVG, E_HI, PHI, P_RES, P_W, ELAST, B40, PHASE = .40, 40., .60, .95, .6, 150., 90., .3, .03, 3
# added here (STYLIZED)
SALES = 10.0                 # TWh a year sold in each country
GDP = 50_000.0               # $m
U0 = 120.0                   # average cost of supply, $/MWh
GAP0 = 0.24/1.24             # share of cost not recovered where no country figure exists: tariffs 24% too low (Trimble et al. 2016, median)
AVOID = 50.0                 # running cost of the fossil power displaced, $/MWh
PU0 = 0.15/1.15              # arrears at that gap (paper 3.1)
BETA = (norm.ppf(PU0)-norm.ppf(.05))/GAP0   # full cost recovery would cut arrears to 5% of years
LIMITS = dict(F1=10., F2=.5, F3=15., F4=.25)


GAPS = {r["iso"]: float(r["own_gap"]) for r in csv.DictReader(open(Path(__file__).resolve().parent/"country_gaps.csv"))}   # note 6.10: gap on the utility's own costs, 15 countries


def gap0(iso, other=GAP0): return GAPS.get(iso, other)


def arrears(gap): return float(norm.cdf(norm.ppf(PU0)+BETA*(gap-GAP0)))


def screen(tt, tf, relief=0.0, displaced=0.0):
    """F1-F3 and abatement for a tax tt and feebate tf ($/t). relief: cut in the tariff from cheaper
    finance, $/MWh of all sales. displaced: share of sales that new plants take from incumbents."""
    a_sub = S_MAX*(1-math.exp(-(tt+tf)/TAU_SW)); up = PHI*E_AVG*tt-relief
    dp = up/P_RES; e = 1-(1-a_sub)*(1-ELAST*max(dp, 0))
    f3 = 100*(tt*E_HI*(1-PHI)+tf*(E_HI-E_AVG)+displaced*(P_W-AVOID))/P_W
    return 100*e, 100*dp/PHASE, 100*B40*dp, f3


def best(limits=LIMITS, tax_only=False, **kw):
    top = (-1,)
    for tt in range(201):
        for tf in range(1 if tax_only else 201):
            e, f1, f2, f3 = screen(tt, tf, **kw)
            if f1 <= limits["F1"] and f2 <= limits["F2"] and f3 <= limits["F3"] and e > top[0]+1e-12:
                top = (e, tt, tf, f1, f2, f3)
    return top


def gap(solar_cost, sigma, tax=0.0, rise=0.0):
    """Share of cost not recovered. solar_cost in $/MWh; rise = allowed tariff increase (fraction)."""
    u = U0+sigma*(solar_cost-AVOID)+PHI*E_AVG*tax
    return max(0.0, 1-U0*(1-GAP0)*(1+rise)/u)


def fixed_point(haircut, base_cost, sigma, start, rise=0.0, tax=0.0, tol=1e-10):
    """Arrears p solve p = arrears(gap(base_cost/(1-haircut(p)))). Returns p and the path."""
    p, path = start, [start]
    for _ in range(500):
        new = arrears(gap(base_cost/(1-haircut(p)), sigma, tax, rise)); path.append(new)
        if abs(new-p) < tol: break
        p = new
    return new, path
