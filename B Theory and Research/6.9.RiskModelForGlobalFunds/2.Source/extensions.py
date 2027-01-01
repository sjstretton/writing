"""Less care, more mechanisms, more technologies (note 6.9, Section 11). Uses risk_engine.py unchanged.

1 moral hazard  2 policy lending  3 reinsurance  4 contracts for difference  5 grids, storage, coal retirement
Writes extensions_results.csv. python3 extensions.py (about a minute). STYLIZED = assumption. 10 GW, ten countries, $m.
"""
import csv
from pathlib import Path
from risk_engine import *
import float_fund as FF, scale as S, feasibility as F
GW, MWH = 10, ENERGY*100                         # GW; $m a year per US cent for 10 GW
SB = S.SB; W = World(sims=40_000)
RULE = .20                                       # capital rule, share of the amount covered
RE_SHARE, RE_RATE = .69, 225.9/28_700            # MIGA, year to June 2026: share of exposure reinsured; premium ceded per $ reinsured
CAT = (2.4, 3.7)                                 # catastrophe bonds, 2024-26: price over expected loss (Artemis)
# contracts for difference (STYLIZED): market price as a share of the contract price
CFD_MEAN, CFD_SD = .80, .25
# technologies: $/kW (storage: 4 kWh at $125, Ember 2025; line: per kW carried), running cost, life, overrun mean and share above 50% (Flyvbjerg et al. 2026), years to build
TECH = {"solar": (800, 12, 25, .01, .0244, 2), "wind": (1300, 35, 25, .12, .0714, 2), "transmission line": (300, 6, 40, .08, .04, 4), "battery, four hours": (500, 10, 20, None, None, 2)}
BAT = dict(cost=125., om=2.5, life=20, eff=.9, use=.8)        # Ember 2025; fade set so that 7% gives its $65/MWh
COAL_E = .95                                     # t per MWh, old coal plant (paper 6.5)


def value(s, ref):
    sav = (ref["tariff"]-s["tariff"])*MWH; return sav, sav-(s["host"]-ref["host"])-s["el"]-KAPPA*s["K"]


def solve(f, lo, hi, n=14):                      # f rises through zero
    for _ in range(n): m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return (lo+hi)/2


def care_limit(net_value, bill):
    """Proposition 11: the rise in the host's bill for arrears at which cover stops being worth having."""
    return net_value/bill


def storage(r):
    """$/MWh delivered by a battery at cost of capital r."""
    fade = (125*crf(.07, 20)+2.5)/(.365*.9*.8*65); return (BAT["cost"]*crf(r, BAT["life"])+BAT["om"])/(.365*BAT["eff"]*BAT["use"]*fade)


def tech_pool(d, name, n=50, seed=5):
    """Returns on a fund of n projects of one technology. Shared risks as for solar; waiting longer to finish raises both."""
    _, _, _, mean, tail, yrs = TECH[name]; old = FF.TAIL_P
    try: FF.TAIL_P = old if tail is None else tail; x, _ = FF.pool(d, int(n*2/yrs), 1, seed)
    finally: FF.TAIL_P = old
    return x, np.maximum(1+FF.SOLAR+x-x.mean(), .02)


