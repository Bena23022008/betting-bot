import random
import unittest
from datetime import date, timedelta

from bot import backtest_tenis, tenis as T, tenis_tipy as TT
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


class Tipy(unittest.TestCase):
    LEG = {"id": "x", "p1": "jannik sinner", "p2": "taylor fritz", "fav": "jannik sinner", "start": "2027-01-02T03:00:00.000Z", "bo": 3, "kurz": 1.2, "p": .85}

    def test_jmena(self):
        known = {"jannik sinner": 1, "felix auger aliassime": 1, "karolina pliskova": 1, "kristyna pliskova": 1}
        self.assertEqual(TT.find_player("Sinner, Jannik", known), "jannik sinner")
        self.assertEqual(TT.find_player("Auger-Aliassime, Felix", known), "felix auger aliassime")
        self.assertEqual(TT.find_player("Pliskova, Karolina", known), "karolina pliskova")
        self.assertIsNone(TT.find_player("Pliskova, K", known))

    def test_preklad_trhu(self):
        t = lambda typ, h, side, fav1=True, per="result": TT.translate((typ, per, h, side), fav1, 3)
        self.assertEqual(t("moneyline", 0.0, "2", fav1=False), ("win", True))
        self.assertEqual(t("moneyline", 0.0, "2", per="p1"), ("set1_fav", False))
        self.assertEqual(t("spreads-games", -3.5, "1"), ("fav_-3.5", True))
        self.assertEqual(t("spreads-games", -3.5, "2"), ("fav_-3.5", False))
        self.assertEqual(t("spreads-games", 5.5, "1", fav1=False), ("fav_-5.5", False))
        self.assertEqual(t("spreads", -1.5, "1"), ("dog_set", False))
        self.assertEqual(t("spreads", -1.5, "2"), ("dog_set", True))
        self.assertEqual(t("winaset-team2", 0.0, "yes"), ("dog_set", True))
        self.assertEqual(t("teamtotals-games-team1", 9.5, "over", fav1=False), ("dog_gemy_nad_9.5", True))
        self.assertEqual(t("totals", 2.5, "under"), ("sety_nad_2.5", False))
        self.assertIsNone(t("totals-games", 9.5, "over", per="p2"))

    def test_kurzy_ze_stranky_betana(self):
        f, = TT.parse_betano("""#### 2027-01-01T03:10:00+00:00 | Donna Vekic | Yulia Putintseva | WTA | United Cup
Vítěz|Donna Vekic|2.12|Yulia Putintseva|1.72|Gamy|Více než|21.5|1.78|Méně než|21.5|1.93|Vítěz setu|Donna Vekic|Yulia Putintseva|1|2.00|1.72|2|2.00|1.72|Handicap - celkem gamů|Donna Vekic|Yulia Putintseva|-7.5|8.50|+7.5|1.04|+5.5|1.26|-5.5|3.50|Donna Vekic Vyhraje set|Ano|1.44|Ne|2.72|Celkový počet tiebreaků|Více než|Méně než|0.5|3.10|1.29|Yulia Putintseva Celkový počet vyhraných gamů|Více než|Méně než|7.5|1.16|4.40|Celkový počet setů za zápas (více než/méně než)|Více než|2.5|2.20|Méně než|2.5|1.62""")
        r = "result"
        self.assertEqual(f["prices"], {
            ("moneyline", r, 0.0, "1"): 2.12, ("moneyline", r, 0.0, "2"): 1.72, ("totals-games", r, 21.5, "over"): 1.78, ("totals-games", r, 21.5, "under"): 1.93,
            ("moneyline", "p1", 0.0, "1"): 2.0, ("moneyline", "p1", 0.0, "2"): 1.72, ("spreads-games", r, -7.5, "1"): 8.5, ("spreads-games", r, -7.5, "2"): 1.04,
            ("spreads-games", r, 5.5, "1"): 1.26, ("spreads-games", r, 5.5, "2"): 3.5, ("winaset-team1", r, 0.0, "yes"): 1.44, ("winaset-team1", r, 0.0, "no"): 2.72,
            ("totals-tiebreaks", r, .5, "over"): 3.1, ("totals-tiebreaks", r, .5, "under"): 1.29, ("teamtotals-games-team2", r, 7.5, "over"): 1.16,
            ("teamtotals-games-team2", r, 7.5, "under"): 4.4, ("totals", r, 2.5, "over"): 2.2, ("totals", r, 2.5, "under"): 1.62})

    def test_vyhodnoceni(self):
        res = lambda score, w="jannik sinner", l="taylor fritz": {frozenset((w, l)): [(w, l, date(2027, 1, 2), score)]}
        leg = {**self.LEG, "key": "dog_set", "over": False}
        self.assertEqual(TT.settle_leg(leg, res("6-4 6-3")), "ano")
        self.assertEqual(TT.settle_leg(leg, res("6-4 3-6 6-3")), "ne")
        self.assertEqual(TT.settle_leg(leg, res("6-4 1-0 RET")), "vraceno")
        self.assertIsNone(TT.settle_leg(leg, {}))
        self.assertEqual(TT.settle_leg({**self.LEG, "key": "fav_set", "over": True}, res("6-4 3-6 6-3", "taylor fritz", "jannik sinner")), "ano")

    def test_tikety(self):
        legs = [{**self.LEG, "id": str(i), "key": "win", "over": True, "p": .92, "kurz": 1.10} for i in range(6)]
        t = {x["strategie"]: x for x in TT.make_tickets(legs)}
        self.assertGreaterEqual(t["jistota80"]["sance"], .82)
        self.assertEqual(len(t["nejjistejsi5"]["nohy"]), 5)
        day = {"sazky": [], "tikety": [TT.ticket("favorite2", [{**legs[0], "vysledek": "ano"}, {**legs[1], "vysledek": "vraceno"}])]}
        TT.settle(day, {})
        self.assertEqual((day["tikety"][0]["vysledek"], day["tikety"][0]["vyplata"]), ("ano", 110.0))
        self.assertIn("favorite2", TT.report([day]))


if __name__ == "__main__":
    unittest.main()
