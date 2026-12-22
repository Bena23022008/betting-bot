import unittest

from bot.settle import _live_final


class TymoveZive(unittest.TestCase):
    def data(self):
        return {"live_matches": {"A – B": {"minute": "konec", "score": "3:2",
                                           "corners": [10, 5], "cards": [1, 3]}}}

    def test_domaci_rohy(self):
        leg = {"match": "A – B", "home": "A", "team": "A", "market": "team_corners"}
        self.assertEqual(_live_final(self.data(), leg), 10)

    def test_hoste_karty(self):
        leg = {"match": "A – B", "home": "A", "team": "B", "market": "team_cards"}
        self.assertEqual(_live_final(self.data(), leg), 3)

    def test_celkem_beze_zmeny(self):
        leg = {"match": "A – B", "home": "A", "market": "total_corners"}
        self.assertEqual(_live_final(self.data(), leg), 15)


if __name__ == "__main__":
    unittest.main()
