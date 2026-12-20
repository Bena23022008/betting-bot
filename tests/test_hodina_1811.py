"""Hodina 20. 12. 18:11: málo startů → šance hráče nesmí být vyšší než skutečný hit rate + 5 pp."""
import unittest

from bot import props


class SmallSample(unittest.TestCase):
    def test_van_hooijdonk_capped(self):
        self.assertLess(props.small_sample_cap(0.80, 6, 8), 0.80)   # 6/8 → 0,75

    def test_strong_record_untouched(self):
        self.assertEqual(props.small_sample_cap(0.84, 10, 11), 0.84)  # Krstović 10/11

    def test_many_starts_untouched(self):
        self.assertEqual(props.small_sample_cap(0.85, 15, 22), 0.85)


if __name__ == "__main__":
    unittest.main()
