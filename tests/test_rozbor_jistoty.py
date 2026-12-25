import unittest

from bot.rozbor_web import _jistoty


def m(name, comp, legs):
    return {"match": name, "competition": comp, "kickoff": "2026-12-26T16:00:00",
            "trhy": [{"sazka": s, "p": p, "betano": True} for s, p in legs]}


class Jistoty(unittest.TestCase):
    def test_jedna_noha_na_zapas(self):
        ms = [m("A – B", "Premier League", [("x", .95), ("y", .94)]), m("C – D", "Serie A", [("z", .9)]),
              m("E – F", "Pro League", [("w", .99)])]
        h = _jistoty(ms)
        self.assertIn("x", h)
        self.assertNotIn("<b>y</b>", h)
        self.assertNotIn("<b>w</b>", h)
        self.assertIn("2 nohy", h)

    def test_cekame(self):
        from bot.rozbor_web import _cekame
        h = _cekame({"match": "A – B", "cisla": {"c": {"h": 5.5, "a": 4.0, "t": 9.5}}})
        self.assertIn("5,5", h)
        self.assertEqual(_cekame({"match": "A – B"}), "")

    def test_malo(self):
        self.assertEqual(_jistoty([m("A – B", "Serie A", [("x", .95)])]), "")


if __name__ == "__main__":
    unittest.main()


class Sestavy(unittest.TestCase):
    def test_prednost_sestavy(self):
        from bot.rozbor_web import _cekame
        sest = {("everton", "sunderland"): {"cekame": {"c": {"h": 7.0, "a": 3.0, "t": 10.0}}}}
        h = _cekame({"match": "Everton – Sunderland", "cisla": {"c": {"h": 5.5, "a": 4.0, "t": 9.5}}}, sest)
        self.assertIn("7,0", h)
        self.assertIn("oficiální sestavou", h)


class Predikce(unittest.TestCase):
    def test_predikce_na_webu(self):
        from bot.rozbor_web import _predikce
        x = {"div": "E0", "den": "d", "domaci": "Everton", "hoste": "Sunderland", "stat": "c", "strana": "h",
             "smer": "nad", "linka": 4.5, "p": 0.78, "pasmo": "75–85 %", "skutecne": 6, "vyslo": True}
        h = _predikce({"match": "Everton – Sunderland"}, {("everton", "sunderland"): [x]})
        self.assertIn("víc než 4,5 rohy", h)
        self.assertIn("✅", h)
        self.assertIn("vyšlo 1/1", h)
        self.assertEqual(_predikce({"match": "A – B"}, {}), "")
