"""bot.live.run s falešným PitchAPI: průběžné hodnoty, poslední snímek a rohy po konci zápasu."""
import copy
import os
import shutil
import tempfile
import unittest
from unittest import mock

from bot import live, tickets
from tests.test_live import D


class FakeApi:
    def __init__(self, payload):
        self.payload = payload

    def get(self, path, **kw):
        return {"data": copy.deepcopy(self.payload)}


class LiveRun(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-19"))
        legs = {"L1": {"match": "Brentford – Newcastle", "home": "Brentford", "away": "Newcastle United",
                       "kickoff": "2026-12-19T12:30:00Z", "market": "total_corners", "line": 8.5, "side": "under", "result": None},
                "L2": {"match": "Brentford – Newcastle", "home": "Brentford", "away": "Newcastle United",
                       "kickoff": "2026-12-19T12:30:00Z", "market": "player_sot", "player": "Igor Thiago", "line": 0.5,
                       "side": "over", "result": None}}
        self.path = os.path.join(self.tmp, "data", "2026-12-19", "tikety.json")
        tickets.save(self.path, {"day": "2026-12-19", "legs": legs, "match_ids": {"Brentford – Newcastle": {"id": "m_x"}},
                                 "tickets": [{"id": "T1", "name": "Jistotka", "legs": ["L1", "L2"]}]})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _run(self, payload, now):
        with mock.patch.dict(os.environ, {"LIVE_NOW": now}), mock.patch.object(live.pitch, "Pitch", lambda key: FakeApi(payload)):
            return live.run(self.tmp, "2026-12-19", send=False)

    def test_live_then_finished_saves_corners(self):
        late = dict(copy.deepcopy(D), clock={"minute": 90})
        msgs = self._run(late, "2026-12-19T14:00:00+00:00")
        d = tickets.load(self.path)
        self.assertEqual(d["legs"]["L1"]["live"], 4)
        self.assertEqual(d["legs"]["L1"]["live_min"], 90)
        self.assertEqual(d["legs"]["L2"]["live"], 1)
        self.assertTrue(any("Igor Thiago" in m for m in msgs))  # 1+ na bránu už vyšlo
        self.assertEqual(d["live_matches"]["Brentford – Newcastle"]["score"], "1:1")
        from bot import tickets_web
        h = tickets_web.render(self.tmp, "2026-12-19")
        self.assertIn("🔴 90&#x27; 1:1 · rohy 0:4 · karty 2:1 (stav z 15:00)", h)
        # konec zápasu: API statistiky smaže, rohy se vezmou z posledního snímku
        self._run({"status": "finished", "score_home": 2, "score_away": 1, "stats": []}, "2026-12-19T14:20:00+00:00")
        extra = tickets.load(os.path.join(self.tmp, "data", "2026-12-19", "doplneni.json"))
        self.assertEqual(extra["rohy"]["Brentford – Newcastle"], [0, 4])
        self.assertEqual(tickets.load(self.path)["legs"]["L1"]["live_min"], "konec")
        legs = tickets.load(self.path)["legs"]
        self.assertTrue(all(l.get("result") in ("win", "loss") for l in legs.values()))  # po konci hned vyhodnoceno
        self.assertEqual(legs["L2"]["result"], "win")
        self.assertEqual(legs["L2"].get("result_src"), "živě")


if __name__ == "__main__":
    unittest.main()
