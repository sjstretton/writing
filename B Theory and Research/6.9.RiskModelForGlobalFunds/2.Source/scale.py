"""How far can a counter-indemnified fund grow before it adds risk to the World Bank? (note 6.9, Section 10).

The host indemnifies the Bank, the Bank issues the guarantee, the fund absorbs the losses. Five things may stay with
the Bank: losses beyond the fund, cash until hosts repay, strain on its own loans, capital rules, and a failed indemnity.
Writes scale_results.csv. python3 scale.py (about half a minute). STYLIZED = assumption.
"""
import csv
from pathlib import Path
from risk_engine import *
import float_fund as FF
STOCK = 50_000.0                                 # Bank loans to ten countries, $m (STYLIZED; the cost per GW hardly depends on it)
REAL = 166_000.0                                 # published IDA and IBRD loans to nine of note 3.5's ten real countries, $m
SERVICE = .05/(1-1.05**-10)                      # a year's payment on a ten-year loan at 5%, per dollar (note 3.5)
SB = "solar being built, guaranteed contracts"
BASE = Mechanism("counter-indemnified fund", cover=3)


def standing_path(d, gw, own, claim, stock=STOCK):
    """v in each country and year. What the host would lose rises with the cover's own value ('own' per dollar of a typical
    claim, 1 = as much as the Bank's loans); what it owes rises only when a claim is outstanding. Never above 1."""
    N = d["w"].N; c0 = stock*SERVICE/10; A = contract_payment()*gw/N
    owed = A*d["short"]*(d["run"] <= BASE.cover)*d["inS"]
    return np.minimum(1.0, (1+own*claim*gw/N/c0)/(1+owed/c0)).astype(np.float32)


def bank_losses(d, v, stock=STOCK):
    """Yearly losses on the Bank's own loans: once in a crisis, if the host stops paying in any of its years."""
    q, L = standing(v); bad = d["inS"] & (d["u"] < q); new = bad.copy(); new[:, 1:] &= ~(bad[:, :-1] & (d["u"][:, 1:] == d["u"][:, :-1]))
    return stock/10*(L*new).sum(2)


def peak_line(cash):
    """Most cash out at once, with each call repaid after the recovery lag."""
    c = np.cumsum(cash, 1); o = c.copy(); o[:, FF.LAG:] -= c[:, :-FF.LAG]; return np.quantile(o.max(1), .995)


def left_over(loss, K, R, fee, df):
    """Losses that remain when a fund opened with K is empty, a year."""
    A = np.full(len(loss), float(K)); out = np.zeros_like(loss)
    for t in range(loss.shape[1]): A = A*R[:, t]+fee-loss[:, t]; out[:, t] = np.maximum(-A, 0); A = np.maximum(A, 0)
    return (out*df).sum(1).mean()/df.sum()


def case(d, R, gw, own, claim, stock=STOCK):
    """One size of program: the fund's losses, the strain on the Bank's own loans, and a fund that absorbs both."""
    df = d["df"]; mean = lambda l: (l*df).sum(1).mean()/df.sum(); v = standing_path(d, gw, own, claim, stock)
    s = settle(d, replace(BASE, v=v), gw=gw/d["w"].N); l0, l1 = bank_losses(d, 1.0, stock), bank_losses(d, v, stock); add = l1-l0
    K = FF.capital_needed(s["loss_y"], R, FF.LOAD_FEE*s["el"]); ea = mean(add)
    return dict(s=s, v=v, add=add, el=s["el"], K=K, added=ea, rise=100*ea/mean(l0), tail=np.quantile((l1*df).sum(1), .995)-np.quantile((l0*df).sum(1), .995),
                both=FF.capital_needed(s["loss_y"]+add, R, FF.LOAD_FEE*(s["el"]+ea)), line=peak_line(s["cash_y"]), eb=mean(l0),
                all=FF.capital_needed(s["loss_y"]+l1, R, FF.LOAD_FEE*(s["el"]+mean(l1))))


