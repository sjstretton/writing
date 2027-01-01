"""Stage-one equity, refinancing on a guaranteed contract, and the speed of building. Note 3.5, Section 8.

One plant of the ten-country program (papers 3.1, 3.2), per kW. Equity builds it with a construction
loan. When it runs, new debt is raised against the contract and the remaining shares are sold.
Run: python3 equity.py -> prints every number used, writes equity_results.csv. STYLIZED = assumption.
"""
import csv
import numpy as np
import model as m
from mechanisms import cost, window

I, OM, KWH, T = 800., 12., 1752., 25
G = .80                            # debt share while building, and of cost when refinanced (paper 3.2)
R1 = .08                           # one loan for life: 0.8x8 + 0.2x18 = 10% (Time and Chance, ch. 18)
RC, KE = .105, .18                 # construction debt; return stage-one equity needs (Time and Chance, ch. 18). 0.8x10.5+0.2x18 = 12%
CASES = dict(                      # refinanced debt rate, cash-flow cover lenders want, yield buyers of the shares want
    plain=(.080, 1.35, .12),       # ordinary project bond (paper 3.2's 8%); cover and yield STYLIZED
    guar=(.0566, 1.20, .10),       # guaranteed contract, pooled (paper 3.2's 5.65%); cover and yield STYLIZED
    market=(.0658, 1.20, .10))     # the same with the thicker cushion of actual deals
rows = []
def put(n, v, u=""):
    rows.append((n, f"{v:.6g}", u)); print(f"{n:<74}{v:>10.4g} {u}")
def ann(r, n): return (1-(1+r)**-n)/r
def cf(p): return p/100*KWH-OM
EQ = (1-G)*I
def debt_at_cod(rc=RC, wait=0, over=0):
    """Half the plant is paid for 1.5 years before completion and half 0.5 years before."""
    return G*I*(1+over)*.5*((1+rc)**1.5+(1+rc)**.5)
def full_cost(): return .5*I*((1+RC)**1.5+(1+RC)**.5)
def sell(p, rd, dscr, ke, cap="cost"):
    """Cash to stage one at completion: new debt plus value of the shares, less the construction loan."""
    c = cf(p); ds = c/dscr; D = ds*ann(rd, T)
    if cap == "cost": cap = G*full_cost()          # central case: no more than 80% of cost with interest
    if cap is not None and D > cap: D = cap; ds = D/ann(rd, T)
    return D, (c-ds)*ann(ke, T)
def irr(x, late=0):
    """Two equal payments 1.5 and 0.5 years before completion, x received at completion (+late)."""
    if x <= 0: return -1.
    lo, hi = -.99, 20.
    for _ in range(80):
        r = (lo+hi)/2; f = x/(1+r)**late-EQ*.5*((1+r)**1.5+(1+r)**.5); lo, hi = (r, hi) if f > 0 else (lo, r)
    return r
def tariff_for(target, case, cap="cost"):
    lo, hi = 1., 12.
    for _ in range(60):
        p = (lo+hi)/2; D, S = sell(p, *case, cap=cap); lo, hi = (p, hi) if irr(D+S-debt_at_cod()) < target else (lo, p)
    return p
def report(nm, p, case, cap="cost"):
    D, S = sell(p, *case, cap=cap); x = D+S-debt_at_cod()
    put(f"{nm}: new debt, % of cash cost", 100*D/I, "%"); put("   shares worth", S, "$/kW"); put("   cash to stage one per $ put in", x/EQ, "x"); put("   return a year", 100*irr(x), "%")
    put("   cash back from the new debt alone, per $", (D-debt_at_cod())/EQ, "x")
    return x


