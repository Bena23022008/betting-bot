import unittest

from bot import jistoty_web


def P(stat, strana, smer, linka, p=0.96):
    return {"div": "E0", "den": "2026-12-30", "domaci": "A", "hoste": "B", "stat": stat, "strana": strana,
            "smer": smer, "linka": linka, "p": p, "pasmo": "95–99 %"}


class TestJistotyWeb(unittest.TestCase):
    def test_stav(self):
        lv = {"min": "60", "c": [3, 1], "g": [0, 2]}
        self.assertEqual(jistoty_web.stav(P("c", "h", "nad", 1.5), lv)[0], "✅")
        self.assertEqual(jistoty_web.stav(P("c", "t", "pod", 3.5), lv)[0], "❌")
        self.assertEqual(jistoty_web.stav(P("c", "t", "pod", 8.5), lv)[0], "⏳")
        self.assertEqual(jistoty_web.stav(P("c", "t", "pod", 8.5), dict(lv, min="konec"))[0], "✅")
        self.assertEqual(jistoty_web.stav(P("s", "h", "nad", 6.5), lv)[0], "⏳")
        self.assertEqual(jistoty_web.stav(P("s", "h", "nad", 6.5), {})[0], "🕒")
        x = dict(P("c", "h", "nad", 1.5), vyslo=False, skutecne=1)
        self.assertEqual(jistoty_web.stav(x, lv)[0], "❌")

    def test_render(self):
        a = dict(P("c", "h", "nad", 1.5, p=0.85), kurz=1.25)
        b = P("g", "t", "pod", 6.5)
        h = jistoty_web.render("2026-12-30", [a, b], {"A|B": {"min": "45", "c": [2, 0], "g": [1, 0]}})
        self.assertIn("Jistoty živě", h)
        self.assertIn("1 ✅ z 1", h)
        self.assertIn("potřeba 80 %", h)
        self.assertNotIn("pod 6,5", h)

    def test_kurz_vyber(self):
        a = dict(P("y", "t", "pod", 5.5, p=0.85), kurz=1.22)
        b = dict(P("y", "t", "pod", 6.5, p=0.97), kurz=1.03)
        c = dict(P("c", "t", "nad", 8.5, p=0.70), kurz=1.50)
        d = dict(P("g", "t", "pod", 4.5, p=0.90), kurz=1.30)
        self.assertEqual(jistoty_web.kurz_vyber([a, b, c, d]), [d, a])
        self.assertIn("potřeba 82 %", jistoty_web.render_kurz([a], {}))

    def test_kurz(self):
        x = dict(P("c", "t", "pod", 15.5), kurz=1.03, p_kurz=0.97)
        self.assertIn("Betano 1,03 = 97 %", jistoty_web.kurz_html(x))
        self.assertIn("kurz –", jistoty_web.kurz_html(P("s", "h", "nad", 6.5)))


if __name__ == "__main__":
    unittest.main()


class TestMainVzdyStranka(unittest.TestCase):
    def test_bez_predpovedi_dnes(self):
        import json, os, tempfile
        with tempfile.TemporaryDirectory() as r:
            web = os.path.join(r, "site")
            jistoty_web.main(r, web, "2026-12-31")
            self.assertTrue(os.path.exists(os.path.join(web, "jistoty.html")))
            os.makedirs(os.path.join(r, "data", "predikce"))
            json.dump([], open(os.path.join(r, "data", "predikce", "2026-12-30.json"), "w"))
            self.assertEqual(jistoty_web.posledni_den(r, "2026-12-31"), "2026-12-30")
            jistoty_web.main(r, web, "2026-12-31")
            self.assertIn("2026-12-30", open(os.path.join(web, "jistoty.html"), encoding="utf-8").read())


class TestSKurzem(unittest.TestCase):
    def test(self):
        a = dict(P("y", "t", "pod", 5.5, p=0.85), kurz=1.22)
        b = dict(P("y", "t", "pod", 6.5, p=0.70), kurz=1.50)
        c = P("c", "t", "pod", 9.5, p=0.88)
        self.assertEqual(jistoty_web.s_kurzem([a, b, c]), [a])
        self.assertIn("Kurz 1,20+", jistoty_web.render("2026-12-30", [a, b, c], {}))
