"""Link between the risk model (note 6.9) and a model of whether governments act (note 6.9, Section 13).

    python3 incentives_link.py                 write to_incentives.csv, then run the loop on the example file
    python3 incentives_link.py <file.csv>      run the loop on output of the incentives model

Out: what each form of cover, loan or capacity saves and costs, and how a crisis discounts a promised reward.
In:  one row per country: iso, gw (covered if the government acts), net_gain (yearly, % of GDP, without cover),
     gdp ($m), base_chance (that it acts without cover), unrecovered (share of cost not recovered), turnover (a year).
Back: the chance that each government acts once cover is offered at cost, and what the fund should then expect.
The rule for acting is a logit in the yearly net gain. Its weight, UNIT, is estimated by the incentives model.
Where note 6.10 has a country's gap on the utility's own costs (country_gaps.csv), it replaces the file's `unrecovered`.
The real country file draws on licensed CPAT results: it stays private, and this script prints totals only.
"""
import csv, sys
from pathlib import Path
from risk_engine import *
import float_fund as FF, scale as S, feasibility as F
H = Path(__file__).resolve().parent; UNIT = .52                # % of GDP that moves the log-odds of acting by one: incentives model, comprehensive version, which also makes base_chance
UNITS = (.35, .56, 1.29)                                       # its simple version: 5th percentile, estimate, 95th percentile
LINE = .005                                                    # yearly charge on the credit line (STYLIZED, as in Section 10.3)
MWH = ENERGY*10                                                # $m a year per GW per US cent


def settings(sims=40_000):
    """Per gigawatt and year, ten countries, 10 GW."""
    d = scenarios(World(sims=sims)); R = FF.returns(d, S.SB); f, h, n = (settle(d, m) for m in (S.BASE, Mechanism("h"), Mechanism("n", host_backs=False))); pts = lambda s: 100*(wacc_of(s["tariff"])-wacc_of(f["tariff"])); rows = []
    for lab, ref in (("nothing backs the buyer", n), ("host guarantees already", h)):
        own = float(own_standing((ref["tariff"]-f["tariff"])*MWH, f["claim"])); c = S.case(d, R, 10, min(own, 1.0), f["claim"]); el = (f["el"])/10; line = LINE*c["line"]/10
        common = dict(start=lab, saving_points=pts(ref), saving_m_per_gw=(ref["tariff"]-f["tariff"])*MWH, host_pays_more_m_per_gw=(f["host"]-ref["host"])/10, host_worst_year_m_per_gw=f["host_year"])
        for who, cost in (("Bank holds 20%", el+KAPPA*.2*3*f["A"].sum()/10), ("Bank holds its loss record", el+KAPPA*f["K"]/10), ("fund of solar stakes holds 20%", FF.LOAD_FEE*(c["el"]+c["added"])/10+line)): rows.append(dict(common, capital=who, cost_m_per_gw=cost))
    other = {f"loss a year per $ of guarantee capacity or loan, standing {v}": P_CRISIS*float(np.prod(standing(v))) for v in (0, .5, 1)}; other["chance a debt crisis starts in a year"] = P_CRISIS
    return rows, other, f


def act(base, gain, unit=UNIT): z = np.log(base/(1-base))+gain/unit; return 1/(1+np.exp(-z))


def reward_today(y, years, r=.10, turnover=.16, crisis=P_CRISIS):
    """Value to a government of a reward y a year: lost if it leaves office or if a debt crisis starts."""
    return y*(1-np.exp(-(r+turnover+crisis)*years))/(r+turnover+crisis)


