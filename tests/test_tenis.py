import random
import unittest
from datetime import date, timedelta

from bot import backtest_tenis, tenis as T
from bot.tenis_data import norm, parse, parse_score

HEAD = "tourney_name,tourney_level,tourney_date,surface,round,best_of,winner_name,loser_name,score,winner_rank,loser_rank,winner_rank_points,loser_rank_points\n"


class Tenis(unittest.TestCase):
    def test_data_skore_a_skrec(self):
        ms = parse(HEAD + "AO,Grand Slam,2026/01/18,Hard,R128,3,Félix Auger-Aliassime,B,6-4 6-7(3) 7-5,8,9,3000,2900\n"
                          "AO,Grand Slam,2025-1-2,Hard,R128,3,A,B,6-4 2-1 RET,8,9,,\nAO,Grand Slam,,Hard,R128,3,A,B,W/O,8,9,,\n", "ATP")
        self.assertEqual(len(ms), 2)
        self.assertEqual((ms[0]["date"], ms[0]["sets"], ms[0]["done"]), (date(2026, 1, 18), [(6, 4), (6, 7), (7, 5)], True))
        self.assertEqual(ms[0]["w"], "felix auger aliassime")
        self.assertFalse(ms[1]["done"])
        self.assertEqual(parse_score("W/O"), ([], False))
        self.assertEqual(norm("Šwiątek  Iga"), "swiatek iga")

    def test_vysledky_trhu(self):
        o = T.outcomes([(6, 4), (6, 7), (7, 5)], 3)   # 19:16 na gemy
        self.assertTrue(o["dog_set"] and o["fav_set"] and o["tiebreak"] and o["set1_fav"])
        self.assertTrue(o["gemy_nad_28.5"] and o["fav_-2.5"])
        self.assertFalse(o["fav_-3.5"])

    def test_nazvy(self):
        self.assertEqual(T.label("dog_set", False, "A", "B"), "A vyhraje bez ztráty setu")
        self.assertEqual(T.label("fav_-3.5", False, "A", "B"), "B +3,5 gemu")
        self.assertEqual(T.label("dog_-3.5", False, "A", "B"), "A +3,5 gemu")
        self.assertEqual(T.label("fav_-3.5", True, "A", "B"), "A -3,5 gemu")
        self.assertEqual(T.label("dog_gemy_nad_7.5", False, "A", "B"), "B: méně než 7,5 gemů")

    def test_fit_najde_vahy(self):
        rnd = random.Random(1)
        rows = [([1.0, x], 1, rnd.random() < T.expit(0.3 + 1.2 * x)) for x in (rnd.uniform(-2, 2) for _ in range(6000))]
        w, _ = T.fit(rows)
        self.assertAlmostEqual(w[0], 0.3, delta=0.12)
        self.assertAlmostEqual(w[1], 1.2, delta=0.12)

    def test_zadne_koukani_dopredu(self):
        """Vstupy pro zápas se nesmí změnit, když se otočí jeho vlastní výsledek nebo chybí pozdější zápasy."""
        rnd = random.Random(2)
        ms = []
        for i in range(400):
            a, b = rnd.sample("abcdef", 2)
            ms.append({"tour": "ATP", "date": date(2026, 1, 1) + timedelta(days=i // 3), "surface": "Hard", "bo": 3, "w": a, "l": b,
                       "w_pts": 100, "l_pts": 100, "sets": [(6, 4), (6, 4)], "done": True})
        x = {id(r["m"]): r["x"] for r in backtest_tenis.build(ms)[0]}[id(ms[300])]
        cut = [dict(m) for m in ms[:301]]
        cut[300].update(w=ms[300]["l"], l=ms[300]["w"])
        y = backtest_tenis.build(cut)[0][-1]["x"]
        for a, b in zip(x, y):
            self.assertAlmostEqual(a, -b)

    def test_spojeni_s_kurzem(self):
        self.assertEqual(T.blend(None, .7, .9), .7)
        self.assertTrue(.6 < T.blend(.6, .8, .9) < .8)


if __name__ == "__main__":
    unittest.main()
