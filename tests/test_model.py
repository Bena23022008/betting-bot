import json
import unittest
from datetime import datetime, timedelta

from bot import model, trhy
from bot.cisla import Cisla, zaznam, zpetne
from bot.model_data import add_referees, by_day


def games(n_rounds=12, season="2627"):
    """4 týmy, A je silné (hodně všeho), D slabé."""
    power = {"A": 2.0, "B": 1.2, "C": 1.0, "D": 0.5}
    out, day = [], datetime(2026, 8, 1)
    for r in range(n_rounds):
        for h, a in (("A", "D"), ("B", "C")) if r % 2 else (("D", "A"), ("C", "B")):
            f, u = power[h], power[a]
            row = {"HomeTeam": h, "AwayTeam": a, "FTHG": round(1.5 * f), "FTAG": round(1.2 * u), "HS": round(13 * f), "AS": round(11 * u),
                   "HST": round(5 * f), "AST": round(4 * u), "HC": round(5 * f), "AC": round(4 * u), "HF": 12, "AF": 12, "HY": 2, "AY": 2}
            g = model.game(row, "E0", season, day)
            g["day"] = day.date().isoformat()
            out.append(g)
        day += timedelta(days=7)
    return out


class TestModel(unittest.TestCase):
    def cisla(self):
        c = Cisla(games=games(), today=datetime(2026, 12, 24).date())
        return c

    def test_rozdeleni(self):
        p = model.nb_pmf(5.0, 12.0)
        self.assertAlmostEqual(sum(p), 1.0, places=6)
        self.assertAlmostEqual(sum(i * x for i, x in enumerate(p)), 5.0, places=4)
        self.assertAlmostEqual(model.over(p, 2.5), 1 - sum(p[:3]))
        r = model.results(2.0, 1.0, -0.06)
        self.assertAlmostEqual(r["1"] + r["x"] + r["2"], 1.0)
        self.assertGreater(r["1"], r["2"])

    def test_silnejsi_tym_ma_vic(self):
        c = self.cisla()
        p = c.zapas("E0", "A", "D")
        for s in ("g", "s", "sot", "c"):
            self.assertGreater(p[s]["h"], p[s]["a"], s)
            self.assertAlmostEqual(p[s]["h"] + p[s]["a"], p[s]["t"])
        self.assertIsNone(c.zapas("E0", "A", "Neznámý"))

    def test_predpoved_nevidi_vysledek(self):
        """Předpověď před zápasem nezávisí na tom, jak ten zápas dopadne."""
        g = games()
        e1, e2 = model.Engine(), model.Engine()
        for day in by_day(g[:-2]):
            for x in day:
                e1.update(x)
                e2.update(x)
        other = {**g[-1], "y": {k: (99, 99) for k in g[-1]["y"]}}
        self.assertEqual(e1.features(g[-1]), e2.features(other))

    def test_zpetne_nevidi_vysledek_dne(self):
        g = games()
        k = (g[-1]["div"], g[-1]["day"], g[-1]["h"], g[-1]["a"])
        other = g[:-1] + [{**g[-1], "y": {s: (30, 30) for s in g[-1]["y"]}}]
        a, b = zpetne(("2627",), games=g), zpetne(("2627",), games=other)
        self.assertEqual(len(a), len(g))
        self.assertEqual(a[k], b[k])

    def test_strely_mimo(self):
        self.assertEqual(games()[0]["y"]["off"], (games()[0]["y"]["s"][0] - games()[0]["y"]["sot"][0],
                                                  games()[0]["y"]["s"][1] - games()[0]["y"]["sot"][1]))

    def test_trhy_berou_sance_z_modelu(self):
        c = self.cisla()
        p = c.zapas("E0", "A", "D")
        hist = [{"home": g["h"], "away": g["a"], "home_id": "E0:" + g["h"], "away_id": "E0:" + g["a"],
                 "home_score": g["y"]["g"][0], "away_score": g["y"]["g"][1],
                 "stats": {"E0:" + g[t]: {"sot": g["y"]["sot"][i], "corners": g["y"]["c"][i], "yellow": g["y"]["y"][i], "fouls": g["y"]["f"][i]}
                           for i, t in enumerate("ha")}} for g in games()]
        rows = trhy.compute(hist, "A", "D", p)
        self.assertTrue(rows)
        for r in rows:
            k = r["key"]
            if k[0] == "res":
                continue
            up = model.over(p[k[0]]["pmf"][k[1]], k[3])
            self.assertAlmostEqual(r["p"], up if k[2] == "nad" else 1 - up, places=3)
        one = next(r for r in rows if r["key"] == ["res", "1"])
        self.assertAlmostEqual(one["p"], p["vysledek"]["1"], places=3)
        self.assertTrue(trhy.compute(hist, "A", "D"))  # bez modelu dál jede starý výpočet

    def test_jmena_rozhodcich(self):
        self.assertEqual(model.ref_key("Michael Oliver"), model.ref_key("M Oliver"))
        self.assertEqual(model.ref_key("Clément Turpin"), "c turpin")
        self.assertEqual(model.ref_key("De Burgos Bengoetxea"), model.ref_key("Ricardo de Burgos"))
        self.assertEqual(model.ref_key(""), "")

    def test_prisny_rozhodci_vic_karet(self):
        c = self.cisla()
        c.engine.ref["y"].d[("E0", "p prisny")] = (120.0, 80.0)
        self.assertGreater(c.zapas("E0", "B", "C", "Petr Přísný")["y"]["t"], c.zapas("E0", "B", "C", "")["y"]["t"])

    def test_hotovy_stav_da_stejna_cisla(self):
        """Ostrý provoz (stav po minulé sezóně + letošek) = celá historie najednou."""
        old, new = games(season="2526"), games()
        for g in old:
            g["day"] = g["day"].replace("2026", "2025")
        full, first = model.Engine(), model.Engine()
        for g in old:
            full.update(g)
            first.update(g)
        cut = model.Engine(stav=json.loads(json.dumps(first.dump("2526"))))
        for g in old + new[:-1]:  # sezóny ze stavu se podruhé nepočítají
            cut.update(g)
        for g in new[:-1]:
            full.update(g)
        for a, b in zip(full.features(new[-1])[:2], cut.features(new[-1])[:2]):
            for x, y in zip(a, b):
                self.assertAlmostEqual(x, y, places=4)

    def test_postup_prenasi_silu(self):
        r = model.Ratings("s")
        for g in games(season="2526"):
            r.update({**g, "div": "E1"})
        strong, weak = r.predict({"div": "E0", "season": "2627", "h": "A", "a": "B"}), r.predict({"div": "E0", "season": "2627", "h": "D", "a": "B"})
        self.assertGreater(strong[0], weak[0])
        self.assertEqual(r.teams[("E", "A")].start[0], "postup")

    def test_stromy(self):
        tree = [[0, 1], [1.0, 5.0], [-1, -2], [1, -3], [10.0, 20.0, 30.0]]  # x0 <= 1 → 10, jinak x1 <= 5 → 20, jinak 30
        self.assertEqual([model.tree_sum([tree], x) for x in ([1, 9], [2, 5], [2, 6])], [10.0, 20.0, 30.0])
        self.assertEqual(model.tree_sum([[[], [], [], [], [0.5]]], [1]), 0.5)
        for trees in model.load_trees().values():
            for feat, _, left, right, leaf in trees:
                self.assertEqual(len(leaf), len(feat) + 1)
                self.assertTrue(all(0 <= f <= len(model.FEATURES) for f in feat))

    def test_doplneni_rozhodcich_podle_skore(self):
        g = games()
        num = {"A": 1, "B": 2, "C": 3, "D": 4}
        rows = [("E0", x["day"], num[x["h"]], num[x["a"]], *x["y"]["g"], "Jan Novák") for x in g]
        ids = add_referees(g, rows)
        self.assertEqual(ids[("E0", "A")], 1)
        self.assertTrue(all(x["ref"] == "Jan Novák" for x in g))

    def test_posun_cele_sezony(self):
        u = model.Uroven()
        self.assertEqual(u("2627", "s"), 1.0)
        pred = {s: {"bez_urovne": 20.0} for s in model.STATS}
        for _ in range(200):
            u.update({"season": "2627", "y": {"s": (12.0, 10.0)}}, pred)  # padá o 10 % víc, než model čeká
        self.assertTrue(1.02 < u("2627", "s") < 1.10)
        self.assertEqual(u("2627", "c"), 1.0)   # bez dat se nic nemění
        self.assertEqual(u("2728", "s"), 1.0)   # nová sezóna začíná od nuly

    def test_zaznam_pro_agenty(self):
        z = zaznam(self.cisla().zapas("E0", "A", "D"), domaci="A")
        self.assertEqual(set(z["cekame"]), set(model.STATS))
        v = list(z["sance_nad"]["c"]["h"].values())
        self.assertEqual(v, sorted(v, reverse=True))


if __name__ == "__main__":
    unittest.main()
