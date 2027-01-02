"""Risk engine for note 6.9, 'Price the Promise'.

Two steps, kept apart so that every mechanism is judged on the same draws:
  scenarios(world)        what goes wrong: utility arrears, debt crises, currency crashes
  settle(draws, mech)     who pays: utility -> host government -> guarantor or fund -> investors

The risk process is that of note 3.5 (2.Source/model.py there), made general: countries may
differ, the copula may have fat tails, and the mechanism is an input instead of being built in.
Parameters marked STYLIZED are assumptions, not estimates. Needs numpy and scipy.
"""
from dataclasses import dataclass, field, replace
import numpy as np
from scipy.stats import norm, t as student, multivariate_normal

# ---- plant and finance (papers 3.1, 3.2, note 3.5)
CAPEX, OM, CF, LIFE = 800.0, 12.0, 0.20, 25     # $/kW, $/kW-year, capacity factor, years
R0 = 0.08            # real cost of capital with no payment risk
R_MDB = 0.039        # real cost of a development bank loan (note 3.4)
DISC = 0.04          # real discount rate for losses (STYLIZED)
M_PRICE = 2.0        # price of risk: investors charge twice the expected loss (paper 3.1)
KAPPA = 0.08         # annual charge on public capital (note 3.5)
# ---- creditor records
# Estimates are from 5.Notes/ParameterEstimates, the supplement to this note. Versions up to 0.5 used assumptions: see ASSUMED in parameters.py
P_CRISIS = 0.019                                # chance a debt crisis starts (estimate, 1976-2024; 90% range 0.010-0.032)
Q0, L_MDB = 0.34, 0.099                         # World Bank's own record, 1981-2023: defaults on it per debt crisis; average loss when not repaid
PD_MDB = P_CRISIS*Q0                            # chance a year that the World Bank is not repaid
L_ORD = 0.37                                    # Cruces and Trebesch 2013: average haircut
# (global, country) loadings. S and X estimated. U: the global part from defaults of public companies, the rest set so that arrears and debt crises
# in one country correlate at 0.50, which no data source pins down (STYLIZED)
LOAD = dict(S=(0.31, 0.65), X=(0.31, 0.65), U=(0.20, (0.50-0.20*0.31)/0.65))


def crf(r, n=LIFE): return r/(1-(1+r)**-n)
def lcoe(r): return 100*(CAPEX*crf(r)+OM)/(8760*CF)            # US cents per kWh
ENERGY = 8760*CF/1000                                           # TWh a year per GW


def wacc_of(tariff):
    """Cost of capital at which the plant breaks even at this tariff."""
    lo, hi = 1e-4, .6
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if lcoe(mid) < tariff else (lo, mid)
    return lo


@dataclass(frozen=True)
class World:
    N: int = 10
    T: int = 20
    pU: tuple = (0.15/1.15,)     # chance of arrears in a year (paper 3.1)
    pS: tuple = (P_CRISIS,)      # chance a debt crisis starts
    pX: tuple = (0.051,)         # chance of a real currency crash (estimate)
    Dc: int = 3                  # years a debt crisis lasts (STYLIZED)
    recU: float = 0.60           # arrears the utility repays itself (paper 3.1)
    recUc: float = 0.30          # the same in a debt crisis (STYLIZED)
    xloss: float = 0.25          # real dollar value lost in a crash (estimate)
    xkeep: float = 0.86          # share of that loss left a year later (estimate)
    shift: float = 1.0           # dollar contract: a crash raises utility distress by 1 s.d. (STYLIZED)
    dollar: bool = True
    spell: float = None          # average length of a spell of arrears in years, same share of years in arrears; None = each year drawn afresh
    nu: float = None             # degrees of freedom of a t copula; None = Gaussian
    corr: float = 1.0            # multiplies every correlation
    sims: int = 20_000
    seed: int = 7

    def vec(self, k):
        v = np.asarray(getattr(self, k), float)
        return np.broadcast_to(v, (self.N,)) if v.size == 1 else v


