import unittest

from bot.kontrola import is_top5


class Top5Liga(unittest.TestCase):
    def test_top5(self):
        for lg in ("Premier League", "LaLiga", "La Liga", "Bundesliga", "Serie A", "Ligue 1"):
            self.assertTrue(is_top5(lg), lg)

    def test_jine(self):
        for lg in ("2. Bundesliga", "Russian Premier League", "Egyptian Premier League",
                   "Serie A Brazil", "Super League Greece", "Pro League", "Liga Portugal", "", None):
            self.assertFalse(is_top5(lg), lg)

    def test_rozbor_badge(self):
        from bot import rozbor_web
        import inspect
        self.assertIn("is_top5", inspect.getsource(rozbor_web))


if __name__ == "__main__":
    unittest.main()
