import unittest

from bot import predikce


class Zapasy(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(predikce.parse_zapasy("E0:Hull:Leeds, P1:Benfica:Sp Lisbon,,X:Y"),
                         [("E0", "Hull", "Leeds"), ("P1", "Benfica", "Sp Lisbon")])

    def test_empty(self):
        self.assertEqual(predikce.parse_zapasy(""), [])


if __name__ == "__main__":
    unittest.main()
