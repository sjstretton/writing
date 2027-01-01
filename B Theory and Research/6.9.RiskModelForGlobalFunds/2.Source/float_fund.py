"""Insurance float and virtual capital (note 6.9, Section 9). Uses the draws of risk_engine.py.

A fund promises cover (the claims come from settle) and holds assets. Two questions:
  float:            how much of other people's money does it hold, and what may it earn on it?
  virtual capital:  how much loss can a dollar of paid-in cash, pledged shares or callable pledge absorb?
Writes float_results.csv. python3 float_fund.py (about half a minute). STYLIZED = assumption.
"""
import csv
from pathlib import Path
from risk_engine import *

BOND = 0.02                                      # real return on safe bonds (STYLIZED)
LAG = 5                                          # years from a call to recovery from the host (STYLIZED)
LOAD_FEE = M_PRICE                               # fee as a multiple of expected loss: the price of risk in paper 3.1
FALL = 0.40                                      # fall in clean power equity when a crisis starts or a currency crashes (paper 4.2)
#            mean real return, yearly s.d. apart from crises, loading on the global factor, countries
SOLAR = .08                                      # real return on solar being built (judgment from IEA surveys; range 6-10%)
ASSETS = {"bonds": (BOND, 0, 0, None), "world equity": (.05, .17, .5, None),        # STYLIZED
          "solar being built, guaranteed contracts": (SOLAR, None, None, ("pool", 50, 1)),     # the central case: see pool()
          "clean power, insured countries": (.10, .20, .3, "in"),                   # mean from paper 4.2; rest STYLIZED
          "clean power, other countries": (.10, .20, .3, "out")}
ALPHA = .005
# A fund that builds solar plants whose contracts are guaranteed and sells them when they run. Shares of cost.
OVER_SD, TAIL_P, TAIL = .15, .0244, .75          # overruns: 2.44% of solar projects exceed 50% (Flyvbjerg et al. 2026); spread and tail size STYLIZED
LOST = .01                                       # plants abandoned with total loss (STYLIZED)
STOP = .15                                       # share of years in which refinancing is shut for everyone (judgment; range 5-30%)
WAIT = SOLAR+.0485                                # a year of waiting: no return, and the extra interest of note 3.5
COMMON = .05                                     # shared shock to equipment and interest costs, half-linked to the global factor (STYLIZED)


def pool(d, n, lev, seed, idio=1.0, wait=1.0, common=1.0, frozen=True):
    """Yearly deviation of a fund of n plants, each built in two years, spread over the insured countries."""
    rng = np.random.default_rng(seed); G = d["G"]; S, T = G.shape; k = n//2              # k plants finish each year
    own = (OVER_SD*np.sqrt(k)*rng.standard_normal((S, T))+TAIL*rng.binomial(k, TAIL_P, (S, T))+rng.binomial(k, LOST, (S, T)))/n
    shut = (d["inS"] | d["hit"]).mean(2); shut = np.where(G < norm.ppf(STOP), 1.0, shut) if frozen else shut   # frozen=False: someone buys the debt in a global freeze
    both_ = COMMON*(.5*G+np.sqrt(.75)*rng.standard_normal((S, T)))
    return lev*(common*both_-idio*own-wait*WAIT*shut), shut


def outside(d, seed=99):
    """Crises and crashes in ten other countries: same global factor, their own country factors."""
    w = d["w"]; rng = np.random.default_rng(seed); ld = loads(w); S, T, N = w.sims, w.T, w.N; g = d["G"][..., None]; cf = rng.standard_normal((S, T, N))
    ev = [a*g+b*cf+np.sqrt(1-a*a-b*b)*rng.standard_normal((S, T, N)) < norm.ppf(p[0]) for (a, b), p in ((ld["S"], w.pS), (ld["X"], w.pX))]
    return ev[0] | ev[1]


