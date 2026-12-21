import json
import os
import tempfile
import unittest

from bot import tickets_web


class LogStrings(unittest.TestCase):
    def test_render_with_string_log(self):
        root = tempfile.mkdtemp()
        os.makedirs(os.path.join(root, "data", "2026-12-21"))
        d = {"day": "2026-12-21", "tickets": [], "legs": {}, "log": ["20:33 builder", {"t": "21:00", "text": "x"}]}
        json.dump(d, open(os.path.join(root, "data", "2026-12-21", "tikety.json"), "w"))
        out = tickets_web.render(root, "2026-12-21")
        self.assertIn("20:33 builder", out)


if __name__ == "__main__":
    unittest.main()
