import unittest
from datetime import datetime

from bot import clock


class Dohnat(unittest.TestCase):
    def test_after_midnight_yesterday(self):
        self.assertEqual(clock.catch_up(datetime(2026, 12, 22, 0, 13, tzinfo=clock.PRAHA)), [("2026-12-21", "včerejšek")])

    def test_late_evening_today(self):
        self.assertEqual(clock.catch_up(datetime(2026, 12, 21, 23, 0, tzinfo=clock.PRAHA)), [("2026-12-21", "po 22:15")])

    def test_afternoon_nothing(self):
        self.assertEqual(clock.catch_up(datetime(2026, 12, 21, 15, 0, tzinfo=clock.PRAHA)), [])


if __name__ == "__main__":
    unittest.main()
