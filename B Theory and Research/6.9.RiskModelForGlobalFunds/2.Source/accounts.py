"""Money parked as collateral: payment accounts and backed loans (note 6.9, Section 11.6). Extends note 3.6.

1 accounts beside guarantees  2 an account in front of a guarantee  3 one pot: what the account holds  4 a market loan backed by an account
Writes accounts_results.csv. python3 accounts.py (about a minute). STYLIZED = assumption. 10 GW, ten countries, $m.
"""
import csv
from pathlib import Path
from scipy.optimize import brentq
from risk_engine import *
import float_fund as FF, scale as S
MWH = ENERGY*100; SB = S.SB
# a market loan (note 3.6): 12 years, repaid evenly after 6 of grace; 7-year Treasuries and Kenya's dollar bonds, December 2026
Y, RM, GRACE, TERM = .0512, .093, 6, 12


def value(s, ref):
    """Yearly saving, and saving less the host's extra payments, final losses and the charge on public capital, which includes the whole account."""
    sav = (ref["tariff"]-s["tariff"])*MWH; return sav, sav-(s["host"]-ref["host"])-s["el"]-s.get("acc_el", 0)-KAPPA*(s["K"]+s.get("acc_size", 0))


# ---- a loan with an account behind it
BAL = np.append([1.]*(GRACE+1), [1-k/(TERM-GRACE) for k in range(1, TERM-GRACE+1)])     # owed at the start of each year, then zero
def payments(rate): return BAL[:-1]*rate+BAL[:-1]-BAL[1:]
def pv(x, r): return float((x*(1+r)**-np.arange(1, len(x)+1.)).sum())


def worth(c, h, left, y=Y):
    """Value at the safe rate of a dollar lent at coupon c, if default comes with chance h a year and lenders then lose `left` of what is owed."""
    alive = (1-h)**np.arange(TERM); return pv(alive*(1-h)*payments(c)+alive*h*BAL[:-1]*(1+c)*(1-left), y)


def loan_saving(M, C, rate, use, rm=RM, loss=L_ORD):
    """Present value saved on $M of usable money. use: 'spend' replaces market debt with the credit; 'claim' the account pays down what lenders are owed;
    'loss' it pays what they lose. The account earns the safe rate and is released as the loan is repaid."""
    h = brentq(lambda x: worth(rm, x, loss)-1, 0, .9); credit = C*payments(rate); full = M*payments(rm)
    if use == "spend": return pv(full-(M-C)*payments(rm)-credit, rm)
    left = loss*(1-C/M) if use == "claim" else max(loss-C/M, 0); c = brentq(lambda x: worth(x, h, left)-1, 0, .9)
    return pv(full-M*payments(c)-credit+C*payments(Y), rm)


def match(d, target, hi=3., **kw):
    """Years of payments in the account at which investors face the same expected loss as under `target`."""
    return brentq(lambda y: settle(d, Mechanism("a", account=y, **kw))["h"]-target, .01, hi, xtol=.002)


