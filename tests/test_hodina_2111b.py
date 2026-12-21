import unittest

from bot import settle, kontrola


M = {"teams": {"t1": "Famalicao", "t2": "FC Porto"},
     "players": {"a": {"name": "A", "tid": "t1", "st": {"goals": 1}},
                 "b": {"name": "B", "tid": "t2", "st": {"goals": 2}}}}


class TeamGoals(unittest.TestCase):
    def test_team_goals_and_diff(self):
        self.assertEqual(settle._value(M, {"market": "team_goals", "team": "FC Porto"}), 2)
        self.assertEqual(settle._value(M, {"market": "team_goal_diff", "team": "FC Porto"}), 1)
        # neprohra Porta = rozdíl > −0,5
        self.assertEqual(settle.decide({"line": -0.5, "side": "over"}, 1), "win")
        self.assertEqual(settle.decide({"line": -0.5, "side": "over"}, -1), "loss")

    def test_kontrola_knows_markets(self):
        self.assertIn("team_goals", kontrola.MARKETS)
        self.assertIn("team_goal_diff", kontrola.MARKETS)

    def test_negative_half_line_ok(self):
        d = {"day": "2026-12-21", "tickets": [{"id": "T1", "stake": 100, "legs": ["L1"]}],
             "legs": {"L1": {"match": "A – B", "market": "team_goal_diff", "team": "B", "line": -0.5, "side": "over", "p": 0.86}}}
        errs, warns = kontrola.check(d)
        self.assertFalse([w for w in warns if "není „,5“" in w])


if __name__ == "__main__":
    unittest.main()
