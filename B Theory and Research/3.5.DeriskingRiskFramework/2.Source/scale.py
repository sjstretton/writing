"""Section 9: what the 2024 Climate Incentives Trust plan needs, by simple scaling of note 6.9's results.

Nothing is simulated here. Inputs are copied from note 6.9 v0.3 (2.Source/float_results.csv), which holds
the model: ten countries, 10 GW, $8bn of plant, three years of cover, fee of twice expected loss.
Scaling assumes the same mix of ten countries at any size. Run: python3 scale.py -> scale_results.csv
"""
import csv
PLANT = 8.0                                                    # $bn of plant per 10 GW
K = {"World Bank standing": 20.2597, "ordinary creditor": 216.297, "20% of amount covered": 521.658,
     "World Bank backs contract, fund covers the rest": 61.0}   # $m
CASH = {"World Bank standing": 182.58, "ordinary creditor": 365.161}                                  # $m, worst year
TRUST10 = {"$95bn private equity": 37.8596, "$10bn private equity": 8.28248}   # $bn after 10 years, ordinary losses, median
STOCK, CYCLE, LAUNCH = 500, 2, 5                               # $bn; years; $bn (May 2024 proposal)
rows = []
def put(n, v, u): rows.append((n, f"{v:.4g}", u)); print(f"{n:<75}{v:>9.4g} {u}")
flow = STOCK/CYCLE
for k, v in K.items():
    c = v/1000/PLANT                                           # capital per $ of plant
    put(f"{k}: capital for ${STOCK}bn of plant", c*STOCK, "$bn")
    put(f"{k}: capital after 10 years at ${flow:.0f}bn a year", c*flow*10, "$bn")
    put(f"{k}: plant that ${LAUNCH}bn supports", LAUNCH/c, "$bn")
for k, v in CASH.items():
    put(f"{k}: worst-year cash for ${STOCK}bn of plant", v/1000/PLANT*STOCK, "$bn")
    put(f"{k}: worst-year cash after 10 years", v/1000/PLANT*flow*10, "$bn")
for k, v in TRUST10.items():
    put(f"ordinary creditor, {k}: plant supported after 10 years", v/(K["ordinary creditor"]/1000/PLANT), "$bn")
    put(f"   building rate that allows", v/(K["ordinary creditor"]/1000/PLANT)/10, "$bn/yr")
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
