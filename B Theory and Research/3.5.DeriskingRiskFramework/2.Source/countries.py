"""Ten real countries: note 3.5, Section 'Ten real countries'.

Uses the risk engine of note 6.9 unchanged (../../6.9.RiskModelForGlobalFunds/2.Source/risk_engine.py,
or the folder named in the environment variable RISK_ENGINE). Every country input carries a tag:
  D  data read from a published source        R  rule applied to data        A  assumption
Run:  python3 countries.py      prints the results and writes countries_results.csv
Sources: ../5.Notes/EvidenceCheck-2027-01-01.md. country_fx_cpi.csv: Penn World Table 11.0 (CC BY 4.0) to
2023, UN 2024, BIS 2025; consumer prices from the World Bank. Ghana 2024: FocusEconomics. US 2025: assumed.
"""
import csv, os, sys
from dataclasses import replace
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get("RISK_ENGINE", os.path.join(HERE, "../../6.9.RiskModelForGlobalFunds/2.Source")))
import risk_engine as e

C = "EGY NGA GHA KEN ZAF PAK BGD IND IDN BRA".split()
NAME = dict(zip(C, "Egypt Nigeria Ghana Kenya,South Africa,Pakistan,Bangladesh,India,Indonesia,Brazil".replace("Egypt Nigeria Ghana Kenya", "Egypt,Nigeria,Ghana,Kenya").split(",")))
RATING = dict(EGY="B", NGA="B", GHA="B-", KEN="B", ZAF="BB+", PAK="B", BGD="B+", IND="BBB", IDN="BBB", BRA="BB")     # D
FIVE = dict(BBB=.0244, BB=.0374, B=.1736)            # D  S&P five-year foreign-currency default rates, 1975-2024
STARTS = dict(EGY=1, NGA=1, GHA=1, KEN=0, ZAF=1, PAK=1, BGD=0, IND=0, IDN=1, BRA=1)     # D  sovereign crises begun 1980-2025
# Bands of payment record: (chance of arrears in a year, share the utility clears itself)      A, guided by data
BAND = dict(current=(.05, .60), slow=(.20, .75), chronic=(.50, .60), unpaid=(.90, .35))
REC = dict(EGY="slow", NGA="unpaid", GHA="chronic", KEN="slow", ZAF="current", PAK="chronic", BGD="chronic", IND="slow", IDN="current", BRA="current")
# Cost of capital for solar, nominal, 2018 basis (D; Nigeria not covered, set equal to Ghana: A); Egypt from note 3.4
WACC = dict(NGA=.112, GHA=.112, KEN=.101, ZAF=.069, PAK=.109, BGD=.085, IND=.062, IDN=.077, BRA=.080)
CAPEX = dict(EGY=715., IND=654.)                     # D; the other eight use the $800 of the stylized case: A
CUT = 1.4/8.2                                        # A  share of the cost of capital the guarantee removes
SIMS = 40_000

rows = []
def put(case, key, val): rows.append((case, key, f"{val:.6g}")); return val


def fx_history():
    d = np.genfromtxt(os.path.join(HERE, "country_fx_cpi.csv"), delimiter=",", names=True); out = {}
    for c in C:
        k = d["year"] >= (1995 if c == "BRA" else 1990)          # Brazil: after the 1994 currency reform
        r = np.log(d["cpi_"+c]/d["fx_"+c]/d["cpi_USA"])[k]; y = d["year"][k].astype(int); ch = np.diff(r)
        bad = [int(a) for a, b in zip(y[1:], ch) if np.exp(b)-1 <= -.15]; ep = []
        for a in bad:                                            # falls less than three years apart are one episode
            if ep and a-ep[-1][-1] < 3: ep[-1].append(a)
            else: ep.append([a])
        i = {a: n for n, a in enumerate(y)}
        depth = [1-np.exp(min(r[i[q]] for q in range(p[0], min(p[-1]+1, y[-1])+1))-r[i[p[0]]-1]) for p in ep]
        out[c] = dict(years=len(ch), ep=ep, depth=depth, ch=dict(zip(y[1:], ch)))
    return out


