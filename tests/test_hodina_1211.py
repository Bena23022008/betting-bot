import unittest

from bot import clv, kontrola
from bot import main as M
from tests.test_web import result, tip


class Clv(unittest.TestCase):
    def test_leg_and_summary(self):
        a = {"odds": 1.5, "odds_history": [{"odds": 1.4}, {"odds": 1.25}]}
        self.assertAlmostEqual(clv.leg_clv(a), 0.2)
        self.assertIsNone(clv.leg_clv({"odds": 1.5}))
        self.assertIsNone(clv.leg_clv({"odds": 1.5, "removed": True, "odds_history": [{"odds": 1.3}]}))
        s = clv.summary([{"legs": {"L1": a, "L2": {"odds": 1.2, "odds_history": [{"odds": 1.5}]}, "L3": {}}}])
        self.assertEqual(s["n"], 2)
        self.assertAlmostEqual(s["pos"], 0.5)
        self.assertIn("2 noh", clv.text(s))
        self.assertEqual(clv.text(clv.summary([])), "zatím bez dat")


class SharedLegsWarning(unittest.TestCase):
    def test_warns_on_leg_in_two_tickets(self):
        ko = "2026-12-20T17:00:00Z"
        leg = lambda m: {"match": m, "market": "total_corners", "side": "over", "line": 8.5, "kickoff": ko}
        d = {"legs": {"A": leg("X – Y"), "B": leg("Z – W")},
             "tickets": [{"name": "Jistotka", "legs": ["A"]}, {"name": "Střední", "legs": ["A", "B"]}]}
        _, w = kontrola.check(d)
        self.assertTrue(any("ve více tiketech" in x and x.startswith("A") for x in w), w)
        self.assertFalse(any(x.startswith("B:") for x in w))


class FixtureDupes(unittest.TestCase):
    def test_same_match_under_two_names(self):
        ko = "2026-12-20T17:30:00+01:00"
        rs = [result("Arsenal – Manchester United", ko, []), result("Arsenal – Man United", ko, []),
              result("La Coruna – Real Madrid", "2026-12-20T21:00:00+01:00", []),
              result("Deportivo – Real Madrid", "2026-12-20T21:00:00+01:00", []),
              result("Union Berlin – Hoffenheim", ko, [])]
        g = M.fixture_groups(rs)
        self.assertEqual(g[id(rs[0])], g[id(rs[1])])
        self.assertEqual(g[id(rs[2])], g[id(rs[3])])
        self.assertNotEqual(g[id(rs[0])], g[id(rs[4])])

    def test_tickets_respect_duplicate_match(self):
        old, M.TICKET_STYLE = M.TICKET_STYLE, "oddelene"
        self.addCleanup(setattr, M, "TICKET_STYLE", old)
        ko = "2026-12-20T17:30:00+01:00"
        rs = [result("Arsenal – Manchester United", ko, [tip("Rohy: více 1", 0.95, 1.3)]),
              result("Arsenal – Man United", ko, [tip("Rohy: více 2", 0.94, 1.3)])]
        rs += [result(f"Tým{i} – Soupeř{i}", ko, [tip(f"Karty: Pod {i}", 0.9, 1.3)]) for i in range(8)]
        for t in M.picks(rs)["tickets"]:
            ars = [l for l in t["legs"] if l["match"].startswith("Arsenal")]
            self.assertLessEqual(len(ars), 1)   # dva rohy „více“ ze stejného zápasu = stejný druh, jen jeden


class PenalisedP(unittest.TestCase):
    def test_leg_p_includes_penalty(self):
        old, M.TICKET_STYLE = M.TICKET_STYLE, "oddelene"
        self.addCleanup(setattr, M, "TICKET_STYLE", old)
        ko = "2026-12-20T17:30:00+01:00"
        rs = []
        for i in range(8):
            r = result(f"Tým{i} – Soupeř{i}", ko, [tip(f"Hráč{i}: 1+ střela", 0.92, 1.3)])
            r["players"] = {"home": [], "away": [{"name": f"Hráč{i}"}]}
            rs.append(r)
        legs = [l for t in M.picks(rs)["tickets"] for l in t["legs"]]
        self.assertTrue(legs)
        self.assertTrue(all(abs(l["p"] - 0.88) < 1e-9 for l in legs), [l["p"] for l in legs])


if __name__ == "__main__":
    unittest.main()
