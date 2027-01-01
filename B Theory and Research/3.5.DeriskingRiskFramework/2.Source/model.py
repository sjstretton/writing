"""Risk model for note 3.5, 'Lend the Standing, Not the Money'.

An international payment intermediary buys solar power in N countries and sells it to
state utilities. Each year, in each country, three things can go wrong together:
  U  the utility stops paying            (paper 3.1's default episodes)
  S  the government enters a debt crisis (so it may not honour its counter-guarantee)
  X  the currency crashes in real terms
A Gaussian copula with one global and one country factor ties them together.
Losses then run down a waterfall: utility -> host government -> guarantor -> note holders.

Everything marked STYLIZED is an assumption, not an estimate.
Run:  python3 model.py      prints every number used in the note and writes results.csv
"""
import csv
from math import exp, log
from pathlib import Path
from statistics import NormalDist
import numpy as np

HERE = Path(__file__).resolve().parent
ND = NormalDist()

P = dict(
    N=10, T=20, GW=1.0,            # countries, contract years, GW per country (STYLIZED)
    capex=800.0, om=12.0, cf=0.20, life=25,   # the series' plant (papers 3.1, 3.2)
    r0=0.08,                       # real WACC without buyer risk (paper 3.1)
    pU=0.15/1.15,                  # share of years a utility is in arrears (paper 3.1: 0.15 x 1 year)
    pS=0.019,                      # chance a debt crisis starts in a year (estimate, note 6.9 Section 16: range 1.0-3.2%)
    pX=0.051,                      # chance of a currency crash in a year (estimate, same source: 3.7-6.9%)
    Dc=3,                          # years a debt crisis lasts (STYLIZED)
    recU=0.60, recU_c=0.30,        # share of arrears the utility repays: normal / in a debt crisis (3.1; STYLIZED)
    q0=0.34, LP=0.099,             # World Bank's own record: not repaid in a debt crisis (23-49%); loss when not repaid (5-15%)
    LM=0.37,                       # loss of a creditor without preferred treatment (Cruces-Trebesch 2013)
    xloss=0.25,                    # real dollar value lost in a crash (estimate, same source: 21-31%)
    xkeep=0.86,                    # share of the loss still there a year later (estimate, same source)
    shift=1.0,                     # dollar-priced contract: crash raises the utility's distress by 1 s.d. (STYLIZED)
    disc=0.04,                     # real discount rate for losses (STYLIZED)
)
Q0 = P["q0"]                       # chance a preferred creditor is not paid on time, given a crisis
POOLED = (38/52, 0.049)            # test: the record of some 29 development banks (GEMs 2025)

LOAD = dict(                       # loadings on (global, country) factors: S and X estimated (note 6.9, Section 16), U STYLIZED
    S=(0.31, 0.65), U=(0.20, 0.674), X=(0.31, 0.65))


def crf(r, n): return r/(1-(1+r)**-n)
def lcoe(r): return 100*(P["capex"]*crf(r, P["life"])+P["om"])/(8760*P["cf"])
ENERGY = 8760*P["cf"]*P["GW"]*1e6               # kWh a year per country
A = ENERGY*lcoe(P["r0"])/100/1e6                # contract payments, $m a year per country
CAPEX = P["capex"]*P["GW"]*1e6/1e6              # $m per country


def corr_matrix(load=LOAD):
    k = ["U", "S", "X"]
    w = [[1.0 if i == j else load[i][0]*load[j][0]+load[i][1]*load[j][1] for j in k] for i in k]
    a = [[load[i][0]*load[j][0] for j in k] for i in k]
    return k, w, a


def relationship(v):
    """Chance of non-payment and loss given non-payment when the relationship is worth v times
    the development bank benchmark (Proposition 2). q = q0**v; loss interpolated on a log scale
    between the two records and never below the benchmark."""
    q = Q0**v
    w = min(v, 1.0)
    return q, P["LP"]**w*P["LM"]**(1-w)


