"""Checks for note 6.9. python3 -m unittest test_model (about 20 seconds)."""
import unittest
from risk_engine import *
import feasibility as F
W = World(sims=20_000); D = scenarios(W)


class Checks(unittest.TestCase):
    def test_reproduces_note_35(self):                 # note 3.5, results.csv: 0.39, 11.4, 183
        b, f = settle(D, Mechanism("b", cover=3)), settle(D, Mechanism("f", cover=3, v=0))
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


if __name__ == "__main__": unittest.main()
