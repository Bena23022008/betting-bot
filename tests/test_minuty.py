import unittest

from bot import props


class Minuty(unittest.TestCase):
    def test_prisnejsi_jistoty(self):
        """Uživatel 21. 12.: jistota u hráče až od 12 startů, 70 % startů dohraje 75+ min, nedávno nestřídán brzy."""
        self.assertEqual(props.MIN_STARTS_SAFE, 12)
        self.assertGreater(props.SAFE_FULL_RATE, props.MIN_FULL_RATE)
        self.assertEqual(props.EARLY_SUB_MIN, 60)
        self.assertGreater(props.EARLY_SUB_PEN, 0)


if __name__ == "__main__":
    unittest.main()