def main():
    rows = []
    def put(name, val, unit=""): rows.append((name, f"{float(val):.6g}", unit)); print(f"{name:<100}{float(val):>10.4g} {unit}")
    d = scenarios(World(sims=40_000)); df = d["df"]; B, R = FF.returns(d, "bonds"), FF.returns(d, SB)
    s1, host, none = settle(d, BASE), settle(d, Mechanism("h")), settle(d, Mechanism("n", host_backs=False)); claim = s1["claim"]
    print("== 1. What the cover is worth to the host, per dollar it may owe (1 = as much as the Bank's loans)")
    st = lambda tariff: float(own_standing((tariff-s1["tariff"])*ENERGY*10, claim)); pts = lambda tariff: 100*(wacc_of(tariff)-wacc_of(s1["tariff"]))
    lo, hi = st(host["tariff"]), st(none["tariff"]); put("claim in a crisis, per GW", claim, "$m")
    for lab, t in (("host would guarantee anyway", host["tariff"]), ("no other backing", none["tariff"])): put(f"{lab}: standing earned", st(t)); put(f"{lab}: saving per GW", (t-s1["tariff"])*ENERGY*10, "$m/yr"); put(f"{lab}: saving in cost of capital", pts(t), "points")
    even = s1["tariff"]+(none["tariff"]-s1["tariff"])/hi; put("saving at which there is no strain, per GW", (even-s1["tariff"])*ENERGY*10, "$m/yr"); put("same, in cost of capital", pts(even), "points"); put("same, share of the power bill", 100*(even/s1["tariff"]-1), "%")
    a, b = s1["tariff"], none["tariff"]
    for _ in range(40): mid = (a+b)/2; a, b = (mid, b) if pts(mid) < 1.4 else (a, mid)
    mid_own = st(a); put("saving of 1.4 points (paper 3.1): standing earned", mid_own)
    save_ = (host["tariff"]-s1["tariff"])*ENERGY*10-(s1["host"]-host["host"])/10; put("most users would pay where the host guarantees, per GW", save_, "$m/yr")
    print("== 2. Scaling in the same ten countries")
    for lab, ow in (("cover adds nothing the host would miss", 0.0), ("host would guarantee anyway", lo), ("saving of 1.4 points", mid_own), ("full value", 1.0)):
        for G in (10, 50, 200):
            c = case(d, R, G, ow, claim); t = f"{lab}, {G} GW"; fee = FF.LOAD_FEE*c["el"]; hit = d["inS"] & (d["short"] > 0) & (d["run"] <= 3)
            put(f"{t}: claims in a crisis, share of what the Bank is owed", 100*claim*G/(STOCK*SERVICE), "%"); put(f"{t}: standing while a claim is outstanding", c["v"][hit].mean()); put(f"{t}: fund's expected loss", c["el"], "$m/yr"); put(f"{t}: fund in solar", c["K"], "$m"); put(f"{t}: left with the Bank when the fund is empty", left_over(c["s"]["loss_y"], c["K"], R, fee, df), "$m/yr")
            put(f"{t}: added expected loss on the Bank's own loans", c["added"], "$m/yr"); put(f"{t}: same, % rise", c["rise"], "%"); put(f"{t}: added 1-in-200 loss on the Bank's own loans", c["tail"], "$m"); put(f"{t}: fund in solar that absorbs the strain too", c["both"], "$m")
            put(f"{t}: fund in solar that absorbs every loss on the Bank's own loans to these countries", c["all"], "$m")
            put(f"{t}: cost of strain per GW, expected loss and capital charge", (c["added"]+KAPPA*(c["both"]-c["K"]))/G, "$m/yr"); put(f"{t}: credit line, most cash out at once", c["line"], "$m"); put(f"{t}: worst year of payments", c["s"]["cash"], "$m"); put(f"{t}: capital at 20% of the amount covered", .2*3*c["s"]["A"].sum(), "$m"); put(f"{t}: plants built", CAPEX*G, "$m")
    c0 = case(d, R, 10, 1.0, claim); put("Bank's own loans: expected loss", c0["eb"], "$m/yr")
    for nm, r in (("bonds", B), ("solar", R)):
        for al in (.005, .001): need = np.cumsum((s1["loss_y"]-FF.LOAD_FEE*s1["el"])/np.cumprod(r, 1), 1).max(1); K = np.quantile(need, 1-al); put(f"full standing, 10 GW, {nm}, fund fails {100*al:.1f}%: capital", K, "$m"); put(f"full standing, 10 GW, {nm}, fund fails {100*al:.1f}%: left with the Bank", left_over(s1["loss_y"], K, r, FF.LOAD_FEE*s1["el"], df), "$m/yr")
    print("== 2b. Can users pay for it where the host would guarantee anyway? Fee of twice all expected losses, strain included; capital earns its own return")
    grid = (5, 10, 20, 50, 100, 200, 500); fees, lines = [], []
    for G in grid:
        c = case(d, R, G, lo, claim); fees.append(FF.LOAD_FEE*(c["el"]+c["added"])/G); lines.append(c["line"]/G); t = f"host would guarantee anyway, {G} GW"
        put(f"{t}: fee per GW that covers the strain too", fees[-1], "$m/yr"); put(f"{t}: yearly charge on the credit line that users could still pay", 100*(save_-fees[-1])/lines[-1], "%")
    put("size at which fee and a 0.5% charge on the credit line pass what users would pay", np.interp(save_, np.array(fees)+.005*np.array(lines), grid), "GW")
    print("== 3. Tests")
    for stock in (25_000., 100_000.): c = case(d, R, 50, lo, claim, stock); put(f"loan book ${stock/1000:.0f}bn, 50 GW, host would guarantee anyway: cost of strain per GW", (c["added"]+KAPPA*(c["both"]-c["K"]))/50, "$m/yr")
    c = case(d, R, 5, lo, claim); put("5 GW, host would guarantee anyway: cost of strain per GW", (c["added"]+KAPPA*(c["both"]-c["K"]))/5, "$m/yr"); put("5 GW, host would guarantee anyway: % rise in the Bank's expected loss", c["rise"], "%")
    dt = scenarios(World(sims=40_000, nu=4)); Rt = FF.returns(dt, SB); c = case(dt, Rt, 50, 1.0, claim); put("shocks strike together, full value, 50 GW: fund in solar", c["K"], "$m"); put("shocks strike together, full value, 50 GW: credit line", c["line"], "$m")
    for G in (10, 50): c = case(dt, Rt, G, lo, claim); put(f"shocks strike together, host would guarantee anyway, {G} GW: fund in solar that absorbs the strain too", c["both"], "$m")
    for G in (10, 50): c = case(d, FF.returns(d, "clean power, insured countries"), G, lo, claim); put(f"contracts not guaranteed, host would guarantee anyway, {G} GW: fund that absorbs the strain too", c["both"], "$m")
    print("== 4. Scaling by adding countries (1 GW each, the Bank's loans per country unchanged)")
    for N in (10, 20, 50):
        dd = scenarios(World(N=N, sims=40_000 if N == 10 else 20_000)); rr = FF.returns(dd, SB)
        for lab, ow in (("host would guarantee anyway", lo), ("full value", 1.0)):
            c = case(dd, rr, N, ow, claim); put(f"{N} countries, {lab}: fund in solar per 10 GW", c["K"]*10/N, "$m"); put(f"{N} countries, {lab}: same, absorbing the strain too", c["both"]*10/N, "$m"); put(f"{N} countries, {lab}: cost of strain per GW", (c["added"]+KAPPA*(c["both"]-c["K"]))/N, "$m/yr"); put(f"{N} countries, {lab}: credit line per 10 GW", c["line"]*10/N, "$m")
    print("== 5. How fast cover grows with the fund, full standing")
    d25 = scenarios(World(sims=40_000, T=25, seed=11)); R25 = FF.returns(d25, SB); s25 = settle(d25, BASE); reg = .2*3*s1["A"].sum(); f1 = FF.LOAD_FEE*s1["el"]
    for lab, K, fee in (("loss record", c0["K"], f1), ("20% rule", reg, f1), ("20% rule, users pay half of what they save", reg, 5*save_)):
        A = np.cumprod(np.maximum(R25+(fee-s25["loss_y"])/K, 0), 1)
        for yr in (10, 20): put(f"{lab}: GW covered after {yr} years, starting from 10, median", 10*np.median(A[:, yr-1]), "GW"); put(f"{lab}: same after {yr} years, 5th percentile", 10*np.quantile(A[:, yr-1], .05), "GW")
    print("== 6. If the indemnity may carry no standing")
    s0 = settle(d, replace(BASE, v=0)); n0, n1 = (np.cumsum((s["loss_y"]-f1)/np.cumprod(R, 1), 1).max(1) for s in (s0, s1))
    for p in (0, 1, 2, 5, 10): put(f"chance {p}% that standing fails: fund in solar", np.quantile(np.concatenate([np.repeat(n0, p), np.repeat(n1, 100-p)]), .995), "$m")
    print("== 7. The Bank's published loans to nine real countries, $166bn, in place of $50bn")
    for lab, ow in (("host would guarantee anyway", lo), ("saving of 1.4 points", mid_own), ("full value", 1.0)):
        for G in (10, 15, 20, 50, 200):
            c = case(d, R, G, ow, claim, REAL); t = f"$166bn of loans, {lab}, {G} GW"; hit = d["inS"] & (d["short"] > 0) & (d["run"] <= 3)
            put(f"{t}: standing while a claim is outstanding", c["v"][hit].mean()); put(f"{t}: fund in solar", c["K"], "$m"); put(f"{t}: added expected loss on the Bank's own loans", c["added"], "$m/yr"); put(f"{t}: same, % rise", c["rise"], "%")
            put(f"{t}: fund in solar that absorbs the strain too", c["both"], "$m"); put(f"{t}: fund in solar that absorbs every loss on the Bank's own loans to these countries", c["all"], "$m"); put(f"{t}: 20% rule", .2*3*c["s"]["A"].sum(), "$m"); put(f"{t}: fee per GW that covers the strain too", FF.LOAD_FEE*(c["el"]+c["added"])/G, "$m/yr")
    d2 = scenarios(World(sims=40_000, seed=23)); R2 = FF.returns(d2, SB)
    for G in (10, 15, 20): put(f"$166bn of loans, host would guarantee anyway, {G} GW, other random draws: fund in solar that absorbs the strain too", case(d2, R2, G, lo, claim, REAL)["both"], "$m")
    print("== 8. Hosts that are also late outside a debt crisis, 10 GW, full standing")
    for lt in (0, .25, .5):
        for ll in (0, L_MDB):
            if lt == 0 and ll: continue
            s = settle(d, replace(BASE, late=lt, late_loss=ll)); t = f"late in {100*lt:.0f}% of ordinary years with arrears, {100*ll:.1f}% lost"
            put(f"{t}: calls", (s["cash_y"]*df).sum(1).mean()/df.sum(), "$m/yr"); put(f"{t}: fund's expected loss", s["el"], "$m/yr"); put(f"{t}: fund in solar", FF.capital_needed(s["loss_y"], R, FF.LOAD_FEE*s["el"]), "$m"); put(f"{t}: worst year of payments", s["cash"], "$m"); put(f"{t}: credit line, five-year recovery", peak_line(s["cash_y"]), "$m"); put(f"{t}: chance of any call in 20 years", 100*s["anycall"], "%")
    with open(Path(__file__).with_name("scale_results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
