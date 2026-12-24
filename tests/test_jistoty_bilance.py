import json
import os
import tempfile
import unittest

from bot.jistoty_bilance import collect, summary


def day(root, d, res, odds=1.6):
    os.makedirs(os.path.join(root, "data", d))
    data = {"day": d, "tickets": [{"id": "T1", "legs": ["L1", "L2"], "stake": 100, "odds": odds}],
            "legs": {"L1": {"result": "win"}, "L2": {"result": res}}}
    json.dump(data, open(os.path.join(root, "data", d, "tikety.json"), "w"))


class Bilance(unittest.TestCase):
    def test_zisk_a_uspesnost(self):
        with tempfile.TemporaryDirectory() as r:
            day(r, "2026-12-23", "loss")  # před jistotami – nepočítá se
            day(r, "2026-12-26", "win")
            day(r, "2026-12-27", "loss")
            day(r, "2026-12-28", None)  # běží
            s = summary(collect(r))
            self.assertEqual((s["n"], s["won"]), (2, 1))
            self.assertAlmostEqual(s["profit"], -40.0)


if __name__ == "__main__":
    unittest.main()
