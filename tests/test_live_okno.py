import os
import unittest

from bot import live


class Okno(unittest.TestCase):
    def setUp(self):
        self.legs = {"a": {"match": "A – B", "kickoff": "2026-12-22T20:45:00Z"}}

    def tearDown(self):
        os.environ.pop("LIVE_NOW", None)

    def test_po_127_min_jeste_sleduje(self):
        os.environ["LIVE_NOW"] = "2026-12-22T22:52:00+00:00"
        self.assertIn("A – B", live._running(self.legs))

    def test_nedohrany_do_180(self):
        os.environ["LIVE_NOW"] = "2026-12-22T23:30:00+00:00"
        self.assertNotIn("A – B", live._running(self.legs))
        self.assertIn("A – B", live._running(self.legs, {"A – B": {"minute": "90+2'"}}))
        self.assertNotIn("A – B", live._running(self.legs, {"A – B": {"minute": "konec"}}))


if __name__ == "__main__":
    unittest.main()