def main():
    rows = []
    def put(n, v, u=""): rows.append((n, f"{float(v):.6g}", u)); print(f"{n:<100}{float(v):>10.4g} {u}")
    d = scenarios(World(sims=40_000)); R = FF.returns(d, SB); B = FF.returns(d, "bonds"); HOST, NONE, FUND = Mechanism("h"), Mechanism("n", host_backs=False), S.BASE
    host, none, fund = (settle(d, m) for m in (HOST, NONE, FUND)); A = fund["A"].sum()
    def show(t, s):
        for lab, o in (("no backing", none), ("host guarantees", host)): put(f"{t}: value against {lab}", value(s, o)[1], "$m/yr"); put(f"{t}: same, if the account's money costs nothing", value(s, o)[1]+KAPPA*s.get("acc_size", 0), "$m/yr")
        put(f"{t}: risk charge removed", 100*(1-s["h"]/host["h"]), "%"); put(f"{t}: lost by account and guarantor", s["el"]+s.get("acc_el", 0), "$m/yr"); put(f"{t}: guarantor's capital", s["K"], "$m"); put(f"{t}: guarantor's credit line", S.peak_line(s["cash_y"]), "$m"); put(f"{t}: account", s.get("acc_size", 0), "$m")
    print("== 1. Accounts beside guarantees"); show("guarantee, 3 years", fund); ys = {}
    for pooled in (False, True):
        t = "shared account" if pooled else "separate accounts"; y = ys[pooled] = match(d, fund["h"], pooled=pooled); put(f"{t} as good as the guarantee: years of payments", y); show(t, settle(d, Mechanism("a", account=y, pooled=pooled)))
        z = match(d, fund["h"], 5., pooled=pooled, own_bonds=L_ORD); put(f"{t}, hosts' own bonds: years of payments", z); put(f"{t}, hosts' own bonds: account", z*A, "$m")
        z = match(d, fund["h"], 5., pooled=pooled, refill=FF.LAG); put(f"{t}, refilled after five years: account", z*A, "$m")
    for nm, o in (("no backing", none), ("host guarantees", host)):
        a = settle(d, Mechanism("a", account=ys[True], pooled=True)); gain = value(a, o)[1]+KAPPA*a["acc_size"]; put(f"yearly cost of parked money at which a shared account equals the guarantee, {nm}", 100*(gain-value(fund, o)[1])/a["acc_size"], "%"); put(f"same, at which it is worth nothing, {nm}", 100*gain/a["acc_size"], "%")
    for lt in (.25,):
        for nm, m in (("guarantee", FUND), ("shared account", Mechanism("a", account=ys[True], pooled=True))):
            s = settle(d, replace(m, late=lt)); put(f"hosts late in {100*lt:.0f}% of ordinary years, {nm}: risk charge removed", 100*(1-s["h"]/host["h"]), "%"); put(f"hosts late, {nm}: guarantor's credit line", S.peak_line(s["cash_y"]), "$m")
    print("== 2. A shared account in front of the guarantee")
    for z in (50, 100, 200):
        show(f"guarantee behind a shared account of ${z}m", settle(d, replace(FUND, account=z/A, pooled=True))); s = settle(d, replace(FUND, account=z/A, pooled=True, refill=FF.LAG)); put(f"same, account refilled after five years, ${z}m: guarantor's credit line", S.peak_line(s["cash_y"]), "$m"); put(f"same, ${z}m: guarantor's capital", s["K"], "$m")
    print("== 3. One pot")
    big = settle(d, replace(FUND, account=50., pooled=True)); o = big["acc_out"]; drop = np.diff(50*A-big["acc_left"], axis=1, prepend=0)   # net money out of an account that never runs dry, losses included
    for nm, r in (("bonds", B), ("solar", R)): put(f"one pot that never runs dry in 199 cases of 200, held in {nm}", FF.capital_needed(drop, r), "$m")
    b5 = settle(d, replace(FUND, account=50., pooled=True, refill=FF.LAG)); put("one pot, bonds, refilled after five years", FF.capital_needed(np.diff(50*A-b5["acc_left"], axis=1, prepend=0), B), "$m"); put("one pot, solar, refilled after five years", FF.capital_needed(np.diff(50*A-b5["acc_left"], axis=1, prepend=0), R), "$m")
    put("money out at the worst moment, same account", np.quantile(o.max(1), .995), "$m"); z = ys[True]*A
    put("interest on the shared account, bonds", FF.BOND*z, "$m/yr, real"); put("return on the shared account, solar", FF.SOLAR*z, "$m/yr, real")
    for nm, r in (("bonds", B), ("solar", R)): put(f"opening size {z:.0f}, {nm}, returns kept: runs dry within 20 years", 100*(np.cumsum(drop/np.cumprod(r, 1), 1).max(1) > z).mean(), "%")
    print("== 4. A market loan of $500m with $200m behind it")
    for nm, rate in (("credit at no interest", 0.), ("credit at Treasuries plus 1 point", Y+.01)):
        for use in ("spend", "claim", "loss"): put(f"{nm}, {use}: saving", loan_saving(500, 200, rate, use), "$m PV")
    for loss in (.25, .37, .60): put(f"lenders lose {100*loss:.0f}%: dollars of loan made safe per dollar that pays losses", 1/loss)
    with open(Path(__file__).with_name("accounts_results.csv"), "w", newline="") as fh: csv.writer(fh).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__": main()