def main():
    rows = []
    def put(n, v, u=""): rows.append((n, f"{float(v):.6g}", u)); print(f"{n:<108}{float(v):>10.4g} {u}")
    d = scenarios(W); df = d["df"]; mean = lambda l: (l*df).sum(1).mean()/df.sum(); R = FF.returns(d, SB)
    FUND, HOST, NONE = Mechanism("f", cover=3), Mechanism("h"), Mechanism("n", host_backs=False)
    fund, host, none = (settle(d, m) for m in (FUND, HOST, NONE)); pU = W.pU[0]
    print("== 1. Less care")
    small = dict(sims=20_000); base = scenarios(replace(W, **small)); ref = {k: settle(base, m) for k, m in (("no backing", NONE), ("host guarantee", HOST))}
    def less(pu=1.0, ps=1.0): return settle(scenarios(replace(W, pU=(pU*pu,), pS=(P_CRISIS*ps,), **small)), FUND)
    for lab, kw in (("arrears", "pu"), ("debt crises", "ps")):
        for k in (1, 1.25, 1.5, 2):
            s = less(**{kw: k}); t = f"{lab} x{k}"; put(f"{t}: fund expected loss", s["el"], "$m/yr"); put(f"{t}: fund capital", s["K"], "$m"); put(f"{t}: host pays", s["host"], "$m/yr")
            for r in ref: put(f"{t}: value against {r}", value(s, ref[r])[1], "$m/yr")
        for r, top in (("no backing", 6), ("host guarantee", 3)):
            g = lambda k: -value(less(**{kw: k}), ref[r])[1]; put(f"{lab}: rise that removes all value against {r}", 100*(solve(g, 1, top)-1) if g(top) > 0 else np.inf, "%")
    for r in ref: f0 = less(); put(f"rise in the host's bill that removes all value against {r}", 100*care_limit(value(f0, ref[r])[1], f0["host"]), "%")
    for keep in (.1, .2): put(f"Bank keeps {100*keep:.0f}% of losses: its capital", keep*fund["K"], "$m"); put(f"Bank keeps {100*keep:.0f}% of losses: its expected loss", keep*fund["el"], "$m/yr")
    for v in (.9, .75): s = settle(d, replace(FUND, v=v)); put(f"Bank collects less hard, v={v}: fund expected loss", s["el"], "$m/yr"); put(f"Bank collects less hard, v={v}: fund capital", s["K"], "$m")
    print("== 2. Policy lending, $10bn added to the Bank's $50bn in the ten countries")
    put("policy lending: expected loss per $bn", 1000*PD_MDB*L_MDB, "$m/yr"); l0 = S.bank_losses(d, 1.0); cap = lambda l, fee: FF.capital_needed(l, R, fee)
    gl, gfee = fund["loss_y"], FF.LOAD_FEE*fund["el"]
    for add in (10_000., 50_000.):
        for spread in (.03, .015, .0):
            y = add/S.STOCK; v = min(1.0, (1+spread/.03*y)/(1+y)); new = S.bank_losses(d, v, add); more = S.bank_losses(d, v)-l0; l = new+more; t = f"${add/1000:.0f}bn of policy loans that save {100*spread:.1f} points"
            put(f"{t}: v", v); put(f"{t}: expected loss to absorb", mean(l), "$m/yr"); put(f"{t}: of which on the Bank's older loans", mean(more), "$m/yr"); put(f"{t}: fund in solar", cap(l, FF.LOAD_FEE*mean(l)), "$m"); put(f"{t}: same, share of the loans", 100*cap(l, FF.LOAD_FEE*mean(l))/add, "%"); put(f"{t}: fee of twice expected loss, points on the loans", 100*FF.LOAD_FEE*mean(l)/add, "points")
            if spread == .03: a, b, c = cap(gl, gfee), cap(l, FF.LOAD_FEE*mean(l)), cap(gl+l, gfee+FF.LOAD_FEE*mean(l)); put(f"{t}: with the guarantees in one fund", c, "$m"); put(f"{t}: two separate funds", a+b, "$m")
    put("capital at 18% of $10bn of policy loans", 1800, "$m")
    p9 = F.arrears(1-F.U0*(1-F.GAP0)*1.10/F.U0); s = less(pu=p9/pU); s0 = less(); put("tariff rise of 10%: arrears", 100*p9, "%"); put("tariff rise of 10%: fund capital for the guarantees", s["K"], "$m"); put("tariff rise of 10%: fund expected loss", s["el"], "$m/yr"); put("tariff rise of 10%: host pays less", s0["host"]-s["host"], "$m/yr")
    print("== 3. Reinsurance")
    face = 3*fund["A"].sum(); rule = RULE*face; idle = fund["el"]+KAPPA*rule; put("amount covered", face, "$m"); put("20% rule held by the Bank: cost a year", idle, "$m/yr")
    put("reinsurance price, MIGA, share of exposure", 100*RE_RATE, "%"); put("same, multiple of this fund's expected loss", RE_RATE*face/fund["el"]); sav = (host["tariff"]-fund["tariff"])*MWH-(fund["host"]-host["host"]); put("users could pay where the host guarantees", sav, "$m/yr")
    for share in (RE_SHARE, .8): 
        for lab, prem in (("MIGA's price", RE_RATE*share*face), *((f"{c} x expected loss", c*share*fund["el"]) for c in CAT)):
            put(f"{100*share:.0f}% reinsured at {lab}: cost a year, rest at the 20% rule", prem+(1-share)*idle, "$m/yr"); put(f"{100*share:.0f}% reinsured at {lab}: value where the host guarantees", sav-prem-(1-share)*idle, "$m/yr")
    put("highest price per $ reinsured that beats capital held by the Bank", 100*idle/face, "%"); put("loss-record capital: highest price, multiple of expected loss", 1+KAPPA*fund["K"]/fund["el"])
    tot = (gl*df).sum(1); q = lambda a: np.quantile(tot, a); ret = q(.95); over = np.maximum(tot-ret, 0); put("losses above the 1-in-20 case: retained limit", ret, "$m"); put("losses above the 1-in-20 case: expected loss ceded, share", 100*over.mean()/tot.mean(), "%"); put("losses above the 1-in-20 case: capital left", np.quantile(np.minimum(tot, ret), .995), "$m")
    for p in (.01, .05): x = np.concatenate([np.repeat(tot, int(p*100)), np.repeat((1-RE_SHARE)*tot, 100-int(p*100))]); put(f"69% reinsured, chance {100*p:.0f}% that reinsurers do not pay: capital", np.quantile(x, .995), "$m")
    put("69% reinsured, sure to pay: capital", (1-RE_SHARE)*fund["K"], "$m"); u = settle(d, Mechanism("u", host_backs=False, cover=3, v=0)); put("no indemnity: expected loss as a multiple of MIGA's price", u["el"]/(RE_RATE*face))
    for v in (.25, .5): s = settle(d, Mechanism("g", cover=3, v=v)); put(f"standing {v}: expected loss, share of the amount covered", 100*s["el"]/face, "%")
    print("== 4. Contracts for difference, same strike as the power contract")
    rng = np.random.default_rng(3); e = rng.standard_normal(d["short"].shape); G = d["G"][..., None]; lsd = np.log(1+(CFD_SD/CFD_MEAN)**2)**.5
    for lab, r in (("price falls in bad years", .5), ("price unrelated to bad years", 0.), ("price rises in bad years", -.5)):
        m = CFD_MEAN*np.exp(lsd*(r*G+np.sqrt(1-r*r)*e)-lsd*lsd/2); top = np.maximum(1-m, 0); back = np.maximum(m-1, 0); dd = dict(d, short=(d["short"]*top).astype(np.float32)); s, h, n = settle(dd, FUND), settle(dd, HOST), settle(dd, NONE); A = fund["A"].sum(); net = A*(top-back).mean(2); gross = A*top.mean(2)
        put(f"{lab}: top-up, average", gross.mean(), "$m/yr"); put(f"{lab}: net of refunds", net.mean(), "$m/yr"); put(f"{lab}: net top-up, worst year in 20", np.quantile(net, .95), "$m"); put(f"{lab}: fund expected loss", s["el"], "$m/yr"); put(f"{lab}: fund capital", s["K"], "$m"); put(f"{lab}: worst-year cash", s["cash"], "$m"); put(f"{lab}: host pays for arrears", s["host"], "$m/yr")
        put(f"{lab}: value of cover against no backing", value(s, n)[1], "$m/yr"); put(f"{lab}: value of cover against host guarantee", value(s, h)[1], "$m/yr"); put(f"{lab}: net top-up in a debt crisis, share of contract", 100*(top-back)[d["inS"]].mean(), "%")
    print("== 5. Technologies")
    for nm, (k, om, life, mo, tail, yrs) in TECH.items():
        pay = k*crf(R0, life)+om; put(f"{nm}: yearly payment per $ invested", pay/k); put(f"{nm}: fund capital per $bn of plant, full standing", fund["K"]/fund["A"].sum()*1000*pay/k, "$m"); put(f"{nm}: amount covered per $ invested", 3*pay/k)
        w0, w1 = wacc_of(none["tariff"]), wacc_of(fund["tariff"]); put(f"{nm}: cut in yearly payment from cover where nothing backs the buyer", 100*(1-(k*crf(w1, life)+om)/(k*crf(w0, life)+om)), "%")
        x, RR = tech_pool(d, nm); put(f"{nm}: s.d. of fund return", 100*x.std(), "%"); put(f"{nm}: fund capital if it holds 50 such projects", cap(gl, gfee) if nm == "solar" else FF.capital_needed(gl, RR, gfee), "$m")
        if mo is not None: put(f"{nm}: average overrun", 100*mo, "%")
    solar = fund["tariff"]*10; put("solar with cover", solar, "$/MWh"); w = {"no backing": wacc_of(none["tariff"]), "host guarantee": wacc_of(host["tariff"]), "cover": wacc_of(fund["tariff"]), "development bank rate": R_MDB}
    print("-- grid: power that cannot be delivered but must be paid for. One GW in a 10 TWh system")
    sg = ENERGY/F.SALES
    for c in (0, .15, .30): g = max(0, 1-F.U0*(1-F.GAP0)/(F.U0+sg*(solar-F.AVOID*(1-c)))); p = F.arrears(g); s = less(pu=p/pU); put(f"{100*c:.0f}% undelivered: arrears", 100*p, "%"); put(f"{100*c:.0f}% undelivered: fund capital", s["K"], "$m"); put(f"{100*c:.0f}% undelivered: host pays", s["host"], "$m/yr"); put(f"{100*c:.0f}% undelivered: cost to the utility", sg*c*F.AVOID*F.SALES, "$m/yr per country")
    print("-- coal: new solar with half its output stored, against the running cost of an old coal plant")
    full = {k: lcoe(r)*10+.5*storage(r) for k, r in w.items()}
    for k, r in w.items(): put(f"{k}: storage", storage(r), "$/MWh"); put(f"{k}: solar with half stored", full[k], "$/MWh"); put(f"{k}: carbon price at which it beats coal running at $50", (full[k]-50)/COAL_E, "$/t"); put(f"{k}: carbon price at which solar alone does", max(0, (lcoe(r)*10-50)/COAL_E), "$/t")
    put("cover lowers the carbon price needed by", (full["no backing"]-full["cover"])/COAL_E, "$/t")
    for sh in (.1, .2):
        g = 1-F.U0*(1-F.GAP0)/(F.U0+sh*(full["cover"]-F.AVOID)); p = F.arrears(g); s = less(pu=p/pU); put(f"{100*sh:.0f}% of sales moved from coal, nobody pays the difference: arrears", 100*p, "%"); put(f"{100*sh:.0f}% of sales moved from coal, nobody pays the difference: fund capital", s["K"], "$m")
    for chi in (.05, .16): put(f"chance a closure still holds after ten years, {100*chi:.0f}% a year reversed", 100*(1-chi)**10, "%")
    with open(Path(__file__).with_name("extensions_results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
