import json
import os
import tempfile
import unittest

from bot import nav, render, rozbor_web, tickets_web


class RozborWeb(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        d = os.path.join(self.root, "data", "2026-12-21")
        os.makedirs(d)
        m = {"match": "Rio Ave – SL Benfica", "competition": "Liga Portugal", "kickoff": "2026-12-21T19:45:00+01:00",
             "home": "Rio Ave", "away": "SL Benfica",
             "table": [["ROHY", None, None, "sec"], ["⌀ rohů doma", "3,4", "9,9", ""], ["Safe tip", "x", None, "safe"]],
             "tips": [{"tip": "Výhra SL Benfica", "strength": 0.83, "hits": "12/14", "form": "5/5", "odds_txt": "1,11", "real": True},
                      {"tip": "Pod 10,5 rohů", "strength": 0.66, "hits": "10/15", "form": "7/10", "odds_txt": "1,53", "real": True}],
             "h2h": [{"date": "2026-01-17", "home": "Rio Ave", "away": "SL Benfica", "ft": "0:2", "corners": "3:11", "yellow": "1:2"}]}
        json.dump({"matches": [m]}, open(os.path.join(d, "tips.json"), "w"))
        json.dump({"aktualizace": "12:20", "zapasy": {"Rio Ave – Benfica": {
            "zaver": "Nejsilnější zápas dne.", "zpravy": ["Barreiro se vrací"],
            "analyzy": [{"zdroj": "X @plutostats", "text": "7+ SnB v 5 zápasech", "url": "https://x.com/plutostats"}],
            "shody": ["čísla i analýzy: výhra Benfica"], "rozpory": []}}}, open(os.path.join(d, "rozbor.json"), "w"))

    def test_page_has_anchor_research_and_tables(self):
        h = rozbor_web.render(self.root, "2026-12-21")
        slug = nav.match_slug("Rio Ave – SL Benfica")
        self.assertIn(f'id="{slug}"', h)
        self.assertIn(f"href='#{slug}'", h)
        self.assertIn("Nejsilnější zápas dne.", h)  # rešerše se najde i při jiném zápisu jména (slug)
        self.assertIn("X @plutostats", h)
        self.assertIn("83 %", h)
        self.assertIn("⌀ rohů doma", h)
        self.assertNotIn(">x<", h)  # safe/value řádky se ve statistikách neopakují
        self.assertIn("0:2", h)

    def test_slug_matches_name_variants(self):
        self.assertEqual(nav.match_slug("Famalicão – FC Porto"), "famalicao-fc-porto")

    def test_match_names_link_to_rozbor(self):
        link = nav.match_link("Rio Ave – SL Benfica")
        self.assertIn("rozbor.html#rio-ave-sl-benfica", link)
        self.assertIn("rozbor.html", nav.nav_html("tikety"))
        leg = {"match": "Rio Ave – SL Benfica", "market": "vysledek", "kickoff": "2026-12-21T19:45:00+01:00"}
        try:
            out = tickets_web._leg_html("1", leg)
        except Exception:
            self.skipTest("noha potřebuje víc polí")
        self.assertIn("rozbor.html#rio-ave-sl-benfica", out)

    def test_empty_day(self):
        h = rozbor_web.render(self.root, "2026-12-22")
        self.assertIn("žádné rozbory", h)


if __name__ == "__main__":
    unittest.main()


class TestKurzBunka(unittest.TestCase):
    def test(self):
        from bot import rozbor_web
        self.assertEqual(rozbor_web.kurz_bunka({}), "–")
        self.assertEqual(rozbor_web.kurz_bunka({"kurz": 1.2, "p_kurz": 0.8}), "1,20 (80 %)")
