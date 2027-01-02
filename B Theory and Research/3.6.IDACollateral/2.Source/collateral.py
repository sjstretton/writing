"""What a cheap World Bank credit buys: spent, parked as collateral, or used as a guarantee (note 3.6).

Three parts, each written to results.csv:
  A  one government loan, priced with and without a collateral account (Kenya's planned deal is the test)
  B  a local bond whose account holds the host's own bonds (Rwanda's development bank)
  C  solar payment accounts, on the same draws as note 6.9 (imports risk_engine.py from that folder)
python3 collateral.py   (under a minute; numpy and scipy). Inputs marked STYLIZED are assumptions.
"""
import csv, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"6.9.RiskModelForGlobalFunds"/"2.Source"))
import risk_engine as E

# ---- rates, nominal dollars, end of 2026 (sources: 5.Notes/EvidenceCheck)
Y = .0512            # 7-year US Treasury, 31 December 2026
RM = .093            # Kenya dollar bonds due 2033-34, 17 December 2026 (9.36 and 9.26 percent)
IBRD = Y+.010        # IBRD lending: SOFR + 1.26 points for 12 to 15 years, taken as 1 point over Treasuries (STYLIZED)
T = 12               # market loan: 12 years, 6 of grace, like a shorter-maturity credit (STYLIZED; Kenya's tenor is not published)
L = E.L_ORD          # lenders' loss on an unsecured claim in default, 0.37
FEE, CHARGE = .0075, .25   # IDA guarantee fee; share of a guarantee counted against the country's IDA allocation
# credit: (rate, years of grace, last year, share repaid each year after grace)
CREDITS = {"Shorter maturity, 0%": (0., 6, 12), "40-year, 0%": (0., 11, 40), "Regular, 1.31%": (.0131, 6, 31), "Blend, 2.15%": (.0215, 5, 25), "IBRD": (IBRD, 6, 12)}


def balances(grace, last): return np.array([1.]*(grace+1)+[1-k/(last-grace) for k in range(1, last-grace)])      # owed at the start of years 1..last
def payments(rate, grace, last): b = np.append(balances(grace, last), 0.); return b[:-1]*rate+b[:-1]-b[1:]
def pv(x, r): return float((np.asarray(x)*(1+r)**-np.arange(1, len(x)+1.)).sum())
BAL = balances(6, T)


# ------------------------------------------------------------------ A. one loan
def worth(c, h, left):
    """Value at the Treasury rate of $1 lent at coupon c, if default strikes with chance h a year and lenders then lose `left` of the claim."""
    b = np.append(BAL, 0.); alive, v = 1., 0.
    for t in range(T): v += (alive*(1-h)*(b[t]*c+b[t]-b[t+1])+alive*h*b[t]*(1+c)*(1-left))*(1+Y)**-(t+1); alive *= 1-h
    return v


def hazard(rm=RM, loss=L): return brentq(lambda h: worth(rm, h, loss)-1, 0, .9)     # the default chance the market rate implies
def left(phi, rule, loss=L):
    """Share of the claim lost in default when the account holds phi of it."""
    return loss*(1-phi) if rule == "claim" else max(loss-phi, 0.)                    # account pays down the claim, or pays the loss itself
def coupon(phi, rule, rm=RM, loss=L): h = hazard(rm, loss); return brentq(lambda c: worth(c, h, left(phi, rule, loss))-1, 0, .9)


def saving(M, C, rate, use, rm=RM, loss=L, disc=RM):
    """Budget saving (present value, $m) on raising $M of usable money, against an unsecured market loan, while nobody defaults."""
    full = M*payments(rm, 6, T); credit = C*payments(rate, 6, T)
    if use == "spend": new = (M-C)*payments(rm, 6, T)+credit                                         # credit replaces $C of market debt
    elif use in ("claim", "loss"): new = M*payments(coupon(C/M, use, rm, loss), 6, T)+credit-C*payments(Y, 6, T)   # account earns Treasuries, released as the loan is repaid
    elif use == "guarantee":
        g = min(C/CHARGE/M, .95); h = hazard(rm, loss); c = brentq(lambda c: worth(c, h, loss*(1-g))-1, 0, .9)
        new = M*payments(c, 6, T)+FEE*g*M*BAL
    return pv(full-new, disc)


