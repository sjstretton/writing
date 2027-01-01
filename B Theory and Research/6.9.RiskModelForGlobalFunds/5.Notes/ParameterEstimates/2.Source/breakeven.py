"""Smallest standing at which a fund is worth having where the host already guarantees its utility. python3 breakeven.py <folder with risk_engine.py>"""
import sys
from rerun import *
def go(lab):
    c = CASES[lab]; E.LOAD.update(U=c["U"], S=c["S"], X=c["X"]); E.Q0, E.L_MDB = c["q0"], c["L"]; w = E.World(sims=SIM, pS=(c["pS"],), pX=(c["pX"],)); d = draw(w, c["persist"]); h, n = E.settle(d, E.Mechanism("h")), E.settle(d, E.Mechanism("n", host_backs=False))
    def val(v, ref):
        s = E.settle(d, E.Mechanism("f", cover=3, v=v)); return (ref["tariff"]-s["tariff"])*E.ENERGY*w.N*10-(s["host"]-ref["host"])-s["el"]-E.KAPPA*s["K"]
    lo, hi = 0., 1.
    for _ in range(8): m = (lo+hi)/2; lo, hi = (lo, m) if val(m, h) > 0 else (m, hi)
    return lab, round(hi, 2), round(val(1, n), 0), round(val(.22, n), 0), round(val(0, n), 0)
if __name__ == "__main__":
    with Pool(3) as p:
        for r in p.imap(go, ["6.9 as it stands", "all three", "all three, arrears last 4 years"]): print(r[0], "| break-even v", r[1], "| value where nothing backs the utility: v=1, 0.22, 0:", *r[2:])