def loop(C, cost, save, charge=KAPPA, sims=20_000, rounds=12, tol=1e-5, unit=None, gap=None):
    """Cover cheapens the program, so more governments act; who acts sets what the fund insures; its loss sets the fee.
    cost: $m per GW beyond the fund's own fee (strain, credit line, capital rule). charge: yearly price of a dollar of tail loss. gap: one cost gap for every country without its own figure, in place of the file's. Returns the path of the fee and final chances."""
    g = {k: np.array([float(c[k]) for c in C]) for k in ("gw", "net_gain", "gdp", "base_chance", "unrecovered", "turnover")}; N = len(C)
    pU = tuple(F.arrears(F.gap0(c["iso"], float(c["unrecovered"]) if gap is None else gap)) for c in C); w = World(N=N, pU=pU, sims=sims); d = scenarios(w); rng = np.random.default_rng(1); u = rng.random((sims, N))
    one = settle(d, S.BASE); by = one["by_country"]/one["ann"]; fee, path = np.zeros(N), []                # losses per GW and year, by country
    for _ in range(rounds):
        gain = 100*g["gw"]*(save-cost-fee)/g["gdp"]; p = act(g["base_chance"], gain, unit or UNIT); on = u < p; loss = (by*g["gw"]*on); tot = loss.sum(1); k = max(1, sims//100); tail = np.argsort(tot)[-k:]
        cov = np.maximum(p*g["gw"], 1e-9); new = (loss.mean(0)+charge*one["ann"]*loss[tail].mean(0))/cov; path.append(float((new*cov).sum()/cov.sum()))   # the fee of Proposition 4, per GW covered
        if abs(new-fee).max() < tol: break
        fee = new
    return dict(chance=p, before=g["base_chance"], fee=fee, path=path, gw=float((p*g["gw"]).sum()), gw0=float((g["base_chance"]*g["gw"]).sum()), capital=float(np.quantile(tot, .995)*one["ann"]), all_in=float(np.quantile((by*g["gw"]).sum(1), .995)*one["ann"]), pU=np.array(pU))


def main(path=None):
    rows, other, f = settings(); out = H/"to_incentives.csv"
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(list(rows[0])); [w.writerow([v if isinstance(v, str) else f"{v:.5g}" for v in r.values()]) for r in rows]; w.writerow([]); w.writerow(["setting", "value"]); [w.writerow([k, f"{v:.5g}"]) for k, v in other.items()]
    print(out.read_text())
    C = list(csv.DictReader(open(path or H/"from_incentives_example.csv")))
    el, k = f["el"]/10, f["K"]/10; priced = {"Bank holds 20%": (el, 0.0), "Bank holds its loss record": (el+KAPPA*k, KAPPA), "fund of solar stakes holds 20%": (FF.LOAD_FEE*el, el/k)}   # the part the loop prices itself
    print(f"{len(C)} countries; own-cost gap from note 6.10 for {sum(c['iso'] in F.GAPS for c in C)}"); res = []
    tests = [("main", {})]+[(f"weight {u}% of GDP", dict(unit=u)) for u in UNITS]+[("19% gap where note 6.10 has none", dict(gap=F.GAP0))]
    for r in rows:
        own, charge = priced[r["capital"]]; sims = 20_000 if len(C) < 30 else 4_000
        for lab, kw in tests if r["capital"].startswith("fund") else tests[:1]:
            q = loop(C, r["cost_m_per_gw"]-own+r["host_pays_more_m_per_gw"], r["saving_m_per_gw"], charge, sims=sims, **kw)
            res.append(dict(start=r["start"], capital=r["capital"], test=lab, gw_before=q["gw0"], gw_after=q["gw"], chance_before=q["before"].mean(), chance_after=q["chance"].mean(), fee=q["path"][-1], rounds=len(q["path"]), mean_arrears=q["pU"].mean(), countries_more_likely=int((q["chance"] > q["before"]).sum())))
            print(" | ".join(f"{v:.4g}" if isinstance(v, float) else str(v) for v in res[-1].values()))
    if path:                                                   # totals over the real countries: no country figures
        with open(H/"link_results.csv", "w", newline="") as fh: w = csv.DictWriter(fh, res[0], lineterminator="\n"); w.writeheader(); w.writerows({k: f"{v:.4g}" if isinstance(v, float) else v for k, v in x.items()} for x in res)
    print("reward of 1 a year for ten years is worth today: certain %.2f; turnover 16%% %.2f; and crises %.2f" % (reward_today(1, 10, turnover=0, crisis=0), reward_today(1, 10, crisis=0), reward_today(1, 10)))


if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else None)
