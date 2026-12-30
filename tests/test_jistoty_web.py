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
        h = jistoty_web.render("2026-12-30", [P("c", "h", "nad", 1.5), P("g", "t", "pod", 6.5)], {"A|B": {"min": "45", "c": [2, 0], "g": [1, 0]}})
        self.assertIn("Jistoty živě", h)
        self.assertIn("✅ 1", h)
        self.assertIn("kurz –", h)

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
