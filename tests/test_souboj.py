import json
import os
import tempfile
import unittest
from unittest import mock

from bot import souboj
from bot.model import STATS


class TestSouboj(unittest.TestCase):
    def test_podklad_neprozradi_zapas(self):
        g = {"div": "E0", "season": "2627", "day": "2026-10-03", "h": "Arsenal", "a": "Leeds", "ref": "M Oliver", "y": {s: (91, 92) for s in STATS}}
        y = {s: (2, 1) for s in STATS}
        t = souboj.podklad("Z01", g, {("E0", "Arsenal"): [("2627", True, y)] * 9, ("E0", "Leeds"): [("2627", False, y)] * 9}, [y] * 50, {})
        for tajne in ("Arsenal", "Leeds", "E0", "2026", "Oliver", "91", "92"):
            self.assertNotIn(tajne, t)

    def test_zapis_chce_uplny_odhad(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(souboj, "DIR", d):
            with open(os.path.join(d, "1.json"), "w") as f:
                json.dump({"Z01": {}}, f)
            a, b = os.path.join(d, "a.txt"), os.path.join(d, "b.txt")
            with open(a, "w") as f:
                json.dump({"Z01": {s: [2, 1] for s in ("g", "s", "sot", "c")}}, f)
            with open(b, "w") as f:
                json.dump({"Z01": {"f": [11, 12], "y": [2, 2]}}, f)
            with self.assertRaises(SystemExit):
                souboj.zapis(1, "tym", [a])
            souboj.zapis(1, "tym", [a, b])
            with open(os.path.join(d, "1.json")) as f:
                self.assertEqual(json.load(f)["Z01"]["tym"]["f"], [11, 12])


if __name__ == "__main__":
    unittest.main()
