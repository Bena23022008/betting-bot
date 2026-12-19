import os
import shutil
import tempfile
import unittest

from bot import af_rohy, settle, tickets


def fx(home, away, hc, ac, status="FT"):
    return {"fixture": {"id": 1, "status": {"short": status}},
            "teams": {"home": {"id": 10, "name": home}, "away": {"id": 20, "name": away}},
            "statistics": [{"team": {"id": 10}, "statistics": [{"type": "Corner Kicks", "value": hc}]},
                           {"team": {"id": 20}, "statistics": [{"type": "Corner Kicks", "value": ac}]}]}


class FakeClient:
    def __init__(self, fixtures):
        self.fixtures, self.calls = fixtures, 0
        self.budget = type("B", (), {"can": lambda s, n=1: True})()

    def get(self, path, **kw):
        self.calls += 1
        if "id" in kw:
            return [f for f in self.fixtures if f["fixture"]["id"] == kw["id"]]
        return self.fixtures


class Rohy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-19"))
        leg = {"match": "AC Milan – Como", "home": "AC Milan", "away": "Como", "kickoff": "2026-12-19T17:00:00Z",
               "market": "team_corners", "team": "AC Milan", "line": 4.5, "side": "under", "result": None}
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "tikety.json"),
                     {"day": "2026-12-19", "legs": {"L1": leg}, "tickets": [{"id": "T1", "legs": ["L1"]}]})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_corners_order(self):
        self.assertEqual(af_rohy.corners(fx("A", "B", 3, 7)), [3, 7])
        self.assertEqual(af_rohy.corners(fx("A", "B", None, 2)), [0, 2])

    def test_fills_and_settles(self):
        c = FakeClient([fx("AC Milan", "Como", 3, 6)])
        self.assertEqual(af_rohy.run(self.tmp, "2026-12-19", c), 1)
        extra = tickets.load(os.path.join(self.tmp, "data", "2026-12-19", "doplneni.json"))
        self.assertEqual(extra["rohy"]["AC Milan – Como"], [3, 6])
        old = settle.CACHE_DIR
        settle.CACHE_DIR = self.tmp
        try:
            data, _ = settle.settle_day(self.tmp, "2026-12-19")
        finally:
            settle.CACHE_DIR = old
        self.assertEqual(data["legs"]["L1"]["result"], "win")  # Milan 3 rohy < 4,5

    def test_not_finished_and_manual_kept(self):
        c = FakeClient([fx("AC Milan", "Como", 3, 6, status="2H")])
        self.assertEqual(af_rohy.run(self.tmp, "2026-12-19", c), 0)
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "doplneni.json"), {"rohy": {"AC Milan – Como": [9, 9]}})
        c = FakeClient([fx("AC Milan", "Como", 3, 6)])
        self.assertEqual(af_rohy.run(self.tmp, "2026-12-19", c), 0)
        self.assertEqual(c.calls, 0)  # ruční čísla mají přednost, nic se nestahuje


if __name__ == "__main__":
    unittest.main()
