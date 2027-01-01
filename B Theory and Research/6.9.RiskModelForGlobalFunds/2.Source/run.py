"""Runs every calculation in note 6.9 and writes results.csv. python3 run.py (about a minute)."""
import csv, itertools
from pathlib import Path
from risk_engine import *
import feasibility as F

rows = []
def put(name, val, unit=""):
    rows.append((name, f"{float(val):.6g}", unit)); print(f"{name:<74}{float(val):>11.4g} {unit}")

GWN = 10; W = World(sims=40_000); MWH = ENERGY*GWN*10          # $m a year per US cent
CATALOG = [
    Mechanism("No backing", host_backs=False),
    Mechanism("Host guarantee only"),
    Mechanism("World Bank guarantee, 3 years", cover=3),
    Mechanism("World Bank guarantee, 1 year", cover=1),
    Mechanism("Fund, ordinary creditor", cover=3, v=0),
    Mechanism("Fund, no host indemnity", host_backs=False, cover=3, v=0),
    Mechanism("Fund, first loss under notes", first_loss=.02, v=0),
    Mechanism("Future-flow account", cover=3, v=0, capture=.75),
    Mechanism("Fund with pledged trust accounts", cover=3, v=0, pledge=25.),
    # World Bank standing is the default for a fund: the host's indemnity is owed to the Bank (Section 5.1)
    Mechanism("Counter-indemnified fund", cover=3),
    Mechanism("Counter-indemnified fund, future-flow account", cover=3, capture=.75),
    Mechanism("Counter-indemnified fund, pledged accounts", cover=3, pledge=25.),
]


def value(s, ref):
    """Yearly value of a mechanism against a reference: saving in power cost less public cost."""
    sav = (ref["tariff"]-s["tariff"])*MWH
    return sav, sav-(s["host"]-ref["host"])-s["el"]-KAPPA*s["K"]


