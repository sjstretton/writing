"""Electricity tariffs below cost, by country. Needs only the standard library.

python3 tariff_gap.py OWID_CSV   (owid-energy-data.csv from github.com/owid/energy-data)

Three tests of the average tariff, each in US cents per kWh delivered to the customer:
  1  full cost of supply now    existing mix, fuel at import or export value, losses, networks
  2  delivered new solar        solar at the plant, losses, networks (daytime power, no storage)
  3  new solar at the plant     solar generation alone; the strictest test, as the tariff must also pay for wires
Inputs marked ASSUMED are judgements, not data. Prices: inputs_prices.csv, with two sources for most countries:
the IMF's fossil fuel subsidy file (2024, built with CPAT) and the GlobalPetrolPrices survey (2023 to 2026).
Order of use: national figure (NAT); survey where SURVEY gives a reason; IMF; survey.
"""
import csv, sys
from pathlib import Path
HERE = Path(__file__).parent

# ---- fuel, $/MMBtu for gas, $/GJ for coal. World Bank April 2026: LNG Japan 12 to 16, coal 108 to 130 $/t, Brent 69 to 86 $/bbl
GAS = dict(own=6.0, pipe=9.0, lng=12.5)             # own = export value net of transport (ASSUMED), pipe ASSUMED
COAL = dict(own=2.6, imp=4.3)                       # imp = 108 $/t at 25.1 GJ/t; own = inland value (ASSUMED)
OIL = 13.7                                          # $/MMBtu, fuel oil near 75 $/bbl Brent (ASSUMED)
HR = dict(gas=7.58, coal=10.0, oil=9.2)             # fuel per MWh: gas 45%, coal 36%, oil 37% efficient (ASSUMED)
FIX = dict(gas=20, coal=30, oil=25)                 # capital and upkeep, $/MWh (ASSUMED)
FLAT = dict(hydro=45, nuclear=70, solar=44, wind=33, biofuel=90, other_renewables_exc_bio=80)   # solar, wind: IRENA 2026; rest ASSUMED
NET = dict(big=30, mid=35, small=50)                # networks and retail, $/MWh sold (ASSUMED)
# ---- new solar: 800 $/kW and 12 $/kW-yr as in note 6.9; capacity factor by sun band; real cost of capital by risk band (ASSUMED)
CAPEX, OM, LIFE = 800., 12., 25
SUN = dict(H=.22, M=.18, L=.14)
RISK = dict(A=.05, B=.075, C=.10)
IRENA = dict(IND=35., CHN=36., BRA=37.)             # IRENA 2026, $/MWh, used in place of the formula
FIRM = (54., 82.)                                   # IRENA 2026: solar with storage in strong sites, $/MWh
RES = .35                                           # share of sales to households unless given (ASSUMED)

# iso: (gas, coal, network, loss %, sun, risk, household share or None)
S = {}
def add(codes, gas, coal, net, loss, sun, risk, res=None):
    for c in codes.split(): S[c] = [gas, coal, net, loss, sun, risk, res]