@dataclass(frozen=True)
class Mechanism:
    name: str
    host_backs: bool = True      # does the host government stand behind its utility?
    cover: int = 0               # years of arrears the guarantor pays per episode
    v: float = 1.0               # relationship value relative to the development bank benchmark
    first_loss: float = 0.0      # share of contract value the fund absorbs before note holders
    loan: bool = False           # development bank lends the capital instead
    r0: float = R0               # cost of capital before any payment risk
    capture: float = 0.0         # share of claims met from receipts held abroad (future-flow deals)
    pledge: float = 0.0          # host money pledged against losses, $m per country (trust accounts)
    late: float = 0.0            # chance, one number or one per country, that a host outside a debt crisis does not pay its utility's arrears in time
    late_loss: float = 0.0       # share of such late payments never recovered (Ghana 2020-25: none)
    account: float = 0.0         # years of contract payments held in an account per country, which pays before the guarantor; the host owes the refill to the World Bank
    pooled: bool = False         # the countries share one account
    own_bonds: float = 0.0       # share of the account's value lost in a country while its host is in crisis, if it holds the hosts' bonds
    refill: int = 0              # years before a host that stopped repaying refills the account; 0 = when its crisis ends


def loads(w):
    k = w.corr**.5
    return {i: (a*k, b*k) for i, (a, b) in LOAD.items()}


def standing(v):
    """Chance of non-payment in a crisis and loss given non-payment (note 3.5, Section 5)."""
    s = np.minimum(v, 1.0)
    return Q0**np.asarray(v, float), L_MDB**s*L_ORD**(1-s)


def scenarios(w):
    """Draw the three risks. Arrays are (simulation, year, country)."""
    rng = np.random.default_rng(w.seed); ld = loads(w); S, T, N = w.sims, w.T, w.N
    ppf = norm.ppf if w.nu is None else (lambda p: student.ppf(p, w.nu))
    c = {k: ppf(w.vec("p"+k)) for k in "USX"}
    if w.spell:                                        # a spell starts with chance p/(1-p)/spell and ends with chance 1/spell; own random stream
        pu = w.vec("pU"); c["U"] = ppf(pu/(1-pu)/w.spell); rs = np.random.default_rng(w.seed+2000); on = rs.random((S, N)) < pu
    short = np.zeros((S, T, N), np.float32); inS = np.zeros((S, T, N), bool)
    run = np.zeros((S, T, N), np.int8); udraw = np.zeros((S, T, N), np.float32); fx = np.zeros((S, T, N), np.float32)
    G = np.zeros((S, T), np.float32); hit = np.zeros((S, T, N), bool)   # global factor; crisis starts or currency crashes
    left = np.zeros((S, N), int); stuck = np.zeros((S, N), bool); rn = np.zeros((S, N), int)
    if w.spell: rn = np.where(on, rs.geometric(1/w.spell, (S, N)), 0)
    u = np.ones((S, N)); f = np.zeros((S, N))
    for t in range(T):
        g, cf = rng.standard_normal((S, 1)), rng.standard_normal((S, N))
        scale = 1.0 if w.nu is None else np.sqrt(w.nu/rng.chisquare(w.nu, (S, 1)))
        z = {k: scale*(a*g+b*cf+np.sqrt(1-a*a-b*b)*rng.standard_normal((S, N))) for k, (a, b) in ld.items()}
        new_u = rng.random((S, N))
        X = z["X"] < c["X"]
        start = (z["S"] < c["S"]) & (left == 0)
        U = z["U"]-(w.shift*X if w.dollar else 0) < c["U"]
        G[:, t] = g[:, 0]; hit[:, t] = start | X
        left = np.where(start, w.Dc, left); cr = left > 0
        u = np.where(start, new_u, u); stuck = np.where(start, U, stuck & cr)
        if w.spell: U = on = U | on & (rs.random((S, N)) > 1/w.spell)
        arr = U | stuck; rn = np.where(arr, rn+1, 0)
        short[:, t] = arr*np.where(cr, 1-w.recUc, 1-w.recU); inS[:, t] = cr; run[:, t] = np.minimum(rn, 100); udraw[:, t] = u
        f = np.where(X, np.maximum(f*w.xkeep, w.xloss), f*w.xkeep); fx[:, t] = f
        left = np.maximum(left-1, 0)
    return dict(w=w, short=short, inS=inS, run=run, u=udraw, fx=fx, G=G, hit=hit, df=(1+DISC)**-np.arange(1, T+1))


