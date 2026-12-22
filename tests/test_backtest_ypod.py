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