add("EGY", "lng", "imp", "big", 17.6, "H", "C"); add("DZA", "own", "imp", "big", 15, "H", "C"); add("TUN MAR", "pipe", "imp", "mid", 14, "H", "B")
add("IRQ", "pipe", "imp", "mid", 30, "H", "C", .5); add("IRN", "own", "own", "big", 12, "H", "C", .35)
add("SAU QAT ARE OMN BHR", "own", "imp", "big", 8, "H", "A", .5); add("KWT", "lng", "imp", "big", 8, "H", "A", .6); add("JOR", "pipe", "imp", "mid", 12, "H", "B", .45)
add("NGA", "own", "own", "small", 17.2, "M", "C", .5); add("GHA", "own", "imp", "small", 27, "M", "C"); add("KEN", "lng", "imp", "small", 22, "H", "C")
add("ZAF BWA", "lng", "own", "mid", 12, "H", "B"); add("ETH", "lng", "imp", "small", 20, "H", "C"); add("AGO", "own", "imp", "small", 20, "H", "C")
add("ZMB MWI LSO SWZ NAM", "lng", "own", "small", 15, "H", "C"); add("SDN", "lng", "imp", "small", 20, "H", "C"); add("MOZ TZA", "own", "own", "small", 17, "M", "C")
add("COD CMR RWA UGA MDG SLE TGO", "own", "imp", "small", 20, "M", "C"); add("SEN MLI BFA", "lng", "imp", "small", 20, "H", "C"); add("CIV", "own", "imp", "small", 17, "M", "C")
add("PAK", "lng", "imp", "mid", 17, "H", "C", .45); add("BGD", "lng", "imp", "mid", 10, "L", "C", .5); add("IND", "lng", "own", "big", 15, "M", "B"); add("NPL BTN", "lng", "imp", "mid", 13, "M", "C", .4)
add("LKA", "lng", "imp", "mid", 9, "M", "C"); add("AFG", "lng", "imp", "small", 25, "H", "C"); add("MMR LAO KHM", "own", "own", "mid", 14, "M", "C")
add("IDN", "own", "own", "mid", 9, "M", "B", .4); add("VNM", "lng", "imp", "big", 7, "M", "B"); add("MYS", "own", "imp", "big", 7, "M", "A", .22); add("PHL THA", "lng", "imp", "mid", 9, "M", "B"); add("CHN", "pipe", "own", "big", 5, "M", "A", .17)
add("RUS", "own", "own", "big", 10, "L", "C", .22); add("UKR MDA", "pipe", "own", "mid", 12, "L", "C"); add("BLR", "pipe", "imp", "mid", 8, "L", "C")
add("KAZ UZB TKM", "own", "own", "mid", 12, "M", "B"); add("KGZ TJK", "own", "own", "mid", 15, "M", "C", .6); add("AZE GEO ARM", "own", "imp", "mid", 9, "M", "B"); add("TUR", "pipe", "own", "big", 11, "M", "B", .25)
add("SRB ALB BIH", "pipe", "own", "mid", 13, "L", "B"); add("HUN", "pipe", "own", "mid", 8, "L", "A")
add("ARG", "own", "imp", "mid", 15, "H", "C"); add("VEN CUB", "own", "imp", "mid", 25, "M", "C", .5); add("TTO", "own", "imp", "mid", 8, "M", "B"); add("PRY", "own", "imp", "mid", 22, "M", "B", .42)
add("SUR", "own", "imp", "mid", 12, "M", "C"); add("ECU", "own", "imp", "mid", 15, "L", "C"); add("BRA", "own", "own", "mid", 15, "H", "B"); add("MEX", "own", "imp", "mid", 12, "H", "B", .27)
add("COL PER PAN SLV", "own", "imp", "mid", 12, "M", "B"); add("CHL", "lng", "imp", "mid", 6, "H", "A"); add("DOM JAM HND", "lng", "imp", "mid", 25, "M", "B")

add("LBY", "own", "imp", "mid", 30, "H", "C"); add("MNG", "own", "own", "mid", 14, "M", "C"); add("COG GAB GNQ GIN LBR GNB BEN BDI CAF", "own", "imp", "small", 20, "M", "C")
add("MRT NER TCD SOM GMB YEM DJI ZWE", "lng", "own", "small", 20, "H", "C"); add("MUS MDV COM CPV TLS PNG HTI", "lng", "imp", "small", 15, "M", "C"); add("BRN", "own", "imp", "mid", 8, "M", "A")
add("NIC GTM CRI GUY BOL", "own", "imp", "mid", 15, "M", "B"); add("URY", "lng", "imp", "mid", 15, "M", "A"); add("MKD", "pipe", "own", "mid", 14, "M", "B")

