import unittest

from bot.tips_merge import merge


class TestTipsMerge(unittest.TestCase):
    def test_keeps_started_matches(self):
        old = {"day": "2026-12-27", "matches": [
            {"home": "Genk", "away": "Lommel", "kickoff": "2026-12-27T16:00:00+01:00"},
            {"home": "Gent", "away": "Antwerp", "kickoff": "2026-12-27T18:30:00+01:00", "tips": ["stary"]}]}
        new = {"day": "2026-12-27", "matches": [
            {"home": "Gent", "away": "Antwerp", "kickoff": "2026-12-27T18:30:00+01:00", "tips": ["novy"]}]}
        out, n = merge(new, old)
        self.assertEqual(n, 1)
        self.assertEqual([m["home"] for m in out["matches"]], ["Genk", "Gent"])
        self.assertEqual(out["matches"][1]["tips"], ["novy"])

    def test_other_day_or_missing(self):
        new = {"day": "2026-12-28", "matches": []}
        self.assertEqual(merge(new, {"day": "2026-12-27", "matches": [{"home": "a"}]})[1], 0)
        self.assertEqual(merge(new, None)[1], 0)


if __name__ == "__main__":
    unittest.main()
