"""Egypt run of the note 3.5 model: 5 GW of solar selling to one state buyer (EETC).

Uses model.py unchanged, with Egypt's own numbers in place of the stylized ones.
Run:  python3 egypt.py      prints every number used in the Egypt section and writes egypt_results.csv
Sources: ../5.Notes/EvidenceCheck-2027-01-01.md. STYLIZED marks an assumption.
"""
import csv
import numpy as np
import model as m

GW = 5.0                     # size of the operation (STYLIZED)
R_MKT, R_GTD = .082, .068    # real cost of capital in note 3.4: today, and with a payment guarantee
GAS_TCO2, GAS_FUEL = .446, 90.0      # t/MWh; $/MWh of fuel at $12/mmBtu (note 3.4)
IBRD, UNDISB, SBL = 12.38, 2.31, 22.6          # $bn: loans outstanding, undisbursed, lower country limit
EXT, MULTI, GOVEXT = 164.8, 43.1, 82.8         # $bn: external debt; owed to multilaterals; of government

# Pounds per dollar, annual average (FRED/Penn World Table to 2023; World Bank via CEIC 2024-25)
FX = dict(zip(range(1990, 2026), [2.6140, 3.1380, 3.3217, 3.3525, 3.3851, 3.3922, 3.3915, 3.3888, 3.3880, 3.3953,
     3.4721, 3.9730, 4.4997, 5.8509, 6.1962, 5.7788, 5.7332, 5.6354, 5.4325, 5.5446, 5.6219, 5.9328, 6.0561, 6.8703,
     7.0776, 7.6913, 10.0254, 17.7825, 17.7673, 16.7706, 15.7592, 15.6445, 19.1604, 30.6264, 45.277, 50.659]))
CPI = dict(zip(range(1990, 2026), [16.76, 19.75, 13.64, 12.09, 8.15, 15.74, 7.19, 4.63, 3.87, 3.08, 2.68, 2.27, 2.74,
     4.51, 11.27, 4.87, 7.64, 9.32, 18.32, 11.76, 11.27, 10.06, 7.11, 9.47, 10.07, 10.37, 13.81, 29.51, 14.40, 9.15,
     5.04, 5.21, 13.90, 33.88, 28.27, 14.07]))
US = .025                    # US inflation, average (STYLIZED)

rows = []
def put(name, val, unit=""):
    rows.append((name, f"{val:.6g}", unit)); print(f"{name:<70}{val:>11.4g} {unit}")


def real_index():
    v, out = 1.0, {1990: 1.0}
    for y in range(1991, 2026):
        v *= FX[y-1]/FX[y]*(1+CPI[y]/100)/(1+US); out[y] = v
    return out


def setup(gw=GW, r=R_GTD, n=1, **kw):
    """Put Egypt's numbers in the model. n > 1 splits the same program across n similar countries."""
    m.P.update(dict(N=n, GW=gw/n, capex=CAPEX_KW, om=.015*CAPEX_KW, cf=.266, life=25, r0=r, pU=.20, recU=.75,
                    pS=1-(1-.1736)**.2, pX=3/36, xloss=.39, xkeep=.75))
    m.P.update(kw)
    m.ENERGY = 8760*m.P["cf"]*m.P["GW"]*1e6
    m.A = m.ENERGY*m.lcoe(m.P["r0"])/100/1e6
    m.CAPEX = m.P["capex"]*m.P["GW"]


CAPEX_KW = 715.0             # $ per kW in 2026; upkeep 1.5% a year (note 3.4)