def contract_payment(mech=None):
    """$m a year per GW, at the tariff with no payment risk. A loan is repaid as debt service."""
    if mech is not None and mech.loan: return CAPEX*crf(R_MDB)
    return ENERGY*lcoe(mech.r0 if mech else R0)*10


def run_account(short, years_paid, stop, crisis, loss, pooled, own_bonds, refill=0):
    """Account pays the shortfall until empty. The host refills it in the same year unless `stop`; then it owes the money until it no longer stops (or for `refill` years), and
    a share `loss` of that is never paid. years_paid: $m in the account per country. Returns what the account pays, what it loses, money still out at each year's end, and balances."""
    S, T, N = short.shape; bal = np.ones((S, N))*years_paid; owed = np.zeros((S, N)); loss = np.broadcast_to(loss, short.shape); paid, lost, out = (np.zeros(short.shape) for _ in range(3)); left = np.zeros((S, T, N)); new = np.zeros(short.shape)
    for t in range(T):
        s, st = short[:, t], stop[:, t]; back = (new[:, t-refill] if t >= refill else 0*owed) if refill else np.where(st, 0., owed); lost[:, t] = loss[:, t-(refill or 1)]*back if t else 0.; bal += back-lost[:, t]; owed = owed-back
        f = 1-own_bonds*crisis[:, t]                   # what a dollar of the account's bonds fetches
        if pooled: f = f.mean(1, keepdims=True); pay = s*np.minimum(1, bal.sum(1, keepdims=True)*f/np.maximum(s.sum(1, keepdims=True), 1e-9)); use = (pay/f).sum(1, keepdims=True); bal = np.repeat((bal.sum(1, keepdims=True)-use)/N, N, 1)
        else: pay = np.minimum(s, bal*f); bal = bal-pay/f
        now = np.where(st, 0., pay/f); bal = bal+now; new[:, t] = pay/f-now; owed = owed+new[:, t]; paid[:, t] = pay; out[:, t] = owed; left[:, t] = bal
    return paid, lost, out, left


def settle(d, m, gw=1.0):
    """Run the payment waterfall. Everything in $m; 'loss' is final, 'cash' is before recovery."""
    w, A = d["w"], contract_payment(m)*np.broadcast_to(gw, (d["w"].N,))
    q, L = standing(m.v); bad = d["inS"] & (d["u"] < q*(1-m.capture))
    late = np.zeros_like(bad)
    if np.any(m.late):                                 # own random stream, so results without it do not move
        late = ~d["inS"] & (np.random.default_rng(w.seed+1000).random(bad.shape) < m.late)
    if m.loan:                                         # the state owns the plant and owes the bank
        due = A*(d["run"] >= 0)
        call, unc = due*bad, 0*d["short"]; short = A*d["short"]
        g_loss, inv, host = L*call, unc, short-L*call
        cash = call
    else:
        whole = short = A*d["short"]; cov = d["run"] <= m.cover; acc = 0.0
        if m.account:                                  # the account pays first; the guarantor and the investors meet what is left
            assert m.host_backs, "the host must owe the refill"
            paid, acc, out_, bal_ = run_account(whole, m.account*A, bad | late, d["inS"], np.where(d["inS"], L, m.late_loss), m.pooled, m.own_bonds, m.refill); short = whole-paid
        if m.host_backs:                               # crisis: the host pays the guarantor with chance 1-q
            call = short*cov*(bad | late); g_loss, cash = (L*bad+m.late_loss*late)*call, call
            inv = short*~cov*(d["inS"]*L_ORD+m.late_loss*late)
        else:                                          # no indemnity: the guarantor eats the arrears
            call = short*cov; g_loss = cash = call; inv = short*~cov
        if m.pledge:                                   # pledged balances absorb the guarantor's losses first
            cum = np.cumsum(g_loss, 1); g_loss = np.diff(np.maximum(cum-m.pledge, 0), axis=1, prepend=0)
        host = whole-g_loss-inv-acc; short = whole
    df = d["df"]; pvA = A.sum()*df.sum(); ann = df.sum()
    if m.first_loss:                                   # the fund takes the first slice of pool losses
        cum = np.cumsum(inv.sum(2)*df, 1); lay = np.minimum(cum, m.first_loss*pvA)
        fl = np.diff(lay, axis=1, prepend=0)/df; share = fl/np.maximum(inv.sum(2), 1e-12)
        add = inv*share[..., None]; inv, g_loss, cash = inv-add, g_loss+add, cash+add
    lg = g_loss.sum(2); path = np.cumsum(lg*df, 1)
    K = np.quantile(path[:, -1], .995)                 # capital: covers final losses in 199 cases of 200
    h = M_PRICE*(inv.sum(2)*df).sum(1).mean()/pvA
    tariff = lcoe(R_MDB) if m.loan else lcoe(m.r0)/(1-h)
    out = dict(mech=m, A=A, el=path[:, -1].mean()/ann, K=K, cash=np.quantile(cash.sum(2).max(1), .995),
               host=(host.sum(2)*df).sum(1).mean()/ann, host_peak=np.quantile(host, .995),
               inv_el=(inv.sum(2)*df).sum(1).mean()/ann, h=h, tariff=tariff, pvA=pvA, ann=ann,
               by_country=(g_loss*df[None, :, None]).sum(1), path=path, loss_y=lg, cash_y=cash.sum(2), inv_y=inv.sum(2),
               anycall=(cash.sum((1, 2)) > 0).mean(), short=(short.sum(2)*df).sum(1).mean()/ann,
               claim=call[call > 0].mean() if (call > 0).any() else 0.0)
    if m.account: out.update(acc_size=m.account*A.sum(), acc_el=(acc.sum(2)*df).sum(1).mean()/ann, acc_paid=paid.sum(2), acc_out=out_.sum(2), acc_left=bal_.sum(2))
    for x in (.995,): out["host_year"] = np.quantile(host.max(1), x)     # worst year, one country
    return out


