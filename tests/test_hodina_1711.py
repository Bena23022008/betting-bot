"""Hodina 20. 12. 17:11: Betano nenabízí „1+ střela“ hráče a hráčské tipy nad 80 % dřív vůbec nevznikaly."""
import unittest

from bot import kontrola, props


class Hodina1711(unittest.TestCase):
    def test_safe_allows_over_80(self):
        # tip s šancí 85 % má odhad kurzu 1/0,85 ≈ 1,18 – musí projít do „safe“, jinak tikety ≥ 80 % nemají střelce
        self.assertLessEqual(props.SAFE_ODDS[0], 1 / 0.85)

    def test_two_shots_market_calibrated(self):
        names = [m[0] for m in props.MARKETS]
        self.assertIn("2+ střely", names)
        self.assertNotIn("1+ střela", names)
        self.assertAlmostEqual(props.calib(0.932, props.CALIB["2+ střely"]), 0.863, places=2)

    def _warns(self, leg):
        d = {"day": "2026-12-20", "legs": {"L1": dict({"match": "Arsenal – Manchester United", "kickoff": "2026-12-20T16:30:00Z",
                                                        "side": "over"}, **leg)},
             "tickets": [{"id": "T1", "name": "Test", "legs": ["L1"], "stake": 100}]}
        return " ".join(kontrola.check(d)[1])

    def test_warns_one_shot(self):
        w = self._warns({"market": "player_shots", "player": "Bruno Fernandes", "line": 0.5, "odds": None})
        self.assertIn("1+ střela", w)
        self.assertIn("bez kurzu", w)

    def test_two_shots_with_odds_ok(self):
        w = self._warns({"market": "player_shots", "player": "Fisnik Asllani", "line": 1.5, "odds": 1.25, "p": 0.84})
        self.assertNotIn("1+ střela", w)
        self.assertNotIn("bez kurzu", w)


if __name__ == "__main__":
    unittest.main()


class SmallSampleWarn(unittest.TestCase):
    def test_warns_6_of_8(self):
        d = {"day": "2026-12-20", "legs": {"L1": {"match": "PSV – PEC Zwolle", "kickoff": "2026-12-20T19:00:00Z", "market": "player_shots",
                                                  "player": "Sydney van Hooijdonk", "line": 1.5, "side": "over", "odds": 1.25, "p": 0.80,
                                                  "why": "2+ střely 6/8 startů"}},
             "tickets": [{"id": "T1", "name": "T", "legs": ["L1"], "stake": 100}]}
        self.assertIn("6/8", " ".join(kontrola.check(d)[1]))
