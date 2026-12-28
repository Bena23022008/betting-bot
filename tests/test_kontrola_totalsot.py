import unittest

from bot import kontrola


class TotalSot(unittest.TestCase):
    def test_total_sot_is_known_market(self):
        d = {"day": "2026-12-28", "legs": {"L1": {"match": "A – B", "home": "A", "away": "B", "market": "total_sot",
                                                    "side": "over", "line": 3.5, "p": 0.97, "league": "Premier League"}},
             "tickets": [{"id": "T1", "legs": ["L1"], "stake": 100}]}
        errs, _ = kontrola.check(d)
        self.assertFalse([e for e in errs if "neznámý trh" in e])


if __name__ == "__main__":
    unittest.main()