# ---- survey used instead of the IMF's 2024 price, and why
SURVEY = {
 "EGY": "pound fell after 2024; IMF household price is near the top of the published price bands",
 "ETH": "birr halved after July 2024; the utility's chief executive put households at 0.5 cents in February 2026",
 "TUN": "IMF household price is a third of the survey's, and below the published price bands",
 "DZA": "a 2025 press report of the national average is closer to the survey",
 "SDN": "IMF price uses the official exchange rate", "VEN": "IMF price uses the official exchange rate",
 "JOR": "IMF household price is more than twice the survey's", "JAM": "IMF household price of 74 cents is not plausible",
}
# ---- published national figures, cents per kWh sold: (average tariff, utility's own cost, note). Replace the survey price.
NAT = {
 "NGA": (7.70, 12.68, "NERC 2025: N2,988bn billed on 25,868 GWh; subsidy N1,928bn; N1,500/$ (ASSUMED rate)"),
 "IDN": (6.76, 10.85, "IEEFA Aug 2026: Rp1,112.69 and Rp1,785.64 for 2025; Rp16,450/$ (ASSUMED rate)"),
 "BGD": (8.65, 11.80, "BERC Jun 2026: +Tk1.52 is 16.7%, so Tk10.62 after the rise; Tk41,000 crore still uncovered over 106 TWh; Tk122.75/$"),
 "KWT": (0.89, 14.80, "Baker Institute Sep 2026: $11.9bn over 80.6 TWh, 6% recovered"),
 "SAU": (5.88, 7.26, "Argaam, 2025: SAR77.0bn from customers, SAR95.1bn required, 349.2 TWh; fuel at regulated prices"),
 "KGZ": (1.88, 3.46, "24.kg Mar 2026: som 1.64 and 3.03; som 87.45/$. Old hydro, little new capital"),
 "ETH": (None, 9.20, "Energy for Growth Jul 2026: cost estimate from before 2018"),
 "RUS": (7.20, None, "Expert, 2026: firms paid RUB6.12 in 2025; RUB84/$ (ASSUMED rate); households from the survey"),
 "PAK": (None, 11.92, "NEPRA Jan 2026: Rs33.38; Rs280/$ (ASSUMED rate)"),
}
# ---- share of the utility's own cost not recovered, where it is built another way (share, note)
OWN = {
 "IRQ": (.90, "World Bank via Baker Institute: revenue about 10% of operating cost"),
 "EGY": (.22, "Budget subsidy EGP104.2bn (FY2026/27) over 201 TWh is EGP0.52, against a surveyed average price of EGP1.80 at EGP54/$; fuel at domestic prices"),
 "GHA": (.38, "IMF 2026: sector shortfall $1.4bn in 2025, against bills of about $2.3bn; includes unpaid bills and losses, so an upper figure"),
 "ZAF": (.17, "Eskom FY2026: awarded 220.9 c/kWh (195.95 raised 12.74%), asked 266.8; an upper figure, as Eskom made a profit"),
 "IND": (.01, "Power Ministry FY2025: gap Rs0.06 per kWh, after state subsidies are counted as revenue"),
 "KEN": (.00, "Kenya Power FY2026: net profit KSh36bn on KSh238bn"),
 "BRA": (.00, "Tariffs are set to recover cost; average R$748/MWh, December 2025"),
 "TJK": (.24, "World Bank: 76% of required revenue in October 2025, up from 20% in August 2024"),
}
PRICE = {r["iso"]: r for r in csv.DictReader(open(HERE/"inputs_prices.csv"))}

def crf(r, n=LIFE): return r/(1-(1+r)**-n)
def solar(iso):
    if iso in IRENA: return IRENA[iso]/10
    _, _, _, _, sun, risk, _ = S[iso]
    return (CAPEX*crf(RISK[risk])+OM)/(8.76*SUN[sun])/10

MIX = "gas coal oil hydro nuclear solar wind biofuel other_renewable_exc_biofuel".split()
def mix(r): return sum(float(r[x+"_electricity"] or 0) for x in MIX)