# ------------------------------------------------------------------ B. Rwanda
def rwanda(put, sims=200_000):
    bond, coup, plain, step, acct, yld = 30., 12.85, 14., .40, 10*1.25, 12.5   # RWF bn and %; $24m = RWF 30bn gives 1,250 a dollar; 12.5% is STYLIZED
    put("B: account as share of bond", 100*acct/bond, "%"); put("B: cost to BRD if it keeps the interest and earns the step-down", coup-step-yld*acct/bond, "%")
    put("B: of the fall from 14%: lower risk", plain-coup, "points"); put("B: of the fall: interest on the account", yld*acct/bond, "points"); put("B: of the fall: step-down", step, "points")
    put("B: of the fall: interest on the account, share", 100*(yld*acct/bond)/(plain-coup+step+yld*acct/bond), "%")
    put("B: lower risk if the account pays down the claim", (plain-yld)*acct/bond, "points"); put("B: lower risk if it pays the loss first (most possible)", plain-yld, "points")
    put("B: franc's fall a year, Oct 2023 to Nov 2026", 100*((1482.84/1250)**(1/3.08)-1), "%")
    # the host owes dollars at 0% and holds francs at yld: 6 years of grace, then six repayments
    W = E.World()
    for trend, lab in ((.04, "trend fall 4% a year"), (.06, "trend fall 6% a year"), (.09, "trend fall 9% a year")):
        rng = np.random.default_rng(3); lev = np.zeros(sims); dep = np.zeros(sims); a = np.ones(sims)
        for t in range(1, 13):
            lev += np.log(1+trend)+.04*rng.standard_normal(sims); crash = rng.random(sims) < W.pX[0]
            dep = np.where(crash, np.maximum(dep*W.xkeep, W.xloss), dep*W.xkeep); px = np.exp(lev)/(1-dep)
            a = a*(1+yld/100)-(px/6 if t > 6 else 0)
        put(f"B: chance the host loses on dollars held as francs, {lab}", 100*(a < 0).mean(), "%"); put(f"B: average gain per $1, {lab}, in dollars of year 12", (a/px).mean(), "$")
    pS = 1-(1-E.P_CRISIS)**3                                    # chance of being in a three-year debt crisis in a given year
    for rho in (0., .5, .8):
        cond = E.both(.02, pS, rho)/.02 if rho else pS
        for hair in (.30, .37): put(f"B: bank fails while the host is in crisis, correlation {rho}", 100*cond, "%"); put(f"B: account pays, per $1, correlation {rho}, own bonds lose {hair}", 1-hair*cond, "$")


# ------------------------------------------------------------------ C. solar payment accounts
def account(d, years, pooled, v=1.):
    """Accounts of `years` of contract payments per country pay the utility's shortfall first. The host owes the refill to the World Bank:
    it refills at once, except in a debt crisis with chance q(v), when it waits for the crisis to end and l(v) is lost. Investors claim the rest on the host."""
    w, A = d["w"], E.contract_payment(); q, lmdb = E.standing(v); S, T_, N = d["short"].shape
    bal = np.full((S, N), years*A); owed = np.zeros((S, N)); inv = np.zeros((S, T_)); lost = np.zeros((S, T_)); host = np.zeros((S, T_)); low = np.full(S, N*years*A)
    for t in range(T_):
        cr, bad = d["inS"][:, t], d["inS"][:, t] & (d["u"][:, t] < q); s = A*d["short"][:, t]
        back = np.where(~bad, owed, 0.); late = np.where(~bad & (owed > 0), lmdb, 0.)*back; bal += back-late; lost[:, t] += late.sum(1); host[:, t] += (back-late).sum(1); owed = np.where(~bad, 0., owed)
        pay = s*np.minimum(1, bal.sum(1, keepdims=True)/np.maximum(s.sum(1, keepdims=True), 1e-9)) if pooled else np.minimum(s, bal)
        if pooled: bal = bal-pay; tot = bal.sum(1, keepdims=True); bal = np.repeat(tot/N, N, 1)
        else: bal = bal-pay
        low = np.minimum(low, bal.sum(1)); now = np.where(~bad, pay, 0.); bal += now; owed += pay-now; host[:, t] += now.sum(1)
        u = s-pay; loss = u*cr*E.L_ORD; inv[:, t] = loss.sum(1); host[:, t] += (u-loss).sum(1)
    df = d["df"]; ann = df.sum(); h = E.M_PRICE*(inv*df).sum(1).mean()/(A*N*ann)
    return dict(tariff=E.lcoe(E.R0)/(1-h), h=h, lost=(lost*df).sum(1).mean()/ann, host=(host*df).sum(1).mean()/ann, size=years*A, A=A)


