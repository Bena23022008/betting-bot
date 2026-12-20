import unittest

from bot import sheet


class H2HUnder(unittest.TestCase):
    def test_under_dropped_when_h2h_above_line(self):
        c = sheet._totals([], [], 1, 2, lambda m: None, [4.5, 7.5], None, "karet", h2h=(7.2, 5))
        names = [x[0] for x in c]
        self.assertNotIn("Pod 4,5 karet", names)
        self.assertIn("Pod 7,5 karet", names)
        self.assertIn("Nad 4,5 karet", names)

    def test_small_h2h_sample_ignored(self):
        c = sheet._totals([], [], 1, 2, lambda m: None, [4.5], None, "karet", h2h=(7.2, 2))
        self.assertIn("Pod 4,5 karet", [x[0] for x in c])


if __name__ == "__main__":
    unittest.main()
