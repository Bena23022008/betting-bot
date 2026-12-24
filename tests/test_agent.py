import unittest

from bot import agent
from bot.model import STATS


def zapas(**zmeny):
    m = {"g": [1.5, 1.0], "s": [14, 11], "sot": [5, 4], "off": [9, 7], "c": [5, 4], "f": [11, 12], "y": [2, 2]}
    return {"div": "E0", "domaci": "A", "hoste": "B", "model": m, "agent": zmeny, "duvody": ["x"], "zdroje": ["y"]}


class TestAgent(unittest.TestCase):
    def test_kontrola(self):
        self.assertEqual(agent.chyby({"zapasy": [zapas(g=[1.5, 0.9])]}), [])
        self.assertTrue(agent.chyby({"zapasy": [zapas(g=[1.5, 0.5])]}))
        self.assertTrue(agent.chyby({"zapasy": [{**zapas(g=[1.5, 0.9]), "duvody": []}]}))

    def test_porovnava_jen_zmenena_cisla(self):
        z = zapas(s=[14, 10])
        self.assertEqual(agent.odhad(z)["off"], [9, 6])
        y = {("E0", "d", "A", "B"): {s: (3, 8) for s in STATS}}
        rows = agent.rozdily([{"den": "d", "zapasy": [z]}], y)
        self.assertEqual(rows, [("d A – B", "s", 1, 11, 10, 8)])
        r = agent.shrnuti(rows)
        self.assertEqual((r["n"], r["agent_bliz"]), (1, 1))
        self.assertLess(r["rozdil"], 0)
        self.assertIsNone(agent.shrnuti([]))


if __name__ == "__main__":
    unittest.main()
