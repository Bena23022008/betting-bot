import unittest
from datetime import datetime, timezone
from unittest import mock

from bot import main


class TestFdVypadek(unittest.TestCase):
    def test_football_data_org_500_neshodi_den(self):
        with mock.patch.object(main, "collect_fd", side_effect=RuntimeError("football-data.org 500")):
            data = main.collect_sources(None, "klic", datetime(2026, 12, 28, 11, tzinfo=timezone.utc), timezone.utc)
        self.assertEqual(data[0], [])
        self.assertIn("nefunguje", data[3])


if __name__ == "__main__":
    unittest.main()