def solar(put):
    d = E.scenarios(E.World(sims=40_000)); N = 10; st = lambda m: E.settle(d, m); ref = st(E.Mechanism("host")); none = st(E.Mechanism("none", host_backs=False))
    bill = lambda o, x: (o["tariff"]-x["tariff"])*E.ENERGY*10                               # $m a year per GW
    net = lambda o, x, el: bill(o, x)-(x["host"]-o["host"])/N-el/N
    gtee = {c: st(E.Mechanism("g", cover=c)) for c in (1, 3)}; fund = gtee[3]["K"]/N; A = ref["A"][0]
    put("C: contract payments", A, "$m/yr per GW")
    grid = (.1, .25, .5, .75, 1., 1.25, 1.5, 2., 3.); acc = {}
    for pooled in (False, True):
        for y in grid:
            x = acc[pooled, y] = account(d, y, pooled); t = f"C: {'pooled' if pooled else 'separate'} accounts, {y} years"
            put(f"{t}: share of investors' risk charge removed", 100*(1-x["h"]/ref["h"]), "%"); put(f"{t}: net value, host guarantees", net(ref, x, x["lost"]), "$m/yr per GW"); put(f"{t}: net value, nothing backs", net(none, x, x["lost"]), "$m/yr per GW")
    for c, g in gtee.items():
        put(f"C: guarantee, {c} years: share of investors' risk charge removed", 100*(1-g["h"]/ref["h"]), "%"); put(f"C: guarantee, {c} years: net value, host guarantees", net(ref, g, g["el"]), "$m/yr per GW"); put(f"C: guarantee, {c} years: net value, nothing backs", net(none, g, g["el"]), "$m/yr per GW")
        for pooled in (False, True):
            b = brentq(lambda y: account(d, y, pooled)["h"]-g["h"], .02, 3, xtol=.01) if account(d, 3, pooled)["h"] < g["h"] else np.nan
            put(f"C: {'pooled' if pooled else 'separate'} account as good as a {c}-year guarantee", b, "years of payments")
            put(f"C: {'pooled' if pooled else 'separate'} account as good as a {c}-year guarantee, size", b*A, "$m per GW")
            if c == 3: acc["as", pooled] = (b, account(d, b, pooled))
    put("C: fund capital behind a 3-year guarantee", fund, "$m per GW")
    # what $100m of credit at 0% does. Carry: what parked money earns. Real or nominal makes no difference to a carry.
    C, carry = 100., Y*100
    # the guarantee is sized at the same dollars per GW as the separate account it replaces
    rows = {"lend to plants": (C/E.CAPEX, None, 0.), "separate account": (C/acc["as", False][1]["size"], acc["as", False][1], carry), "pooled account": (C/acc["as", True][1]["size"], acc["as", True][1], carry),
            "guarantee": (C/CHARGE/acc["as", False][1]["size"], acc["as", False][1], 0.), "fund capital": (C/fund, gtee[3], carry)}
    for k, (gw, x, cy) in rows.items():
        put(f"C: $100m, {k}: covers", gw, "GW"); put(f"C: $100m, {k}: interest earned on parked money", cy, "$m/yr")
        for lab, o in (("host guarantees", ref), ("nothing backs", none)):
            if x is None: v = C*(E.wacc_of(o["tariff"])+.025)                                  # replaces private finance at its real cost; 0% nominal is -2.5% real
            else: v = gw*net(o, x, x.get("lost", x.get("el")))-(FEE*C/CHARGE if k == "guarantee" else 0)
            put(f"C: $100m, {k}: saves, {lab}", v, "$m/yr")
    return grid, acc, gtee, ref


