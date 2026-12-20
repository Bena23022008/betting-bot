"""Hodina 20. 12. 19:11: stejný zápas pod dvěma názvy se v tips.json sloučí do jednoho."""
import unittest

from bot import main


def r(match, home, away, tips, url=None, table=()):
    return {"match": match, "home": home, "away": away, "kickoff": "2026-12-20T20:45:00+01:00", "tips": tips,
            "bookmaker": {"url": url}, "table": list(table)}


class Merge(unittest.TestCase):
    def test_merges_and_keeps_unique_tips(self):
        t1 = {"tip": "Pod 4,5 žlutých karet", "strength": 0.84, "real": True, "market": "Karty", "price": 1.33}
        t2 = {"tip": "2+ střely: Nikola Krstović", "strength": 0.84, "real": False, "market": "Nikola Krstović", "price": 1.18}
        a = r("Atalanta BC – SSC Napoli", "Atalanta BC", "SSC Napoli", [t1, t2], url="https://x", table=[1, 2])
        b = r("Atalanta – Napoli", "Atalanta", "Napoli", [dict(t2)])
        c = r("Genoa – Udinese", "Genoa", "Udinese", [])
        c["kickoff"] = "2026-12-20T18:00:00+01:00"
        out = main.merge_duplicate_fixtures([b, a, c])
        self.assertEqual(len(out), 2)
        atal = [x for x in out if "Atalanta" in x["match"]][0]
        self.assertEqual(atal["match"], "Atalanta BC – SSC Napoli")
        self.assertEqual(sorted(t["tip"] for t in atal["tips"]), sorted([t1["tip"], t2["tip"]]))


if __name__ == "__main__":
    unittest.main()
