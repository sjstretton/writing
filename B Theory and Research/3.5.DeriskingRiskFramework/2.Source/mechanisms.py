"""Two-stage finance, securitization and the Climate Investment Trust in the note 3.5 model.

Uses model.py (ten stylized countries) and egypt.py (5 GW in Egypt) unchanged, with the structures
of papers 3.2 and 4.2. Run: python3 mechanisms.py -> prints every number used and writes
mechanisms_results.csv. STYLIZED marks an assumption.
"""
import csv, copy
from math import exp, log
import numpy as np
import model as m
import egypt as e

BASE = copy.deepcopy(m.P)
BUILD, GEAR = 2, .80                 # years of construction; senior debt share (paper 3.2)
STOP = .15                           # share of years in which world markets shut for everyone (note 6.9, Section 16; weak evidence, 5-30%)
rows = []
def put(name, val, unit=""):
    rows.append((name, f"{val:.6g}", unit)); print(f"{name:<78}{val:>10.4g} {unit}")


def ten():
    m.P.clear(); m.P.update(BASE)
    m.ENERGY = 8760*m.P["cf"]*m.P["GW"]*1e6; m.A = m.ENERGY*m.lcoe(m.P["r0"])/100/1e6; m.CAPEX = m.P["capex"]*m.P["GW"]
def egypt(): ten(); e.setup()


def cost(rc, ro):
    """Paper 3.2, equation 1: capital drawn evenly over the build, cents per kWh."""
    return 100*(m.P["capex"]*(1+rc)**(BUILD/2)*m.crf(ro, m.P["life"])+m.P["om"])/(8760*m.P["cf"])
def pool(fl, mz, rf, rm, rs, fee=.003): return fl*rf+mz*rm+(1-fl-mz)*rs+fee


def window(sims=40_000, seed=11):
    """Share of years in which a country's plants cannot be refinanced, and the mean wait."""
    rng = np.random.default_rng(seed); T = 60; L = m.LOAD
    g = rng.standard_normal((sims, T)); c = rng.standard_normal((sims, T))
    z = {k: L[k][0]*g+L[k][1]*c+np.sqrt(1-L[k][0]**2-L[k][1]**2)*rng.standard_normal((sims, T)) for k in ("S", "X")}
    cs, cx, cg = (m.ND.inv_cdf(p) for p in (m.P["pS"], m.P["pX"], STOP))
    left = np.zeros(sims, int); shut = np.zeros((sims, T), bool)
    for t in range(T):
        left = np.where((left == 0) & (z["S"][:, t] < cs), m.P["Dc"], left)
        shut[:, t] = (left > 0) | (z["X"][:, t] < cx) | (g[:, t] < cg); left = np.maximum(left-1, 0)
    t0 = 20; s = shut[:, t0:]; wait = np.argmax(~s, axis=1)
    return s[:, 0].mean(), wait[s[:, 0]].mean(), wait.mean()


def tranches(cover, label):
    o = m.simulate(cover=cover); x = o["note"]/o["pv"]; a, b = np.quantile(x, .95), np.quantile(x, .995)
    put(f"{label}, cover {cover} yr: expected loss", 100*x.mean(), "% of contract value")
    put("   first loss (to the 95th percentile)", 100*a, "%"); put("   mezzanine (to the 99.5th)", 100*(b-a), "%")
    if a > 0: put("   expected loss of the first-loss layer", 100*np.minimum(x, a).mean()/a, "% of layer")
    if b > a: put("   expected loss of the mezzanine", 100*np.clip(x-a, 0, b-a).mean()/(b-a), "% of layer")
    put("   expected loss of the senior layer", 1e4*np.maximum(x-b, 0).mean()/(1-b), "bp of layer")


