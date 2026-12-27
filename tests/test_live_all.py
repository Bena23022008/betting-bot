"""bot.live_all: živě i zápasy s tipy mimo tikety (uživatel 20. 12.)."""
import copy
import os
import shutil
import tempfile
import unittest
from unittest import mock

from bot import live_all, tickets, tickets_web
from tests.test_live import D
from tests.test_live_run import FakeApi


class ParseTip(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(live_all.parse_tip("Pod 6,5 žlutých karet"), {"market": "total_cards", "line": 6.5, "side": "under"})
        self.assertEqual(live_all.parse_tip("Nad 8,5 rohů")["market"], "total_corners")
        self.assertEqual(live_all.parse_tip("Nad 3,5 rohů Como")["team"], "Como")
        self.assertEqual(live_all.parse_tip("1+ střela na branku: Igor Thiago"),
                         {"market": "player_sot", "line": 0.5, "side": "over", "player": "Igor Thiago"})
        self.assertEqual(live_all.parse_tip("3+ střely: Scott McTominay")["line"], 2.5)
        self.assertIsNone(live_all.parse_tip("Výhra domácích"))


class LiveAll(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-19"))
        ko = "2026-12-19T12:30:00+00:00"
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "tips.json"), {"matches": [
            {"match": "Brentford – Newcastle", "home": "Brentford", "away": "Newcastle United", "kickoff": ko,
             "tips": [{"tip": "Pod 8,5 rohů", "odds_txt": "1,40", "strength": 0.8},
                      {"tip": "1+ střela na branku: Igor Thiago", "odds_txt": "1,30", "strength": 0.85}]},
            {"match": "Brentford – Newcastle United", "home": "Brentford", "away": "Newcastle United", "kickoff": ko,
             "tips": [{"tip": "Pod 8,5 rohů", "odds_txt": "1,40", "strength": 0.8}]},
            {"match": "Later – Match", "kickoff": "2026-12-19T19:00:00+00:00", "tips": [{"tip": "Nad 8,5 rohů"}]}]})
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "live_vse.json"),
                     {"ids": {"Brentford – Newcastle": "m_x"}, "matches": {}})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_run_and_page(self):
        late = dict(copy.deepcopy(D), clock={"minute": 90})
        with mock.patch.dict(os.environ, {"LIVE_NOW": "2026-12-19T14:00:00+00:00"}), \
                mock.patch.object(live_all.pitch, "Pitch", lambda key: FakeApi(late)):
            out = live_all.run(self.tmp, "2026-12-19")
        self.assertEqual(list(out["matches"]), ["Brentford – Newcastle"])     # duplicita sloučená, pozdější zápas ne
        rows = {r["tip"]: r for r in out["matches"]["Brentford – Newcastle"]["tips"]}
        self.assertEqual(rows["Pod 8,5 rohů"]["value"], 4)
        self.assertEqual(rows["1+ střela na branku: Igor Thiago"]["result"], "win")
        h = tickets_web.render(self.tmp, "2026-12-19")                        # stránka i bez tikety.json
        self.assertIn("Živě – další zápasy s tipy", h)
        self.assertIn("rohy 0:4", h)
        self.assertIn("Brentford – Newcastle", out["posledni"])                # poslední stav zůstává

    def test_posledni_survives_cleanup(self):
        # dohraný zápas zmizí z "matches", ale rohy/karty zůstanou v "posledni" pro večerní vyhodnocení
        st = {"score": "1:0", "minute": "90'", "corners": [5, 3], "cards": [2, 1],
              "kickoff": "2026-12-19T12:30:00+00:00", "tips": []}
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "live_vse.json"),
                     {"ids": {}, "matches": {"Brentford – Newcastle": st}})
        with mock.patch.dict(os.environ, {"LIVE_NOW": "2026-12-19T23:30:00+00:00"}), \
                mock.patch.object(live_all.pitch, "Pitch", lambda key: FakeApi(D)):
            out = live_all.run(self.tmp, "2026-12-19")
        self.assertNotIn("Brentford – Newcastle", out["matches"])
        self.assertEqual(out["posledni"]["Brentford – Newcastle"]["corners"], [5, 3])


if __name__ == "__main__":
    unittest.main()
