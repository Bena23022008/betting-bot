import os
import tempfile
import unittest
from datetime import datetime, timezone

from bot import nhl_model as M
from bot import nhl_predikce as P
from bot import u20_model as U


def hrac(pid, tym, doma, gid, date, **k):
    return dict(dict(pid=pid, name="Hráč " + pid, pos="C", team=tym, opp="MTL" if tym == "FLA" else "FLA", home=doma, gid=gid, date=date,
                     toi=18.0, sog=3, g=0, pts=1, pen=0, xg=0.2), **k)


def data(n=12):
    return {p: [hrac(p, t, t == "FLA", str(i), f"202611{i + 1:02d}", g=(1 if t == "FLA" else 0)) for i in range(n)]
            for t in ("FLA", "MTL") for p in (t + "1", t + "2")}


class Model(unittest.TestCase):
    def test_rozdeleni(self):
        self.assertAlmostEqual(M.nb_nad(2.0, 0.5, None), 1 - 2.718281828 ** -2, places=6)
        self.assertAlmostEqual(M.nb_nad(3.0, 2.5, 1e9), M.nb_nad(3.0, 2.5, None), places=6)
        self.assertGreater(M.nb_nad(28, 35.5, 20), M.nb_nad(28, 35.5, None))   # větší rozptyl = tlustší konec
        self.assertAlmostEqual(M.vyhra(3, 3), 0.5, places=3)

    def test_skore_s_prodlouzenim(self):
        z, k = M.skore(3.4, 3.0, 0.5, 0.65, 0.1)
        for m in (z, k):
            self.assertAlmostEqual(sum(map(sum, m)), 1, places=6)
        self.assertAlmostEqual(sum(i * sum(r) for i, r in enumerate(k)), 3.4, delta=0.02)   # čekané góly sedí i s prodloužením
        self.assertLess(sum(k[i][i] for i in range(M.NG)), sum(z[i][i] for i in range(M.NG)))
        cely, zaklad = M.goly_nad(3.4, 3.0, "t", 4.5, (0.0, 0.5, 0.0))
        self.assertGreater(cely, zaklad)   # z 2:2 je v prodloužení 5 gólů
        cely, zaklad = M.goly_nad(3.4, 3.0, "t", 5.5, (0.0, 0.5, 0.0))
        self.assertAlmostEqual(cely, zaklad, places=6)   # remíza nemá 5 gólů

    def test_brankar(self):
        b = {str(i): {"FLA": ("dobry", "Dobrý Jan", 3.0, 1.0), "MTL": ("m", "M", 3.0, 3.0)} for i in range(11)}
        b["11"] = {"FLA": ("spatny", "Špatný Petr", 3.0, 7.0), "MTL": ("m", "M", 3.0, 3.0)}
        mod = M.natrenuj([2026], lambda s: (data(), None), brankari=lambda s: b)
        d = M.den("2026-11-20")
        g = [mod.tymy("FLA", "MTL", d, x)["g"] for x in (None, {"FLA": "dobry"}, {"FLA": "spatny"})]
        self.assertLess(g[1][1], g[2][1])
        self.assertEqual(g[0][0], g[1][0])
        self.assertEqual(mod.br.jmena[M.jmeno("SPATNY petr")], "spatny")
        self.assertLess(mod.vlivy("MTL", "FLA", False, d, {"FLA": "dobry"})["gol"], mod.vlivy("MTL", "FLA", False, d, {"FLA": "spatny"})["gol"])

    def test_silnejsi_tym(self):
        mod = M.natrenuj([2026], lambda s: (data(), None))
        g = mod.tymy("FLA", "MTL", M.den("2026-11-20"))["g"]
        self.assertGreater(g[0], g[1])
        self.assertEqual(sorted(mod.sestava("FLA")), ["FLA1", "FLA2"])

    def test_predpoved_nevidi_zapas(self):
        mod = M.Model()
        z = M.zapasy_z_hracu(data(2))
        pred = mod.tymy("FLA", "MTL", M.den(z[0]["date"]))
        self.assertAlmostEqual(pred["sog"][0] / pred["sog"][1], mod.t["sog"].p["home"] ** 2, places=6)