def simulate(sims=40_000, seed=7, load=LOAD, dollar=True, N=None, v=1.0, cover=3, draws=None):
    """Returns per-simulation arrays. cover = years of arrears the guarantor pays per episode."""
    N = N or P["N"]; T = P["T"]
    rng = np.random.default_rng(seed)
    q, L = relationship(v)
    c = {k: ND.inv_cdf(p) for k, p in (("U", P["pU"]), ("S", P["pS"]), ("X", P["pX"]))}
    crisis = np.zeros((sims, N), int)      # years of crisis left
    bad = np.zeros((sims, N), bool)        # this crisis: counter-guarantee not honoured
    stuck = np.zeros((sims, N), bool)      # utility in arrears since the crisis began
    run = np.zeros((sims, N), int)         # consecutive years of arrears
    fx = np.zeros((sims, N))
    df = (1+P["disc"])**-np.arange(1, T+1)
    out = {k: np.zeros(sims) for k in ("host", "wb_el", "note", "fx", "pv")}
    calls = np.zeros((sims, T)); joint = 0.0; nU = 0.0; nS = 0.0
    for t in range(T):
        g = rng.standard_normal((sims, 1)); cf = rng.standard_normal((sims, N))
        z = {k: load[k][0]*g+load[k][1]*cf+np.sqrt(1-load[k][0]**2-load[k][1]**2)*rng.standard_normal((sims, N))
             for k in ("U", "S", "X")}
        u_draw = rng.random((sims, N))
        X = z["X"] < c["X"]
        start = (z["S"] < c["S"]) & (crisis == 0)
        U = z["U"] - (P["shift"]*X if dollar else 0) < c["U"]
        crisis = np.where(start, P["Dc"], crisis)
        inS = crisis > 0
        bad = np.where(start, u_draw < q, bad)
        stuck = np.where(start, U, stuck & inS)
        arre = U | stuck
        run = np.where(arre, run+1, 0)
        short = A*arre*np.where(inS, 1-P["recU_c"], 1-P["recU"])   # not recovered from the utility
        cov = run <= cover
        # covered arrears: the guarantor pays, then claims on the government
        unpaid = short*cov*(inS & bad)
        calls[:, t] = unpaid.sum(1)                                # cash the guarantor is out of pocket
        out["wb_el"] += df[t]*L*unpaid.sum(1)
        # arrears beyond the cover: note holders claim on the government as ordinary creditors
        out["note"] += df[t]*(short*(~cov)*inS*P["LM"]).sum(1)
        out["host"] += df[t]*(short.sum(1)-unpaid.sum(1)-(short*(~cov)*inS).sum(1))
        fx = np.where(X, np.maximum(fx*P["xkeep"], P["xloss"]), fx*P["xkeep"])
        out["fx"] += df[t]*(A*fx).sum(1)
        joint += (arre & inS).mean(); nU += arre.mean(); nS += inS.mean()
        crisis = np.maximum(crisis-1, 0)
    out["pv"] = A*N*df.sum()
    out["calls"] = calls
    out["p_joint"], out["p_U"], out["p_S"] = joint/T, nU/T, nS/T
    out["ann"] = df.sum()
    return out


def summary(o, N=None):
    """$m a year (annuity) unless stated; tails are 99.5th percentiles over the 20-year contract."""
    a = o["ann"]
    return dict(el=o["wb_el"].mean()/a, tail=np.quantile(o["wb_el"], .995),
                call=np.quantile(o["calls"].max(1), .995), host=o["host"].mean()/a,
                hosttail=np.quantile(o["host"], .995)/a,
                note_el=o["note"].mean()/o["pv"], note_tail=np.quantile(o["note"], .995)/o["pv"],
                fx_el=o["fx"].mean()/a, fx_tail=np.quantile(o["fx"], .995)/o["pv"])


def scaled(k):
    """Loadings that multiply every correlation by k."""
    return {i: (a*k**.5, b*k**.5) for i, (a, b) in LOAD.items()}


