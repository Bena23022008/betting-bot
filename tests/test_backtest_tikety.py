import unittest

from bot import backtest_tikety as bt


class Tikety(unittest.TestCase):
    def test_ticket_jedna_noha_na_zapas(self):
        legs = [(0.95, True, "A – B", "x"), (0.94, True, "A – B", "y"), (0.9, False, "C – D", "z")]
        t = bt.ticket(legs, 2, 0.8)
        self.assertEqual([p for p, _ in t], [0.95, 0.9])

    def test_dve_na_zapas(self):
        legs = [(0.95, True, "A – B", "x"), (0.94, True, "A – B", "y"), (0.9, False, "C – D", "z")]
        self.assertEqual([p for p, _ in bt.ticket(legs, 2, 0.8, per_match=2)], [0.95, 0.94])

    def test_malo_noh(self):
        self.assertIsNone(bt.ticket([(0.95, True, "A – B", "x")], 2, 0.8))

    def test_evaluate(self):
        by = {"d1": [(0.9, True, "A", "x"), (0.9, True, "B", "y")], "d2": [(0.9, True, "A", "x"), (0.9, False, "B", "y")]}
        r = bt.evaluate(["d1", "d2"], by, 2, 0.8)
        self.assertEqual((r["n"], r["won"]), (2, 1))
        self.assertAlmostEqual(r["rate"], 0.5)

    def test_report(self):
        res = [{"k": 2, "minp": 0.9, "train": {"n": 40, "won": 34, "rate": 0.85, "roi": 0.02},
                "test": {"n": 30, "won": 25, "rate": 25 / 30, "roi": 0.01}}]
        md, best = bt.report(res, ["2026-08-01"], ["2026-11-01"])
        self.assertIn("PROŠLO", md)
        self.assertEqual(best["k"], 2)


if __name__ == "__main__":
    unittest.main()


class PoTrzich(unittest.TestCase):
    def test_by_market(self):
        by_day = {"d": [(0.95, True, "A", "x", "corners"), (0.9, False, "B", "y", "cards"), (0.92, True, "A", "z", "cards")]}
        st = bt.by_market(["d"], by_day)
        self.assertEqual(st, {"corners": [1, 1], "cards": [1, 0]})
        md, _ = bt.report([], [], [], st)
        self.assertIn("| cards | 1 | 0 % |", md)


class NovyModel(unittest.TestCase):
    def test_bez_pred_preskoci(self):
        hist = [{"id": "E0-1", "date": "2026-09-01", "home": "A", "away": "B", "home_id": "E0:A"}]
        self.assertEqual(bt.legs_by_day(hist, preds={}), {})
