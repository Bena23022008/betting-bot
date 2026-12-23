import unittest

from bot.rozbor_web import _fer, _navrh


class FerovyKurz(unittest.TestCase):
    def test_pod_5(self):
        t = _fer(0.5)
        self.assertIn("2.00", t)
        self.assertIn("spojit", t)

    def test_nad_5(self):
        self.assertIn("sám stačí", _fer(0.15))

    def test_prazdne(self):
        self.assertEqual(_fer(None), "")
        self.assertEqual(_fer(0), "")

    def test_v_navrhu(self):
        h = _navrh({"legs": ["a", "b", "c"], "joint": 0.6, "soucin": 0.55, "n": 40})
        self.assertIn("Férový kurz ~1.67", h)


if __name__ == "__main__":
    unittest.main()
