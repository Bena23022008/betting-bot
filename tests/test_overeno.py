"""Uživatel 20. 12.: tipy až po sestavách → po potvrzené sestavě má každá noha zápasu značku „ověřeno“."""
import os
import shutil
import tempfile
import unittest
from unittest import mock

from bot import lineupcheck, tickets, tickets_web


class Overeno(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-20"))
        ko = "2026-12-20T16:30:00Z"
        legs = {"L1": {"match": "Arsenal – Manchester United", "kickoff": ko, "market": "total_cards", "line": 4.5, "side": "under"},
                "L2": {"match": "Arsenal – Manchester United", "kickoff": ko, "market": "player_sot", "player": "Kai Havertz",
                       "line": 0.5, "side": "over"},
                "L3": {"match": "Atalanta – Napoli", "kickoff": "2026-12-20T19:45:00Z", "market": "total_cards", "line": 4.5, "side": "under"}}
        self.path = os.path.join(self.tmp, "data", "2026-12-20", "tikety.json")
        tickets.save(self.path, {"day": "2026-12-20", "legs": legs,
                                 "tickets": [{"id": "T1", "name": "Jistotka", "legs": ["L1", "L2", "L3"], "stake": 100}]})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_marks_confirmed_match(self):
        lus = {"Arsenal – Manchester United": {"confirmed": True, "starters": ["Kai Havertz", "Bukayo Saka"]}}
        with mock.patch.dict(os.environ, {"PITCHAPI_KEY": "x"}), mock.patch.object(lineupcheck, "_upcoming_lineups", lambda api, legs: lus):
            lineupcheck.check(self.tmp, "2026-12-20", send=False)
        legs = tickets.load(self.path)["legs"]
        self.assertTrue(legs["L1"].get("overeno"))
        self.assertTrue(legs["L2"].get("overeno"))
        self.assertFalse(legs["L3"].get("overeno"))
        h = tickets_web.render(self.tmp, "2026-12-20")
        self.assertIn("ověřeno po sestavě", h)
        self.assertIn("čeká na sestavu", h)
        self.assertIn("sestavy 2/3 – zatím nesázet", h)


if __name__ == "__main__":
    unittest.main()
