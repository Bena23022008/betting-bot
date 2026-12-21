import os
import unittest
from unittest import mock

from bot import clock


class Retez(unittest.TestCase):
    def test_relaunch_dispatches_eval(self):
        with mock.patch.object(clock, "_req") as r:
            self.assertTrue(clock.relaunch())
        path, body = r.call_args[0][1], r.call_args[0][2]
        self.assertIn("eval.yml/dispatches", path)
        self.assertEqual(body["inputs"]["hodiny"], "5.8")

    def test_main_relaunches_once_near_end(self):
        env = {"CLOCK_HOURS": "0.05", "CLOCK_CHAIN": "1"}  # 3 min → hned v okně 5 min
        calls = []
        with mock.patch.dict(os.environ, env), \
             mock.patch.object(clock, "relaunch", side_effect=lambda: calls.append(1) or True), \
             mock.patch.object(clock, "dispatch"), mock.patch.object(clock, "kickoffs", return_value=[]), \
             mock.patch.object(clock, "tip_kickoffs", return_value=[]), \
             mock.patch.object(clock.time, "sleep", side_effect=lambda s: None), \
             mock.patch.object(clock, "datetime", wraps=clock.datetime) as dt:
            seq = iter([clock.datetime.now(clock.timezone.utc) + clock.timedelta(minutes=m) for m in range(0, 40)])
            dt.now.side_effect = lambda tz=None: next(seq)
            clock.main()
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
