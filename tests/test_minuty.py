import unittest

from bot import props


class Minuty(unittest.TestCase):
    def test_prisnejsi_jistoty(self):
        """Uživatel 21. 12.: jistota u hráče až od 12 startů, 70 % startů dohraje 75+ min, nedávno nestřídán brzy."""
        self.assertEqual(props.MIN_STARTS_SAFE, 12)
        self.assertGreater(props.SAFE_FULL_RATE, props.MIN_FULL_RATE)

    def test_unava(self):
        team = {"conc": [("2026-12-18", 12, 4), ("2026-12-14", 10, 3), ("2026-12-22", 9, 2)]}
        self.assertEqual(props._rest_days(team, "2026-12-21"), 3)
        self.assertIsNone(props._rest_days({"conc": []}, "2026-12-21"))
        self.assertEqual(props.TIRED_DAYS, 3)


if __name__ == "__main__":
    unittest.main()
