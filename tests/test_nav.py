import unittest


class TestGen(unittest.TestCase):
    def test_gen(self):
        from bot import nav
        h = nav.nav_html("jistoty")
        self.assertIn(f'data-gen="{nav.GEN}"', h)
        self.assertIn("location.replace", h)
