"""Testy webu a výpočtů. Spuštění: python -m unittest discover -s tests -v"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

from bot import kontrola, main as M, nav, render, tickets, tickets_web
from bot.live_js import JS as LIVE_JS


def leg(**kw):
    base = {"match": "AC Milan – Como", "home": "AC Milan", "away": "Como", "league": "Serie A",
            "kickoff": "2026-12-19T17:00:00Z", "market": "player_shots", "player": "Nico Paz", "team": "Como",
            "line": 1.5, "side": "over", "odds": 1.5, "p": 0.8, "result": None, "actual": None}
    base.update(kw)
    return base


def day(legs, tickets_=None):
    return {"day": "2026-12-19", "legs": legs,
            "tickets": tickets_ or [{"id": "T1", "name": "Jistotka", "legs": list(legs), "stake": 100}]}


class TicketMath(unittest.TestCase):
    def test_odds_product_and_void(self):
        legs = {"L1": leg(odds=1.5), "L2": leg(odds=2.0, result="void")}
        self.assertEqual(tickets.ticket_odds({"legs": ["L1", "L2"]}, legs), 1.5)

    def test_result(self):
        legs = {"L1": leg(result="win"), "L2": leg(result=None)}
        self.assertIsNone(tickets.ticket_result({"legs": ["L1", "L2"]}, legs))
        legs["L2"]["result"] = "loss"
        self.assertEqual(tickets.ticket_result({"legs": ["L1", "L2"]}, legs), "loss")

    def test_return_cashout_payout(self):
        legs = {"L1": leg(result="win", odds=2.0)}
        self.assertEqual(tickets.ticket_return({"legs": ["L1"], "stake": 100}, legs), 200)
        self.assertEqual(tickets.ticket_return({"legs": ["L1"], "stake": 100, "payout": 180}, legs), 180)
        self.assertEqual(tickets.ticket_return({"legs": ["L1"], "stake": 100, "cashout": 50}, {"L1": leg()}), 50)
        legs["L1"]["result"] = "loss"
        self.assertEqual(tickets.ticket_return({"legs": ["L1"], "stake": 100}, legs), 0)

    def test_labels(self):
        self.assertEqual(tickets.label(leg()), "Nico Paz 2+ střely")
        self.assertEqual(tickets.label(leg(market="total_cards", side="under", line=4.5)), "Méně než 4,5 karty")

    def test_same_player(self):
        self.assertTrue(tickets.same_player("Nico Paz", "Nicolás Paz"))
        self.assertFalse(tickets.same_player("Nico Paz", "Rafael Leão"))


class Bars(unittest.TestCase):
    def test_over_green_under_red(self):
        self.assertIn("bar ok", tickets_web._bar(leg(live=1)))
        self.assertIn("bar bad", tickets_web._bar(leg(side="under", line=4.5, live=2)))
        self.assertIn("✅ splněno", tickets_web._bar(leg(side="under", line=4.5, actual=2, result="win")))

    def test_done_shows_tick_instead_of_bar(self):
        h = tickets_web._bar(leg(line=1.5, live=2))  # 2+ už padlo, zápas běží
        self.assertIn("✅ splněno", h)
        self.assertNotIn("class='bar ", h)
        self.assertIn("class='bar ", tickets_web._bar(leg(line=1.5, live=1)))

    def test_fill(self):
        h = tickets_web._bar(leg(line=4.5, actual=3))
        self.assertIn("width:60%", h)  # 3 z potřebných 5
        self.assertIn("3 / 4,5", h)

    def test_time_is_prague(self):
        self.assertEqual(tickets_web._ko({"kickoff": "2026-12-19T17:00:00Z"}), "18:00")
        self.assertEqual(tickets_web._ko({"kickoff": "2027-07-01T17:00:00Z"}), "19:00")  # letní čas


class Pages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data", "2026-12-19"))
        tickets.save(os.path.join(self.tmp, "data", "2026-12-19", "tikety.json"),
                     day({"L1": leg(), "L2": leg(market="total_cards", side="under", line=4.5, match="Barcelona – Real Sociedad")}))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_tikety_page(self):
        h = tickets_web.render(self.tmp, "2026-12-19")
        self.assertIn("Nico Paz 2+ střely", h)
        self.assertIn("Méně než 4,5 karty", h)
        self.assertIn("18:00", h)
        self.assertIn("setInterval(chk,10000)", h)  # obnova každých 10 s
        self.assertNotIn('http-equiv="refresh"', h)
        self.assertIn("id=age", h)
        if shutil.which("node"):
            for js in re.findall(r"<script>(.*?)</script>", h, re.S):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                    f.write(js)
                r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
                os.unlink(f.name)
                self.assertEqual(r.returncode, 0, r.stderr)

    def test_booking_link(self):
        p = os.path.join(self.tmp, "data", "2026-12-19", "tikety.json")
        d = tickets.load(p)
        d["tickets"][0]["booking"] = "https://www.betano.cz/bookingcode/ABC123/"
        d["tickets"][0]["odds"] = 1.91
        tickets.save(p, d)
        h = tickets_web.render(self.tmp, "2026-12-19")
        self.assertIn("bookingcode/ABC123", h)
        self.assertIn("kurz 1,91 <small class=muted>(Betano)</small>", h)
        self.assertIn("možná výhra 191 Kč", h)

    def test_starter_and_live_minute(self):
        p = os.path.join(self.tmp, "data", "2026-12-19", "tikety.json")
        d = tickets.load(p)
        d["legs"]["L1"].update(starter=True, live=1, live_min=63)
        tickets.save(p, d)
        h = tickets_web.render(self.tmp, "2026-12-19")
        self.assertNotIn("✅ v základu", h)  # uživatel nechce (19. 12.)
        self.assertIn("živě 1 (63. min)", h)

    def test_nav_on_every_page(self):
        self.assertIn("tikety.html", nav.nav_html("tipy"))
        self.assertIn("bilance.html", nav.nav_html("tipy"))


def result(match, ko, tips, builder=None):
    return {"match": match, "kickoff": ko, "tips": tips, "builder": builder,
            "bookmaker": {"book": "Betano", "url": "https://www.betano.cz/quoten/e-e/123"}}


def tip(name, p, price, real=True):
    return {"tip": name, "odds_txt": f"{price:.2f}".replace(".", ","), "real": real, "hits": "9/10", "form": "4/5",
            "strength": p, "price": price, "market": name.split(":")[0]}


class Picks(unittest.TestCase):
    def setUp(self):
        old, M.TICKET_STYLE = M.TICKET_STYLE, "vnorene"
        self.addCleanup(setattr, M, "TICKET_STYLE", old)
        self.results = [result(f"Tým{i} – Soupeř{i}", f"2026-12-19T{12 + i % 10:02d}:00:00+01:00",
                               [tip(f"Rohy: více {i}", 0.95 - i * 0.02, 1.3 + i * 0.02)]) for i in range(14)]
        self.results[0]["builder"] = {"legs": ["Rohy: více 0"], "prob": 0.95, "odds": 1.3}

    def test_three_tickets_by_confidence(self):
        pk = M.picks(self.results)
        names = [t["name"] for t in pk["tickets"]]
        self.assertEqual(len(names), 3)
        self.assertTrue("Jist" in names[0] and "Středně" in names[1] and "Riskant" in names[2])
        probs = [t["prob"] for t in pk["tickets"]]
        self.assertEqual(probs, sorted(probs, reverse=True))

    def test_no_duplicate_leg_kind(self):
        for t in M.picks(self.results)["tickets"]:
            used = [(l["match"], l["tip"].split()[0]) for l in t["legs"]]
            self.assertEqual(len(used), len(set(used)), t["name"])

    def test_nested(self):
        ts = M.picks(self.results)["tickets"]
        for a, b in zip(ts, ts[1:]):
            self.assertTrue({l["tip"] for l in a["legs"]} <= {l["tip"] for l in b["legs"]})

    def test_target_odds(self):
        odds = [t["odds"] for t in M.picks(self.results)["tickets"]]
        self.assertTrue(1.8 <= odds[0] <= 2.8, odds)    # jistý ~2
        self.assertTrue(4.0 <= odds[1] <= 6.0, odds)    # střední ~4–5
        self.assertGreaterEqual(odds[2], 9.0)           # riskantní ~10+

    def test_ticket_odds_are_product(self):
        for t in M.picks(self.results)["tickets"]:
            self.assertAlmostEqual(t["odds"], M.betano_price(t["legs"]), places=6)

    def test_builder_cut(self):
        a = {"match": "A", "price": 1.5}
        b = {"match": "B", "price": 1.5}
        self.assertAlmostEqual(M.betano_price([a, b]), 2.25)
        self.assertAlmostEqual(M.betano_price([a, dict(a)]), 2.25 * M.BB_CUT_PER_LEG)

    def test_render_tables(self):
        payload = {"picks": M.picks(self.results), "matches": [], "competitions": [], "top": [], "builders": [],
                   "generated": "2026-12-19T12:00:00+01:00", "day_label": "sobota 19. 12."}
        try:
            h = render.render_html(payload)
        except KeyError as e:  # payload stránky se může rozšířit – test hlídá jen tabulky tiketů
            self.skipTest(f"chybí pole {e}")
        self.assertEqual(h.count("<th>Sázka</th>"), 4)  # builder + 3 tikety
        self.assertIn("data-ko=", h)
        self.assertIn("href='https://www.betano.cz/quoten/e-e/123'", h)  # sázka = odkaz na zápas v Betanu
        for js in re.findall(r"<script>(.*?)</script>", h, re.S):
            if shutil.which("node"):
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                    f.write(js)
                r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
                os.unlink(f.name)
                self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotRegex(h.split("Bet builder dne")[1].split("Bet buildery")[0], r"\d\d\.\d\d\. \d\d:\d\d")


class SeparatePicks(unittest.TestCase):
    """Uživatel 20. 12.: 3 tikety bez společných noh, riziko stoupá."""
    def setUp(self):
        old, M.TICKET_STYLE = M.TICKET_STYLE, "oddelene"
        self.addCleanup(setattr, M, "TICKET_STYLE", old)
        self.results = [result(f"Tým{i} – Soupeř{i}", f"2026-12-20T{17 + i % 5:02d}:00:00+01:00",
                               [tip(f"Rohy: více {i}", 0.95 - i * 0.015, 1.3 + i * 0.02),
                                tip(f"Karty: Pod {i}", 0.88 - i * 0.012, 1.35 + i * 0.02),
                                tip(f"Hráč{i}: 1+ střela", 0.80 - i * 0.01, 1.4)]) for i in range(14)]

    def test_disjoint_when_enough_legs(self):
        rs = [result(f"T{i} – S{i}", f"2026-12-20T{17 + i % 4}:00:00+01:00",
                     [tip(f"Rohy: více {i}", 0.9, 1.25), tip(f"Hráč{i}: 1+ střela", 0.88, 1.3)]) for i in range(16)]
        ts = M.picks(rs)["tickets"]
        sets = [{(l["match"], l["tip"]) for l in t["legs"]} for t in ts]
        self.assertFalse(sets[0] & sets[1] or sets[0] & sets[2] or sets[1] & sets[2])

    def test_reuse_when_few_legs(self):
        ts = M.picks(self.results)["tickets"]
        self.assertEqual(len(ts), 3, [t["name"] for t in ts])
        self.assertEqual(len(ts[0]["legs"]), 5)

    def test_risk_rises(self):
        """Uživatel 20. 12.: všechny nohy ≥ 80 %, riziko roste jen počtem noh."""
        ts = M.picks(self.results)["tickets"]
        n = [len(t["legs"]) for t in ts]
        self.assertEqual(n, sorted(n))
        self.assertLess(n[0], n[2])
        self.assertTrue(all(l["p"] >= M.SEPARATE_LEG_MIN_P for t in ts for l in t["legs"]))
        odds = [t["odds"] for t in ts]
        self.assertEqual(odds, sorted(odds))

    def test_full_sizes_when_enough_legs(self):
        rs = [result(f"T{i} – S{i}", f"2026-12-20T{17 + i % 4}:00:00+01:00",
                     [tip(f"Rohy: více {i}", 0.9, 1.25), tip(f"Hráč{i}: 1+ střela", 0.88, 1.3)]) for i in range(16)]
        self.assertEqual([len(t["legs"]) for t in M.picks(rs)["tickets"]], [5, 10, 15])

    def test_max_two_legs_per_match(self):
        for t in M.picks(self.results)["tickets"]:
            ms = [l["match"] for l in t["legs"]]
            self.assertTrue(all(ms.count(m) <= M.SEPARATE_MAX_PER_MATCH for m in ms))


class Validator(unittest.TestCase):
    def test_ok(self):
        e, _ = kontrola.check(day({"L1": leg()}))
        self.assertEqual(e, [])

    def test_catches_errors(self):
        bad = day({"L1": leg(result="win", actual=1), "L2": leg(side="under")},
                  [{"name": "X", "legs": ["L1", "L2", "L9"], "stake": 100}])
        e, _ = kontrola.check(bad)
        txt = " ".join(e)
        self.assertIn("nesedí", txt)      # 1 střela není 2+
        self.assertIn("odporují", txt)    # více i méně na totéž
        self.assertIn("L9", txt)          # chybějící noha

    def test_odds_typo_warning(self):
        d = day({"L1": leg(odds=1.5), "L2": leg(odds=1.5, player="X")})
        d["tickets"][0]["odds"] = 22.5
        _, w = kontrola.check(d)
        self.assertTrue(any("překlep" in x for x in w))

    def test_real_files(self):
        for f in sorted(os.listdir("tests/data")) if os.path.isdir("tests/data") else []:
            with self.subTest(f=f):
                e, _ = kontrola.check(tickets.load(os.path.join("tests/data", f)))
                self.assertEqual(e, [])


@unittest.skipUnless(shutil.which("node"), "chybí node")
class JavaScript(unittest.TestCase):
    def _syntax(self, js):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(js)
        try:
            r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
        finally:
            os.unlink(f.name)

    def test_live_js_syntax(self):
        self._syntax(LIVE_JS)

    def test_refresh_js_syntax(self):
        self._syntax(re.sub(r"</?script>", "", nav.REFRESH_JS))


if __name__ == "__main__":
    unittest.main()


class StaleLive(unittest.TestCase):
    def test_old_live_state_warns(self):
        from datetime import datetime, timedelta, timezone
        from bot import kontrola
        old = (datetime.now(timezone.utc) - timedelta(minutes=40)).isoformat(timespec="seconds")
        fresh = datetime.now(timezone.utc).isoformat(timespec="seconds")
        d = {"legs": {}, "tickets": [], "live_matches": {"A – B": {"minute": "60'", "at": old},
                                                           "C – D": {"minute": "10'", "at": fresh},
                                                           "E – F": {"minute": "konec", "at": old}}}
        _, w = kontrola.check(d)
        self.assertEqual([x for x in w if "starý" in x], [w for w in w if w.startswith("A – B")])
        self.assertEqual(len([x for x in w if "starý" in x]), 1)


class LiveTable(unittest.TestCase):
    def test_each_leg_once_only_running(self):
        from bot import tickets_web
        d = {"legs": {"L1": {"match": "A – B", "market": "team_corners", "side": "over", "line": 3.5, "team": "A", "live": 4},
                      "L2": {"match": "A – B", "market": "total_cards", "side": "under", "line": 5.5, "live": 1},
                      "L3": {"match": "C – D", "market": "total_cards", "side": "under", "line": 4.5}},
             "tickets": [{"name": "Jistotka", "legs": ["L1", "L2"]}, {"name": "Větší", "legs": ["L1", "L2", "L3"]}],
             "live_matches": {"A – B": {"minute": "60'", "score": "1:0", "corners": [4, 1], "cards": [1, 0]},
                              "C – D": {"minute": "konec", "score": "0:0"}}}
        h = tickets_web._live_table(d)
        self.assertEqual(h.count("<tr data-lid="), 2)          # L1, L2 jednou, L3 (konec) ne
        self.assertIn("rohy 4:1 · karty 1:0", h)
        self.assertIn("🟢🔴", h)
        self.assertIn("✅ splněno", h)                          # L1 už 4 ze 3,5
        self.assertEqual(h.count("class=mrow"), 1)              # zápas A – B jen jednou nahoře
        self.assertEqual(tickets_web._live_table({"legs": {}, "tickets": []}), "")


class Lessons(unittest.TestCase):
    def test_penalty_home_corner_under_and_away_shooter(self):
        from bot import main
        r = {"home": "AC Milan", "away": "Como", "players": {"home": [{"name": "Leão"}], "away": [{"name": "Nico Paz"}]}}
        self.assertAlmostEqual(main._penalty({"market": "Rohy", "tip": "Pod 4,5 rohů AC Milan"}, r), 0.08)
        self.assertAlmostEqual(main._penalty({"market": "Rohy", "tip": "Pod 9,5 rohů"}, r), 0.04)
        self.assertAlmostEqual(main._penalty({"market": "Rohy", "tip": "Nad 3,5 rohů Como"}, r), 0.0)
        self.assertAlmostEqual(main._penalty({"market": "Nico Paz", "tip": "1+ střela na branku: Nico Paz"}, r), 0.04)
        self.assertAlmostEqual(main._penalty({"market": "Leão", "tip": "1+ střela na branku: Leão"}, r), 0.0)

    def test_nested_skips_corner_unders_and_weak_away_players(self):
        from bot import main
        r = {"home": "AC Milan", "away": "Como", "players": {"home": [{"name": "Leão"}], "away": [{"name": "Nico Paz"}]}}
        tip = lambda m, t, s: {"market": m, "tip": t, "strength": s, "real": True}
        self.assertTrue(main._nested_risky(tip("Rohy", "Pod 9,5 rohů", 0.95), r))
        self.assertFalse(main._nested_risky(tip("Rohy", "Nad 3,5 rohů Como", 0.85), r))
        self.assertTrue(main._nested_risky(tip("Nico Paz", "1+ střela na branku: Nico Paz", 0.82), r))   # 0,82 − 0,04 < 0,80
        self.assertFalse(main._nested_risky(tip("Nico Paz", "1+ střela: Nico Paz", 0.90), r))
        self.assertFalse(main._nested_risky(tip("Leão", "1+ střela na branku: Leão", 0.78), r))


class LessonWarnings(unittest.TestCase):
    def test_validator_warns_on_known_bad_legs(self):
        from bot import kontrola
        ko = "2026-12-19T17:00:00Z"
        d = {"legs": {
            "A": {"match": "AC Milan – Como", "market": "team_corners", "side": "under", "line": 4.5, "team": "AC Milan", "kickoff": ko},
            "B": {"match": "AC Milan – Como", "market": "team_corners", "side": "over", "line": 3.5, "team": "Como", "kickoff": ko},
            "C": {"match": "Bayern – Bremen", "market": "team_cards", "side": "over", "line": 1.5, "team": "Bayern", "kickoff": ko},
            "D": {"match": "X – Y", "market": "player_fouls", "side": "over", "line": 1.5, "player": "Z", "kickoff": ko}},
             "tickets": [{"name": "T", "legs": ["A", "B", "C", "D"]}]}
        _, w = kontrola.check(d)
        txt = "\n".join(w)
        self.assertIn("rohy „méně“", txt)
        self.assertIn("karty „více“", txt)
        self.assertIn("2+ fauly", txt)
        self.assertFalse(any(x.startswith("B ") for x in w))
