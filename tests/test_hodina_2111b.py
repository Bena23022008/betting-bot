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


if __name__ == "__main__":
    unittest.main()