def main():
    print("== Cost of capital, power and carbon")
    for r in (.10, .08, .069, .06, .04): put(f"cost of power at {100*r:.1f}%", m.lcoe(r), "c/kWh")
    d = (m.lcoe(.09)-m.lcoe(.08))*10; put("one point of cost of capital (9 to 8%)", d, "$/MWh")
    for ef in (.446, .6, .9): put(f"   same as a carbon price of, at {ef} t/MWh", d/ef, "$/t")
    a, b = cost(.10, .10)*10, cost(.12, .06924)*10
    put("single loan at 10%", a, "$/MWh"); put("two stages, guaranteed and pooled", b, "$/MWh"); put("   same as a carbon price of, 0.6 t/MWh", (a-b)/.6, "$/t"); put("   and for gas, 0.446", (a-b)/.446, "$/t")
    for lab, alt in (("gas fuel at $12/mmBtu", 90), ("gas fuel at $6/mmBtu", 45), ("cheap coal fuel and running cost", 35)):
        w = np.arange(.01, .4, .0005); ok = w[[m.lcoe(x)*10 <= alt for x in w]]; put(f"solar beats {lab} up to a cost of capital of", 100*ok.max(), "%")

    print("== Stage-one equity"); p0 = cost(.10, .10); put("tariff bid on one loan at 10%", p0, "c/kWh"); put("equity put in", EQ, "$/kW"); put("construction loan at completion", debt_at_cod(), "$/kW")
    hold = cf(p0)-debt_at_cod(R1)/ann(R1, T)      # one 8% loan kept for life
    lo, hi = 0., 1.
    for _ in range(60):
        r = (lo+hi)/2; f = hold*ann(r, T)-EQ*.5*((1+r)**1.5+(1+r)**.5); lo, hi = (r, hi) if f > 0 else (lo, r)
    HOLD = r; put("one loan for life: return a year on equity", 100*r, "%"); put("   dividends a year per $", hold/EQ, "x")
    report("refinanced without the guarantee", p0, CASES["plain"]); x = report("refinanced on the guaranteed contract (central)", p0, CASES["guar"])
    V = x+debt_at_cod(); C = EQ+debt_at_cod(); put("   plant worth, over what it cost", 100*(V/C-1), "%"); put("   plant worth", V, "$/kW"); put("   cost with interest", C, "$/kW"); put("   check: 1 + gain/equity", 1+(V-C)/EQ, "x")
    report("   thicker cushion", p0, CASES["market"]); report("as much debt as the contract supports", p0, CASES["guar"], cap=None)
    print("-- one change at a time, from the plain refinancing")
    q = list(CASES["plain"]); base = sum(sell(p0, *q, cap=None))-debt_at_cod()
    for i, nm in ((0, "cheaper debt"), (1, "more debt per $ of income"), (2, "buyers accept a lower yield")):
        q[i] = CASES["guar"][i]; x = sum(sell(p0, *q, cap=None))-debt_at_cod(); put(f"   {nm}: adds to cash per $", (x-base)/EQ, "x"); base = x

    print("== Who gets the gain")
    pg = tariff_for(KE, CASES["guar"]); pp = tariff_for(KE, CASES["plain"])
    put("tariff that leaves stage one 18%, guaranteed", pg, "c/kWh"); put("   fall from the one-loan bid", 100*(pg/p0-1), "%"); put("tariff that leaves stage one 18%, no guarantee", pp, "c/kWh")
    for s in (0, .25, .5, .75, 1):
        p = p0-s*(p0-pg); D, S = sell(p, *CASES["guar"]); x = D+S-debt_at_cod()
        put(f"{100*s:.0f}% of the gain to consumers: tariff", p, "c/kWh"); put("   cash per $", x/EQ, "x"); put("   return a year", 100*irr(x), "%"); put("   surplus above 18%", x-EQ*.5*(1.18**1.5+1.18**.5), "$/kW")
    sur = sum(sell(p0, *CASES["guar"]))-debt_at_cod()-EQ*.5*(1.18**1.5+1.18**.5)
    put("surplus per GW if the tariff does not fall", sur, "$m"); t = KWH*.6*T/1000
    put("   per tonne over 25 years", sur/t, "$/t"); put("   quarter share to the host, 10 GW", .25*sur*10, "$m")

    print("== Risk to stage one"); rng = np.random.default_rng(3); n = 200_000
    ps, mw, _ = window(); shut = rng.random(n) < ps; wait = np.where(shut, rng.geometric(1/mw, n), 0); wait = np.where(shut, np.clip(wait, 1, 8), 0)
    over = np.maximum(rng.normal(.03, .10, n), -.05)
    put("mean wait if shut", wait[shut].mean(), "years")
    def risky(p):
        D, S = sell(p, *CASES["guar"]); loan = np.full(n, debt_at_cod())
        for k in range(1, 9): loan = np.where(wait >= k, loan*(1+RC)-cf(p), loan)   # income pays the loan while waiting
        return np.maximum(D+S-loan-over*I, 0)                                       # overrun met by equity
    def show(lab, p):
        x = risky(p); put(f"{lab}: tariff", p, "c/kWh"); put("   share of the gain to consumers", 100*(p0-p)/(p0-pg), "%"); put("   mean cash per $", x.mean()/EQ, "x")
        put("   chance of getting back less than was put in", 100*(x < EQ).mean(), "%"); put("   return a year on average cash", 100*irr(x.mean(), wait.mean()), "%"); return x.mean()/EQ
    for s in (0, .5, 1): show(f"{100*s:.0f}% to consumers", p0-s*(p0-pg))
    def solve(f):
        lo, hi = 3., p0
        for _ in range(40):
            p = (lo+hi)/2; lo, hi = (lo, p) if f(p) else (p, hi)
        return p
    pr = solve(lambda p: irr(risky(p).mean(), wait.mean()) >= KE); show("average return of 18% after risks", pr); put("   fall from the one-loan bid", 100*(pr/p0-1), "%")
    pace = {}
    for g in (.05, .15, .30):
        pace[g] = solve(lambda p: risky(p).mean()/EQ >= (1+g)**3); show(f"just enough to grow {100*g:.0f}% a year", pace[g])
    D, S = sell(p0, *CASES["guar"]); put("10% overrun cuts cash per $ by", .1*I/EQ, "x")

    print("== Speed of building: 12 years, equity for 5 GW a year at the start, sold every 3 years (2 to build, 1 to sell)")
    def race(mult, lim, years=12, cycle=3):
        """Each year builds the smaller of what equity can fund and what sites, grids and buyers allow."""
        E = np.zeros(years+10); E[:cycle] = 5*EQ; tot = idle = 0.; room = 5.
        for y in range(years):
            want = E[y]/EQ; b = min(want, room); tot += b; idle += want-b
            E[y+cycle] += (b*mult+(want-b))*EQ; room *= 1+lim
        return tot, 100*idle/(tot+idle)
    def kept(years=12):
        """Shares kept for life: only the first three years' equity, then dividends, build plants."""
        c = np.zeros(years+5); c[:3] = 5*EQ; gw = 0.
        for y in range(years):
            gw += c[y]/EQ
            for z in range(y+2, years): c[z] += c[y]*hold/EQ
        return gw
    put("shares kept, dividends reinvested", kept(), "GW"); put("sold at cost", race(1., 9.)[0], "GW")
    for lim in (.05, .15, .30):
        put(f"sites and grid grow {100*lim:.0f}%: most that could be built", sum(5*(1+lim)**y for y in range(12)), "GW")
        for lab, p in (("all the gain kept", p0), ("half kept", p0-.5*(p0-pg)), ("just enough", pace[lim]), ("average return 18%", pr)):
            t_, i_ = race(risky(p).mean()/EQ, lim); put(f"   {lab}: GW", t_, "GW"); put("      equity with nothing to buy", i_, "%")
    put("equity growth a year, all kept", 100*((risky(p0).mean()/EQ)**(1/3)-1), "%"); put("equity growth a year, half kept", 100*((risky(p0-.5*(p0-pg)).mean()/EQ)**(1/3)-1), "%"); put("equity growth a year, 18% average return", 100*((risky(pr).mean()/EQ)**(1/3)-1), "%")
    put("equity growth a year, half kept, five-year cycle", 100*((risky(p0-.5*(p0-pg)).mean()/EQ)**(1/5)-1), "%")
    S_ = np.linspace(0, 1, 21); CURVE = {g: [race(risky(p0-s*(p0-pg)).mean()/EQ, g)[0]/sum(5*(1+g)**y for y in range(12)) for s in S_] for g in (.05, .15, .30)}
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    INK, MUT, GRID = "#191919", "#666666", "#e1e0d9"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT})
    fig, ax = plt.subplots(figsize=(6.4, 3.1))
    for g, c, dy in ((.05, "#257de0", 0), (.15, "#f47230", 0), (.30, "#191919", 0)):
        y = 100*np.array(CURVE[g]); ax.plot(100*S_, y, color=c, lw=2); ax.text(101.5, y[-1]+dy, f"{100*g:.0f}% a year", va="center", fontsize=8.5)
    ax.set_xlim(0, 128); ax.set_ylim(0, 105); ax.set_xticks([0, 25, 50, 75, 100]); ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
    ax.set_xlabel("Share of the refinancing gain that goes to power bills, %"); ax.set_ylabel("Built, % of what sites,\ngrids and buyers allow", fontsize=8); ax.text(101.5, 100, "Sites, grids and\nbuyers grow by", fontsize=8.5, color=MUT, va="center")
    for k in ("top", "right", "left"): ax.spines[k].set_visible(False)
    ax.spines["bottom"].set_color(GRID); fig.savefig(m.HERE/"figures/fig5-equity-speed.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close()
    print("== Incentive arithmetic, 10 GW"); q = 17.52
    gain = cost(.10, .10)*10-cost(.12, .06924)*10; put("cash subsidy giving the same cut in cost", gain*q, "$m/yr"); put("capital charge plus expected loss on three years of cover", .2*3*m.A*10*.08+m.summary(m.simulate())["el"], "$m/yr")
    with open(m.HERE/"equity_results.csv", "w", newline="") as f: csv.writer(f).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
