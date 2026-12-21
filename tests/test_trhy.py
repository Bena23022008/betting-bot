import unittest

from bot import rozbor_web, trhy


def _row(d, h, a, hg, ag, hs, as_, hc, ac):
    return {"date": d, "home": h, "away": a, "home_id": "P1:" + h, "away_id": "P1:" + a, "home_score": hg, "away_score": ag,
            "stats": {"P1:" + h: {"sot": hs, "corners": hc, "yellow": 1, "fouls": 10},
                      "P1:" + a: {"sot": as_, "corners": ac, "yellow": 2, "fouls": 12}}}


HIST = [_row(f"2026-09-{i:02d}", "Benfica", f"T{i}", 3, 0, 7, 2, 8, 2) for i in range(1, 5)] + \
       [_row(f"2026-10-{i:02d}", f"U{i}", "Benfica", 0, 2, 2, 6, 3, 6) for i in range(1, 5)] + \
       [_row(f"2026-11-{i:02d}", "Rio Ave", f"V{i}", 1, 1, 3, 4, 4, 5) for i in range(1, 5)] + \
       [_row(f"2026-12-{i:02d}", f"W{i}", "Rio Ave", 1, 0, 5, 2, 6, 3) for i in range(1, 5)]


class Trhy(unittest.TestCase):
    def test_compute_has_team_sot_and_results(self):
        out = trhy.compute(HIST, "Rio Ave", "Benfica")
        names = [t["sazka"] for t in out]
        self.assertTrue(any(n.startswith("Benfica – střel na branku více než") for n in names), names)
        self.assertIn("Výhra Benfica", names)
        for t in out:
            self.assertTrue(0 <= t["p"] <= 1)

    def test_too_few_matches(self):
        self.assertEqual(trhy.compute(HIST[:5], "Rio Ave", "Benfica"), [])

    def test_enrich_maps_full_names(self):
        p = {"matches": [{"home": "Rio Ave", "away": "SL Benfica"}]}
        self.assertEqual(trhy.enrich(p, HIST), 1)
        self.assertTrue(p["matches"][0]["trhy"])
        self.assertIn("Všechny trhy", rozbor_web._trhy(p["matches"][0]["trhy"]))

    def test_suggest_builder_distinct_families(self):
        out = trhy.compute(HIST, "Rio Ave", "Benfica")
        b = trhy.suggest(HIST, "Rio Ave", "Benfica", out)
        self.assertIsNotNone(b)
        self.assertTrue(3 <= len(b["legs"]) <= 5)
        self.assertGreaterEqual(b["joint"], trhy.JOINT_MIN)
        keys = {tuple(t["key"][:2]) for t in out if t["sazka"] in b["legs"]}
        self.assertEqual(len(keys), len(b["legs"]))
        self.assertIn("Návrh builderu", rozbor_web._navrh(b))
        self.assertEqual(rozbor_web._navrh(None), "")

    def test_on_betano(self):
        self.assertTrue(trhy.on_betano(["y", "t", "pod", 5.5]))
        self.assertTrue(trhy.on_betano(["res", "1x"]))
        self.assertFalse(trhy.on_betano(["f", "h", "nad", 8.5]))
        self.assertFalse(trhy.on_betano(["c", "a", "pod", 6.5]))
        self.assertFalse(trhy.on_betano(["sot", "a", "pod", 7.5]))
        # Benfica ⌀ 7,5 SnB: Betano má 6,5–8,5, ne 2,5
        self.assertTrue(trhy.on_betano(["sot", "a", "nad", 6.5], 7.5))
        self.assertFalse(trhy.on_betano(["sot", "a", "nad", 2.5], 7.5))
        self.assertFalse(trhy.on_betano(["g", "a", "nad", 0.5], 2.8))
        out = trhy.compute(HIST, "Rio Ave", "Benfica")
        b = trhy.suggest(HIST, "Rio Ave", "Benfica", out)
        if b:
            leg_keys = [t["key"] for t in out if t["sazka"] in b["legs"]]
            self.assertTrue(all(trhy.on_betano(k) for k in leg_keys))
        self.assertIn("Betano", rozbor_web._trhy(out))


if __name__ == "__main__":
    unittest.main()


class Backtest(unittest.TestCase):
    def test_outcome_and_run(self):
        from bot import backtest_trhy
        g = {"g": (2, 0), "sot": (7, 2), "c": (8, 2), "y": (1, 2), "f": (10, 12)}
        self.assertTrue(trhy.outcome(["sot", "a", "pod", 2.5], g))
        self.assertTrue(trhy.outcome(["res", "1"], g))
        self.assertFalse(trhy.outcome(["c", "t", "nad", 10.5], g))
        stats = backtest_trhy.run(HIST + [_row("2026-12-20", "Rio Ave", "Benfica", 0, 2, 2, 6, 3, 6)])
        md, calib = backtest_trhy.report(stats)
        self.assertIn("Všechny trhy", md)
        self.assertTrue(any(k[0] == "vše" for k in stats))


class Calib(unittest.TestCase):
    def tearDown(self):
        trhy._CALIB = None

    def test_calibrate_shifts_only_big_buckets(self):
        trhy._CALIB = {"f": {"0.80": {"n": 1968, "p": 0.836, "real": 0.894}, "0.85": {"n": 10, "p": 0.86, "real": 0.5}}}
        self.assertAlmostEqual(trhy.calibrate(0.82, "f"), 0.82 + 0.058, places=3)
        self.assertEqual(trhy.calibrate(0.87, "f"), 0.87)  # malý koš → beze změny
        self.assertEqual(trhy.calibrate(0.82, "c"), 0.82)
        trhy._CALIB = {"f": {"0.80": {"n": 999, "p": 0.8, "real": 0.99}}}
        self.assertAlmostEqual(trhy.calibrate(0.82, "f"), 0.88)  # max +6 b.


class Joint(unittest.TestCase):
    def test_joint_vs_product(self):
        keys = [["res", "2"], ["c", "a", "nad", 2.5]]
        j, prod, n = trhy.joint(HIST, "Rio Ave", "Benfica", keys)
        self.assertTrue(0 <= j <= 1 and 0 <= prod <= 1)
        self.assertGreater(n, 0)
        self.assertEqual(trhy.joint(HIST, "X", "Y", keys), (None, None, 0))