def main():
    print("== Currency history"); R = real_index()
    for a, b in ((2000, 2003), (2015, 2017), (2021, 2024)):
        put(f"real dollar value of the pound, {a} to {b}", 100*(R[b]/R[a]-1), "%")
    put("crash episodes a year, 1990-2025", 3/36); put("recovery: 2003 to 2008", 100*(R[2008]/R[2003]-1), "%"); put("recovery: 2017 to 2021", 100*(R[2021]/R[2017]-1), "%")
    for span in (10, 20):
        v = [np.mean([R[t] for t in range(s+1, s+span+1)])/R[s]-1 for s in range(1991, 2026-span)]
        put(f"inflation-linked {span}-yr pound contract, average dollar value vs start: mean", 100*np.mean(v), "%"); put("   worst start year", 100*min(v), "%"); put("   best start year", 100*max(v), "%")
    k = max(range(1991, 2006), key=lambda s: -np.mean([R[t]/R[s] for t in range(s+1, s+21)])); put("   worst start year is", k)

    print("== Operation"); setup()
    put("tariff without guarantee", m.lcoe(R_MKT), "c/kWh"); put("tariff with guarantee", m.lcoe(R_GTD), "c/kWh")
    put("payments", m.A, "$m/yr"); put("investment", m.CAPEX, "$m"); put("power", m.ENERGY/1e9, "TWh/yr")
    save = (m.lcoe(R_MKT)-m.lcoe(R_GTD))/100*m.ENERGY/1e6; put("1. saving", save, "$m/yr")
    put("arrears cleared, months of payments", 500/60); put("unpaid after a 3-year spell in the model, months", 36*(1-m.P["recU"]))

    print("== Loss, cash, liability")
    S = {}
    for v in (1, 0):
        o = m.simulate(v=v); S[v] = s = m.summary(o)
        put(f"v={v}: guarantor expected loss", s["el"], "$m/yr"); put(f"v={v}: 99.5% worst-year call", s["call"], "$m"); put(f"v={v}: 99.5% loss PV", s["tail"], "$m")
    o = m.simulate(); s = S[1]
    put("saving per $ of expected public cost (loss + host)", save/(s["el"]+s["host"])); put("share of years in arrears", o["p_U"]); put("share of years in debt crisis", o["p_S"]); put("both", o["p_joint"]); put("...if independent", o["p_U"]*o["p_S"])
    put("chance of any call in 20 years", (o["calls"].sum(1) > 0).mean()); put("host expected payments", s["host"], "$m/yr"); put("most the guarantor could be out of pocket, 3 years running", 3*(1-m.P["recU_c"])*m.A, "$m"); put("host 99.5% tail", s["hosttail"], "$m/yr")
    put("host expected, share of payments", 100*s["host"]/m.A, "%")
    face = 3*m.A/1000
    for yrs in (1, 3):
        f = yrs*m.A/1000; v = (IBRD+UNDISB)/(IBRD+UNDISB+f)
        put(f"cover {yrs} yr: face", f, "$bn"); put(f"   v after adding it", v); put("   q, from 0.257 to", m.Q0**v); put("   capital charge", .2*f*1000*.08, "$m/yr")
        put("   investment per $ of cover", m.CAPEX/1000/f)
    dq = (m.Q0**((IBRD+UNDISB)/(IBRD+UNDISB+face))-m.Q0)
    # the extra non-payment also applies to the Bank's existing loans, when a crisis comes
    put("   guarantor loss at the higher q", s["el"]*(m.Q0+dq)/m.Q0, "$m/yr")
    put("   spillover on existing loans", dq*m.P["pS"]*m.P["LP"]*IBRD*1000, "$m/yr")
    put("country limit used now", 100*IBRD/SBL, "%"); put("...with guarantee at 25%", 100*(IBRD+UNDISB+.25*face)/SBL, "% incl. undisbursed")
    for nm, sh in (("external debt", MULTI/EXT), ("government external debt (upper bound)", MULTI/GOVEXT)):
        put(f"multilateral share of {nm}", 100*sh, "%"); put("   others recover", 100*((1-.37)-sh*(1-.049))/(1-sh), "%")

    print("== One country or ten")
    o0 = m.summary(m.simulate(cover=0), 1); put("Egypt alone: cushion under uncovered notes", 100*o0["note_tail"], "%")
    put("Egypt alone: worst-year call, % of payments", 100*s["call"]/m.A, "%")
    setup(n=10); t = m.summary(m.simulate(cover=0), 10); put("ten similar countries: cushion", 100*t["note_tail"], "%")
    t = m.summary(m.simulate(), 10); put("ten similar countries: worst-year call", t["call"], "$m")

    print("== Currency"); setup()
    for d, nm in ((True, "dollar contract"), (False, "pound contract")):
        o = m.simulate(dollar=d); t = m.summary(o); put(f"{nm}: arrears share", o["p_U"]); put(f"{nm}: host payments", t["host"], "$m/yr"); put(f"{nm}: guarantor loss", t["el"], "$m/yr")
    put("5. currency: expected loss to the holder", t["fx_el"], "$m/yr"); put("   share of payments", 100*t["fx_el"]/m.A, "%"); put("   99.5% loss", 100*t["fx_tail"], "% of contract value")
    put("   rise in the bill in pounds after a crash", 100*(1/(1-m.P["xloss"])-1), "%"); put("   one-year dollar value lost in a crash", m.A*m.P["xloss"], "$m")
    put("   dollar value lost until the pound recovers, one crash", m.A*m.P["xloss"]/(1-m.P["xkeep"]), "$m")

    print("== Tonnes"); mwh = m.ENERGY/1e9*1e6; mt = mwh*GAS_TCO2/1e6; cap = .2*3*m.A*.08
    put("tonnes if all additional", mt, "Mt/yr"); put("gas saved, if all additional", mwh*GAS_FUEL/1e6, "$m/yr"); put("   at $8.8/mmBtu", mwh*GAS_FUEL*8.8/12/1e6, "$m/yr")
    pub = s["el"]+cap+s["host"]
    for a in (.5, .25, .1):
        put(f"additional {a}: loss per tonne", s["el"]/(a*mt), "$/t"); put("   plus capital", (s["el"]+cap)/(a*mt), "$/t"); put("   plus host", pub/(a*mt), "$/t")
    put("break-even additional share at $50/t", pub/50/mt); put("   capital and loss only", (s["el"]+cap)/50/mt)

    print("== What moves the answer")
    for nm, kw in (("central", {}), ("arrears half as common", dict(pU=.10)), ("arrears 1.5 times as common", dict(pU=.30)), ("debt crisis 2.6% a year", dict(pS=.0262)),
                   ("debt crisis 7% a year", dict(pS=.07)), ("crashes at post-2000 rate", dict(pX=3/26)), ("utility repays 60%", dict(recU=.6)), ("slower pound recovery", dict(xkeep=.9))):
        setup(xkeep=.75); setup(**kw); t = m.summary(m.simulate()); f = m.summary(m.simulate(dollar=False))
        put(f"{nm}: guarantor loss", t["el"], "$m/yr"); put(f"{nm}: worst-year call", t["call"], "$m"); put(f"{nm}: host", t["host"], "$m/yr"); put(f"{nm}: currency", f["fx_el"], "$m/yr")
    setup(xkeep=.75)
    for sc in (0, 1.4):
        t = m.summary(m.simulate(load=m.scaled(sc))); put(f"correlations x{sc}: guarantor loss", t["el"], "$m/yr"); put(f"correlations x{sc}: worst-year call", t["call"], "$m")
    put("cost of power at 11% real (pound finance, one-year bill rate)", m.lcoe(.11), "c/kWh")
    with open(m.HERE/"egypt_results.csv", "w", newline="") as f:
        csv.writer(f).writerows([("quantity", "value", "unit"), *rows])


if __name__ == "__main__":
    main()
