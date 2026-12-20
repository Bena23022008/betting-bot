import unittest

from bot import pitch


class FakeApi:
    def __init__(self, ev):
        self.ev = ev

    def get(self, path, **kw):
        if path.endswith("/players"):
            return {"data": [{"player": {"id": "p1", "name": "A"}, "team_id": "t1",
                              "stats": [{"stats": {"m": {"key": "minutes_played", "stat": {"value": 90}}}}]}]}
        if path.endswith("/shots"):
            return {"data": {"periods": []}}
        return self.ev

    def show(self, *a):
        pass


class CardDedupe(unittest.TestCase):
    def test_same_card_twice_counts_once(self):
        ev = {"data": [{"type": "yellow_card", "player_id": "p1", "minute": 30},
                       {"type": "yellow_card", "player_id": "p1", "minute": 30},
                       {"type": "yellow_card", "player_id": "p1", "minute": 70}]}
        out = pitch._fetch_match(FakeApi(ev), {"id": "m1", "date": "2026-12-20", "teams": {"t1": "X"}})
        self.assertEqual(out["players"]["p1"]["yc"], 2)

    def test_instrukce_has_data_section(self):
        txt = open("ai/INSTRUKCE.md", encoding="utf-8").read()
        self.assertIn("Než napíšeš „nemám data“", txt)


class H2HCards(unittest.TestCase):
    def test_warns_when_h2h_above_line(self):
        from bot import kontrola
        d = {"legs": {"L1": {"match": "Getafe CF – Levante UD", "market": "total_cards", "line": 6.5,
                             "side": "under", "odds": 1.42, "p": 0.9,
                             "why": "14/15 zápasů (pozor: vzájemné ⌀ 7,2)"}},
             "tickets": [{"name": "T", "legs": ["L1"]}]}
        res = kontrola.check(d)
        warns = res[1] if isinstance(res, tuple) else res
        self.assertTrue(any("Getafe–Levante" in w for w in warns))


if __name__ == "__main__":
    unittest.main()
