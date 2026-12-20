"""NHL týmové trhy: backtest běží na syntetických datech a NB funkce sedí."""
import random
import unittest
from unittest import mock

from bot import backtest_nhl_teams as T


def fake_load(season):
    rnd = random.Random(1)
    teams = [f"T{i}" for i in range(6)]
    players = {}
    gid = 0
    for day in range(1, 61):
        rnd.shuffle(teams)
        for h, a in ((teams[0], teams[1]), (teams[2], teams[3]), (teams[4], teams[5])):
            gid += 1
            for team, opp, home in ((h, a, True), (a, h, False)):
                for p in range(3):
                    players.setdefault(f"{team}{p}", []).append(
                        {"gid": str(gid), "team": team, "opp": opp, "home": home, "date": str(20251000 + day),
                         "sog": rnd.randint(0, 18), "pen": rnd.randint(0, 2), "g": rnd.randint(0, 2)})
    return players, {}


class NhlTymy(unittest.TestCase):
    def test_nb_matches_poisson_for_big_r(self):
        self.assertAlmostEqual(T.nb_cdf_ge(3.0, 2, 1e9), T.nb_cdf_ge(3.0, 2, None), places=3)
        self.assertAlmostEqual(T.nb_cdf_ge(3.0, 0, 5), 1.0, places=6)

    def test_backtest_runs(self):
        with mock.patch.object(T.B, "load", fake_load):
            recs, hist, games = T.build([2026])
            res, calib, shape, pairs = T.evaluate(recs)
            txt = T.report(res, T.facts(recs, games, pairs, shape), T.team_table(hist, 2026))
        self.assertGreater(len(recs), 50)
        self.assertIn("Týmy – aktuální sezóna", txt)
        self.assertEqual(len(T.team_table(hist, 2026)), 6)


if __name__ == "__main__":
    unittest.main()