def main():
    H = fx_history(); S = lambda d: np.array([d[c] for c in C], float)
    print("== History")
    for c in C: print(f"{NAME[c]:<13}{H[c]['years']} years; real crashes {H[c]['ep']} depth {[round(x, 2) for x in H[c]['depth']]}")
    n, yrs = S({c: len(H[c]["ep"]) for c in C}), S({c: H[c]["years"] for c in C})
    alld = [x for c in C for x in H[c]["depth"]]
    put("history", "crashes", n.sum()); put("history", "country-years", yrs.sum()); print("crash rate", put("history", "crash rate", n.sum()/yrs.sum()), "mean depth", put("history", "mean depth", np.mean(alld)))
    common = range(1996, 2026); M = np.array([[H[c]["ch"][y] for y in common] for c in C]); R = np.corrcoef(M)
    rk = np.corrcoef(M.argsort(1).argsort(1)); iu = np.triu_indices(10, 1)
    print("mean pairwise correlation of yearly real exchange rate changes, 1996-2025:", put("history", "fx correlation", R[iu].mean()), "rank", put("history", "fx rank correlation", rk[iu].mean()))

    big = lambda c: RATING[c].rstrip("+-")
    rate = S({c: 1-(1-FIVE[big(c)])**.2 for c in C}); own = (S(STARTS)+.5)/46
    pS, pX = (rate+own)/2, (n+.5)/yrs                            # R  half rating, half own record; half an event added
    pU, rec = S({c: BAND[REC[c]][0] for c in C}), S({c: BAND[REC[c]][1] for c in C})
    w0 = S({c: .082 if c == "EGY" else WACC[c]-.02 for c in C}); w1 = w0*(1-CUT)       # real, less 2% inflation: A
    cap = S({c: CAPEX.get(c, 800.) for c in C}); crf = np.vectorize(e.crf)
    A = cap*crf(w1)+e.OM; save = cap*(crf(w0)-crf(w1))                 # $m a year for 1 GW (=$/kW-year)
    gw = A/e.contract_payment()
    W = e.World(N=10, pU=tuple(pU), pS=tuple(pS), pX=tuple(pX), recU=rec, recUc=rec/2, xloss=float(np.mean(alld)), sims=SIMS)
    d = e.scenarios(W)
    print("rates: crisis", pS.round(4), pS.mean().round(4), "crash", pX.round(3), "time in crisis", d["inS"].mean((0, 1)).round(3))

    def report(case, m, d=d, show=True):
        o = e.settle(d, m, gw); bc = o["by_country"]; el = bc.mean(0)/o["ann"]
        alone = np.quantile(bc, .995, axis=0); es, sh = e.shortfall_allocation(bc)
        fee = el+e.KAPPA*o["K"]*sh/es
        put(case, "expected loss", el.sum()); put(case, "capital pooled", o["K"]); put(case, "capital sum alone", alone.sum()); put(case, "cash worst year", o["cash"])
        put(case, "host", o["host"]); put(case, "any call", o["anycall"]); put(case, "fee", fee.sum()/A.sum())
        for c, *v in zip(C, el, alone, fee, fee/A, sh/es):
            for k, x in zip(("expected loss", "capital alone", "fee", "fee share of payment", "share of tail"), v): put(f"{case}: {NAME[c]}", k, x)
        if show: print(f"{case:<34} EL {el.sum():6.2f}  K {o['K']:6.1f} (alone {alone.sum():6.1f})  cash {o['cash']:6.1f}  host {o['host']:6.1f}  fee {100*fee.sum()/A.sum():.2f}%  anycall {o['anycall']:.2f}")
        return o, el, alone, fee, sh/es

    # Three years of cover, refilled when the host repays (Ghana, 2025). A crisis lasts three years, so cover never runs out.
    m = e.Mechanism("guarantee", cover=99)
    print(f"== Pool: payments {A.sum():.0f}, investment {cap.sum():.0f}, saving {save.sum():.0f} ($m)"); put("pool", "payments", A.sum()); put("pool", "investment", cap.sum()); put("pool", "saving", save.sum())
    o, el, al, fee, sh = report("World Bank standing", m)
    # host cost by country
    short = d["short"]*A; cov = d["run"] <= m.cover; q, L = e.standing(1.); df = d["df"][:, None]
    call = short*cov*(d["inS"] & (d["u"] < q)); inv = short*~cov*d["inS"]*e.L_ORD
    host = ((short-L*call-inv)*df).sum(1).mean(0)/o["ann"]; cash1 = np.quantile(call.max(1), .995, axis=0)
    fxl = (d["fx"]*df).sum(1).mean(0)/o["ann"]; anyc = (call.sum(1) > 0).mean(0)
    print(f"{'':<13}{'pU':>5}{'rec':>5}{'pS%':>6}{'pX%':>6}{'w0%':>6}{'pay':>6}{'save':>6}{'host':>6}{'h/pay%':>7}{'EL':>7}{'K':>6}{'cash':>6}{'call%':>6}{'fee%':>6}{'tail%':>6}{'fx%':>6}")
    for i, c in enumerate(C):
        print(f"{NAME[c]:<13}{pU[i]:>5.2f}{rec[i]:>5.2f}{100*pS[i]:>6.1f}{100*pX[i]:>6.1f}{100*w0[i]:>6.1f}{A[i]:>6.0f}{save[i]:>6.1f}{host[i]:>6.1f}{100*host[i]/A[i]:>7.1f}{el[i]:>7.3f}{al[i]:>6.1f}{cash1[i]:>6.0f}{100*anyc[i]:>6.0f}{100*fee[i]/A[i]:>6.2f}{100*sh[i]:>6.1f}{100*fxl[i]:>6.1f}")
        for k, x in dict(pU=pU, rec=rec, pS=pS, pX=pX, cost_of_capital=w0, payment=A, saving=save, host=host, cash_alone=cash1, any_call=anyc, currency_loss=fxl).items(): put(f"inputs and host: {NAME[c]}", k, x[i])
    pooled = ((d["fx"]*A).sum(2)*df[:, 0]).sum(1)/o["pvA"]; single = np.quantile((d["fx"]*df).sum(1)/o["ann"], .995, axis=0)
    print("currency: expected", put("currency", "expected share", pooled.mean()), "1-in-200 pooled", put("currency", "tail pooled", np.quantile(pooled, .995)), "average alone", put("currency", "tail alone", (single*A).sum()/A.sum()))

    print("== Tests")
    o3, el3, *_ = report("cover not refilled", replace(m, cover=3)); print("   loss to investors after cover runs out, % of payment:", dict(zip(C, (100*((short*(d["run"] > 3)*d["inS"]*e.L_ORD)*df).sum(1).mean(0)/o["ann"]/A).round(2))), "guarantor", dict(zip(C, el3.round(3))))
    for c, a, b in zip(C, el3, ((short*(d["run"] > 3)*d["inS"]*e.L_ORD)*df).sum(1).mean(0)/o["ann"]/A): put(f"cover not refilled: {NAME[c]}", "investor loss share", b)
    report("ordinary fund (v=0)", replace(m, v=0.))
    late6 = np.isin(C, ["NGA", "GHA", "PAK", "BGD"])
    for nm, k in (("six with working utilities", ~late6), ("four in chronic arrears", late6)):
        K = np.quantile(o["by_country"][:, k].sum(1), .995); print(f"{nm}: saving {put(nm, 'saving', save[k].sum()):.1f} host {put(nm, 'host', host[k].sum()):.1f} EL {put(nm, 'expected loss', el[k].sum()):.3f} K {put(nm, 'capital', K):.1f} payments {put(nm, 'payments', A[k].sum()):.0f}")
    ida = np.isin(C, ["NGA", "GHA", "KEN", "PAK", "BGD"])
    report("IDA borrowers at half standing", replace(m, v=np.where(ida, .5, 1.)))
    for k in (.5, 1.5): report(f"correlations x{k}", m, e.scenarios(replace(W, corr=k)))
    report("crisis rates doubled", m, e.scenarios(replace(W, pS=tuple(2*pS))))
    # The World Bank's own record (26 defaults against 76 debt crises, 9.6% average loss) in place of the GEMs pooled one,
    # then also the weaker links between countries estimated in the supplement to note 6.9
    Q, Lm, load = e.Q0, e.L_MDB, dict(e.LOAD); e.Q0, e.L_MDB = .34, .096
    report("World Bank's own record", m)
    for g in "SX": e.LOAD[g] = (.31, load[g][1])
    report("own record, weaker links between countries", m, e.scenarios(W))
    e.Q0, e.L_MDB = Q, Lm; e.LOAD.update(load)
    # Ghana test: the host is also late outside debt crises. Calls rise; the loss on them is what is uncertain
    rng = np.random.default_rng(11); late = rng.random(d["u"].shape) < q
    nc = short*cov*(d["inS"] & (d["u"] < q) | ~d["inS"] & late & (pU >= .5)); y = nc.sum(2)
    print("late hosts (4 chronic countries): cash", put("late hosts", "cash worst year", np.quantile(y.max(1), .995)), "any call", put("late hosts", "any call", (y.sum(1) > 0).mean()), "average calls a year", put("late hosts", "calls a year", y.mean()), "vs", put("late hosts", "calls a year, base", call.sum(2).mean()), "EL if 4.9% is lost", put("late hosts", "expected loss", L*(y*d["df"]).sum(1).mean()/o["ann"]))
    # leave one country out: what each adds to the capital of the pool
    for i, c in enumerate(C):
        k = np.arange(10) != i; put(f"without {NAME[c]}", "capital", np.quantile(o["by_country"][:, k].sum(1), .995))
    print("capital without each:", {c: round(float([r for r in rows if r[0] == f'without {NAME[c]}'][0][2]), 1) for c in C})
    with open(os.path.join(HERE, "countries_results.csv"), "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows([("case", "quantity", "value"), *rows])


if __name__ == "__main__": main()
