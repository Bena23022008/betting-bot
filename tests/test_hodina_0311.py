import unittest

from bot import kontrola, selfcalib, sheet

KO = "2026-12-21T19:00:00Z"


class Kontrola0311(unittest.TestCase):
    def test_hrac_pod_12_zapasu(self):
        leg = {"match": "X – Y", "market": "player_sot", "side": "over", "line": 0.5, "kickoff": KO,
               "player": "Hráč", "odds": 1.3, "p": 0.85, "why": "9/10 zápasů"}
        d = {"legs": {"L1": leg}, "tickets": [{"name": "Jistotka", "legs": ["L1"]}]}
        _, w = kontrola.check(d)
        self.assertTrue(any("až od 12" in x for x in w), w)
        leg["why"] = "13/14 zápasů"
        _, w = kontrola.check(d)
        self.assertFalse(any("až od 12" in x for x in w), w)

    def test_delka_tiketu(self):
        legs = {f"L{i}": {"match": f"T{i} – S{i}", "market": "total_corners", "side": "over", "line": 8.5,
                          "kickoff": KO} for i in range(6)}
        d = {"legs": legs, "tickets": [{"name": "Jistotka", "legs": ["L0", "L1", "L2", "L3"]},
                                       {"name": "Střední", "legs": ["L4", "L5"]}]}
        _, w = kontrola.check(d)
        self.assertTrue(any("Jistotka" in x and "max. 3" in x for x in w), w)
        self.assertFalse(any("Střední" in x and "max." in x for x in w), w)


class SamouceniTymy(unittest.TestCase):
    def test_kategorie_a_oprava(self):
        sheet._CTX.clear()
        sheet._CTX.update(hh=[], ah=[], hid=1, aid=2, fav=None, adj={}, cat={})
        cands = sheet._totals([], [], 1, 2, lambda m: None, [4.5], None, "žlutých karet", kind="karty")
        self.assertEqual(sheet._CTX["cat"]["Pod 4,5 žlutých karet"], "karty celkem méně")
        self.assertEqual(sheet._CTX["cat"]["Nad 4,5 žlutých karet"], "karty celkem více")
        old = selfcalib._CACHE.get("t")
        selfcalib._CACHE["t"] = {"karty celkem méně": {"factor": 0.9}}
        try:
            self.assertAlmostEqual(selfcalib.adjust(0.8, "karty celkem méně"), 0.72)
        finally:
            if old is None:
                selfcalib._CACHE.pop("t", None)
            else:
                selfcalib._CACHE["t"] = old
        self.assertEqual(len(cands), 2)


if __name__ == "__main__":
    unittest.main()