# ------------------------------------------------------------------ closed forms
def both(pa, pb, rho):
    """Chance that two linked events happen together (Gaussian copula)."""
    return float(multivariate_normal([0, 0], [[1, rho], [rho, 1]]).cdf([norm.ppf(pa), norm.ppf(pb)]))


def rho_in(a="U", b="S", corr=1.0): return corr*(LOAD[a][0]*LOAD[b][0]+LOAD[a][1]*LOAD[b][1])


def cond_joint(g, pU, pS, corr=1.0, n=64):
    """Chance of a double failure given the global factor g: integrate over the country factor."""
    x, wt = np.polynomial.hermite_e.hermegauss(n); wt = wt/wt.sum(); k = corr**.5
    f = lambda p, l: norm.cdf((norm.ppf(p)-k*l[0]*np.asarray(g)[..., None]-k*l[1]*x)/np.sqrt(1-corr*(l[0]**2+l[1]**2)))
    return (f(pU, LOAD["U"])*f(pS, LOAD["S"])*wt).sum(-1)


def large_pool_quantile(pU, pS, alpha, corr=1.0):
    """Limit, as the number of countries grows, of the share of countries in double failure."""
    return float(cond_joint(np.array(norm.ppf(1-alpha)), pU, pS, corr))


def one_factor_buffer(n, p, rho, L, alpha, sims=400_000, seed=1):
    """Paper 4.2's buffer: n equal programs, one factor. Used as a check."""
    rng = np.random.default_rng(seed); z = rng.standard_normal(sims)
    return float(np.quantile(L*rng.binomial(n, norm.cdf((norm.ppf(p)-np.sqrt(rho)*z)/np.sqrt(1-rho)))/n, 1-alpha))


def shortfall_allocation(by_country, beta=.99):
    """Expected shortfall of the fund and each country's share of it (they add up exactly)."""
    tot = by_country.sum(1); k = max(1, int(round((1-beta)*len(tot)))); idx = np.argsort(tot)[-k:]
    return tot[idx].mean(), by_country[idx].mean(0)


def own_standing(saving, claim, years=None, rho=0.10, chi=0.0, s0=0.03):
    """Relationship value a fund earns for itself: what the host would lose, per dollar owed,
    relative to the same ratio for a development bank loan (Proposition 3).
    Benchmark: a spread of s0 kept for ever against one year's payment on a ten-year loan at 5%."""
    bench = (s0/rho)/(0.05/(1-1.05**-10))
    r = rho+chi; a = 1/r if years is None else (1-(1+r)**-years)/r
    return saving*a/claim/bench
