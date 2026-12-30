import unittest

from bot import kurzy


class TestKurzy(unittest.TestCase):
    def test_bez_marze(self):
        p = kurzy.bez_marze(1.9, 1.9)
        self.assertAlmostEqual(p[0], 0.5)
        self.assertAlmostEqual(sum(kurzy.bez_marze(2.1, 3.4, 3.6)), 1.0)

    def test_fduk_sance(self):
        q = kurzy.fduk_sance({"AvgH": "2.0", "AvgD": "3.5", "AvgA": "4.0", "Avg>2.5": "1.8", "Avg<2.5": "2.0"})
        self.assertAlmostEqual(q["1"] + q["x"] + q["2"], 1.0)
        self.assertAlmostEqual(q["1x"], q["1"] + q["x"])
        self.assertGreater(q["g_nad_2.5"], 0.5)

    def test_klic(self):
        self.assertEqual(kurzy.klic({"stat": "c", "strana": "t", "smer": "pod", "linka": 10.5}), "c_pod_10.5")
        self.assertEqual(kurzy.klic({"stat": "vysledek", "strana": "t", "smer": "1x", "linka": 0}), "1x")
        self.assertEqual(kurzy.klic({"stat": "c", "strana": "h", "smer": "nad", "linka": 3.5}), "c_h_nad_3.5")
        self.assertIsNone(kurzy.klic({"stat": "s", "strana": "h", "smer": "nad", "linka": 9.5}))

    def test_srovnani_tymove_rohy(self):
        preds = [{"stat": "c", "strana": "h", "smer": "nad", "linka": 3.5, "p": 0.6, "p_kurz": 0.5, "vyslo": True},
                 {"stat": "s", "strana": "h", "smer": "nad", "linka": 9.5, "p": 0.6, "p_kurz": 0.5, "vyslo": True}]
        s = kurzy.srovnani_predikci(preds)
        self.assertIn("rohy (tým)", s)
        self.assertEqual(s["vše"]["n"], 1)

    def test_pripoj_nemeni_nase_p(self):
        preds = [{"domaci": "A", "hoste": "B", "stat": "g", "strana": "t", "smer": "nad", "linka": 2.5, "p": 0.6}]
        n = kurzy.pripoj(preds, {("A", "B"): {"g_nad_2.5": 0.52}})
        self.assertEqual(n, 1)
        self.assertEqual(preds[0]["p"], 0.6)
        self.assertEqual(preds[0]["p_kurz"], 0.52)

    def test_srovnej(self):
        s = kurzy.srovnej([(0.7, 0.5, 1), (0.7, 0.5, 0), (0.4, 0.5, 1)])
        self.assertEqual(s["n"], 3)
        self.assertEqual(s["my_vys"]["n"], 2)
        self.assertEqual(s["my_niz"]["n"], 1)
        self.assertIn("nejlepsi_vaha_nase", s)
        self.assertEqual(kurzy.srovnej([])["n"], 0)

    def test_srovnani_predikci_md(self):
        preds = [{"stat": "vysledek", "strana": "t", "smer": "1", "linka": 0, "p": 0.6, "p_kurz": 0.5, "vyslo": True}]
        s = kurzy.srovnani_predikci(preds)
        self.assertIn("výsledek", s)
        self.assertIn("výsledek", kurzy.md_srovnani(s))

    def test_odds_sance(self):
        prices = {("1x2", "fulltime", 0.0, "1"): 2.0, ("1x2", "fulltime", 0.0, "x"): 3.5, ("1x2", "fulltime", 0.0, "2"): 4.0,
                  ("totals-corners", "fulltime", 9.5, "over"): 1.85, ("totals-corners", "fulltime", 9.5, "under"): 1.95}
        s = kurzy.odds_sance(prices)
        self.assertIn("c_nad_9.5", s)
        self.assertAlmostEqual(s["c_nad_9.5"] + s["c_pod_9.5"], 1.0)
        self.assertAlmostEqual(s["1"] + s["x"] + s["2"], 1.0)


if __name__ == "__main__":
    unittest.main()