def load(path):
    d = {}
    for r in csv.DictReader(open(path)):
        if r["iso_code"] in S and r["electricity_generation"] and mix(r) > .9*float(r["electricity_generation"]): d[r["iso_code"]] = r   # latest year with a full mix
    return d

def supply_cost(iso, r, own_gas=None, hydro=None, k=1.0):
    g, c, n, loss, *_ = S[iso]; f = lambda x: float(r[x] or 0)
    gas = own_gas if (own_gas is not None and g == "own") else GAS[g]
    t = dict(gas=gas*HR["gas"]*k+FIX["gas"], coal=COAL[c]*HR["coal"]*k+FIX["coal"], oil=OIL*HR["oil"]*k+FIX["oil"], **FLAT)
    if hydro is not None: t["hydro"] = hydro
    q = {"gas": f("gas_electricity"), "coal": f("coal_electricity"), "oil": f("oil_electricity"), "hydro": f("hydro_electricity"), "nuclear": f("nuclear_electricity"),
         "solar": f("solar_electricity"), "wind": f("wind_electricity"), "biofuel": f("biofuel_electricity"), "other_renewables_exc_bio": f("other_renewable_exc_biofuel_electricity")}
    tot = sum(q.values())
    gen = sum(q[x]*t[x] for x in q)/tot
    return (gen/(1-loss/100)+NET[n])/10

num = lambda x: float(x) if x not in ("", None) else None
def share(iso): return num(PRICE[iso]["imf_household_share"]) if PRICE[iso]["imf_household_share"] else (S[iso][6] if S[iso][6] is not None else RES)
def average(iso, src):
    """Average price from one source, cents per kWh; None if the source has no household price."""
    p = PRICE[iso]; h, b = num(p[src+"_household"]), num(p[src+("_business" if src == "survey" else "_industry")])
    if h is None or (src == "imf" and b is None): return None
    return 100*h if b is None else 100*(share(iso)*h+(1-share(iso))*b)
def tariff(iso):
    """(tariff, source)"""
    if iso in NAT and NAT[iso][0] is not None: return NAT[iso][0], "national"
    f, g = average(iso, "imf"), average(iso, "survey")
    return (g, "survey") if (iso in SURVEY or f is None) else (f, "IMF")

def run(path, **kw):
    out = []
    for iso, r in load(path).items():
        if iso not in PRICE: continue
        loss, net = S[iso][3]/100, NET[S[iso][2]]/10
        (t, src), c, sp = tariff(iso), supply_cost(iso, r, **kw), solar(iso); sd = sp/(1-loss)+net
        sales = float(r["electricity_demand"] or r["electricity_generation"])*(1-loss)
        n = NAT.get(iso); f, g, ic = average(iso, "imf"), average(iso, "survey"), num(PRICE[iso]["imf_cost"]); hh = 100*(num(PRICE[iso]["survey_household" if src == "survey" else "imf_household"]) or num(PRICE[iso]["survey_household"]))
        known = [t]+[x for x in (f, g) if x is not None and src != "national"]
        out.append(dict(iso=iso, country=r["country"], year=r["year"], sales_twh=sales, tariff=t, household=hh, cost=c, solar_plant=sp, solar_delivered=sd,
            gap=max(0, 1-t/c), gap_bn=max(0, c-t)*sales/100, below_delivered=t < sd, below_plant=t < sp, hh_below_plant=hh < sp,
            solar_gap_bn=max(0, sd-t)*sales/100, own_gap=(OWN[iso][0] if iso in OWN else max(0, 1-t/n[1]) if n and n[1] else None), own_cost=(n[1] if n else None),
            robust=t < .75*c, source=src, tariff_imf=f, tariff_survey=g, cost_imf=100*ic if ic else None, both_costs=(t < .75*c and bool(ic) and t < 75*ic), all_prices_below_plant=max(known) < sp, n_prices=len(known)-1))
    return sorted(out, key=lambda x: -x["gap"])

