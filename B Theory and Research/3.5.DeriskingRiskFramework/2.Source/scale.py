"""Section 9: what the 2024 Climate Incentives Trust plan needs, by simple scaling of note 6.9's results.

Nothing is simulated here. Inputs are copied from note 6.9 v0.4 (2.Source/float_results.csv, scale_results.csv), which holds
the model: ten countries, 10 GW, $8bn of plant, three years of cover, fee of twice expected loss.
Scaling assumes the same mix of ten countries at any size. Run: python3 scale.py -> scale_results.csv
"""
import csv
PLANT, GW = 8.0, 10                                            # $bn of plant; gigawatts
# $m per 10 GW, counter-indemnified fund in guaranteed solar; 6.9's results are proportional to size for these three
NEED = {"fund for guarantee losses": 16.5725, "fund at 20% of the amount covered": 521.658, "credit line, most cash out at once": 547.741}
ORD = {"ordinary fund, solar": 204.494}
TRUST10 = {"$95bn private equity": 39.7787, "$10bn private equity": 8.9676}   # $bn after 10 years, World Bank standing, median
STOCK, CYCLE, LAUNCH = 500, 2, 5                               # $bn; years; $bn (May 2024 proposal)
rows = []
def put(n, v, u): rows.append((n, f"{v:.4g}", u)); print(f"{n:<75}{v:>9.4g} {u}")
flow = STOCK/CYCLE
put(f"${STOCK}bn of plant", STOCK/PLANT*GW, "GW")
for k, v in {**NEED, **ORD}.items():
    c = v/1000/PLANT                                           # $ per $ of plant
    put(f"{k}: share of plant cost", 100*c, "%"); put(f"{k}: for ${STOCK}bn of plant", c*STOCK, "$bn")
    put(f"{k}: after 10 years at ${flow:.0f}bn a year", c*flow*10, "$bn"); put(f"{k}: plant that ${LAUNCH}bn supports", LAUNCH/c, "$bn")
c = NEED["fund at 20% of the amount covered"]/1000/PLANT
for k, v in TRUST10.items(): put(f"20% fund, {k}: plant supported after 10 years", v/c, "$bn")
put("GDP of hosts needed at 2 GW per $50bn of GDP (6.9's limit on worst-year payments)", STOCK/PLANT*GW/2*50/1000, "$tn")
# 25% fee on the stage-one gain of Section 8 (after risks $1.29 per $1, three-year cycle), half of it left to power bills
put("fee on stage-one gains, $95bn of equity", 95*.25*1.29/2/3, "$bn/yr"); put("fee in paper 4.2 (25% of a 10% return)", 95*.25*.10, "$bn/yr")
# Fixed against floating: 20-year level-payment senior debt at the 5.7% of Section 8, cover of 1.20, fixed contract income
ann = lambda r, n=20: r/(1-(1+r)**-n)
lo, hi = 0, .2
for _ in range(60): mid = (lo+hi)/2; lo, hi = (mid, hi) if ann(.057+mid)/ann(.057) < 1.2 else (lo, mid)
put("floating debt: rate rise that uses up cover of 1.20", 100*lo, "points")
put("floating debt: cover after a 3-point rise", 1.2*ann(.057)/ann(.087), "x")
put("fixed bond: price after a 3-point rise", 100*ann(.057)/ann(.087), "% of face")
# Section 8.4: a fixed reward must also offset the gain from waiting, so it scales with (r+g)/r times the cost
for r in (.10, .06): put(f"fixed reward removed per $1 off the cost, r = {100*r:.0f}%, costs falling 7% a year", (r+.07)/r, "$")
csv.writer(open("scale_results.csv", "w", newline="")).writerows([("quantity", "value", "unit")]+rows)
