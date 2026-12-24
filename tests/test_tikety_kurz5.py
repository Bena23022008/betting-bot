import unittest

from bot import kontrola


def leg(m, p, o):
    return {"match": m, "market": "team_cards", "p": p, "odds": o, "kickoff": "2026-12-23T20:00:00+00:00"}


class TiketyKurz5(unittest.TestCase):
    def check(self, legs, t):
        _, w = kontrola.check({"day": "2026-12-23", "legs": legs, "tickets": [t]})
        return " ".join(w)

    def test_vic_zapasu_v_rozsahu_ok(self):
        legs = {"a": leg("A – B", .8, 1.6), "b": leg("A – B", .8, 1.5), "c": leg("C – D", .8, 1.7), "d": leg("C – D", .8, 1.5)}
        w = self.check(legs, {"id": 1, "name": "Tiket", "wave": "20:45", "stake": 100, "legs": list("abcd")})
        self.assertNotIn("jeden zápas", w)
        self.assertNotIn("celkový kurz", w)

    def test_mimo_rozsah_a_slaba_noha(self):
        legs = {"a": leg("A – B", .7, 1.2), "b": leg("A – B", .9, 1.2), "c": leg("A – B", .9, 1.2)}
        w = self.check(legs, {"id": 1, "name": "Tiket", "wave": "20:45", "stake": 100, "legs": list("abc")})
        self.assertIn("celkový kurz", w)
        self.assertIn("jen 70 %", w)

    def test_stare_dny_beze_zmeny(self):
        legs = {"a": leg("A – B", .85, 1.3), "b": leg("C – D", .85, 1.3), "c": leg("A – B", .85, 1.3)}
        _, w = kontrola.check({"day": "2026-12-22", "legs": legs,
                               "tickets": [{"id": 1, "name": "B", "wave": "1", "stake": 100, "legs": list("abc")}]})
        self.assertIn("jeden builder = jeden zápas", " ".join(w))


class Top5(unittest.TestCase):
    def test_jina_liga_varuje(self):
        legs = {"a": dict(leg("A – B", .85, 2.5), league="Liga Portugal"), "b": dict(leg("C – D", .85, 2.5), league="Premier League")}
        _, w = kontrola.check({"day": "2026-12-26", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "15:45", "stake": 100, "legs": ["a", "b"]}]})
        w = " ".join(w)
        self.assertIn("Liga Portugal", w)
        self.assertNotIn("Premier League –", w)

    def test_chybi_liga_varuje(self):
        legs = {"a": leg("A – B", .85, 2.5), "b": dict(leg("A – B", .85, 2.5), league="Serie A")}
        _, w = kontrola.check({"day": "2026-12-26", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "15:45", "stake": 100, "legs": ["a", "b"]}]})
        w = " ".join(w)
        self.assertIn("noha a nemá vyplněnou ligu", w)
        self.assertNotIn("noha b nemá", w)


class Jistoty(unittest.TestCase):
    def test_nizky_kurz_od_24_ok(self):
        legs = {k: leg("A – B", .9, 1.2) for k in "abc"}
        for k in legs:
            legs[k]["league"] = "Premier League"
        _, w = kontrola.check({"day": "2026-12-26", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "15:45", "stake": 100, "legs": list("abc")}]})
        self.assertNotIn("aspoň 5", " ".join(w))

    def test_dve_nohy_z_jednoho_zapasu(self):
        legs = {"a": dict(leg("A – B", .9, 1.2), league="Serie A"), "b": dict(leg("A – B", .9, 1.2), league="Serie A")}
        _, w = kontrola.check({"day": "2026-12-26", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "15:45", "stake": 100, "legs": ["a", "b"]}]})
        self.assertIn("max. 1 nohu na zápas", " ".join(w))

    def test_noha_pod_85_varuje(self):
        legs = {"a": dict(leg("A – B", .82, 1.3), league="Serie A")}
        _, w = kontrola.check({"day": "2026-12-26", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "15:45", "stake": 100, "legs": ["a"]}]})
        self.assertIn("nejméně 85 %", " ".join(w))


class MaxZapasu(unittest.TestCase):
    def test_ctyri_zapasy_varuje(self):
        legs = {k: leg(m, .85, 1.6) for k, m in zip("abcd", ["A – B", "C – D", "E – F", "G – H"])}
        _, w = kontrola.check({"day": "2026-12-23", "legs": legs,
                               "tickets": [{"id": 1, "name": "T", "wave": "20:45", "stake": 100, "legs": list("abcd")}]})
        self.assertIn("4 zápasů", " ".join(w))


if __name__ == "__main__":
    unittest.main()