if __name__ == "__main__":
    p = sys.argv[1]; o = run(p)
    with open(HERE/"results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, o[0].keys(), lineterminator="\n"); w.writeheader()
        for x in o: w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in x.items()})
    for x in o: print(f'{x["country"][:22]:22s} {x["sales_twh"]:7.0f} t{x["tariff"]:5.1f} hh{x["household"]:5.1f} c{x["cost"]:5.1f} sp{x["solar_plant"]:4.1f} sd{x["solar_delivered"]:5.1f} g{100*x["gap"]:4.0f}% ${x["gap_bn"]:6.1f}bn {"PLANT" if x["below_plant"] else "deliv" if x["below_delivered"] else ""} own={x["own_gap"] if x["own_gap"] is None else round(x["own_gap"],2)}')
    T = sum(x["sales_twh"] for x in o)
    def s(lab, xs): print(f"{lab}: {len(xs)} countries, {sum(x['sales_twh'] for x in xs):.0f} TWh ({100*sum(x['sales_twh'] for x in xs)/T:.0f}%), gap ${sum(x['gap_bn'] for x in xs):.0f}bn")
    print(len(o), "countries", round(T), "TWh")
    s("below full cost", [x for x in o if x["gap"] > 0]); s("more than 25% below", [x for x in o if x["robust"]]); s("more than half below", [x for x in o if x["gap"] > .5])
    s("more than 25% below on both cost estimates", [x for x in o if x["both_costs"]]); print([x["iso"] for x in o if x["robust"] and not x["both_costs"]])
    s("below delivered solar", [x for x in o if x["below_delivered"]]); s("below solar at plant", [x for x in o if x["below_plant"]])
    print([x["iso"] for x in o if x["below_plant"]]); print("below solar at plant on every price source:", [x["iso"] for x in o if x["all_prices_below_plant"]])
    d = [(abs(x["tariff_imf"]/x["tariff_survey"]-1), x["iso"]) for x in o if x["tariff_imf"] and x["tariff_survey"]]; print("IMF within 25% of survey:", sum(a < .25 for a, _ in d), "of", len(d)); print("sources used:", {k: sum(x["source"] == k for x in o) for k in ("national", "IMF", "survey")})
    for i, v in (("NGA", 7.70), ("IDN", 6.76), ("BGD", 8.65), ("KWT", .89), ("SAU", 5.88), ("RUS", 7.20), ("BRA", 13.9)): print("against national", i, v, round(average(i, "imf"), 1), round(average(i, "survey"), 1))
    print("households below solar at plant:", [x["iso"] for x in o if x["hh_below_plant"]])
    print("solar gap $bn:", round(sum(x["solar_gap_bn"] for x in o)))
    for lab, v in (("India, 3.5", 3.5), ("world average, 4.4", 4.4)): print("average tariff below solar in", lab, [x["iso"] for x in o if x["tariff"] < v])
    for lab, k in (("-25%", .75), ("+25%", 1.25)): print("solar cost", lab, "below at plant:", sum(x["tariff"] < k*x["solar_plant"] for x in o))
    hh = lambda x: share(x["iso"])*max(0, x["cost"]-x["household"])*x["sales_twh"]/100
    print("extra household gap where the average covers cost, $bn:", round(sum(hh(x) for x in o if x["gap"] == 0), 1), {x["iso"]: round(hh(x), 1) for x in o if x["gap"] == 0 and hh(x) > 1})
    for lab, kw in (("own gas at $3", dict(own_gas=3.)), ("old hydro at $15", dict(hydro=15.)), ("both", dict(own_gas=3., hydro=15.)), ("fuel +25%", dict(k=1.25)), ("fuel -25%", dict(k=.75))):
        y = run(p, **kw); print(lab, "gap $bn", round(sum(x["gap_bn"] for x in y)), "in countries >25% below", round(sum(x["gap_bn"] for x in y if x["robust"])), "countries >25% below", sum(x["robust"] for x in y))
