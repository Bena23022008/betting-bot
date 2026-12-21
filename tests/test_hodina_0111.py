import unittest

from bot import settle


class LiveFinal(unittest.TestCase):
    def test_live_final_cards(self):
        data = {"live_matches": {"A – B": {"minute": "konec", "cards": [2, 2], "corners": [6, 8]}}}
        self.assertEqual(settle._live_final(data, {"match": "A – B", "market": "total_cards"}), 4)
        self.assertEqual(settle._live_final(data, {"match": "A – B", "market": "total_corners"}), 14)
        self.assertIsNone(settle._live_final(data, {"match": "A – B", "market": "player_shots"}))

    def test_not_finished(self):
        data = {"live_matches": {"A – B": {"minute": "80'", "cards": [2, 2]}}}
        self.assertIsNone(settle._live_final(data, {"match": "A – B", "market": "total_cards"}))


if __name__ == "__main__":
    unittest.main()