def returns(d, name, seed=5):
    """Yearly gross real returns (simulation, year). The mean is net of the falls in crises."""
    m, sd, a, where = ASSETS[name]; S, T = d["G"].shape
    if isinstance(where, tuple):
        x, _ = pool(d, where[1], where[2], seed, *where[3:]); x = np.maximum(1+m+x-x.mean(), .02); return x*(1+m)/x.mean()
    if sd == 0: return np.full((S, T), 1+m)
    z = a*d["G"]+np.sqrt(1-a*a)*np.random.default_rng(seed).standard_normal((S, T))
    fall = 0 if where is None else FALL*(d["hit"] if where == "in" else outside(d)).mean(2)
    x = np.exp(sd*z-sd*sd/2)*(1-fall); return x*(1+m)/x.mean()


def capital_needed(loss, R, fee=0.0, upfront=0.0):
    """Opening fund that survives all but ALPHA of the cases. Each case has an exact answer:
    the largest sum of net claims, each discounted at what the fund itself earned (Proposition 7)."""
    need = np.cumsum((loss-fee)/np.cumprod(R, 1), 1).max(1)
    return max(0.0, float(np.quantile(need, 1-ALPHA))-upfront)


def float_held(cash, L, fee, T, upfront):
    """Insurer's definition: fees not yet earned, less money paid out and still to be recovered."""
    c = np.cumsum(cash*(1-L), 1); owed = c.copy(); owed[:, LAG:] -= c[:, :-LAG]
    t = np.arange(T); unearned = fee*(1-(1+DISC)**-(T-t-.5))/DISC if upfront else np.full(T, fee/2)
    return unearned-owed


def worst_window(loss, R, n=3):
    """Fall in value of an asset over the n-year spells in which the fund's losses are in their worst half percent."""
    S, T = loss.shape; l = np.stack([loss[:, t:t+n].sum(1) for t in range(T-n+1)], 1); r = np.stack([R[:, t:t+n].prod(1) for t in range(T-n+1)], 1)
    return 1-r[l >= np.quantile(l, 1-ALPHA)].mean(), 1-r.mean()


def survives(loss, S0, E, V, rc=0.0):
    """Cash S0, earning rc, pays first; then shares worth E at the start are sold as needed at the year's price V."""
    df = (1+rc)**-np.arange(1, loss.shape[1]+1); loss, V = loss*df, V*df; cum = np.cumsum(loss, 1); short = np.diff(np.maximum(cum-S0, 0), axis=1, prepend=0)
    return (short/V).sum(1) <= E


def solve(f, lo, hi, n=40):
    """Smallest x with f(x) true, f monotone."""
    for _ in range(n): mid = (lo+hi)/2; lo, hi = (lo, mid) if f(mid) else (mid, hi)
    return hi


def roll(K0, loss, R, fee, keep=None, Rsafe=None):
    """Fund balance each year with a constant book. If keep is set, that much stays in bonds and only the surplus is in R."""
    A = np.full(len(loss), float(K0)); out = []; dead = np.zeros(len(loss), bool)
    for t in range(loss.shape[1]):
        r = R[:, t] if keep is None else (np.minimum(A, keep)*Rsafe[:, t]+np.maximum(A-keep, 0)*R[:, t])/np.maximum(A, 1e-9)
        A = A*r+fee-loss[:, t]; dead |= A < 0; A = np.where(dead, 0, A); out.append(A)
    return np.stack(out, 1), dead


