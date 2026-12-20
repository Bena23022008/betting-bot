import unittest

from bot import settle
from tests.test_hodina_2111 import FakeApi
from bot import pitch


class Cards(unittest.TestCase):
    def test_two_yellows_without_red_count_once(self):
        self.assertEqual(settle._cards({"yc": 2, "rc": 0}), 1)
        self.assertEqual(settle._cards({"yc": 1, "rc": 0}), 1)
        self.assertEqual(settle._cards({"yc": 2, "rc": 1}), 4)
        self.assertEqual(settle._cards({}), 0)

    def test_duplicate_with_other_type_name(self):
        ev = {"data": [{"type": "card", "card": "yellow", "player_id": "p1", "minute": 30},
                       {"type": "yellow_card", "player_id": "p1", "minute": 30}]}
        out = pitch._fetch_match(FakeApi(ev), {"id": "m1", "date": "2026-12-20", "teams": {"t1": "X"}})
        self.assertEqual(out["players"]["p1"]["yc"], 1)


if __name__ == "__main__":
    unittest.main()
