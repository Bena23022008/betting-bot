import unittest
from unittest import mock
from datetime import datetime, timezone

from bot import hraci, sestavy

XI = [f"{t}{i}" for t in "ab" for i in range(11)]


def tm(a=16.0, b=14.0):
    """a = drahý tým, b = levný; první hráč brankář, čtyři obránci, zbytek útok."""
    return {p: ["GDDDDAAAAAA"[int(p[1:])], a if p[0] == "a" else b, 3000, 25.0, 5] for p in XI}


def radky(t, n=11):
    return [[f"{t}{i}", 90, 0, 0, 0, 1] for i in range(n)]


class TestHraci(unittest.TestCase):
    def h(self, rounds=4):
        h = hraci.Hraci()
        h.season("2026-07-06", tm())
        for d in range(rounds):
            for t in "ab":
                h.update(f"2026-08-{d + 1:02d}", hraci.team_key("E0", t.upper()), radky(t), "E0")
        return h

    def g(self):
        return {"div": "E0", "h": "A", "a": "B", "day": "2026-09-01"}

    def test_drazsi_tym_a_chybejici_opory(self):
        h = self.h(8)
        a, b = h.features(self.g())
        self.assertGreater(a[0], b[0])
        self.assertEqual(a[6:], [0.0] * 6)  # bez známé sestavy se nic nemění
        for i in range(5, 11):
            h.players[f"n{i}"] = ["A", 12.0, 0, 0.0, 0]
        slaba = [f"a{i}" for i in range(5)] + [f"n{i}" for i in range(5, 11)]
        a, b = h.features(self.g(), (slaba, [f"b{i}" for i in range(11)]))
        self.assertLess(a[6], 0)
        self.assertLess(a[9], 0)  # méně gólů v nohách
        self.assertAlmostEqual(b[6], 0, places=6)

    def test_malo_zapasu_nebo_nezname_jmena(self):
        self.assertIsNone(self.h(2).features(self.g()))
        self.assertIsNone(self.h().xi(["x"] * 11, "2026-09-01"))

    def test_parovani_hracu(self):
        t = {"1": ["Dominik Szoboszlai", "31"], "2": ["Mohamed Salah", "31"], "3": ["Martin Ødegaard", "11"], "4": ["Mohamed Salah", "99"]}
        t = {k: v + ["M", 15.0, 0, 0, 0] for k, v in t.items()}
        data = {"hraci": {"p1": "Dominik Szoboszlai", "p2": "Mohamed Salah", "p3": "Martin Odegaard", "p4": "D. Szoboszlai", "p5": "Úplně Neznámý"},
                "zapasy": [["2026-08-01", "L", "R", [["p1"], ["p2"], ["p4"], ["p5"]], [["p3"]]]], "dalsi": []}
        self.assertEqual(hraci.match_players(data, t), {"p1": "1", "p2": "2", "p3": "3", "p4": "1"})

    def test_parovani_tymu(self):
        games = [{"div": "E0", "day": f"2026-08-0{d}", "h": h, "a": a} for d, h, a in ((1, "Man City", "Hull"), (1, "Leeds", "Everton"), (2, "Hull", "Leeds"), (3, "Everton", "Man City"))]
        names = {"c": "Manchester City", "h": "Hull City", "l": "Leeds United", "e": "Everton"}
        ms = [["2026-08-01", "c", "h"], ["2026-08-01", "l", "e"], ["2026-08-02", "h", "l"], ["2026-08-03", "e", "c"]]
        self.assertEqual({k: v[1] for k, v in hraci.teams_by_days(games, ms, names).items()}, {"c": "Man City", "h": "Hull", "l": "Leeds", "e": "Everton"})

    def test_hotovy_stav(self):
        s = hraci.nacti_stav()
        self.assertGreater(len(s["hraci"]), 10000)
        self.assertTrue(all(len(p) == 7 and p[2] in "GDMA" for p in s["hraci"].values()))


class TestSestavy(unittest.TestCase):
    def test_kdy_se_ptat(self):
        now = datetime(2026, 12, 26, 14, 0, tzinfo=timezone.utc)
        z = lambda t, ok: [t, "a", "b", [], [], ok]
        self.assertEqual(sestavy.brzy_zacina([z("2026-12-26T15:00:00Z", 0), z("2026-12-26T15:00:00Z", 1), z("2026-12-26T17:30:00Z", 0), z("2026-12-26T12:30:00Z", 0)], now), 1)

    def test_za_jak_dlouho_se_ptat(self):
        now = datetime(2026, 12, 26, 14, 0, tzinfo=timezone.utc)
        z = lambda t, ok: [t, "a", "b", [], [], ok]
        self.assertEqual(sestavy.dalsi_kontrola([z("2026-12-26T15:00:00Z", 0), z("2026-12-26T17:30:00Z", 0)], now), 180)
        self.assertEqual(sestavy.dalsi_kontrola([z("2026-12-26T15:00:00Z", 1), z("2026-12-26T17:30:00Z", 0)], now), 130 * 60)
        self.assertIsNone(sestavy.dalsi_kontrola([z("2026-12-26T15:00:00Z", 1), z("2026-12-28T17:30:00Z", 0)], now))

    def test_vypadek_zdroje_nesmaze_seznam(self):
        data = {"dalsi": [["2026-12-28T20:45:00Z", "a", "b", [], [], 0]], "hraci": {}, "tymy": {}}
        with mock.patch.object(sestavy.pitch, "upcoming", side_effect=RuntimeError("502")), mock.patch.object(sestavy.time, "sleep"), \
                mock.patch.object(sestavy, "brzy_zacina", return_value=1), mock.patch.object(sestavy, "uloz") as uloz:
            self.assertRaises(RuntimeError, sestavy.brzy, "k", data)
        self.assertEqual(len(data["dalsi"]), 1)
        uloz.assert_not_called()

    def test_zapsana_cisla_se_nemeni(self):
        a, b = {"div": "E0", "domaci": "A", "hoste": "B", "x": 1}, {"div": "E0", "domaci": "C", "hoste": "D"}
        self.assertEqual(sestavy.slouc([a], [{**a, "x": 2}, b]), [a, b])


if __name__ == "__main__":
    unittest.main()
