import unittest

from bot import settle


class SkoreZeZivych(unittest.TestCase):
    def setUp(self):
        self.data = {"live_matches": {"A – B": {"minute": "konec", "score": "3:2"}}}

    def leg(self, mk, team=None, line=0.5):
        return {"match": "A – B", "home": "Famalicao", "away": "FC Porto", "market": mk,
                "team": team, "line": line, "side": "over"}

    def test_team_goals_away(self):
        self.assertEqual(settle._live_final(self.data, self.leg("team_goals", "FC Porto")), 2)

    def test_goal_diff_home(self):
        self.assertEqual(settle._live_final(self.data, self.leg("team_goal_diff", "Famalicao", -0.5)), 1)

    def test_total_goals(self):
        self.assertEqual(settle._live_final(self.data, self.leg("total_goals")), 5)

    def test_not_finished(self):
        self.data["live_matches"]["A – B"]["minute"] = "80'"
        self.assertIsNone(settle._live_final(self.data, self.leg("team_goals", "FC Porto")))

    def test_bad_score(self):
        self.data["live_matches"]["A – B"]["score"] = "?:?"
        self.assertIsNone(settle._live_final(self.data, self.leg("total_goals")))


if __name__ == "__main__":
    unittest.main()
