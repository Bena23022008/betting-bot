"""Síla základní sestavy pro bot/model.py: hodnota hráčů, jejich góly, asistence, žluté a ohranost. Bez kurzů.

Pro každý tým dvě skupiny vstupů (KEYS): „obvykle“ = klouzavý průměr posledních sestav proti průměru ligy,
„dnes“ = o kolik se dnešní jedenáctka liší od obvyklé (bez známé sestavy 0). Hodnota hráče je zmrazená k 6. 7. před sezónou,
protože novější volný zdroj není; góly, žluté a minuty = poslední dva roky, během sezóny se přičítají odehrané zápasy.
Stav k začátku letošní sezóny je v model_hraci.json.gz (učí bot/backtest_model.py z transfermarkt-datasets, CC0),
letošní sestavy jsou z PitchAPI (bot/sestavy.py, větev data). Jen standardní knihovna.
"""
import gzip
import json
import math
import os
import unicodedata
import urllib.request
from collections import Counter, defaultdict
from datetime import date
from difflib import SequenceMatcher

from .fduk import LEAGUES
from .model import COUNTRY
from .names import full_name

PATH = os.path.join(os.path.dirname(__file__), "model_hraci.json.gz")
URL = "https://raw.githubusercontent.com/bena23022008/betting-bot/data/data/sestavy/sestavy.json"
LOCAL = os.path.join("site", "sestavy.json")
KEYS = ("hodnota", "hodnota_vzadu", "hodnota_vpredu", "goly_asistence", "zlute", "ohranost")
PRIOR = {"G": (0.0, 0.05), "D": (0.07, 0.2), "M": (0.2, 0.2), "A": (0.42, 0.13)}  # góly + 0,7 asistence a žluté na 90 minut
SHRINK = 8.0      # kolik zápasů průměru pozice se přičte
HALF = 0.5 ** (1 / 5)  # sestava před pěti zápasy má poloviční váhu
MIN_XI, MIN_GAMES = 8, 3
LETTERS = str.maketrans({"ø": "o", "Ø": "O", "ł": "l", "Ł": "L", "đ": "d", "Đ": "D", "ı": "i", "ß": "ss", "æ": "ae", "Æ": "Ae", "œ": "oe", "ð": "d", "þ": "th"})


def plain(name):
    """„Nico O'Reilly“ → „nico o reilly“, bez háčků a velkých písmen."""
    t = (name or "").translate(LETTERS)
    t = "".join(c if c.isalnum() else " " for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c))
    return " ".join(t.lower().split())


def team_key(div, name):
    return f"{COUNTRY.get(div, div)}|{name}"


class Hraci:
    """players: {id: [pozice, log hodnoty nebo None, minuty, góly + 0,7 asistence, žluté]} (dva roky před sezónou)."""

    def __init__(self, stav=None):
        self.players, self.now, self.start = {}, {}, None
        self.teams = {k: list(v) for k, v in (stav or {}).get("tymy", {}).items()}  # tým → [váha, počet sestav, součty…]
        self.league = {k: list(v) for k, v in (stav or {}).get("ligy", {}).items()}

    def season(self, start, players):
        self.start, self.players, self.now = date.fromisoformat(start), players, {}

    def xi(self, ids, day):
        """Šest čísel dané jedenáctky, nebo None, když hráče neznáme."""
        ps = [(self.players[p], self.now.get(p, (0.0, 0.0, 0.0))) for p in ids if p in self.players]
        if len(ps) < MIN_XI:
            return None
        w = max(0.0, 1 - (date.fromisoformat(day) - self.start).days / 730)
        known = [p[1] for p, _ in ps if p[1] is not None]
        if not known:
            return None
        fill = sum(known) / len(known) - 0.3  # hráč bez hodnoty bývá mladík nebo nováček
        val = [(p[0] in "GD", p[1] if p[1] is not None else fill) for p, _ in ps]
        back, front = [v for b, v in val if b], [v for b, v in val if not b]
        ga = yel = mins = 0.0
        for p, n in ps:
            m = (p[2] * w + n[0]) / 90
            pg, py = PRIOR[p[0]]
            ga += (p[3] * w + n[1] + pg * SHRINK) / (m + SHRINK)
            yel += (p[4] * w + n[2] + py * SHRINK) / (m + SHRINK)
            mins += m
        k = 11 / len(ps)
        mean = sum(v for _, v in val) / len(val)
        return [mean, sum(back) / len(back) if back else mean, sum(front) / len(front) if front else mean, ga * k, yel * k, mins / len(ps)]

    def usual(self, key):
        t = self.teams.get(key)
        return [x / t[0] for x in t[2:]] if t and t[1] >= MIN_GAMES else None

    def features(self, g, lineups=None):
        """12 vstupů domácích a 12 vstupů hostů, nebo None, když obvyklé sestavy neznáme. lineups = (id domácích, id hostů) nebo None."""
        out = []
        for i, side in enumerate("ha"):
            u = self.usual(team_key(g["div"], g[side]))
            lg = self.league.get(g["div"])
            if u is None or not lg or not self.players:
                return None
            today = self.xi(lineups[i], g["day"]) if lineups and lineups[i] else None
            out.append([a - b for a, b in zip(u, lg)] + ([a - b for a, b in zip(today, u)] if today else [0.0] * len(KEYS)))
        return out

    def update(self, day, key, rows, div=None):
        """Po zápase. rows = [[id, minuty, góly, asistence, žluté, v základu]]"""
        u = self.usual(key) if div else None
        if u:
            lg = self.league.setdefault(div, list(u))
            for j, x in enumerate(u):
                lg[j] += (x - lg[j]) / 300
        x = self.xi([r[0] for r in rows if r[5]], day)
        if x:
            t = self.teams.setdefault(key, [0.0, 0] + [0.0] * len(KEYS))
            t[0] = t[0] * HALF + 1
            t[1] += 1
            for j, v in enumerate(x):
                t[2 + j] = t[2 + j] * HALF + v
        for pid, mins, goals, assists, yellow, _ in rows:
            a = self.now.get(pid, (0.0, 0.0, 0.0))
            self.now[pid] = (a[0] + mins, a[1] + goals + 0.7 * assists, a[2] + yellow)

    def dump(self):
        rd = lambda v: [float(f"{x:.6g}") for x in v]
        return {"tymy": {k: rd(v) for k, v in sorted(self.teams.items())}, "ligy": {k: rd(v) for k, v in sorted(self.league.items())}}


