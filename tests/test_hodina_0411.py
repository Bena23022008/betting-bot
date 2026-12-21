import unittest

from bot import bilance_web as B


class PBuckets(unittest.TestCase):
    def test_rozdeleni(self):
        legs = {"A": {"p": 0.82, "result": "win"}, "B": {"p": 0.83, "result": "loss"},
                "C": {"p": 0.92, "result": "win"}, "D": {"p": 0.9, "result": "win"}, "E": {"p": 0.95}}
        b = B.p_buckets([{"legs": legs}])
        self.assertEqual((b["80–85 %"]["hits"], b["80–85 %"]["n"]), (1, 2))
        self.assertEqual((b["90 % a víc"]["hits"], b["90 % a víc"]["n"]), (2, 2))
        self.assertEqual(b["pod 80 %"]["n"], 0)


if __name__ == "__main__":
    unittest.main()
