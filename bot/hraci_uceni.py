"""Sestavy a hráči minulých sezón z transfermarkt-datasets (CC0) – jen pro učení modelu (bot/backtest_model.py learn)."""
import csv
import gzip
import io
import math
import os
from collections import defaultdict

from .hraci import Hraci, team_key
from .model_data import TM_DIV, _get, add_referees, referees_old

BASE = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/"
DIR = os.path.join("cache", "tm")
CUT = "-07-06"  # stejný den jako konec dat 2026: hodnoty hráčů k začátku sezóny
FIRST = 2015
POS = {"Goalkeeper": "G", "Defender": "D", "Attack": "A"}


def _rows(name, cols):
    path = os.path.join(DIR, name + ".csv.gz")
    if not os.path.exists(path):
        os.makedirs(DIR, exist_ok=True)
        with open(path, "wb") as f:
            f.write(_get(BASE + name + ".csv.gz"))
    with gzip.open(path) as f:
        r = csv.reader(io.TextIOWrapper(f, "utf-8"))
        head = next(r)
        ix = [head.index(c) for c in cols]
        for x in r:
            yield [x[i] for i in ix]


def _num(x):
    return int(float(x)) if x else 0


class TM:
    def __init__(self):
        self.games = {g: (c, d, h, a, t) for g, c, d, h, a, t in _rows("games", ("game_id", "competition_id", "date", "home_club_id", "away_club_id", "competition_type"))
                      if d >= f"{FIRST - 1}-07-01" and (c in TM_DIV or t == "international_cup")}
        self.info = {i: (n, club, POS.get(p, "M"), int(last or 0)) for i, n, club, p, last in _rows("players", ("player_id", "name", "current_club_id", "position", "last_season"))}
        self.values = defaultdict(list)
        for i, d, v in _rows("player_valuations", ("player_id", "date", "market_value_in_eur")):
            if v:
                self.values[i].append((d, math.log(max(float(v), 1e4))))
        self.stats, self.lines = defaultdict(lambda: [0, 0.0, 0]), defaultdict(dict)  # (hráč, sezóna) → součty; (zápas, klub) → řádky
        for g, i, club, d, y, go, a, m in _rows("appearances", ("game_id", "player_id", "player_club_id", "date", "yellow_cards", "goals", "assists", "minutes_played")):
            if d >= f"{FIRST - 2}{CUT}":
                y, go, a, m = _num(y), _num(go), _num(a), _num(m)
                s = self.stats[(i, int(d[:4]) - (d[4:] <= CUT))]
                s[0] += m
                s[1] += go + 0.7 * a
                s[2] += y
                if g in self.games:
                    self.lines[(g, club)][i] = [i, m, go, a, y, 0]
        for g, i, club, typ in _rows("game_lineups", ("game_id", "player_id", "club_id", "type")):
            if typ == "starting_lineup" and g in self.games:
                self.lines[(g, club)].setdefault(i, [i, 0, 0, 0, 0, 0])[5] = 1

    def players(self, year):
        """Hráči k 6. 7. roku year: {id: [pozice, log hodnoty, minuty, góly + 0,7 asistence, žluté]}"""
        out = {}
        for i, (_, _, pos, last) in self.info.items():
            v = [x for d, x in self.values.get(i, []) if d <= f"{year}{CUT}"]
            s = [self.stats.get((i, y), (0, 0.0, 0)) for y in (year - 1, year - 2)]
            if v or s[0][0] or s[1][0]:
                out[i] = [pos, round(v[-1], 3) if v else None, s[0][0] + s[1][0], round(s[0][1] + s[1][1], 1), s[0][2] + s[1][2]]
        return out


def projdi(games):
    """Vstupy sestav pro staré zápasy: ({(div, den, domácí, hosté): (se sestavou, bez ní)}, stav pro letošek)."""
    tm = TM()
    ids = add_referees([dict(g) for g in games if g["div"] in TM_DIV.values()], referees_old())
    name = {str(v): k for k, v in ids.items()}  # klub → (div, jméno)
    by_day, h, out = defaultdict(list), Hraci(), {}
    for g, (c, d, a, b, t) in tm.games.items():
        by_day[d].append((g, TM_DIV.get(c), a, b))
    year = None
    for day in sorted(by_day):
        y = int(day[:4]) - (day[4:] <= CUT)
        if y != year and y >= FIRST:
            h.season(f"{y}{CUT}", tm.players(y))
        year = y
        for g, div, a, b in by_day[day]:
            if div and a in name and b in name and h.players:
                m = {"div": div, "h": name[a][1], "a": name[b][1], "day": day}
                xi = tuple([i for i, r in tm.lines.get((g, c), {}).items() if r[5]] for c in (a, b))
                f = h.features(m, xi)
                if f and all(xi):
                    out[(div, day, m["h"], m["a"])] = f
        for g, div, a, b in by_day[day]:
            for c in (a, b):
                if c in name and h.players:
                    h.update(day, team_key(*name[c]), list(tm.lines.get((g, c), {}).values()), div)
    now = max(int(d[:4]) - (d[4:] <= CUT) for d in by_day) + 1
    ps = {i: [tm.info[i][0], tm.info[i][1]] + p for i, p in tm.players(now).items() if tm.info[i][3] >= now - 2}
    return out, {"zacatek": f"{now}{CUT}", **h.dump(), "hraci": ps}

