"""Checks for note 6.9. python3 -m unittest test_model (about 20 seconds)."""
import unittest
from risk_engine import *
import feasibility as F
import float_fund as FF
import scale as S
import extensions as X, incentives_link as L, accounts as AC
import parameters as P
import risk_engine as E
W = World(sims=20_000); D = scenarios(W)


class Checks(unittest.TestCase):
    def test_reproduces_note_35(self):                 # note 3.5, results.csv: 0.39, 11.4, 183
        with P.using(P.ASSUMED) as w: d = scenarios(w(20_000)); b, f = settle(d, Mechanism("b", cover=3)), settle(d, Mechanism("f", cover=3, v=0))
        self.assertAlmostEqual(b["el"], .39, delta=.02); self.assertAlmostEqual(f["el"], 11.4, delta=.4); self.assertAlmostEqual(b["cash"], 183, delta=2)
    def test_reproduces_paper_42_buffers(self):        # 0.49% and 9.25%
        self.assertAlmostEqual(one_factor_buffer(20, .0077, .2, .049, .01), .0049, places=4)
        self.assertAlmostEqual(one_factor_buffer(20, .03, .2, .37, .01), .0925, places=4)
    def test_reproduces_paper_65_screen(self):         # best tax $35, feebate-mix abatement about a quarter
        b = F.best(tax_only=True); self.assertEqual(b[1], 35); self.assertAlmostEqual(b[0], 25.3, delta=.1)
    def test_every_dollar_has_a_bearer(self):
        for m in (Mechanism("a", host_backs=False), Mechanism("b", cover=3), Mechanism("c", first_loss=.02, v=0), Mechanism("d", cover=3, v=0, pledge=25.), Mechanism("e", cover=2, v=0, capture=.5), Mechanism("g", loan=True)):
            s = settle(D, m); self.assertAlmostEqual((s["host"]+s["el"]+s["inv_el"])/s["short"], 1, places=3)
    def test_margins_do_not_depend_on_copula(self):    # one year, no crash feedback: each risk keeps its own chance
        for nu in (None, 4):
            d = scenarios(World(sims=60_000, T=1, dollar=False, nu=nu)); self.assertAlmostEqual((d["short"] > 0).mean(), W.pU[0], delta=.002); self.assertAlmostEqual(d["inS"].mean(), P_CRISIS, delta=.001)
    def test_double_failure_closed_form(self):
        d = scenarios(World(sims=40_000, T=1, dollar=False)); mc = ((d["short"] > 0) & d["inS"]).mean()
        self.assertAlmostEqual(mc, both(W.pU[0], P_CRISIS, rho_in()), delta=.0006)
        g = np.random.default_rng(0).standard_normal(200_000); self.assertAlmostEqual(cond_joint(g, W.pU[0], P_CRISIS).mean(), both(W.pU[0], P_CRISIS, rho_in()), delta=.0003)
    def test_allocation_adds_up(self):
        es, al = shortfall_allocation(settle(D, Mechanism("f", cover=3, v=0))["by_country"]); self.assertAlmostEqual(al.sum()/es, 1, places=5)
    def test_standing_limits(self):
        self.assertAlmostEqual(standing(1)[0]*P_CRISIS*standing(1)[1], PD_MDB*L_MDB, places=8); self.assertEqual(standing(0), (1.0, L_ORD))

    def test_invested_buffer_reproduces_paper_42(self):  # one year, half in an asset that falls 40% in the bad cases: 1.25 times
        loss = np.zeros((100_000, 1)); loss[:1000] = 1.0; R = np.ones_like(loss); R[:1000] = 1-.5*.4
        self.assertAlmostEqual(FF.capital_needed(loss, R)/FF.capital_needed(loss, np.ones_like(loss)), 1.25, places=6)
    def test_capital_needed_is_exact(self):            # roll the fund forward from that capital: it fails in 0.5% of cases
        lo = settle(D, Mechanism("f", cover=3, v=0))["loss_y"]; R = FF.returns(D, "clean power, insured countries"); self.assertAlmostEqual(R.mean(), 1.10, places=6)
        self.assertAlmostEqual(FF.roll(FF.capital_needed(lo, R, 20.), lo, R, 20.)[1].mean(), .005, delta=.0001)
    def test_cash_and_shares_agree_with_bonds(self):   # shares that behave like bonds replace cash one for one
        lo = settle(D, Mechanism("f", cover=3, v=0))["loss_y"]; B = FF.returns(D, "bonds"); K = FF.capital_needed(lo, B)
        self.assertAlmostEqual((~FF.survives(lo, K/2, K/2*1.0001, np.cumprod(B, 1), FF.BOND)).mean(), .005, delta=.0002)

    def test_solar_pool(self):                         # plant-specific risk falls with the square root of the number of plants; the window is shut 16% of the time, as in note 3.5
        a, b = (FF.pool(D, n, 1, 1, 1., 0., 0.)[0].std() for n in (10, 90)); self.assertAlmostEqual(a/b, 3, delta=.05); 
        with P.using(P.ASSUMED) as w: self.assertAlmostEqual(FF.pool(scenarios(w(20_000)), 50, 1, 1)[1].mean(), .16, delta=.01)

    def test_bank_own_loans(self):                     # full standing returns the Bank's record; cover worth as much as a loan leaves it unchanged; worthless cover does not
        a = S.bank_losses(D, 1.0).sum(1).mean()/W.T; self.assertAlmostEqual(a/(S.STOCK*D["inS"][:, 0].mean()*Q0*L_MDB), 1, delta=.12)
        self.assertTrue((S.standing_path(D, 50, 1.0, 60.86) > 1-1e-3).all()); v = S.standing_path(D, 50, 0.0, 60.86); self.assertAlmostEqual(v.min(), 1/(1+50*60.86/(S.STOCK*S.SERVICE)), delta=.001)
        self.assertGreater(S.bank_losses(D, v).mean(), S.bank_losses(D, 1.0).mean())
    def test_credit_line(self):                        # calls repaid after five years: three in a row stand together, six years apart they do not
        c = np.zeros((1, 12)); c[0, [0, 1, 2, 8]] = 1; self.assertEqual(S.peak_line(c), 3)

    def test_care_limit(self):                         # Proposition 11 against a run with more arrears: value is gone when the host's bill has risen by that share
        h = settle(D, Mechanism("h")); f = settle(D, Mechanism("f", cover=3)); lim = X.care_limit(X.value(f, h)[1], f["host"])
        s = settle(scenarios(replace(W, pU=(W.pU[0]*1.2,))), Mechanism("f", cover=3)); self.assertAlmostEqual(X.value(s, h)[1]/f["host"], lim-(s["host"]/f["host"]-1), delta=.02)
    def test_late_host(self):                          # late payments repaid in full add calls and no loss; every dollar still has a bearer
        a, b, c = settle(D, Mechanism("a", cover=3)), settle(D, Mechanism("b", cover=3, late=.25)), settle(D, Mechanism("c", cover=3, late=np.full(10, .25), late_loss=.049))
        self.assertAlmostEqual(a["el"], b["el"], places=6); self.assertGreater(b["cash_y"].mean(), 2*a["cash_y"].mean()); self.assertAlmostEqual((c["host"]+c["el"]+c["inv_el"])/c["short"], 1, places=3)
    def test_spells(self):                             # spells of four years: same share of years in arrears, and they last four years on average
        d = scenarios(World(sims=20_000, dollar=False, spell=4., pS=(1e-9,), seed=8)); a = d["short"] > 0; self.assertAlmostEqual(a.mean(), W.pU[0], delta=.006)
        self.assertAlmostEqual(a[:, 1:][a[:, :-1]].mean(), .75, delta=.02)
    def test_settings_are_restored(self):
        q = E.Q0, FF.WAIT, dict(E.LOAD)
        with P.using(P.HIGH): self.assertNotEqual(E.Q0, q[0])
        self.assertEqual(q, (E.Q0, FF.WAIT, dict(E.LOAD)))
    def test_storage_cost(self): self.assertAlmostEqual(X.storage(.07), 65, places=6)   # Ember 2025
    def test_link(self):                               # a gain of zero changes nothing; more gain, more action; the loop settles
        self.assertAlmostEqual(float(L.act(np.array([.3]), 0.)[0]), .3); C = [dict(iso="S", gw=1, net_gain=0, gdp=50000, base_chance=.3, unrecovered=.19, turnover=.16)]*4
        a, b = (L.loop(C, .4, s, sims=4000) for s in (2., 18.)); self.assertGreater(b["gw"], a["gw"]); self.assertLess(len(b["path"]), 12)

    def test_account_reproduces_note_36(self):         # 1.73 years of payments in separate accounts, 0.26 in a shared one; $39m, $115m saved on a loan of Kenya's shape
        d = scenarios(World(sims=40_000)); h = settle(d, S.BASE)["h"]
        for y, pooled in ((1.734, False), (.2626, True)): self.assertAlmostEqual(settle(d, Mechanism("a", account=y, pooled=pooled))["h"]/h, 1, delta=.02)
        self.assertAlmostEqual(AC.loan_saving(500, 200, AC.Y+.01, "claim"), 39.9, delta=.1); self.assertAlmostEqual(AC.loan_saving(500, 200, AC.Y+.01, "loss"), 114.9, delta=.1)
    def test_account_keeps_every_dollar(self):         # host, guarantor, account and investors add up; the account never holds less than nothing; off by default
        d = scenarios(World(sims=3_000)); w = d["short"]
        for m in (Mechanism("a", account=.3, pooled=True, cover=2, late=.2), Mechanism("a", account=1., own_bonds=.37), Mechanism("a", account=.5, pooled=True, refill=5)):
            s = settle(d, m); self.assertAlmostEqual(s["host"]+s["el"]+s["inv_el"]+s["acc_el"], s["short"], delta=1e-4*s["short"]); self.assertGreater(s["acc_left"].min(), -1e-3)
        a, b = settle(d, Mechanism("a", cover=3)), settle(d, Mechanism("a", cover=3, account=1e-9)); self.assertAlmostEqual(a["K"], b["K"], places=3)
    def test_parking_equals_spending(self):            # Proposition 13: small loss of a fraction because default also cuts the coupon
        a, b, c = (AC.loan_saving(500, 100, 0., u) for u in ("spend", "claim", "loss")); self.assertAlmostEqual(a/b, 1, delta=.03); self.assertGreater(c, 1.3*b)
    def test_country_gaps(self):                       # a country's own gap is used where there is one; the median country sits at 13%
        self.assertEqual(F.gap0("IND"), .01); self.assertEqual(F.gap0("S", .3), .3); self.assertAlmostEqual(F.arrears(F.GAP0), F.PU0)
        C = [dict(iso=i, gw=1, net_gain=0, gdp=50000, base_chance=.3, unrecovered=.6, turnover=.16) for i in ("BRA", "S")]
        p = L.loop(C, .4, 2., sims=500)["pU"]; self.assertAlmostEqual(p[0], F.arrears(0)); self.assertAlmostEqual(p[1], F.arrears(.6))


if __name__ == "__main__": unittest.main()
