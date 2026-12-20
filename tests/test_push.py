"""Push notifikace (ntfy): posílají se jen novinky, každá jednou."""
import os
import shutil
import tempfile
import unittest
from unittest import mock

from bot import push, tickets


class Push(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-20"))
        self.path = os.path.join(self.tmp, "data", "2026-12-20", "tikety.json")
        legs = {"L1": {"match": "A – B", "market": "total_cards", "line": 4.5, "side": "under", "odds": 1.4},
                "L2": {"match": "C – D", "market": "total_corners", "line": 8.5, "side": "over", "odds": 1.4}}
        tickets.save(self.path, {"legs": legs, "tickets": [{"id": "T1", "name": "Jistotka", "legs": ["L1", "L2"]}]})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _run(self):
        sent = []
        with mock.patch.object(push, "send", lambda *a, **k: sent.append(a[0])):
            push.check(self.tmp, "2026-12-20")
        return sent

    def test_flow(self):
        self.assertEqual(self._run(), ["🎫 Dnešní tikety jsou venku"])
        self.assertEqual(self._run(), [])                       # nic nového → nic
        d = tickets.load(self.path)
        d["legs"]["L1"]["overeno"] = "16:40"
        tickets.save(self.path, d)
        self.assertEqual(self._run(), [])                       # ověřená jen 1 ze 2
        d["legs"]["L2"]["overeno"] = "17:40"
        tickets.save(self.path, d)
        self.assertEqual(self._run(), ["✅ Tiket Jistotka – můžeš vsadit"])
        d["legs"]["L1"]["result"] = "win"
        d["legs"]["L2"]["result"] = "win"
        tickets.save(self.path, d)
        self.assertEqual(self._run(), ["🎉 Tiket Jistotka VYŠEL"])

    def test_no_topic_no_network(self):
        with mock.patch.dict(os.environ, {"NTFY_TOPIC": ""}):
            self.assertFalse(push.send("x", "y"))


if __name__ == "__main__":
    unittest.main()
