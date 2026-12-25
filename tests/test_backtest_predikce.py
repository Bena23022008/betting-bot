import os
import tempfile
import unittest
from unittest import mock

from bot import backtest_predikce


class BacktestPredikce(unittest.TestCase):
    def test_main_zapise_tabulky(self):
        preds = [{"div": "E0", "domaci": "A", "hoste": "B", "stat": "c", "pasmo": "75–85 %", "p": 0.8, "vyslo": True},
                 {"div": "E0", "domaci": "A", "hoste": "B", "stat": "c", "pasmo": "75–85 %", "p": 0.8, "vyslo": False}]
        d = tempfile.mkdtemp()
        cwd = os.getcwd()
        try:
            os.chdir(d)
            with mock.patch.object(backtest_predikce, "run", return_value=preds):
                backtest_predikce.main([])
            md = open("site/backtest_predikce.md").read()
        finally:
            os.chdir(cwd)
        self.assertIn("| 75–85 % | 2 | 80.0% | 50.0% |", md)


if __name__ == "__main__":
    unittest.main()