def main():
    global Q0
    rows = []
    def put(name, val, unit=""):
        rows.append((name, f"{val:.6g}", unit)); print(f"{name:<66}{val:>12.4g} {unit}")
    N = P["N"]
    print("== Programme")
    put("tariff at 8% (guaranteed)", lcoe(.08), "c/kWh")
    put("contract payments, all countries", A*N, "$m/yr")
    put("investment, all countries", CAPEX*N, "$m")
    put("power", ENERGY*N/1e9, "TWh/yr")
    print("== Correlation matrix (U, S, X): within a country, then across countries")
    k, w, a = corr_matrix()
    for i in range(3): print("  ", k[i], [round(x, 2) for x in w[i]], [round(x, 2) for x in a[i]])
    put("q0: chance a preferred creditor is not paid, given a crisis", Q0)

    print("== 1. Who stands behind the contract (3-year cover, dollar contract)")
    base = simulate()
    put("share of years utility in arrears", base["p_U"]); put("share of years in debt crisis", base["p_S"])
    put("share of years both", base["p_joint"]); put("...if independent", base["p_U"]*base["p_S"])
    S = {}
    for name, v in (("no relationship (stand-alone fund)", 0), ("half", .5), ("MDB record (v=1)", 1), ("one and a half", 1.5)):
        o = base if v == 1 else simulate(v=v); S[v] = s = summary(o); q, L = relationship(v)
        put(f"{name}: q", q); put(f"{name}: loss given non-payment", L)
        put(f"{name}: expected loss", s["el"], "$m/yr"); put(f"{name}: 99.5% loss over contract", s["tail"], "$m PV")
        put(f"{name}: 99.5% worst-year call", s["call"], "$m")
    s = S[1]
    put("host: expected payments under the guarantee", s["host"], "$m/yr"); put("host: 99.5% tail, annualised", s["hosttail"], "$m/yr")
    put("ratio of expected loss, no relationship / MDB", S[0]["el"]/S[1]["el"])

    keep = Q0, P["LP"]; Q0, P["LP"] = POOLED; t = summary(simulate()); Q0, P["LP"] = keep
    put("test, pooled development bank record: expected loss", t["el"], "$m/yr"); put("test, pooled development bank record: 99.5% loss", t["tail"], "$m PV"); put("test, pooled development bank record: worst-year call", t["call"], "$m")
    print("== 2. Correlation")
    for kk in (0, .5, 1, 1.4):
        o = simulate(load=scaled(kk)); t = summary(o); o2 = simulate(load=scaled(kk), cover=0); t2 = summary(o2)
        put(f"correlations x{kk}: both-at-once share of years", o["p_joint"])
        put(f"correlations x{kk}: guarantor expected loss", t["el"], "$m/yr"); put(f"correlations x{kk}: worst-year call 99.5%", t["call"], "$m")
        put(f"correlations x{kk}: cushion under uncovered notes", 100*t2["note_tail"], "% of PV")
    for n in (1, 5, 10, 20):
        t = summary(simulate(N=n, cover=0), n); put(f"{n} countries: cushion under uncovered notes", 100*t["note_tail"], "% of PV")

    print("== 3. Cover and the securitised pool")
    for cov in (0, 1, 2, 3):
        t = summary(simulate(cover=cov)); face = cov*A*N
        put(f"cover {cov} yr: guarantor face exposure", face, "$m"); put(f"cover {cov} yr: cushion (99.5%)", 100*t["note_tail"], "% of PV")
        put(f"cover {cov} yr: guarantor expected loss", t["el"], "$m/yr"); put(f"cover {cov} yr: note expected loss", 100*t["note_el"], "% of PV")
        if cov: put(f"cover {cov} yr: investment per $ of face", CAPEX*N/face)
    put("loan guarantee on 75% debt: investment per $ of face", 1/.75)

    print("== 4. Currency")
    for d, nm in ((True, "dollar-priced"), (False, "local-currency")):
        o = simulate(dollar=d, cover=3); t = summary(o)
        put(f"{nm}: utility arrears share", o["p_U"]); put(f"{nm}: guarantor expected loss", t["el"], "$m/yr")
        put(f"{nm}: host expected payments", t["host"], "$m/yr")
    put("local-currency: expected currency loss (intermediary bears)", t["fx_el"], "$m/yr")
    put("local-currency: same, share of payments", 100*t["fx_el"]/(A*N), "%")
    put("local-currency: 99.5% currency loss, pool of 10", 100*t["fx_tail"], "% of PV")
    for n in (1, 5, 20):
        put(f"local-currency: 99.5% currency loss, pool of {n}", 100*summary(simulate(dollar=False, N=n), n)["fx_tail"], "% of PV")
    put("value of local-currency collateral after median crash", 100*(1-P["xloss"]), "% of dollars lent")

    print("== 5. Relationship value")
    for v in (.25, .5, .75, 1, 1.5, 2):
        q, L = relationship(v); put(f"v={v}: q", q)
    put("extra non-payment from one more dollar of claims, as multiple of the average", 1-log(Q0))
    for h in (5, 10, 25, 50):
        w = 1-1.10**-h; put(f"relationship with {h} years left (10% discount), v relative to open-ended", w); put(f"   q with {h} years left", Q0**w)
    ncap = .08*(S[0]["tail"]-S[1]["tail"])
    put("value of the relationship: expected loss avoided", S[0]["el"]-S[1]["el"], "$m/yr")
    put("value of the relationship: capital charge on tail avoided", ncap, "$m/yr")
    put("only the lower chance of non-payment: loss falls by", 1/Q0, "x"); put("only the higher recovery: loss falls by", P["LM"]/P["LP"], "x")
    for mult in (1, 1.5, 2, 3):
        put(f"claims x{mult} on the same relationship: q", Q0**(1/mult))

    print("== 6. Emissions against losses")
    for ef, add in ((.6, 1), (.6, .5), (.4, .25)):
        mt = ENERGY*N/1e9*ef*add
        put(f"grid factor {ef}, additional share {add}: tonnes", mt, "Mt/yr")
        for v in (1, 0):
            put(f"   guarantor expected loss per tonne, v={v}", 100*S[v]["el"]/mt, "cents/t")
        put("   all public expected cost (guarantor+host) per tonne", (S[1]["el"]+S[1]["host"])/mt, "$/t")
        cap = .20*3*A*N*.08
        put("   plus capital charge: 20% of 3-yr face at 8%", (S[1]["el"]+cap)/mt, "$/t")
        tot = S[1]["el"]+cap+S[1]["host"]
        put("   guarantor + capital + host, per tonne", tot/mt, "$/t")
        put("   value at $50/t / all of it", 50*mt/tot, "x")
        put("   additional share at which value at $50/t covers all of it", tot/50/(ENERGY*N/1e9*ef))
        put("   value at $50/t", 50*mt, "$m/yr"); put("   value / guarantor expected loss", 50*mt/S[1]["el"])

    print("== 7. Cost of capital chain")
    w0, w1 = .094, .08
    w2 = .75*.0565+.25*.12
    for nm, r in (("no intermediary", w0), ("contract guaranteed", w1), ("and pooled notes", w2)):
        put(f"{nm}: WACC", 100*r, "%"); put(f"{nm}: cost of power", lcoe(r), "c/kWh")
    save1 = (lcoe(w0)-lcoe(w1))/100*ENERGY*N/1e6; save2 = (lcoe(w0)-lcoe(w2))/100*ENERGY*N/1e6
    put("saving from the guarantee", save1, "$m/yr"); put("saving with pooled notes", save2, "$m/yr")
    put("saving / guarantor expected loss", save1/S[1]["el"]); put("saving / all public expected cost", save1/(S[1]["el"]+S[1]["host"]))
    put("2.2-point hedge premium on 75% debt: cost of power", lcoe(.08+.75*.022)-lcoe(.08), "c/kWh")
    put("capital charge (20% of 3-yr face at 8%)", .2*3*A*N*.08, "$m/yr")

    print("== 8. Project management: overruns and delay")
    def built(over, delay, r=.08, rc=.12, build=2):
        k = P["capex"]*(1+over)
        idc = ((1+rc)**(build/2+delay)) / ((1+rc)**(build/2))
        return 100*(k*idc*crf(r, P["life"])+P["om"])/(8760*P["cf"])
    b0 = built(0, 0)
    for nm, o_, d_ in (("10% overrun", .1, 0), ("1-year delay", 0, 1), ("10% and 1 year", .1, 1), ("25% and 2 years", .25, 2)):
        put(f"{nm}: cost of power up", 100*(built(o_, d_)/b0-1), "%")
    for d_ in (.5, 1, 2): put(f"delay {d_} yr equals WACC rise", 1e4*((lambda f: f)(next(r for r in np.arange(.08, .2, .0001) if lcoe(r) >= built(0, d_)))-.08), "bp")

    print("== 9. Seniority: what other creditors recover (pool recovery 63%, seniors 95.1%)")
    for sh in (.1, .2, .3, .4, .5):
        put(f"senior share {sh}: others recover", 100*((1-P["LM"])-sh*(1-P["LP"]))/(1-sh), "%")
    with open(HERE/"results.csv", "w", newline="") as f:
        csv.writer(f).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__":
    main()
