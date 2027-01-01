"""The main results under other parameters (note 6.9, Section 16).

main: the estimates used everywhere in the note. Source: 5.Notes/ParameterEstimates (supplement to this note).
Writes parameter_results.csv. python3 parameters.py (about two minutes).
"""
import csv
from contextlib import contextmanager
from pathlib import Path
import risk_engine as E, float_fund as FF, scale as S
from risk_engine import *
SB = S.SB
MAIN = dict(pS=P_CRISIS, pX=World.pX[0], **LOAD, q0=Q0, L=L_MDB, xloss=World.xloss, xkeep=World.xkeep, ret=FF.SOLAR, stop=FF.STOP, spell=None)
POOLED = dict(MAIN, q0=38/52, L=.049)                      # some 29 development banks, 1984-2024: 38 defaults for 52 debt crises, loss 4.9% (GEMs 2025)
ASSUMED = dict(pS=.03, pX=.06, S=(.45, .65), X=(.55, .55), U=(.25, .60), q0=.0077/.03, L=.049, xloss=1-1/1.48, xkeep=.75, ret=.10, stop=.05, spell=None)   # versions up to 0.5
HIGH = dict(MAIN, pS=.032, pX=.069, S=(.45, .65), X=(.41, .60), U=(.245, (.50-.245*.45)/.65), q0=.49, L=.153, xloss=.31, ret=.06, stop=.30)
ALONE = .22                                              # standing of lenders owned by other governments (weak evidence, range 0.15-0.4)
CASES = {"main": MAIN, "pooled record": POOLED, "arrears last four years": dict(MAIN, spell=4.), "assumptions of version 0.5": ASSUMED, "high end": HIGH}


@contextmanager
def using(c):
    """Put one set of numbers into the model, and take it out again."""
    old = dict(E.LOAD), E.Q0, E.L_MDB, FF.STOP, FF.ASSETS[SB], FF.WAIT
    E.LOAD.update({k: c[k] for k in "USX"}); E.Q0, E.L_MDB, FF.STOP = c["q0"], c["L"], c["stop"]; FF.ASSETS[SB] = (c["ret"], *FF.ASSETS[SB][1:]); FF.WAIT = c["ret"]+.0485
    try: yield lambda sims=40_000, **k: World(sims=sims, pS=(c["pS"],), pX=(c["pX"],), xloss=c["xloss"], xkeep=c["xkeep"], spell=c["spell"], **k)
    finally: E.LOAD.update(old[0]); E.Q0, E.L_MDB, FF.STOP, FF.ASSETS[SB], FF.WAIT = old[1:]


def net(s, o, N=10): return (o["tariff"]-s["tariff"])*ENERGY*N*10-(s["host"]-o["host"])-s["el"]-KAPPA*s["K"]


def run(c, put, lab):
    with using(c) as W:
        d = E.scenarios(W()); R = FF.returns(d, SB); st = lambda m: E.settle(d, m)
        host, none = st(Mechanism("h")), st(Mechanism("n", host_backs=False))
        for nm, v, cov in (("World Bank standing", 1., 3), ("fund alone", ALONE, 3), ("World Bank standing, cover for as long as arrears last", 1., 99)):
            s = st(Mechanism("m", cover=cov, v=v)); t = f"{lab}: {nm}"; put(f"{t}: expected loss", s["el"], "$m/yr"); put(f"{t}: capital", s["K"], "$m"); put(f"{t}: value, host guarantees", net(s, host), "$m/yr"); put(f"{t}: value, nothing backs", net(s, none), "$m/yr"); put(f"{t}: worst year of payments", s["cash"], "$m")
        s1 = st(S.BASE); val = lambda v: net(st(replace(S.BASE, v=v)), host); a, b = 0., 1.
        for _ in range(12): m = (a+b)/2; a, b = (a, m) if val(m) > 0 else (m, b)
        put(f"{lab}: standing at which cover breaks even, host guarantees", b); K0 = st(Mechanism("x", host_backs=False, cover=3))["K"]; put(f"{lab}: fund with no indemnity: capital", K0, "$m")
        claim = s1["claim"]; own = lambda o: float(own_standing((o["tariff"]-s1["tariff"])*ENERGY*10, claim)); pts = lambda t: 100*(wacc_of(t)-wacc_of(s1["tariff"])); lo = own(host)
        put(f"{lab}: cover saves, host guarantees", pts(host["tariff"]), "points"); put(f"{lab}: cover saves, nothing backs", pts(none["tariff"]), "points"); put(f"{lab}: standing earned, host guarantees", lo); put(f"{lab}: standing earned, nothing backs", own(none))
        put(f"{lab}: saving at which there is no strain", pts(s1["tariff"]+(none["tariff"]-s1["tariff"])/own(none)), "points"); put(f"{lab}: credit line", S.peak_line(s1["cash_y"]), "$m")
        for stock in (S.STOCK, S.REAL):
            for G in (10, 20, 30, 50, 200):
                for nm, o in (("host guarantees", lo), ("no strain", 1.)):
                    if nm == "no strain" and stock != S.STOCK: continue
                    k = S.case(d, R, G, o, claim, stock); t = f"{lab}: {nm}, ${stock/1000:.0f}bn, {G} GW"; put(f"{t}: fund in solar", k["K"], "$m"); put(f"{t}: fund in solar that absorbs the strain too", k["both"], "$m"); put(f"{t}: rise in the Bank's expected loss", k["rise"], "%"); put(f"{t}: 20% rule", .6*k["s"]["A"].sum(), "$m")
        lo_ = s1["loss_y"]; K = FF.capital_needed(lo_, FF.returns(d, "bonds")); H = K/2
        sh = FF.solve(lambda x: (~FF.survives(lo_, x, H, np.cumprod(R, 1), FF.BOND)).mean() <= FF.ALPHA, 0, K, 25); put(f"{lab}: a dollar of solar stakes replaces, in bonds", (K-sh)/H, "$")
        keep = FF.ASSETS[SB]; fee = FF.LOAD_FEE*s1["el"]; Kb = FF.capital_needed(lo_, FF.returns(d, "bonds"), fee)
        def with_return(r): FF.ASSETS[SB] = (r, *keep[1:]); return FF.returns(d, SB)
        put(f"{lab}: whole fund in bonds", Kb, "$m"); put(f"{lab}: return at which a fund all in solar needs no more than one in bonds", 100*FF.solve(lambda r: FF.capital_needed(lo_, with_return(r), fee) <= Kb, .0, .2, 20), "%")
        half = lambda r: (~FF.survives(lo_, H, H, np.cumprod(with_return(r), 1), FF.BOND)).mean() <= FF.ALPHA; put(f"{lab}: return at which half in solar needs no more than bonds", 100*FF.solve(half, .0, .2, 20), "%"); FF.ASSETS[SB] = keep
        for N in (1, 40): dd = E.scenarios(W(20_000, N=N)); x = E.settle(dd, S.BASE); put(f"{lab}: {N} countries: capital per 10 GW", x["K"]*10/N, "$m")


def main():
    rows = []
    def put(name, v, unit=""): rows.append((name, f"{float(v):.6g}", unit))
    for lab, c in CASES.items(): run(c, put, lab)
    with open(Path(__file__).with_name("parameter_results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])
    n = len(rows)//len(CASES); print(" "*78+"".join(f"{k[:14]:>16}" for k in CASES))
    for i in range(n): print(f"{rows[i][0].split(': ',1)[1]:<78}"+"".join(f"{float(rows[i+j*n][1]):16.4g}" for j in range(len(CASES))))


if __name__ == "__main__": main()
