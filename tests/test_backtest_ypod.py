import unittest

from bot import backtest_trhy


class YpodGoly(unittest.TestCase):
    def test_report_section(self):
        stats = {("ypod", "lo"): [300, 260, 255.0], ("ypod", "hi"): [100, 75, 85.0], ("vše", 3): [10, 9, 8.3]}
        md, calib = backtest_trhy.report(stats)
        self.assertIn("Žluté pod (80 %+) podle čekaných gólů", md)
        self.assertEqual(calib["ypod_goly"]["hi"]["n"], 100)
        self.assertAlmostEqual(calib["ypod_goly"]["hi"]["real"], 0.75)


if __name__ == "__main__":
    unittest.main()


class Strana(unittest.TestCase):
    def test_side_table_preferred(self):
        from bot import trhy
        old = trhy._CALIB
        try:
            trhy._CALIB = {"y": {"0.80": {"n": 500, "p": 0.83, "real": 0.85}},
                           "y_pod": {"0.80": {"n": 500, "p": 0.83, "real": 0.80}}}
            self.assertAlmostEqual(trhy.calibrate(0.82, "y", "pod"), 0.79)
            self.assertAlmostEqual(trhy.calibrate(0.82, "y", "nad"), 0.84)
            self.assertAlmostEqual(trhy.calibrate(0.82, "y"), 0.84)
        finally:
            trhy._CALIB = old

    def test_report_side_calib(self):
        stats = {("y_pod", 3): [400, 330, 332.0], ("vše", 3): [10, 9, 8.3]}
        md, calib = backtest_trhy.report(stats)
        self.assertIn("y_pod", calib)
        self.assertIn("podle strany", md)