def main():
    global Y
    rows = []
    def put(n, v, u=""): rows.append((n, f"{float(v):.6g}", u))
    h = hazard(); put("A: default chance a year that the market rate implies", 100*h, "%"); put("A: spread over Treasuries", 100*(RM-Y), "points")
    for k, (r, g, t) in CREDITS.items():
        put(f"A: {k}: gift in each $1, at the Treasury rate", 1-pv(payments(r, g, t), Y), "$"); put(f"A: {k}: gift in each $1, at the market rate", 1-pv(payments(r, g, t), RM), "$")
    M, C = 500., 200.
    for phi in (.1, .2, .3, .37, .4, .6): 
        for rule in ("claim", "loss"): put(f"A: coupon, account {phi:.0%} of loan, pays the {rule}", 100*coupon(phi, rule), "%")
    for src, rate in (("IBRD", IBRD), ("0% credit", 0.), ("blend credit", .0215)):
        for use in ("spend", "claim", "loss"): put(f"A: Kenya shape ($200m behind $500m), {src}, {use}: saving", saving(M, C, rate, use), "$m PV")
    put("A: Kenya shape, IBRD, claim: saving at the Treasury rate", saving(M, C, IBRD, "claim", disc=Y), "$m PV"); put("A: Kenya shape, IBRD, loss: saving at the Treasury rate", saving(M, C, IBRD, "loss", disc=Y), "$m PV"); put("A: Kenya shape, IBRD, spend: saving at the Treasury rate", saving(M, C, IBRD, "spend", disc=Y), "$m PV")
    for rm in (.075, .08, .11):
        for use in ("spend", "claim", "loss"): put(f"A: Kenya shape, IBRD, {use}, market rate {100*rm:g}%: saving", saving(M, C, IBRD, use, rm=rm, disc=rm), "$m PV")
    for loss in (.25, .6):
        for use in ("claim", "loss"): put(f"A: Kenya shape, IBRD, {use}, lenders lose {loss:.0%}: saving", saving(M, C, IBRD, use, loss=loss), "$m PV")
    need = brentq(lambda c: pv(M*(payments(RM, 6, T)-payments(c, 6, T))-C*(payments(IBRD, 6, T)-payments(Y, 6, T)), RM)-70, 0, .2); put("A: fall in coupon that gives the World Bank's $70m", 100*(RM-need), "points")
    put("A: fall in coupon, 40% account pays the claim", 100*(RM-coupon(.4, "claim")), "points"); put("A: break-even fall in coupon, IBRD money", 100*(RM-brentq(lambda c: pv(M*(payments(RM, 6, T)-payments(c, 6, T))-C*(payments(IBRD, 6, T)-payments(Y, 6, T)), RM), 0, .2)), "points")
    put("A: fall in coupon at which parking beats spending", 100*(RM-brentq(lambda c: pv(M*(payments(RM, 6, T)-payments(c, 6, T))-C*(payments(RM, 6, T)-payments(Y, 6, T)), RM), 0, .2)), "points")
    for use in ("spend", "claim", "loss", "guarantee"): put(f"A: $100m of 0% allocation behind $500m, {use}: saving", saving(500, 100, 0., use), "$m PV")
    for p in (E.P_CRISIS, 2*E.P_CRISIS): put(f"A: chance the account is called in 12 years, crisis chance {100*p:.1f}% a year", 100*(1-(1-p)**T), "%")
    keep = Y; Y = .040                                   # February 2026, when the deal was designed: new Kenya 2034 notes at 8.1%, Treasuries near 4%
    for use in ("spend", "claim", "loss"): put(f"A: Kenya shape, IBRD, {use}, rates of February 2026: saving", saving(M, C, Y+.010, use, rm=.081, disc=.081), "$m PV")
    Y = keep
    rwanda(put); solar(put)
    with open(HERE/"results.csv", "w", newline="") as f: csv.writer(f).writerows([("quantity", "value", "unit"), *rows])
    for r in rows: print(f"{r[0]:<95}{float(r[1]):10.4g} {r[2]}")


if __name__ == "__main__": main()
