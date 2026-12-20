import unittest

from bot import hockey, nhl_eval


class PenaltySettle(unittest.TestCase):
    def _teams(self):
        # (date, gid, gf, ga, sf, sa, pen, pen_o)
        return {"TBL": [("20261220", 1, 3, 2, 30, 25, 2, 4)]}

    def test_pen1_and_pent(self):
        teams = self._teams()
        start = "2026-12-20T22:00:00+00:00"
        win = {"start": start, "settle": {"t": "pen1", "team": "TBL", "n": 2}}
        loss = {"start": start, "settle": {"t": "pen1", "team": "TBL", "n": 3}}
        tot = {"start": start, "settle": {"t": "pent", "team": "TBL", "n": 6}}
        self.assertEqual(nhl_eval.settle(win, {}, teams), "win")
        self.assertEqual(nhl_eval.settle(loss, {}, teams), "loss")
        self.assertEqual(nhl_eval.settle(tot, {}, teams), "win")


class PenaltyCandidates(unittest.TestCase):
    def test_team_two_plus_penalties_offered(self):
        rows = [("2026120%d" % (i % 9 + 1), i, 3, 3, 28, 28, 3.5, 3.5) for i in range(20)]
        teams = {"AAA": rows, "BBB": rows}
        f = {"home": "Alpha", "away": "Beta", "team": {}, "players": {}}
        out = hockey.candidates("AAA", "BBB", f, {}, teams)
        tips = {c["tip"]: c["p"] for c in out}
        self.assertIn("Alpha 2+ trestů", tips)
        self.assertIn("5+ trestů v zápase", tips)
        # λ=3,5 → Poisson P(≥2) ≈ 86 %, minus 3 pb za dvouminutové tresty
        self.assertAlmostEqual(tips["Alpha 2+ trestů"], 0.864 - 0.03, places=2)

    def test_team_shots_use_nb(self):
        self.assertGreater(hockey._nb_ge(28, 24, r=81), 0.7)
        self.assertLess(hockey._nb_ge(28, 24, r=81), hockey._pois_ge(28, 24) + 0.02)


if __name__ == "__main__":
    unittest.main()