class Predpovedi(unittest.TestCase):
    def setUp(self):
        self.mod = M.natrenuj([2026], lambda s: (data(), None))
        self.preds = P.predpovedi(self.mod, "FLA", "MTL", "2026-11-21T00:00+00:00")

    def test_americky_den_a_pasma(self):
        self.assertEqual({x["den"] for x in self.preds}, {"2026-11-20"})
        self.assertTrue(all(0.55 <= x["p"] < 0.99 for x in self.preds))

    def test_vyhodnoceni(self):
        lide = [hrac("FLA1", "FLA", True, "9", "20261120", sog=5, g=2, pts=2), hrac("MTL1", "MTL", False, "9", "20261120", sog=0, g=1, pts=1)]
        z = M.zapasy_z_hracu({g["pid"]: [g] for g in lide})[0]
        P.vyhodnot_nhl(self.preds, {("2026-11-20", "FLA", "MTL"): z})
        for x in self.preds:
            if x["stat"].startswith("h_") and x["pid"].endswith("2"):
                self.assertEqual(x["nejde"], "nehrál")
                self.assertNotIn("vyslo", x)
            elif x["stat"] == "sog" and x["strana"] == "t":
                self.assertEqual(x["skutecne"], 5)
                self.assertEqual(x["vyslo"], x["smer"] == "pod")
            elif x["stat"] == "vysledek":
                self.assertEqual(x["vyslo"], x["smer"] == "1")

    def test_kurz_nemeni_sanci_a_sedi_linka(self):
        x = next(x for x in self.preds if x["stat"] == "pen" and x["strana"] == "h" and x["p"] >= 0.8)
        pred = x["p"]
        muj, dr = ("nad", "pod") if x["smer"] == "nad" else ("pod", "nad")
        k = {"zapas": "Florida Panthers|Montreal Canadiens", "trh": "pen", "strana": "h", "linka": x["linka"], muj: 1.25, dr: 3.6}
        P.pripoj_kurzy(self.preds, {"kurzy": [k]})
        self.assertEqual((x["p"], x["kurz"]), (pred, 1.25))
        self.assertEqual(P.kurz_120(self.preds), [x])
        self.assertTrue(all("kurz" not in y for y in self.preds if y["linka"] != x["linka"]))

    def test_goly_s_kurzem_jen_zakladni_doba(self):
        z = {"stat": "g", "strana": "t", "smer": "nad", "linka": 5.5, "p": .85, "p_zakl": .83, "kurz_prodl": False, "den": "d", "h": "A", "a": "B", "kurz": 1.3}
        x = dict(z, skore=[3, 3], skutecne=6, vyslo=True)
        self.assertTrue(P.oznac_kurzy([x], {})[0]["kurz_vyslo"])
        x = dict(z, skore=[4, 2], skutecne=6, vyslo=True)
        self.assertTrue(P.oznac_kurzy([x], {})[0]["kurz_vyslo"])
        x = dict(z, linka=6.5, skore=[4, 3], skutecne=7, vyslo=True)
        self.assertNotIn("kurz_vyslo", P.oznac_kurzy([x], {})[0])
        self.assertFalse(P.oznac_kurzy([x], {"d|A|B": True})[0]["kurz_vyslo"])
        self.assertNotIn("overit", x)

    def test_betano_a_linka_navic(self):
        k = P.betano_goly(["Vítěz A 1.78 B 1.93", "Počet gólů Více než Méně než 5.5 1.85 1.95 6.5 2.25 1.60 ZOBRAZIT MÉNĚ",
                           "Počet gólů (zákl. hrací doba) Více než 5.5 1.9 Méně než 5.5 1.9", "B Počet gólů Více než Méně než 1.5 1.23 3.70"], "A", "B")
        self.assertEqual(len(k), 4)
        self.assertIn({"trh": "g", "strana": "a", "linka": 1.5, "nad": 1.23, "pod": 3.7, "prodl": True}, k)
        x = {"div": "U20", "den": "d", "domaci": "A", "hoste": "B", "stat": "g", "strana": "h", "smer": "nad", "linka": 2.5, "p": 0.66,
             "pasmo": "65–75 %", "cekame": 3.4}
        preds = [x]
        P.pripoj_kurzy(preds, {"kurzy": [{"zapas": "A|B", "trh": "g", "strana": "h", "linka": 5.5, "nad": 5.9, "pod": 1.21, "prodl": True}]})
        self.assertEqual([(y["smer"], y["linka"], y["kurz"]) for y in preds[1:]], [("pod", 5.5, 1.21)])
        self.assertTrue(preds[1]["navic"])
        self.assertEqual(sum(n for n, _, _ in P.souhrn([dict(y, vyslo=True) for y in preds])["pasma"].values()), 1)

    def test_prepocet_jen_do_zacatku(self):
        nove = [dict(x, p=0.6) for x in self.preds]
        self.assertEqual(P.pridej(self.preds, nove, datetime(2026, 11, 20, tzinfo=timezone.utc)), nove)
        self.assertEqual(P.pridej(self.preds, nove, datetime(2026, 11, 22, tzinfo=timezone.utc)), self.preds)
        self.assertEqual(P.pridej([], self.preds, datetime(2026, 11, 22, tzinfo=timezone.utc)), [])

    def test_web_a_md(self):
        self.assertNotIn("Florida Panthers", P.web_jistoty({"2026-11-20": self.preds}))   # bez kurzu není jistota
        x = next(x for x in self.preds if x["stat"] == "pen" and x["smer"] == "pod" and x["p"] >= 0.8)
        x["kurz"] = 1.25
        h = P.web_jistoty({"2026-11-20": self.preds})
        self.assertEqual((h.count("<li>"), h.count("1,25")), (1, 1))
        self.assertIn("🕒", h)
        x.update(vyslo=True, kurz_vyslo=True, skutecne=2)
        self.assertIn("1 ✅ z 1", P.web_jistoty({"2026-11-20": self.preds}))
        self.assertIn("Čekáme", P.md(self.preds))
        self.assertIn("žádný hokejový tip", P.web_jistoty({}))


class U20(unittest.TestCase):
    def test_data_a_predpoved(self):
        v = U.zapasy()
        self.assertGreater(len(v), 250)
        with tempfile.TemporaryDirectory() as d:
            U.den("2027-01-02", d, "CAN:SVK@2099-01-03T01:30Z")
            import json
            p = json.load(open(os.path.join(d, "2027-01-02.json")))
        g = P.cekane(p)["g"]
        self.assertGreater(g["h"], g["a"] + 1)
        self.assertFalse([x for x in p if x["stat"] == "sog" and x["strana"] == "t"])
        P.vyhodnot_u20(p, [{"den": "2027-01-02", "h": "CAN", "a": "SVK", "g": [3, 3], "sog": [40, 20], "sn": "2"}])
        self.assertTrue(all("vyslo" in x for x in p))
        self.assertFalse(next(x for x in p if x["stat"] == "vysledek" and x["smer"] == "1")["vyslo"])

    def test_nejde_dvakrat(self):
        n = len(U.zapasy())
        self.assertEqual(len(U.zapasy([{"den": "2026-12-26", "h": "CAN", "a": "SUI", "g": [7, 3], "sog": [39, 23]}])), n)


if __name__ == "__main__":
    unittest.main()
