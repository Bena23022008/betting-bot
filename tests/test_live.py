"""Živá data: tvar odpovědi PitchAPI /live podle záznamu 19. 12. 2026 (Brentford – Newcastle)."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

from bot import live_parse
from bot.live_js import JS

D = {"status": "started", "live": True, "clock": {"minute": 44, "display": "44'"}, "score_home": 1, "score_away": 1,
     "home_team": {"id": "t_2ihyjC", "name": "Brentford"}, "away_team": {"id": "t_2eQl9k", "name": "Newcastle United"},
     "lineups": {"home": {"confirmed": True, "starters": [
         {"name": "Igor Thiago", "status": "on_pitch", "stats": [{"key": "total_shots", "title": "Total shots", "value": 3},
                                                                 {"key": "ShotsOnTarget", "title": "Shots on target", "value": 1},
                                                                 {"key": "fouls", "title": "Fouls committed", "value": 2}]},
         {"name": "Dango Ouattara", "status": "on_pitch", "stats": [{"key": "rating_title", "title": "Rating", "value": 7.1}]}],
         "subs": [{"name": "Hákon Rafn Valdimarsson", "status": "on_pitch", "stats": []}]},
                 "away": {"confirmed": True, "starters": [{"name": "Harvey Barnes", "status": "on_pitch", "stats": [
                     {"key": "ShotsOnTarget", "title": "Shots on target", "value": 2}]}], "subs": []}},
     "events": [{"type": "goal", "team_id": "t_2ihyjC", "player": {"name": "Dango Ouattara"}},
                {"type": "red_card", "team_id": "t_2ihyjC", "player": {"name": "Caoimhín Kelleher"}},
                {"type": "goal", "team_id": "t_2eQl9k", "player": {"name": "Harvey Barnes"}},
                {"type": "yellow_card", "team_id": "t_2eQl9k", "player": {"name": "Joelinton"}}],
     "stats": [{"key": "corners", "title": "Corners", "home": "0", "away": "4"},
               {"key": "ShotsOnTarget", "title": "Shots on target", "home": "2", "away": "2"},
               {"key": "accurate_passes", "title": "Accurate passes", "home": "125 (76%)", "away": "108 (73%)"},
               {"key": "fouls", "title": "Fouls committed", "home": "5", "away": "5"},
               {"key": "yellow_cards", "title": "Yellow cards", "home": "0", "away": "1"},
               {"key": "red_cards", "title": "Red cards", "home": "1", "away": "0"}]}

CASES = [  # (noha, očekávaná hodnota)
    ({"market": "total_corners"}, 4),
    ({"market": "team_corners", "team": "Newcastle"}, 4),
    ({"market": "team_corners", "team": "Brentford"}, 0),
    ({"market": "team_sot", "team": "Brentford"}, 2),
    ({"market": "total_sot"}, 4),
    ({"market": "total_cards"}, 3),
    ({"market": "team_cards", "team": "Brentford"}, 2),
    ({"market": "total_fouls"}, 10),
    ({"market": "total_goals"}, 2),
    ({"market": "player_shots", "player": "Igor Thiago"}, 3),
    ({"market": "player_sot", "player": "Igor Thiago"}, 1),
    ({"market": "player_fouls", "player": "Igor Thiago"}, 2),
    ({"market": "player_goal", "player": "Dango Ouattara"}, 1),
    ({"market": "player_sot", "player": "Dango Ouattara"}, 0),
]


class Python(unittest.TestCase):
    def test_values(self):
        for leg, want in CASES:
            with self.subTest(leg=leg):
                self.assertEqual(live_parse.value(D, leg), want)

    def test_missing_player_void(self):
        self.assertEqual(live_parse.value(D, {"market": "player_sot", "player": "Bruno Guimarães"}), "void")


@unittest.skipUnless(shutil.which("node"), "chybí node")
class JavaScript(unittest.TestCase):
    def test_same_values_in_browser_code(self):
        src = ("var window={LIVE_CFG:{proxy:'x',legs:{},matches:{},tickets:[]}};var document={getElementById:()=>null,"
               "querySelector:()=>null,querySelectorAll:()=>[]};var fetch=()=>Promise.reject();\n" + JS +
               "\nconst D=" + json.dumps(D) + ";const C=" + json.dumps(CASES) + ";const out=C.map(c=>window.__live.legValue(D,c[0]));"
               "console.log(JSON.stringify(out));process.exit(0);")
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(src)
        try:
            r = subprocess.run(["node", f.name], capture_output=True, text=True, timeout=20)
        finally:
            os.unlink(f.name)
        self.assertEqual(r.returncode, 0, r.stderr)
        got = json.loads(r.stdout.strip().splitlines()[-1])
        for (leg, want), g in zip(CASES, got):
            with self.subTest(leg=leg):
                self.assertEqual(g, want)


if __name__ == "__main__":
    unittest.main()