# ---------- letošek z PitchAPI ----------
def nacti_stav(path=PATH):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return json.load(f)


def stahni():
    if os.path.exists(LOCAL):  # právě stažené v tomtéž běhu (bot/sestavy.py)
        with open(LOCAL, encoding="utf-8") as f:
            return json.load(f)
    return z_vetve()


def z_vetve():
    req = urllib.request.Request(URL, headers={"User-Agent": "betting-bot (personal use)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def teams_by_days(games, matches, names):
    """{id týmu v PitchAPI: (div, jméno v CSV)}: rozhoduje, kdo doma a venku hraje ve stejné dny, a podobnost jména."""
    by_day, votes = defaultdict(list), defaultdict(Counter)
    for g in games:
        if g["div"] in LEAGUES:
            by_day[g["day"]].append(g)
    for day, h, a, *_ in matches:
        for g in by_day.get(day, []):
            votes[h][(g["div"], g["h"])] += 1
            votes[a][(g["div"], g["a"])] += 1
    pairs = []
    for t, c in votes.items():
        for (div, name), n in c.items():
            mine = plain(names.get(t))
            pairs.append((n * (0.2 + max(SequenceMatcher(None, mine, plain(x)).ratio() for x in (name, full_name(name)))), t, (div, name)))
    out, used = {}, set()
    for score, t, team in sorted(pairs, reverse=True):
        if t not in out and team not in used and score >= 1.5:
            out[t] = team
            used.add(team)
    return out


def match_players(data, tm):
    """{id hráče v PitchAPI: id v transfermarkt}. tm = {id: [jméno, klub, …]}. Nejdřív celé jméno, pak příjmení uvnitř klubu."""
    full, last = defaultdict(list), defaultdict(list)
    for i, p in tm.items():
        n = plain(p[0])
        if n:
            full[n].append(i)
            last[(p[1], n.split()[-1])].append(i)
    squads = defaultdict(set)
    for _, h, a, rh, ra in data["zapasy"]:
        squads[h].update(r[0] for r in rh)
        squads[a].update(r[0] for r in ra)
    for _, h, a, lh, la, _ in data["dalsi"]:
        squads[h].update(lh)
        squads[a].update(la)
    out = {}
    for squad in squads.values():
        clubs = Counter(tm[c[0]][1] for p in squad for c in [full.get(plain(data["hraci"].get(p, "")), [])] if len(c) == 1)
        club = clubs.most_common(1)[0][0] if clubs else None
        for p in squad:
            n = plain(data["hraci"].get(p, ""))
            if not n or p in out:
                continue
            c = full.get(n, [])
            here = [i for i in c if tm[i][1] == club]
            if not c:
                c = here = [i for i in last.get((club, n.split()[-1]), []) if plain(tm[i][0])[0] == n[0] or len(last[(club, n.split()[-1])]) == 1]
            if here or c:
                out[p] = max(here or c, key=lambda i: tm[i][3] or 0)
    return out


def letos(games, data, stav):
    """Letošek: (Hraci na začátku sezóny, {den: [(tým, řádky, liga nebo None u poháru)]}, {(div, domácí, hosté): potvrzené sestavy + výkop})."""
    h = Hraci(stav)
    h.season(stav["zacatek"], {i: p[2:] for i, p in stav["hraci"].items()})
    ids, teams = match_players(data, stav["hraci"]), teams_by_days(games, data["zapasy"], data["tymy"])
    fix = lambda rows: [[ids.get(r[0], r[0])] + r[1:] for r in rows]
    days = defaultdict(list)
    for day, a, b, ra, rb in data["zapasy"]:
        for t, rows in ((a, ra), (b, rb)):
            if t in teams:
                div, name = teams[t]
                liga = a in teams and b in teams and teams[a][0] == teams[b][0]
                days[day].append((team_key(div, name), fix(rows), div if liga else None))
    nxt = {}
    for kick, a, b, la, lb, ok in data["dalsi"]:
        if ok and a in teams and b in teams:
            nxt[(teams[a][0], teams[a][1], teams[b][1])] = ([ids.get(p, p) for p in la], [ids.get(p, p) for p in lb], kick)
    return h, days, nxt
