import unittest

from bot import kontrola, rozbor_web


class BuilderPerMatch(unittest.TestCase):
    def _d(self, legs, ticket):
        return {"day": "2026-12-21", "legs": legs, "tickets": [ticket]}

    def test_builder_from_two_matches_warns(self):
        legs = {"a": {"match": "A – B", "market": "team_cards", "p": 0.85, "odds": 1.3, "kickoff": "2026-12-21T18:00:00+01:00"},
                "b": {"match": "C – D", "market": "team_cards", "p": 0.85, "odds": 1.3, "kickoff": "2026-12-21T18:00:00+01:00"},
                "c": {"match": "A – B", "market": "team_cards", "p": 0.7, "odds": 1.3, "kickoff": "2026-12-21T18:00:00+01:00"}}
        t = {"id": 1, "name": "Builder A – B", "wave": "17:45", "stake": 200, "legs": ["a", "b", "c"]}
        _, warns = kontrola.check(self._d(legs, t))
        txt = " ".join(warns)
        self.assertIn("jeden builder = jeden zápas", txt)
        self.assertIn("100 Kč", txt)
        self.assertIn("jen 70 %", txt)

    def test_single_match_builder_no_per_match_warning(self):
        legs = {k: {"match": "A – B", "market": "team_cards", "p": 0.85, "odds": 1.2, "kickoff": "2026-12-21T18:00:00+01:00"} for k in "abcd"}
        t = {"id": 1, "name": "Builder A – B", "wave": "17:45", "stake": 100, "legs": list("abcd")}
        _, warns = kontrola.check(self._d(legs, t))
        self.assertFalse(any("nohou ze zápasu" in w or "jeden builder" in w for w in warns), warns)


class BuilderEstimate(unittest.TestCase):
    def test_estimate_and_too_few(self):
        m = {"tips": [{"tip": "x", "strength": 0.9}, {"tip": "y", "strength": 0.85}, {"tip": "z", "strength": 0.8}]}
        self.assertIn("61 %", rozbor_web._tips_table(m))
        m = {"tips": [{"tip": "x", "strength": 0.9}, {"tip": "y", "strength": 0.6}]}
        self.assertIn("zatím málo", rozbor_web._tips_table(m))


if __name__ == "__main__":
    unittest.main()


class Trhy(unittest.TestCase):
    def test_trhy_table_sorted(self):
        h = rozbor_web._trhy([{"sazka": "A", "p": 0.6, "detail": "x"}, {"sazka": "B", "p": 0.91, "detail": "y"}])
        self.assertLess(h.index(">B<"), h.index(">A<"))
        self.assertIn("91 %", h)
        self.assertEqual(rozbor_web._trhy([]), "")
