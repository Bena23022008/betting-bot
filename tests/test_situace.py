import unittest

from bot import sheet


def prices(h, d, a):
    return {("1x2", "fulltime", 0.0, "1"): h, ("1x2", "fulltime", 0.0, "x"): d, ("1x2", "fulltime", 0.0, "2"): a,
            ("1x2", "p1", 0.0, "1"): 9.0}


class Situace(unittest.TestCase):
    def test_sila_favorita(self):
        self.assertGreater(sheet._fav_strength(prices(1.25, 6.0, 11.0)), 0.75)
        self.assertLess(sheet._fav_strength(prices(2.6, 3.1, 2.8)), 0.45)
        self.assertIsNone(sheet._fav_strength({}))
        self.assertIsNone(sheet._fav_strength({("1x2", "p1", 0.0, "x"): 2.0}))

    def test_posun_podle_situace(self):
        self.assertEqual(sheet._situ_delta("karty", "Pod 5,5 žlutých karet", 0.75), 0.07)
        self.assertEqual(sheet._situ_delta("karty", "Pod 5,5 žlutých karet", 0.40), -0.05)
        self.assertEqual(sheet._situ_delta("karty", "Nad 3,5 žlutých karet", 0.40), 0.07)
        self.assertEqual(sheet._situ_delta("rohy", "Nad 8,5 rohů", 0.70), 0.06)
        self.assertEqual(sheet._situ_delta("rohy", "Nad 8,5 rohů", 0.55), 0.0)
        self.assertEqual(sheet._situ_delta("karty", "Pod 5,5 žlutých karet", None), 0.0)


if __name__ == "__main__":
    unittest.main()
