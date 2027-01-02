"""Checks on collateral.py. python3 -m unittest test_collateral"""
import unittest, numpy as np, collateral as C
E = C.E


class Checks(unittest.TestCase):
    def test_no_account_gives_market_rate(self):
        for r in ("claim", "loss"): self.assertAlmostEqual(C.coupon(0, r), C.RM, 6)
    def test_full_cover_gives_treasury_rate(self): self.assertAlmostEqual(C.coupon(1, "claim"), C.Y, 6)
    def test_parking_equals_spending(self):
        """Proposition 1: an account that pays down the claim is worth what spending the credit is worth, whatever the credit costs."""
        for rate in (0, .02, C.IBRD):
            for c in (50, 200): self.assertLess(abs(C.saving(500, c, rate, "claim")-C.saving(500, c, rate, "spend")), .01*c)
    def test_subsidy_is_the_same_in_every_use(self):
        d = [C.saving(500, 200, 0, u)-C.saving(500, 200, C.IBRD, u) for u in ("spend", "claim", "loss")]; self.assertLess(max(d)-min(d), 1e-6)
    def test_credit_at_discount_rate_is_no_gift(self): self.assertAlmostEqual(C.pv(C.payments(.05, 6, 12), .05), 1, 9)
    def test_repayments_add_to_one(self):
        for r, g, t in C.CREDITS.values(): p = C.payments(r, g, t); self.assertEqual(len(p), t); self.assertAlmostEqual((p-C.balances(g, t)*r).sum(), 1, 9)
    def test_empty_account_is_note_69(self):
        """With nothing in it the solar account gives note 6.9's host guarantee."""
        d = E.scenarios(E.World(sims=4000)); a, h = C.account(d, 1e-9, False), E.settle(d, E.Mechanism("h")); self.assertAlmostEqual(a["h"], h["h"], 6); self.assertAlmostEqual(a["host"], h["host"], 3)
    def test_money_adds_up_and_pooling_helps(self):
        d = E.scenarios(E.World(sims=4000)); s, p = C.account(d, .5, False), C.account(d, .5, True); self.assertLess(p["h"], s["h"]); self.assertAlmostEqual(C.account(d, 50, False)["h"], 0, 6)


if __name__ == "__main__": unittest.main()
