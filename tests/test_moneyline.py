import unittest

from bot import sheet


def pr(h, d, a):
    return {("1x2", "fulltime", 0.0, "1"): h, ("1x2", "fulltime", 0.0, "x"): d, ("1x2", "fulltime", 0.0, "2"): a}


def hist(tid, results):
    """results: seznam (góly týmu, góly soupeře), nejnovější první; tým vždy doma."""
    return [{"home_id": tid, "away_id": 99, "home_score": g, "away_score": c} for g, c in results]


class Moneyline(unittest.TestCase):
    def setUp(self):
        sheet._CTX.clear()
        sheet._CTX.update(book="Betano")

    def test_jasny_favorit_vyhra(self):
        h = hist(1, [(3, 0)] * 8 + [(1, 1)] * 2)
        a = hist(2, [(0, 2)] * 10)
        t = sheet.result_tips("Real", "Getafe", h, a, 1, 2, pr(1.12, 9.0, 21.0))
        self.assertEqual([x["tip"] for x in t], ["Výhra Real"])
        self.assertTrue(t[0]["real"])
        self.assertGreaterEqual(t[0]["p"], sheet.ML_MIN_P)

    def test_vyrovnany_nic(self):
        h = hist(1, [(1, 1)] * 10)
        a = hist(2, [(1, 1)] * 10)
        self.assertEqual(sheet.result_tips("A", "B", h, a, 1, 2, pr(2.4, 3.2, 3.0)), [])

    def test_neprohra_kdyz_vyhra_nestaci(self):
        h = hist(1, [(2, 1)] * 10)
        a = hist(2, [(0, 1)] * 10)
        t = sheet.result_tips("Bayern", "Mainz", h, a, 1, 2, pr(1.45, 4.5, 7.0))
        self.assertEqual([x["tip"] for x in t], ["Neprohra Bayern"])
        self.assertFalse(t[0]["real"])

    def test_jen_jeden_tip_kdyz_favorit_hoste(self):
        h = hist(1, [(1, 2)] * 10)
        a = hist(2, [(3, 0)] * 10)
        t = sheet.result_tips("Rio Ave", "Benfica", h, a, 1, 2, pr(11.0, 6.5, 1.18))
        self.assertEqual([x["tip"] for x in t], ["Výhra Benfica"])

    def test_bez_kurzu(self):
        self.assertEqual(sheet.result_tips("A", "B", [], [], 1, 2, {}), [])


if __name__ == "__main__":
    unittest.main()
