"""How often and how badly the World Bank goes unpaid compared with other creditors. python3 standing.py"""
import numpy as np, json
from estimate import load
rng = np.random.default_rng(0); P = load()
st = lambda a, b: sum(a <= v[0] <= b for x, s in P.values() for v in s)
print("debt crisis starts 1981-2023", st(1981, 2023), "1984-2024", st(1984, 2024), "; 1981-2000", st(1981, 2000), "2001-2023", st(2001, 2023))
def ratio(k, n, B=20000):   # chance q that a start leads to non-payment; Poisson for k, both uncertain
    a = rng.gamma(k+.5, 1, B)/rng.gamma(n+.5, 1, B); return round(k/n, 3), np.round(np.percentile(a, [5, 95]), 3)
print("IBRD events per crisis start", ratio(26, st(1981, 2023)), "GEMs", ratio(37.8, st(1984, 2024)))
L = np.array([.01, .3, .3, .9, .9, 1.5, 2., 2.2, 3.1, 3.3, 3.8, 4.2, 4.6, 4.9, 5.6, 9.5, 13.8, 14., 15.3, 30., 38.6, 58.5])
b = rng.choice(L, (20000, len(L))).mean(1); print("IBRD loss given default", L.mean(), np.median(L), np.percentile(b, [5, 95]))
# Bank of Canada - Bank of England 2026: governments in default by creditor (1981-2025)
rows = """1981,0,1,13,18,6|1982,0,1,20,26,5|1983,0,1,27,33,5|1984,1,1,26,36,6|1985,1,0,35,38,6|1986,0,0,33,42,5|1987,1,1,35,44,6|1988,7,6,35,45,4|1989,8,8,50,45,6|1990,9,5,46,48,4|1991,7,4,47,43,5|1992,9,6,45,47,7|1993,8,6,43,46,5|1994,7,7,46,40,6|1995,7,6,45,33,4|1996,7,6,44,31,4|1997,8,6,34,27,4|1998,8,7,33,27,6|1999,8,8,36,24,7|2000,7,7,51,20,8|2001,8,8,43,21,8|2002,7,11,43,22,9|2003,5,8,38,19,10|2004,5,8,35,19,13|2005,4,8,37,15,9|2006,5,8,34,14,5|2007,4,8,30,13,5|2008,4,4,28,10,8|2009,1,4,24,10,7|2010,1,5,23,10,8|2011,1,4,19,10,7|2012,1,6,16,10,8|2013,2,5,13,10,9|2014,1,5,12,10,5|2015,1,5,13,10,8|2016,1,5,12,11,11|2017,1,5,15,9,11|2018,1,5,17,9,9|2019,1,5,16,9,9|2020,1,5,29,7,10|2021,2,4,32,9,11|2022,4,4,25,11,17|2023,2,4,23,11,16|2024,2,3,24,9,11|2025,2,4,22,8,10"""
A = np.array([[float(v) for v in r.split(",")] for r in rows.split("|")]); y = A[:, 0]
for lo, hi in ((1981, 2000), (2001, 2025), (1981, 2025)):
    m = A[(y >= lo) & (y <= hi)].mean(0); print(lo, hi, "mean governments in default: IBRD %.1f IDA %.1f Paris Club %.1f bank loans %.1f bonds %.1f" % tuple(m[1:]), "IBRD/bank loans %.2f, IBRD/(loans or bonds: max, sum) %.2f %.2f" % (m[1]/m[4], m[1]/max(m[4], m[5]), m[1]/(m[4]+m[5])))
# arrears as a share of debt, 1979-2006 (Schlegl, Trebesch and Wright 2019); ordinary creditor = commercial banks
atd = dict(IMF=2.5, multilateral=3.0, bonds=5.4, bilateral=10.3, banks=14.7, trade=20.4); q0 = atd["multilateral"]/atd["banks"]; print("relative arrears, multilateral to banks", round(q0, 3))
for k, v in atd.items(): print(f"  {k}: implied standing v = {np.log(v/atd['banks'])/np.log(q0):.2f}")
# regression version: coefficients relative to bilateral (country and year effects), added to bilateral mean
co = dict(multilateral=(-8.08, 1.04), bonds=(.54, 2.10), banks=(7.59, 1.48)); s = {k: np.maximum(10.3+m+e*rng.standard_normal(40000), .2) for k, (m, e) in co.items()}
v = np.log(10.3/s["banks"])/np.log(s["multilateral"]/s["banks"]); print("bilateral v, regression", np.round(np.percentile(v, [5, 50, 95]), 2), "multilateral/banks", np.round(np.percentile(s["multilateral"]/s["banks"], [5, 50, 95]), 2))
d = [(v[0], v[1]-v[0]) for x, s_ in P.values() for v in s_ if v[0] <= 2017 and v[1] < 2025]
for lo, hi in ((1970, 1989), (1990, 2017)): z = [b for a, b in d if lo <= a <= hi]; print("years from default to restructuring", lo, hi, len(z), np.mean(z), np.median(z))
n = {k: 0 for k in range(-3, 4)}; tot = 0
for x, s_ in P.values():
    for v in s_:
        tot += 1
        for k in n: n[k] += v[0]+k in x
print("crash k years after a debt crisis starts:", {k: round(a/tot, 3) for k, a in n.items()}, tot, "any within one year", sum(any(abs(c-v[0]) <= 1 for c in x) for x, s_ in P.values() for v in s_)/tot)
