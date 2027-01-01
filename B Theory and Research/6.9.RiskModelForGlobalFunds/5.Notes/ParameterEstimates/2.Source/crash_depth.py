"""How deep are currency crashes in real terms, and how much is left later? World Bank yearly averages, 2015-2024. python3 crash_depth.py"""
import numpy as np
def rd(f): return {l[:3]: [None if x == "." else float(x) for x in l[4:].split()] for l in open(f) if l.strip()}
fx, cpi = rd("fx.txt"), rd("cpi.txt"); us = cpi["USA"]; D = []; rest = []; names = []
for k, v in fx.items():
    last = -9
    for t in range(1, 12):
        if k not in cpi or not v[t] or not v[t-1]: continue
        g = v[t]/v[t-1]-1; p = v[t-1]/v[t-2]-1 if t > 1 and v[t-2] else 0
        if g >= .3 and g-p >= .1 and t-last >= 5:
            last = t; r = 1.; path = []
            for s in range(t, min(12, t+4)):
                if v[s] is None or cpi[k][s] is None: break
                r *= (v[s-1]/v[s])*(1+cpi[k][s]/100)/(1+us[s]/100); path.append(1-r)
            if path: D.append(path); names.append(f"{k}{2014+t}")
pk = np.array([max(p[:2]) for p in D]); print(len(D), " ".join(names)); print("real fall, worst of first two years: mean %.2f median %.2f; 90%% range of mean" % (pk.mean(), np.median(pk)), np.round(np.percentile(np.random.default_rng(0).choice(pk, (9999, len(pk))).mean(1), [5, 95]), 2), "share of 15% or more", (pk >= .15).mean())
q = [(max(p[:2]), p[3]) for p in D if len(p) > 3]; a = np.array(q); print("left in the fourth year, share of the worst fall:", len(a), a[:, 1].sum()/a[:, 0].sum(), "so yearly", (a[:, 1].sum()/a[:, 0].sum())**(1/2.5))
