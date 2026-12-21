import unittest

from bot import sheet


class LigaFauly(unittest.TestCase):
    def run_league(self, league):
        sheet._CTX.clear()
        sheet._CTX.update(hh=[], ah=[], hid=1, aid=2, fav=None, adj={}, cat={}, league=league)
        sheet._totals([], [], 1, 2, lambda m: None, [23.5], None, "faulů", kind="fauly")
        return sheet._CTX["adj"]

    def test_bundesliga_mene_faulu(self):
        a = self.run_league("Bundesliga")
        self.assertLess(a["Nad 23,5 faulů"], 0)
        self.assertGreater(a["Pod 23,5 faulů"], 0)

    def test_super_lig_vic_faulu(self):
        a = self.run_league("Süper Lig")
        self.assertGreater(a["Nad 23,5 faulů"], 0)

    def test_jina_liga_beze_zmeny(self):
        a = self.run_league("Serie A")
        self.assertEqual(a["Nad 23,5 faulů"], 0.0)


if __name__ == "__main__":
    unittest.main()
