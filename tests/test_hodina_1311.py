import unittest

from bot import kontrola
from bot import main as M
from tests.test_web import result, tip


class TicketFilters(unittest.TestCase):
    def setUp(self):
        old, M.TICKET_STYLE = M.TICKET_STYLE, "oddelene"
        self.addCleanup(setattr, M, "TICKET_STYLE", old)

    def test_early_kickoffs_dropped_when_enough_late(self):
        rs = [result(f"Brzy{i} – X{i}", "2026-12-20T15:30:00+01:00", [tip(f"Rohy: více {i}", 0.97, 1.3)]) for i in range(4)]
        rs += [result(f"Pozde{i} – Y{i}", "2026-12-20T18:30:00+01:00",
                      [tip(f"Rohy: více {i}", 0.85, 1.3), tip(f"Karty: Pod {i}", 0.84, 1.3)]) for i in range(8)]
        legs = [l for t in M.picks(rs)["tickets"] for l in t["legs"]]
        self.assertTrue(legs)
        self.assertFalse([l for l in legs if l["match"].startswith("Brzy")])

    def test_same_kind_cap(self):
        rs = [result(f"T{i} – S{i}", "2026-12-20T18:30:00+01:00", [tip(f"Karty: Pod {i}", 0.9, 1.25)]) for i in range(12)]
        rs += [result(f"R{i} – Q{i}", "2026-12-20T19:30:00+01:00", [tip(f"Rohy: více {i}", 0.8, 1.3)]) for i in range(12)]
        t = M.picks(rs)["tickets"][0]     # jistotka: dost jiných noh → limit stejného trhu platí
        n = sum(1 for l in t["legs"] if l["tip"].startswith("Karty"))
        self.assertLessEqual(n, M.SEPARATE_MAX_SAME_KIND, t["name"])

    def test_accent_duplicate(self):
        ko = "2026-12-20T19:00:00+01:00"
        rs = [result("Estrela – Maritimo", ko, []), result("Amadora – Marítimo", ko, [])]
        g = M.fixture_groups(rs)
        self.assertEqual(g[id(rs[0])], g[id(rs[1])])

    def test_validator_same_market_warning(self):
        ko = "2026-12-20T17:00:00Z"
        legs = {f"L{i}": {"match": f"A{i} – B{i}", "market": "total_cards", "side": "under", "line": 4.5, "kickoff": ko} for i in range(4)}
        _, w = kontrola.check({"legs": legs, "tickets": [{"name": "Větší", "legs": list(legs)}]})
        self.assertTrue(any("4× total_cards under" in x for x in w), w)


if __name__ == "__main__":
    unittest.main()
