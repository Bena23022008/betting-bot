import json
import unittest
from datetime import datetime, timezone
from unittest import mock

from bot import clock


class Tipy(unittest.TestCase):
    now = datetime(2026, 12, 22, 11, 5, tzinfo=timezone.utc)

    def test_ran_today(self):
        body = json.dumps({"workflow_runs": [{"created_at": "2026-12-22T11:00:03Z"}]}).encode()
        with mock.patch.object(clock, "_req", return_value=body):
            self.assertTrue(clock.tips_ran_today(self.now))

    def test_not_ran(self):
        body = json.dumps({"workflow_runs": [{"created_at": "2026-12-21T20:08:18Z"}]}).encode()
        with mock.patch.object(clock, "_req", return_value=body):
            self.assertFalse(clock.tips_ran_today(self.now))

    def test_api_error_counts_as_ran(self):
        with mock.patch.object(clock, "_req", side_effect=OSError("x")):
            self.assertTrue(clock.tips_ran_today(self.now))


if __name__ == "__main__":
    unittest.main()