def main():
    d = scenarios(W); R = {m.name: settle(d, m) for m in CATALOG}
    none, host, mdb, fund = (R[CATALOG[i].name] for i in (0, 1, 2, 4))
    print("== 1. Catalog")
    put("contract payments", mdb["A"].sum(), "$m/yr"); put("investment", CAPEX*GWN, "$m"); put("utility shortfall before backing", none["short"], "$m/yr")
    for n, s in R.items():
        put(f"{n}: tariff", s["tariff"], "c/kWh"); put(f"{n}: WACC equivalent", 100*wacc_of(s["tariff"]), "%")
        put(f"{n}: fund or bank expected loss", s["el"], "$m/yr"); put(f"{n}: capital", s["K"], "$m")
        put(f"{n}: worst-year cash", s["cash"], "$m"); put(f"{n}: host pays", s["host"], "$m/yr"); put(f"{n}: investors' expected loss", s["inv_el"], "$m/yr")
        for rn, ref in (("no backing", none), ("host guarantee", host)):
            a, b = value(s, ref); put(f"{n}: saving against {rn}", a, "$m/yr"); put(f"{n}: net value against {rn}", b, "$m/yr")
        if s["K"]:
            put(f"{n}: investment per $ of capital", CAPEX*GWN/s["K"]); put(f"{n}: chance fund loses 25% of capital in 10 years", 100*(s["path"][:, 9] > .25*s["K"]).mean(), "%")
        put(f"{n}: chance of any call in 20 years", 100*s["anycall"], "%")
    for n, c in (("World Bank guarantee, 3 years", 3), ("World Bank guarantee, 1 year", 1)):
        reg = .2*c*mdb["A"].sum(); put(f"{n}: capital at 20% of face", reg, "$m")
        for rn, ref in (("no backing", none), ("host guarantee", host)):
            put(f"{n}: net value against {rn}, capital at 20% of face", value(R[n], ref)[1]+KAPPA*(R[n]["K"]-reg), "$m/yr")
        put(f"{n}: largest capital, share of face, with value against host guarantee", 100*(value(R[n], host)[1]/KAPPA+R[n]["K"])/(reg/.2), "%")
    loan = settle(d, Mechanism("loan", loan=True)); put("loan: tariff", loan["tariff"], "c/kWh"); put("loan: expected loss", loan["el"], "$m/yr"); put("loan: capital", loan["K"], "$m"); put("loan: host pays", loan["host"], "$m/yr")
    put("loan: cost reduction from rate alone", (lcoe(R0)-lcoe(R_MDB))*MWH, "$m/yr")
    for v in (.25, .5, .75):
        s = settle(d, Mechanism("x", cover=3, v=v)); put(f"v={v}: q", standing(v)[0]); put(f"v={v}: expected loss", s["el"], "$m/yr"); put(f"v={v}: capital", s["K"], "$m"); put(f"v={v}: net against host guarantee", value(s, host)[1], "$m/yr")
    # price of risk at which the stand-alone fund pays for itself against a host guarantee
    f = lambda m: (lcoe(R0)/(1-m*host["h"]/2)-lcoe(R0)/(1-m*fund["h"]/2))*MWH-fund["el"]-KAPPA*fund["K"]-(fund["host"]-host["host"])
    a, b = 1, 20
    for _ in range(50): mid = (a+b)/2; a, b = (mid, b) if f(mid) < 0 else (a, mid)
    lo, hi2 = 0.0, 1.0                                  # smallest standing at which a fund pays for itself
    for _ in range(14): mid = (lo+hi2)/2; lo, hi2 = (mid, hi2) if value(settle(d, Mechanism("x", cover=3, v=mid)), host)[1] < 0 else (lo, mid)
    put("break-even standing v, fund against host guarantee", hi2)
    for mp in (1.5, 2, 3):                              # does the ranking survive other prices of risk and capital charges?
        for kp in (.02, .08, .12):
            for i in (2, 4, 5, 6, 7):
                s = R[CATALOG[i].name]; c_ = lambda x: lcoe(R0)/(1-mp*x["h"]/2)
                put(f"risk price {mp}, capital charge {kp}: {s['mech'].name}, net against host guarantee", (c_(host)-c_(s))*MWH-(s["host"]-host["host"])-s["el"]-kp*s["K"], "$m/yr")
    put("break-even price of risk, fund against host guarantee", a); put("break-even annual capital charge, same", ((host["tariff"]-fund["tariff"])*MWH-fund["el"])/fund["K"]*100, "%")
    seeds = [settle(scenarios(replace(W, seed=s, sims=20_000)), CATALOG[4])["K"] for s in (1, 2, 3)]
    put("simulation error: fund capital, range over 3 seeds", max(seeds)-min(seeds), "$m")

    print("== 2. Dependence")
    put("chance per year: utility and government fail together, closed form", both(W.pU[0], P_CRISIS, rho_in())); put("same if independent", W.pU[0]*P_CRISIS)
    for c, nu in ((0, None), (.5, None), (1, None), (1.4, None), (1, 8), (1, 4)):
        dd = d if (c, nu) == (1, None) else scenarios(replace(W, corr=c, nu=nu)); tag = f"corr x{c}, {'Gaussian' if nu is None else f't{nu}'}"
        for nm, m in (("bank", CATALOG[2]), ("fund", CATALOG[4])):
            s = settle(dd, m); put(f"{tag}: {nm} expected loss", s["el"], "$m/yr"); put(f"{tag}: {nm} capital", s["K"], "$m"); put(f"{tag}: {nm} worst-year cash", s["cash"], "$m")
    for N in (1, 2, 5, 10, 20, 40):
        for nu in (None, 4):
            s = settle(scenarios(replace(W, N=N, nu=nu, sims=40_000 if N <= 10 else 20_000)), CATALOG[4], gw=GWN/N); put(f"{N} countries, {'Gaussian' if nu is None else 't4'}: fund capital", s["K"], "$m")

    print("== 3. Fund sizing: fees and capital")
    for fee in (0, .5, 1, 1.5):
        net = np.maximum.accumulate(fund["path"]-fee*fund["el"]*np.cumsum(d["df"]), 1)[:, -1]
        put(f"fee {fee} x expected loss: capital at 0.5% exhaustion", np.quantile(net, .995), "$m")
        for K in (100, 200, 300): put(f"fee {fee}: chance of exhaustion with ${K}m", 100*(net > K).mean(), "%")

    print("== 4. Allocation among unlike countries")
    pS = tuple(np.repeat([.006, .013, .019, .025, .032], 2)); pU = tuple([.06, .13]*5)
    dh = scenarios(replace(W, pS=pS, pU=pU, sims=60_000))
    for nm, m in (("fund", CATALOG[4]), ("bank", CATALOG[2])):
        s = settle(dh, m); X = s["by_country"]; ES, al = shortfall_allocation(X); el = X.mean(0)/s["ann"]; pr = el+KAPPA*al; flat = pr.mean()
        put(f"{nm}: expected shortfall", ES, "$m"); put(f"{nm}: flat fee", flat, "$m/yr per GW")
        for i in range(10): put(f"{nm}: country {i+1} (pS={pS[i]}, pU={pU[i]}) risk-based fee", pr[i], "$m/yr per GW")
        block_flat = block_euler = 0; gain = (0, None)
        for r in range(1, 10):
            for c in itertools.combinations(range(10), r):
                c = list(c); alone = el[c].sum()+KAPPA*shortfall_allocation(X[:, c])[0]
                block_flat += alone < r*flat-1e-9; block_euler += alone < pr[c].sum()-1e-9
                if r*flat-alone > gain[0]: gain = (r*flat-alone, c)
        put(f"{nm}: groups better off leaving, flat fee (of 1,022)", block_flat); put(f"{nm}: groups better off leaving, risk-based fee", block_euler)
        put(f"{nm}: largest gain from leaving", gain[0], "$m/yr"); print("   leavers:", gain[1])
        best4 = [0, 1, 2, 3]; put(f"{nm}: four safest, alone", el[best4].sum()+KAPPA*shortfall_allocation(X[:, best4])[0], "$m/yr"); put(f"{nm}: four safest, flat fee", 4*flat, "$m/yr"); put(f"{nm}: four safest, risk-based", pr[best4].sum(), "$m/yr")

    print("== 5. Standing a fund earns for itself")
    claim = fund["claim"]; put("claim in a default year, 1 GW", claim, "$m")
    for rn, ref in (("no backing", none), ("host guarantee", host)):
        sv = (ref["tariff"]-fund["tariff"])*MWH/GWN
        for yrs, chi in ((None, 0), (None, .05), (10, 0)):
            v = float(own_standing(sv, claim, yrs, chi=chi)); s = settle(d, Mechanism("o", cover=3, v=v)); tag = f"fallback {rn}, {'open-ended' if yrs is None else f'{yrs} years left'}, political turnover {chi}"
            put(f"{tag}: v", v); put(f"{tag}: q", standing(v)[0]); put(f"{tag}: expected loss", s["el"], "$m/yr"); put(f"{tag}: capital", s["K"], "$m")
    for chi in (0, .02, .05, .10): v = .10/(.10+chi); put(f"bank, political turnover {chi}: q", standing(v)[0]); put(f"bank, political turnover {chi}: expected loss", settle(d, Mechanism("o", cover=3, v=v))["el"], "$m/yr")

    print("== 6. Country types")
    for nm, pu, ps in (("sound", .06, .01), ("weak utility", .25, P_CRISIS), ("crisis-prone", .13, .05)):
        dd = scenarios(replace(W, pU=(pu,), pS=(ps,), sims=20_000)); h_ = settle(dd, CATALOG[1]); n_ = settle(dd, CATALOG[0])
        put(f"{nm}: host guarantee against no backing", value(h_, n_)[1], "$m/yr")
        for i in (2, 4, 6, 7, 8): put(f"{nm}: {CATALOG[i].name}, net against host guarantee", value(settle(dd, CATALOG[i]), h_)[1], "$m/yr")

    print("== 7. Currency")
    dl = scenarios(replace(W, dollar=False)); A = contract_payment()
    sl = settle(dl, CATALOG[2]); fx = A*(dl["fx"].sum(2)*dl["df"]).sum(1)
    put("local currency: host pays", sl["host"], "$m/yr"); put("local currency: pool's expected loss", fx.mean()/sl["ann"], "$m/yr"); put("local currency: pool capital", np.quantile(fx, .995)-fx.mean(), "$m above expected loss")
    dt = scenarios(replace(W, dollar=False, nu=4)); ft = A*(dt["fx"].sum(2)*dt["df"]).sum(1); put("local currency, t4: pool capital", np.quantile(ft, .995)-ft.mean(), "$m above expected loss")

    print("== 8. Link to political feasibility")
    sig = ENERGY/F.SALES; put("new solar, share of sales", 100*sig, "%"); put("arrears response to cost recovery gap (beta)", F.BETA); put("starting gap", 100*F.GAP0, "%")
    grid = [.03, .06, .10, W.pU[0], .18, .25, .35]; cur = {}
    for p in grid:
        dd = d if p == W.pU[0] else scenarios(replace(W, pU=(p,), sims=20_000)); cur[p] = [settle(dd, CATALOG[i]) for i in (0, 1, 2, 4)]
    at = lambda p, i, k: float(np.interp(p, grid, [cur[g][i][k] for g in grid]))
    base = 10*lcoe(R0)
    for sg in (sig, .5, .9):
        hc = lambda p: at(p, 0, "h"); lo_, pa = F.fixed_point(hc, base, sg, .03); hi_, pb = F.fixed_point(hc, base, sg, .35)
        sl_ = (F.arrears(F.gap(base/(1-hc(lo_+.01)), sg))-F.arrears(F.gap(base/(1-hc(lo_-.01)), sg)))/.02
        put(f"solar {100*sg:.1f}% of sales: arrears at the joint solution, from below", lo_); put(f"solar {100*sg:.1f}% of sales: from above", hi_); put(f"solar {100*sg:.1f}% of sales: slope of the loop", sl_); put(f"solar {100*sg:.1f}% of sales: steps to converge", len(pa))
    p0 = 120*(1-F.GAP0); rise = .10; tau = rise*p0/(F.PHI*F.E_AVG)
    put("carbon tax that uses a 10% tariff rise", tau, "$/t"); cost = 10*mdb["tariff"]
    for nm, tx, r in (("no change", 0, 0), ("rise spent on cost recovery", 0, rise), ("rise spent on carbon tax", tau, rise)):
        g_ = F.gap(cost, sig, tx, r); p = F.arrears(g_); e = F.screen(tx, 0)[0]
        put(f"{nm}: gap", 100*g_, "%"); put(f"{nm}: arrears", p); put(f"{nm}: host pays", at(p, 2, "host"), "$m/yr"); put(f"{nm}: bank expected loss", at(p, 2, "el"), "$m/yr"); put(f"{nm}: fund capital", at(p, 3, "K"), "$m"); put(f"{nm}: fossil power emissions cut", e, "%")
    relief = sig*10*(none["tariff"]-mdb["tariff"]); put("tariff relief from the guarantee, against no backing", relief, "$/MWh of sales"); put("same, as a carbon tax", relief/(F.PHI*F.E_AVG), "$/t")
    for lab, lim in (("default limits", F.LIMITS), ("tight tariff limit 2%", dict(F.LIMITS, F1=2.))):
        for disp in (0, .5, 1):
            for rl, tag in ((0, "no relief"), (relief, "relief")):
                b = F.best(lim, tax_only=True, relief=rl, displaced=disp*sig); put(f"{lab}, {100*disp:.0f}% displaces incumbents, {tag}: best tax", b[1], "$/t"); put(f"{lab}, {100*disp:.0f}% displaces incumbents, {tag}: abatement", b[0], "%")
                if lab == "default limits" and rl: put(f"{100*disp:.0f}% displaces incumbents: F3 used by the program alone", F.screen(0, 0, displaced=disp*sig)[3], "% of revenue")
    for n in ("World Bank guarantee, 3 years", "Fund, ordinary creditor"): put(f"F4, {n}: host worst year", 100*R[n]["host_year"]/F.GDP, "% of GDP"); put(f"F4, {n}: largest program inside limit", F.LIMITS['F4']/(100*R[n]["host_year"]/F.GDP), "GW per country")
    print("== 9. World Bank standing as the default: how safe is it?")
    for v in (0, .25, .5, .75, 1):
        s = settle(d, Mechanism("x", cover=3, v=v)); tag = f"standing {v}"
        put(f"{tag}: non-payment in a crisis", 100*standing(v)[0], "%"); put(f"{tag}: loss on an unpaid claim", 100*standing(v)[1], "%"); put(f"{tag}: expected loss", s["el"], "$m/yr"); put(f"{tag}: capital", s["K"], "$m"); put(f"{tag}: cash", s["cash"], "$m"); put(f"{tag}: net against host guarantee", value(s, host)[1], "$m/yr"); put(f"{tag}: net against no backing", value(s, none)[1], "$m/yr")
    a, b = fund["path"][:, -1], mdb["path"][:, -1]; n = len(a)
    def mix(p):                                        # with chance p the indemnity carries no standing at all
        k = int(round(p*100)); x = np.concatenate([np.repeat(a, k), np.repeat(b, 100-k)]); K = np.quantile(x, .995); return K, p*fund["el"]+(1-p)*mdb["el"]
    for p in (.01, .02, .05, .10, .25, .5):
        K, el = mix(p); ho = p*fund["host"]+(1-p)*mdb["host"]; put(f"chance {100*p:.0f}% that standing fails: capital", K, "$m"); put(f"chance {100*p:.0f}% that standing fails: expected loss", el, "$m/yr"); put(f"chance {100*p:.0f}% that standing fails: net against host guarantee", (host["tariff"]-mdb["tariff"])*MWH-(ho-host["host"])-el-KAPPA*K, "$m/yr")
    for N in (1, 2, 5, 10, 20, 40):
        for nu in (None, 4):
            s = settle(scenarios(replace(W, N=N, nu=nu, sims=40_000 if N <= 10 else 20_000)), CATALOG[9], gw=GWN/N); put(f"{N} countries, {'Gaussian' if nu is None else 't4'}: counter-indemnified fund capital", s["K"], "$m")
    for fee in (1, 1.5, 2):
        net = np.maximum.accumulate(mdb["path"]-fee*mdb["el"]*np.cumsum(d["df"]), 1)[:, -1]; put(f"counter-indemnified fund, fee {fee} x expected loss: capital", np.quantile(net, .995), "$m")
    with open(Path(__file__).with_name("results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
