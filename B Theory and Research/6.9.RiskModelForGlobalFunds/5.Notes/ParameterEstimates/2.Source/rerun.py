"""What changes in note 6.9 if the estimates replace the assumptions. Uses its risk_engine.py and float_fund.py unchanged.
python3 rerun.py <folder with risk_engine.py>"""
import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, json
from dataclasses import replace
import risk_engine as E, float_fund as F
from multiprocessing import Pool
SIM = 30_000
OLD = dict(pS=.03, pX=.06, S=(.45, .65), X=(.55, .55), U=(.25, .60), q0=.0077/.03, L=.049, recU=.6, stop=.05, ret=.10, persist=False)
def b(r, a1, a2, b2): return (r-a1*a2)/b2
EST = dict(OLD, pS=.019, pX=.051, S=(.31, .65), X=(.31, .65), U=(.20, b(.50, .20, .31, .65)), q0=.34, L=.099)
CASES = {"6.9 as it stands": OLD, "rates only": dict(OLD, pS=.019, pX=.051), "links only": dict(OLD, S=EST["S"], X=EST["X"], U=EST["U"]), "Bank record only": dict(OLD, q0=.34, L=.099),
         "all three": EST, "all three, arrears last 4 years": dict(EST, persist=True), "as it stands, arrears last 4 years": dict(OLD, persist=True),
         "all three, utility-government link 0.3": dict(EST, U=(.20, b(.30, .20, .31, .65))), "all three, utility-government link 0.65": dict(EST, U=(.20, b(.65, .20, .31, .65))),
         "high end": dict(EST, pS=.032, pX=.069, S=(.45, .65), X=(.41, .60), U=(.245, b(.50, .245, .45, .65)), q0=.49, L=.153),
         "all three, utilities repay 88%": dict(EST, recU=.878), "solar: return 8%, market shut 15% of years": dict(EST, ret=.08, stop=.15), "solar: return 6%, market shut 30% of years": dict(EST, ret=.06, stop=.30), "solar: old links, return 8%, shut 15%": dict(OLD, ret=.08, stop=.15)}


def draw(w, persist, onset=.0375, leave=.25):
    if not persist: return E.scenarios(w)
    # same draws, but an episode of arrears starts with chance 3.75% a year and then lasts four years on average (13% of years in arrears)
    d = E.scenarios(replace(w, pU=(onset,))); rng = np.random.default_rng(123); S, T, N = d["short"].shape; on = d["short"] > 0
    arr = np.zeros((S, T, N), bool); st = rng.random((S, N)) < .13; rn = np.where(st, rng.geometric(leave, (S, N)), 0); run = np.zeros((S, T, N), np.int8)
    for t in range(T):
        st = on[:, t] | (st & (rng.random((S, N)) > leave)); rn = np.where(st, rn+1, 0); arr[:, t] = st; run[:, t] = np.minimum(rn, 100)
    d["short"] = (arr*np.where(d["inS"], 1-w.recUc, 1-w.recU)).astype(np.float32); d["run"] = run; return d


def one(item):
    lab, c = item; E.LOAD.update(U=c["U"], S=c["S"], X=c["X"]); E.Q0, E.L_MDB = c["q0"], c["L"]; F.STOP = c["stop"]
    w = E.World(sims=SIM, pS=(c["pS"],), pX=(c["pX"],), recU=c["recU"]); d = draw(w, c["persist"]); o = {}
    for k, m in {"v1": E.Mechanism("b", cover=3, v=1), "v0": E.Mechanism("f", cover=3, v=0), "v.22": E.Mechanism("g", cover=3, v=.22), "host": E.Mechanism("h")}.items():
        s = E.settle(d, m); o[k] = s
    val = lambda s: (o["host"]["tariff"]-s["tariff"])*E.ENERGY*w.N*10-(s["host"]-o["host"]["host"])-s["el"]-E.KAPPA*s["K"]
    r = dict(arrears=float((d["short"] > 0).mean()), **{f"{k} {q}": round(float(o[k][q]), 2) for k in ("v1", "v.22", "v0") for q in ("el", "K")}, cash=round(float(o["v1"]["cash"]), 0), **{f"value {k}": round(float(val(o[k])), 1) for k in ("v1", "v.22", "v0")})
    SB = "solar being built, guaranteed contracts"; F.ASSETS[SB] = (c["ret"], *F.ASSETS[SB][1:]); lo = o["v1"]["loss_y"]; B, R = F.returns(d, "bonds"), F.returns(d, SB)
    Sk = F.capital_needed(lo, B); H = Sk/2; Sh = F.solve(lambda s_: (~F.survives(lo, s_, H, np.cumprod(R, 1), F.BOND)).mean() <= F.ALPHA, 0, Sk, 25)
    r["solar $ counts for"] = round((Sk-Sh)/H, 2); r["market shut"] = round(float(F.pool(d, 50, 1, 5)[1].mean()), 3); r["solar fund, fee 2x"] = round(F.capital_needed(lo, R, 2*o["v1"]["el"]), 1)
    return lab, r


if __name__ == "__main__":
    with Pool(4) as p: res = dict(p.imap(one, CASES.items()))
    keys = list(next(iter(res.values()))); print("case".ljust(46), *[k[:11].rjust(11) for k in keys])
    for l, r in res.items(): print(l.ljust(46), *[f"{r[k]:11.3g}" for k in keys])
    json.dump(res, open("rerun.json", "w"), indent=1)
