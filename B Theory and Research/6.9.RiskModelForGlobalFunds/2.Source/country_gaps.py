"""Section 12.1: the cost gaps of note 6.10 in place of one gap for every country. Writes country_results.csv. Under half a minute."""
import csv
import numpy as np
from scipy.stats import norm
from risk_engine import *
import feasibility as F
from scale import BASE
from run import value
TEN = "NGA IDN GHA BGD EGY ZAF IND KEN PAK BRA".split()        # the ten countries of note 3.5
NOTE35 = dict(NGA=.90, GHA=.50, BGD=.50, PAK=.50, EGY=.20, KEN=.20, IND=.20, ZAF=.05, IDN=.05, BRA=.05)   # arrears rates judged there from payment records
rows = []
def put(k, v, u=""): rows.append((k, f"{v:.5g}", u)); print(f"{k}: {v:.4g} {u}")


def program(pU, tag):
    d = scenarios(World(pU=tuple(pU), sims=40_000)); f, h, n = (settle(d, m) for m in (BASE, Mechanism("h"), Mechanism("n", host_backs=False)))
    put(f"{tag}: mean arrears", 100*np.mean(pU), "% of years"); put(f"{tag}: capital", f["K"], "$m"); put(f"{tag}: expected loss", f["el"], "$m/yr"); put(f"{tag}: host pays", f["host"], "$m/yr")
    put(f"{tag}: net against no backing", value(f, n)[1], "$m/yr"); put(f"{tag}: net against host guarantee", value(f, h)[1], "$m/yr")


def slope(gaps, judged):
    """Least squares of the judged arrears rates (as normal scores) on the gaps: slope, standard error."""
    x, y = np.array(gaps), norm.ppf(judged); X = np.c_[np.ones_like(x), x]; b = np.linalg.solve(X.T@X, X.T@y); e = y-X@b
    return b[1], np.sqrt(e@e/(len(x)-2)*np.linalg.inv(X.T@X)[1, 1])


if __name__ == "__main__":
    v = sorted(F.GAPS.values()); put("countries with a gap on own costs", len(v)); put("median gap", 100*np.median(v), "%"); put("median gap, ten countries", 100*np.median([F.GAPS[i] for i in TEN]), "%")
    for i in TEN: put(f"{i}: arrears from its gap", 100*F.arrears(F.GAPS[i]), "% of years"); put(f"{i}: arrears judged in note 3.5", 100*NOTE35[i], "% of years")
    program([F.PU0]*10, "one gap of 19%"); program([F.arrears(F.GAPS[i]) for i in TEN], "ten countries' own gaps"); program([NOTE35[i] for i in TEN], "arrears judged in note 3.5")
    for lab, over in (("gaps as reported", {}), ("Indonesia's gap set to zero, as its budget pays", dict(IDN=0.))):
        g = [over.get(i, F.GAPS[i]) for i in TEN]; b, s = slope(g, [NOTE35[i] for i in TEN]); put(f"slope fitted to note 3.5, {lab}", b); put(f"standard error, {lab}", s)
    with open("country_results.csv", "w", newline="") as fh: w = csv.writer(fh, lineterminator="\n"); w.writerow(["quantity", "value", "unit"]); w.writerows(rows)