def trust(label, saving, cover):
    for v, nm in ((1, "claims booked through the Bank"), (0, "free-standing")):
        o = m.simulate(v=v, cover=cover); q, L = m.relationship(v); c = o["calls"].ravel()
        k_cash, k_loss = np.quantile(c, .99), L*np.quantile(c, .99); el = L*c.mean()
        tag = f"{label}, {cover}-yr cover, {nm}"
        put(f"{tag}: chance of a call in a year", 100*(c > 0).mean(), "%")
        put(f"{tag}: buffer, losses only (1% a year)", k_loss, "$m"); put(f"{tag}: buffer, paying calls in cash", k_cash, "$m")
        put(f"{tag}: expected loss", el, "$m/yr")
        put(f"{tag}: saving per donor $, 2% carry, cash buffer", saving/(el+.02*k_cash), "x")
        put(f"{tag}: same with a liquidity line", saving/(el+.02*k_loss), "x")


def main():
    for who, setup in (("ten countries", ten), ("Egypt", egypt)):
        setup(); print("==", who, "two-stage finance")
        if who == "Egypt": single, build, eq, sr, mz, fl = .082, .102, .102, .039, .062, .102
        else:              single, build, eq, sr, mz, fl = .10, .12, .12, .05, .08, .12
        c0 = cost(single, single); put(f"{who}: single-stage cost of power", c0, "c/kWh")
        for nm, f_, z_ in (("model cushion 7.7%", .031, .046), ("market cushion 27% (IFC 2026)", 59/509, 80/509)):
            rd = pool(f_, z_, fl, mz, sr); ro = GEAR*rd+(1-GEAR)*eq; c = cost(build, ro)
            put(f"{who}: {nm}: pool cost", 100*rd, "%"); put("   operating cost of capital", 100*ro, "%"); put("   cost of power", c, "c/kWh"); put("   change", 100*(c/c0-1), "%")
            put("   saving", (c0-c)/100*m.ENERGY*m.P["N"]/1e6, "$m/yr")
        p, w, ew = window(); put(f"{who}: chance the refinancing window is shut", 100*p, "%"); put("   mean wait if shut", w, "years")
        debt = GEAR*m.CAPEX*m.P["N"]*(1+build)**(BUILD/2); yr = debt*(build-rd)
        put("   construction debt to refinance", debt, "$m"); put("   extra interest per year of waiting, all plants", yr, "$m"); put("   as % of a year's payments", 100*yr/(m.A*m.P["N"]), "%")
        put("   expected extra interest", yr*ew, "$m")
        put("   three-year wait raises cost of power by", 100*(100*(m.P["capex"]*(1+build)**(BUILD/2)*(1+GEAR*(build-rd)*3)*m.crf(ro, m.P["life"])+m.P["om"])/(8760*m.P["cf"])/c-1), "%")
        print("==", who, "securitization")
        for cov in (0, 1, 3): tranches(cov, who)
        print("==", who, "Trust")
        sv = 92.0 if who != "Egypt" else (m.lcoe(e.R_MKT)-m.lcoe(e.R_GTD))/100*m.ENERGY/1e6
        if who != "Egypt": sv = (m.lcoe(.094)-m.lcoe(.08))/100*m.ENERGY*m.P["N"]/1e6
        put("saving", sv, "$m/yr")
        for cov in (1, 3): trust(who, sv, cov)
    print("== Recycling"); put("investment per $ of construction money over 10 years", 10/BUILD, "x")
    print("== Future flows: offshore dollars for the Egyptian contract"); egypt()
    for nm, f in (("2023 peak", 10.2), ("FY2025/26", 4.67)):
        low = f*(1-.61)*1000; put(f"share of canal receipts to pledge so a 61% fall still covers payments, from {nm}", 100*m.A/low, "%")
    put("coverage needed", 1/(1-.61), "x")
    print("== A pledged account as part of the relationship")
    # q = exp(-V/(C*mu)); q0 fixes V/(C*mu) = -ln q0. An account B pledged to the guarantor adds B*w/(C*mu).
    put("value of the relationship per $ of claims at the benchmark, in units of mean premium", -log(m.Q0))
    for w, nm in ((1, "drawable now"), (1.10**-23, "locked to 2050, 10% discount")):
        put(f"account equal to claims, {nm}: weight", w); put("   q", m.Q0*exp(-w))
    put("   loss given non-payment if half the claim can be taken from the account", 50*m.P["LM"], "% for an ordinary creditor")
    with open(m.HERE/"mechanisms_results.csv", "w", newline="") as f:
        csv.writer(f).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__":
    main()
