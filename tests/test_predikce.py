import unittest

from bot import predikce


REC = {"div": "E0", "den": "2026-12-26", "domaci": "Everton", "hoste": "Sunderland",
       "sance_nad": {"c": {"h": {"3.5": 0.9, "4.5": 0.78, "5.5": 0.6, "6.5": 0.4, "7.5": 0.2}}}}


class Predikce(unittest.TestCase):
    def test_vyber_pasma(self):
        p = predikce.vyber(REC)
        nad = {x["pasmo"]: x["linka"] for x in p if x["smer"] == "nad"}
        self.assertEqual(nad["75–85 %"], 4.5)
        self.assertEqual(nad["85–95 %"], 3.5)
        pod = {x["pasmo"]: x["linka"] for x in p if x["smer"] == "pod"}
        self.assertEqual(pod["75–85 %"], 7.5)
        self.assertIn("Everton: víc než 4,5 rohy", [predikce.popis(x) for x in p])

    def test_vyhodnot_a_souhrn(self):
        p = predikce.vyber(REC)
        rows = {("E0", "Everton", "Sunderland"): {"HC": "5", "AC": "2"}}
        predikce.vyhodnot(p, rows)
        x = next(x for x in p if x["smer"] == "nad" and x["linka"] == 4.5)
        self.assertTrue(x["vyslo"])
        s = predikce.souhrn(p)
        self.assertIn("75–85 %", s["pasma"])
        self.assertIn("Kalibrace", predikce.md(p))

    def test_strely_mimo(self):
        self.assertEqual(predikce.skutecnost("off", "t", {"HS": "10", "HST": "4", "AS": "6", "AST": "2"}), 10)

    def test_den_nepřepisuje(self):
        import json, os, tempfile
        d = tempfile.mkdtemp()
        src = os.path.join(d, "c.json")
        json.dump([REC, dict(REC, den="2026-12-27", domaci="X")], open(src, "w"))
        predikce.main(["den", src, "2026-12-26", d])
        p = json.load(open(os.path.join(d, "2026-12-26.json")))
        self.assertTrue(p and all(x["den"] == "2026-12-26" for x in p))
        json.dump([], open(os.path.join(d, "2026-12-26.json"), "w"))
        predikce.main(["den", src, "2026-12-26", d])
        self.assertEqual(json.load(open(os.path.join(d, "2026-12-26.json"))), [])


if __name__ == "__main__":
    unittest.main()


class Vysledek(unittest.TestCase):
    def test_vysledek(self):
        rec = dict(REC, sance_nad={}, vysledek={"1": 0.6, "x": 0.25, "2": 0.15, "btts": 0.5})
        p = predikce.vyber(rec)
        k = {x["smer"]: x for x in p}
        self.assertIn("1x", k)
        self.assertNotIn("btts", k)
        self.assertEqual(predikce.popis(k["1x"]), "Everton neprohraje")
        predikce.vyhodnot(p, {("E0", "Everton", "Sunderland"): {"FTHG": "1", "FTAG": "1"}})
        self.assertTrue(k["1x"]["vyslo"])
        self.assertFalse(k["1"]["vyslo"])
        self.assertEqual(predikce.skut(k["1"]), "1:1")


class TestJistoty(unittest.TestCase):
    def test_jen_95_a_nejtezsi(self):
        from bot import predikce
        base = {"domaci": "A", "hoste": "B", "strana": "h", "smer": "nad"}
        xs = [base | {"stat": "c", "linka": 1.5, "p": 0.97, "pasmo": "95–99 %"},
              base | {"stat": "c", "linka": 2.5, "p": 0.951, "pasmo": "95–99 %"},
              base | {"stat": "s", "linka": 5.5, "p": 0.90, "pasmo": "85–95 %"}]
        j = predikce.jistoty(xs)
        self.assertEqual([(x["stat"], x["linka"]) for x in j], [("c", 2.5)])
        self.assertEqual(predikce._pasmo(0.96), "95–99 %")
        self.assertIn("Jistoty (95 %+)", predikce.md(xs))


class TestWebJistoty(unittest.TestCase):
    def test_tabulka(self):
        from bot import rozbor_web
        base = {"domaci": "Arsenal", "hoste": "Chelsea", "strana": "h", "smer": "nad"}
        xs = [base | {"stat": "c", "linka": 1.5, "p": 0.96, "pasmo": "95–99 %"},
              base | {"stat": "s", "linka": 9.5, "p": 0.8, "pasmo": "75–85 %"}]
        h = rozbor_web._predikce({"home": "Arsenal", "away": "Chelsea"}, {("arsenal", "chelsea"): xs})
        self.assertIn("Jistoty (95 %+)", h)
        self.assertIn("Předpovědi", h)


class TestKurz120(unittest.TestCase):
    def test_md(self):
        a = {"domaci": "A", "hoste": "B", "stat": "y", "strana": "t", "smer": "pod", "linka": 5.5, "p": 0.85,
             "kurz": 1.25, "vyslo": True, "skutecne": 4, "pasmo": "85"}
        b = dict(a, linka=6.5, p=0.97, kurz=1.03)
        from bot import predikce
        self.assertEqual(predikce.kurz_120([a, b]), [a])
        m = predikce.md([a, b])
        self.assertIn("Kurz 1,20+", m)
        self.assertIn("Vyšlo 1/1", m)
        self.assertIn("+25 Kč", m)


class TestBilanceKurz120(unittest.TestCase):
    def test(self):
        import json, os, tempfile
        a = {"domaci": "A", "hoste": "B", "stat": "y", "strana": "t", "smer": "pod", "linka": 5.5, "p": 0.85, "kurz": 1.25, "vyslo": True}
        b = dict(a, linka=4.5, vyslo=False)
        with tempfile.TemporaryDirectory() as d:
            json.dump([a, b], open(os.path.join(d, "2026-12-30.json"), "w"))
            self.assertEqual(predikce.bilance_kurz120(d), {"n": 2, "vyslo": 1, "zisk": -75})