def main():
    rows = []
    def put(name, val, unit=""): rows.append((name, f"{float(val):.6g}", unit)); print(f"{name:<98}{float(val):>10.4g} {unit}")
    W = World(sims=40_000); d = scenarios(W); ten = {n: returns(d, n) for n in ASSETS}
    cases = {"v=0": Mechanism("f", cover=3, v=0), "v=1": Mechanism("b", cover=3, v=1)}; res = {k: settle(d, m) for k, m in cases.items()}
    host = settle(d, Mechanism("h")); MWH = ENERGY*W.N*10; ann = res["v=0"]["ann"]
    print("== 0. Assets")
    for n, R in ten.items(): put(f"{n}: mean return", 100*(R.mean()-1), "%"); put(f"{n}: s.d.", 100*R.std(), "%")
    for k, s in res.items():
        lo, el = s["loss_y"], s["el"]; fee = LOAD_FEE*el; L = standing(cases[k].v)[1]; up = fee*ann
        print(f"== 1. Float, {k}"); put(f"{k}: expected loss", el, "$m/yr"); put(f"{k}: fee", fee, "$m/yr"); put(f"{k}: fee, share of amount covered", 100*fee/(3*s['A'].sum()), "%")
        put(f"{k}: most users would pay (saving against host guarantee, less extra host payments)", (host["tariff"]-s["tariff"])*MWH-(s["host"]-host["host"]), "$m/yr"); put(f"{k}: cash paid out a year", s["cash_y"].mean(), "$m/yr")
        for tag, u in (("yearly fee", False), ("fee paid up front", True)):
            f = float_held(s["cash_y"], L, fee, W.T, u); put(f"{k}, {tag}: average float", f.mean(), "$m"); put(f"{k}, {tag}: float per $ of yearly fee", f.mean()/fee, "x"); put(f"{k}, {tag}: float below zero at some point", 100*(f < 0).any(1).mean(), "%"); put(f"{k}, {tag}: float, share of plant investment", 100*f.mean()/(CAPEX*W.N), "%")
        put(f"{k}: fee paid up front, amount", up, "$m"); put(f"{k}: same, if payer discounts at 8%, cost in yearly-fee terms", 100*(up*crf(R0, W.T)/fee-1), "% more")
        print(f"== 2. Capital by what the fund holds, {k}")
        for n, R in ten.items():
            for w in ((0,) if n == "bonds" else (.25, .5, 1)):
                Rw = 1+(1-w)*BOND+w*(R-1)
                put(f"{k}: capital, {100*w:.0f}% in {n}, no fee", capital_needed(lo, Rw), "$m"); put(f"{k}: capital, {100*w:.0f}% in {n}, yearly fee", capital_needed(lo, Rw, fee), "$m"); put(f"{k}: capital, {100*w:.0f}% in {n}, fee up front", capital_needed(lo, Rw, 0, up), "$m")
            if n != "bonds":
                a, b = worst_window(lo, R); put(f"{k}: {n}, value change over the worst three years", -100*a, "%"); put(f"{k}: {n}, same, average three years", -100*b, "%")
        K0 = capital_needed(lo, ten["bonds"], fee); put(f"{k}: worst-year cash", s["cash"], "$m"); put(f"{k}: largest share in assets that cannot be sold at once, no credit line", 100*max(0, 1-s["cash"]/K0), "%")
    print("== 3. Fund over time, constant book of 10 GW")
    W25 = World(sims=40_000, T=25, seed=11); d25 = scenarios(W25); R25 = {n: returns(d25, n) for n in ASSETS}; r25 = {k: settle(d25, m) for k, m in cases.items()}
    for k, s in r25.items():
        lo, fee = s["loss_y"], LOAD_FEE*res[k]["el"]; K0 = capital_needed(res[k]["loss_y"], ten["bonds"], fee); put(f"{k}: opening fund", K0, "$m")
        rules = {"all in bonds": (R25["bonds"], None), **{f"surplus in {n}": (R25[n], K0) for n in list(ASSETS)[1:]}, **{f"all in {n}": (R25[n], None) for n in list(ASSETS)[1:]}}
        for n, (R, keep) in rules.items():
            A, dead = roll(K0, lo, R, fee, keep, R25["bonds"])
            for y in (10, 25): put(f"{k}, {n}: median fund after {y} years, multiple of opening", np.median(A[:, y-1])/K0, "x")
            put(f"{k}, {n}: fund after 25 years, 5th percentile", np.quantile(A[:, -1], .05)/K0, "x"); put(f"{k}, {n}: runs out within 25 years", 100*dead.mean(), "%")
    print("== 4. How fast can it grow if the book grows with the fund?")
    s = res["v=1"]; price = (host["tariff"]-s["tariff"])*MWH-(s["host"]-host["host"])   # the most that users would pay
    face = 3*res["v=1"]["A"].sum()
    for lab, k, n, fee, Kreg in (("ordinary fund, bonds", "v=0", "bonds", None, None), ("ordinary fund, world equity", "v=0", "world equity", None, None), ("ordinary fund, solar being built", "v=0", "solar being built, guaranteed contracts", None, None), ("ordinary fund, clean power in insured countries", "v=0", "clean power, insured countries", None, None), ("ordinary fund, clean power elsewhere", "v=0", "clean power, other countries", None, None),
                                 ("counter-indemnified fund, world equity", "v=1", "world equity", None, None), ("counter-indemnified fund, solar being built", "v=1", "solar being built, guaranteed contracts", None, None), ("counter-indemnified fund, clean power in insured countries", "v=1", "clean power, insured countries", None, None),
                                 ("counter-indemnified fund, solar being built, highest price users accept", "v=1", "solar being built, guaranteed contracts", price, None), ("counter-indemnified fund, solar being built, capital 20% of face", "v=1", "solar being built, guaranteed contracts", None, .2*face), ("counter-indemnified fund, solar being built, highest price users accept, capital 20% of face", "v=1", "solar being built, guaranteed contracts", price, .2*face),
                                 ("World Bank standing, bonds, fee 2 x own loss", "v=1", "bonds", None, None), ("World Bank standing, bonds, highest price users accept", "v=1", "bonds", price, None), ("World Bank standing, bonds, highest price users accept, capital 20% of face", "v=1", "bonds", price, .2*face)):
        fe = LOAD_FEE*res[k]["el"] if fee is None else fee; K = Kreg or capital_needed(res[k]["loss_y"], ten[n], LOAD_FEE*res[k]["el"])
        g = R25[n]+(fe-r25[k]["loss_y"])/K; A = np.cumprod(np.maximum(g, 0), 1); med = np.median(A[:, -1])**(1/25)-1
        put(f"growth, {lab}: capital per 10 GW", K, "$m"); put(f"growth, {lab}: from assets", 100*(R25[n].mean()-1), "%/yr"); put(f"growth, {lab}: from fees less losses", 100*(fe-res[k]["el"])/K, "%/yr")
        put(f"growth, {lab}: median", 100*med, "%/yr"); put(f"growth, {lab}: years to double", np.log(2)/np.log(1+med) if med > 0 else np.inf, "years"); put(f"growth, {lab}: fund halves at some point", 100*(A.min(1) < .5).mean(), "%")
    print("== 5. A second line of insurance whose claims are independent")
    rng = np.random.default_rng(3); el = res["v=0"]["el"]; lo = res["v=0"]["loss_y"]; cat = rng.binomial(W.N, .05, lo.shape)*el/(.05*W.N)
    a, b, c = (capital_needed(x, ten["bonds"], 0) for x in (lo, cat, lo+cat)); put("second line: capital alone", b, "$m"); put("both lines: capital", c, "$m"); put("both lines: capital saved by joining", 100*(1-c/(a+b)), "%"); put("extra capital for the second line, share of its stand-alone need", 100*(c-a)/b, "%")
    print("== 6. Virtual capital: what a dollar of each layer absorbs")
    for k in cases:
        lo = res[k]["loss_y"]; tot = lo.sum(1); S0 = float(np.quantile(tot, 1-ALPHA)); put(f"{k}: paid-in cash needed on its own", S0, "$m")
        for n in list(ASSETS)[1:]:
            V = np.cumprod(ten[n]/ten[n].mean(), 1)   # price only: the owner takes the return each year
            E1 = solve(lambda e: (~survives(lo, 0, e, V)).mean() <= ALPHA, 0, 40*S0); put(f"{k}, {n}: shares needed with no cash", E1, "$m"); put(f"{k}, {n}: cash replaced per $ pledged, shares alone", S0/E1)
            Eh = S0/2; Sh = solve(lambda s_: (~survives(lo, s_, Eh, V)).mean() <= ALPHA, 0, S0); put(f"{k}, {n}: cash replaced per $ pledged, first half", (S0-Sh)/Eh)
            V = np.cumprod(ten[n], 1); Sk = capital_needed(lo, ten["bonds"]); Ek = capital_needed(lo, ten[n]); Eh = Sk/2   # returns kept in the fund
            Sh = solve(lambda s_: (~survives(lo, s_, Eh, V, BOND)).mean() <= ALPHA, 0, Sk); put(f"{k}, {n}: cash replaced per $, returns kept, shares alone", Sk/Ek); put(f"{k}, {n}: cash replaced per $, returns kept, first half", (Sk-Sh)/Eh)
        for p in (.0, .02, .05, .10, .25):           # all callers refuse together with chance p
            f = lambda s_, Y: ((tot > s_+Y)*(1-p)+(tot > s_)*p).mean() <= ALPHA
            Y = S0/2; Sh = solve(lambda s_: f(s_, Y), 0, S0); put(f"{k}, callable, chance of refusal {100*p:.0f}%: cash replaced per $ pledged, first half", (S0-Sh)/Y)
            smin = solve(lambda s_: f(s_, 1e9), 0, S0); put(f"{k}, callable, chance of refusal {100*p:.0f}%: cash still needed however large the pledge", smin, "$m")
        for sh in (.1, .25, .5): put(f"{k}: chance that losses pass {100*sh:.0f}% of the cash requirement in 20 years", 100*(tot > sh*S0).mean(), "%")
    print("== 6b. Do the results depend on the assumptions about clean power?")
    name = "clean power, insured countries"; base = ASSETS[name]; global FALL
    def credit(dd, lo):
        R, B = returns(dd, name), returns(dd, "bonds"); Sk, E = capital_needed(lo, B), (.5*capital_needed(lo, B)); Sh = solve(lambda s_: (~survives(lo, s_, E, np.cumprod(R, 1), BOND)).mean() <= ALPHA, 0, Sk)
        return (Sk-Sh)/E, capital_needed(lo, 1+.5*BOND+.5*(R-1))/Sk
    lo = res["v=0"]["loss_y"]; dt = scenarios(replace(W, nu=4)); lt = settle(dt, cases["v=0"])["loss_y"]
    for lab, mean, fall, dd, l in (("central", .10, .40, d, lo), ("return 6%", .06, .40, d, lo), ("fall 70%", .10, .70, d, lo), ("shocks cluster (t4)", .10, .40, dt, lt)):
        ASSETS[name] = (mean, *base[1:]); FALL = fall; c, m = credit(dd, l); put(f"sensitivity, {lab}: cash replaced per $, returns kept, first half", c); put(f"sensitivity, {lab}: capital with half in clean power, relative to bonds", m, "x")
    ASSETS[name] = base; FALL = .40
    print("== 6c. Solar being built: how far does construction risk spread, and what is left?")
    SB = "solar being built, guaranteed contracts"; keepA = ASSETS[SB]; B = ten["bonds"]
    for k, T in (("v=0", ""), ("v=1", "v=1, ")):
        lo = res[k]["loss_y"]; el0 = res[k]["el"]; Kb = capital_needed(lo, B, LOAD_FEE*el0)
        for lab, par, mean in (("10 plants", (10, 1), SOLAR), ("50 plants", (50, 1), SOLAR), ("200 plants", (200, 1), SOLAR), ("50 plants, construction risk doubled", (50, 1, 2.), SOLAR), ("50 plants, only plant-specific risk", (50, 1, 1., 0., 0.), SOLAR), ("50 plants, only the shut market", (50, 1, 0., 1., 0.), SOLAR), ("50 plants, only shared costs", (50, 1, 0., 0., 1.), SOLAR), ("50 plants, waits cost three times as much", (50, 1, 1., 3.), SOLAR), ("50 plants, debt bought in a global freeze", (50, 1, 1., 1., 1., False), SOLAR), ("50 plants, waits cost three times as much, debt bought in a global freeze", (50, 1, 1., 3., 1., False), SOLAR), ("50 plants, 6% return", (50, 1), .06), ("50 plants, 10% return", (50, 1), .10), ("50 plants, four-fifths debt", (50, 5), SOLAR+.08)):
            ASSETS[SB] = (mean, None, None, ("pool", *par)); R = returns(d, SB); Sk = capital_needed(lo, B); E = Sk/2
            Sh = solve(lambda s_: (~survives(lo, s_, E, np.cumprod(R, 1), BOND)).mean() <= ALPHA, 0, Sk); V = np.cumprod(R/R.mean(), 1); S0 = float(np.quantile(lo.sum(1), 1-ALPHA)); Sp = solve(lambda s_: (~survives(lo, s_, S0/2, V)).mean() <= ALPHA, 0, S0)
            put(f"{T}pool, {lab}: s.d. a year", 100*R.std(), "%"); put(f"{T}pool, {lab}: fund loses value in a year", 100*(R < 1).mean(), "%"); put(f"{T}pool, {lab}: value change over the worst three years for claims", -100*worst_window(lo, R)[0], "%"); put(f"{T}pool, {lab}: same, average", -100*worst_window(lo, R)[1], "%")
            put(f"{T}pool, {lab}: capital with yearly fee", capital_needed(lo, R, LOAD_FEE*el0), "$m"); put(f"{T}pool, {lab}: cash replaced per $, returns kept", (Sk-Sh)/E); put(f"{T}pool, {lab}: cash replaced per $, returns paid out", (S0-Sp)/(S0/2))
        def gap(m): ASSETS[SB] = (m, *keepA[1:]); return capital_needed(lo, returns(d, SB), LOAD_FEE*el0) <= Kb
        put(f"{T}pool: average return at which solar needs no more capital than bonds", 100*solve(gap, .02, .15, 20), "%")
        x, sh = pool(d, 50, 1, 5, frozen=False); put("market shut if debt is bought in a global freeze, share of country-years", 100*sh.mean(), "%")
        ASSETS[SB] = keepA; dev, shut = pool(d, 50, 1, 5); put("market shut, share of country-years", 100*shut.mean(), "%")
        w3 = np.stack([lo[:, t:t+3].sum(1) for t in range(W.T-2)], 1); s3 = np.stack([shut[:, t:t+3].mean(1) for t in range(W.T-2)], 1); put(f"{T}market shut, share of country-years in the worst three-year spells for claims", 100*s3[w3 >= np.quantile(w3, 1-ALPHA)].mean(), "%")
    print("== 6d. Who backs the contract, and what is left for a guarantee on the plants' debt")
    for lab, m in (("nobody", Mechanism("n", host_backs=False)), ("host only", Mechanism("h")), ("host, then 1 year of cover", Mechanism("b1", cover=1)), ("host, then 3 years of cover", cases["v=1"])):
        s = settle(d, m); l = s["inv_y"]; put(f"contract backed by {lab}: losses left for a credit guarantee", s["inv_el"], "$m/yr"); put(f"contract backed by {lab}: capital for a credit guarantee, bonds, no fee", capital_needed(l, B), "$m"); put(f"contract backed by {lab}: capital, bonds, fee 2 x loss", capital_needed(l, B, 2*s["inv_el"]), "$m"); put(f"contract backed by {lab}: capital, solar being built, fee 2 x loss", capital_needed(l, ten[SB], 2*s["inv_el"]), "$m")
    lo, el0 = res["v=0"]["loss_y"], res["v=0"]["el"]; l1, e1 = res["v=1"]["loss_y"], res["v=1"]["el"]
    inv3 = r25["v=1"]["inv_y"]; i3 = res["v=1"]["inv_y"]; eli = res["v=1"]["inv_el"]
    for lab, l20, l25, el_ in (("A: others back the contract, fund takes what is left", i3, inv3, eli), ("B: fund backs the contract", lo, r25["v=0"]["loss_y"], el0), ("B1: counter-indemnified fund backs the contract", l1, r25["v=1"]["loss_y"], e1), ("A+B1: counter-indemnified fund backs the contract and takes what is left", l1+i3, r25["v=1"]["loss_y"]+inv3, e1+eli), ("A+B: fund backs both", lo+i3, r25["v=0"]["loss_y"]+inv3, el0+eli)):
        K = capital_needed(l20, ten[SB], 2*el_); A = np.cumprod(np.maximum(R25[SB]+(2*el_-l25)/K, 0), 1); g = np.median(A[:, -1])**(1/25)-1
        put(f"{lab}: capital, solar being built", K, "$m"); put(f"{lab}: capital, bonds", capital_needed(l20, B, 2*el_), "$m"); put(f"{lab}: median growth if the book grows too", 100*g, "%/yr"); put(f"{lab}: fund halves at some point", 100*(A.min(1) < .5).mean(), "%")
    print("== 7. Return to an investor who pledges shares")
    for k in cases:
        lo = res[k]["loss_y"]; el = lo.mean()
        for n in list(ASSETS)[1:]:
            V = np.cumprod(ten[n]/ten[n].mean(), 1); E = solve(lambda e: (~survives(lo, 0, e, V)).mean() <= ALPHA, 0, 40*lo.sum(1).max())
            r = ten[n]-1; x = r-lo/E; own = (r.mean()-BOND)/r.std(); need = BOND+own*x.std()-x.mean()
            put(f"{k}, {n}: own return", 100*r.mean(), "%"); put(f"{k}, {n}: expected loss per $ pledged", 100*lo.mean()/E, "%"); put(f"{k}, {n}: return with fee of 2 x expected loss", 100*(r.mean()+el/E), "%")
            put(f"{k}, {n}: fee that keeps reward for risk unchanged, multiple of expected loss", need*E/el, "x"); put(f"{k}, {n}: same, per $ pledged", 100*need, "%"); put(f"{k}, {n}: chance of losing a quarter of the pledge in 20 years", 100*(lo.sum(1) > .25*E).mean(), "%")
    print("== 8. Paper 4.2's growth path, then with simulated losses and returns")
    for lab, lam, b in (("record", .0077*.049, .0925), ("stress", .0111, .0925)):
        for Ep in (95, 10):
            K = 5.0
            for t in range(25):
                K += (.04-.005-lam/b)*K+.25*.10*Ep
                if t == 9: put(f"paper 4.2 path, {lab}, ${Ep}bn private equity: 10 years", K, "$bn")
            put(f"paper 4.2 path, {lab}, ${Ep}bn private equity: 25 years", K, "$bn")
    for k in cases:
        lo = r25[k]["loss_y"]; Kr = capital_needed(res[k]["loss_y"], ten["bonds"])
        for Ep in (95, 10):
            K = np.full(len(lo), 5.0); R = R25["clean power, insured countries"]; path = []
            for t in range(25): K = np.maximum(K*(1+BOND-.005-lo[:, t]/Kr)+.25*np.maximum(R[:, t]-1, 0)*Ep, 0); path.append(K)
            for y in (10, 25): put(f"Trust with this model's losses, {k}, ${Ep}bn: median after {y} years", np.median(path[y-1]), "$bn"); put(f"Trust with this model's losses, {k}, ${Ep}bn: 5th percentile after {y} years", np.quantile(path[y-1], .05), "$bn")
    print("== 9. Same answers under the sovereign incentives model's discount rate and turnover?")
    for k in cases:
        for r in (.04, .06): put(f"{k}: capital with losses discounted at {100*r:.0f}%", np.quantile((res[k]["loss_y"]*(1+r)**-np.arange(1, W.T+1)).sum(1), 1-ALPHA), "$m")
    for r in (.06, .10):
        for chi in (.05, .16):
            v = r/(r+chi); put(f"bank, host discounts at {100*r:.0f}%, relationship ends at {100*chi:.0f}% a year: chance of non-payment in a crisis", 100*standing(v)[0], "%"); put(f"bank, host discounts at {100*r:.0f}%, relationship ends at {100*chi:.0f}% a year: expected loss", settle(d, Mechanism("o", cover=3, v=v))["el"], "$m/yr")
    with open(Path(__file__).with_name("float_results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
