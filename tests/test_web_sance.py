import unittest

from bot import tickets_web


class Sance(unittest.TestCase):
    def test_sance_v_hlavicce(self):
        legs = {"a": {"match": "A – B", "market": "team_cards", "p": 0.9, "odds": 1.5},
                "b": {"match": "C – D", "market": "team_cards", "p": 0.8, "odds": 1.5}}
        d = {"day": "2026-12-23", "legs": legs, "tickets": [{"id": 1, "name": "T", "stake": 100, "legs": ["a", "b"]}]}
        self.assertIn("šance celého tiketu ~72 %", tickets_web._day_html(d, "x"))


if __name__ == "__main__":
    unittest.main()
