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


if __name__ == "__main__":
    unittest.main()
