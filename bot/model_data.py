"""Zápasy pro bot/model.py z football-data.co.uk: 9 předpovídaných lig + druhé a další ligy pro učení, staré sezóny z mezipaměti.

Rozhodčí: Premier League je má v CSV. Letošek 7 lig je z football-data.org (bot/rozhodci.py, větev data),
starší sezóny všech lig z volné databáze transfermarkt-datasets (CC0, jen pro učení, končí 7/2026).
"""
import csv
import gzip
import io
import json
import os
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from itertools import groupby

from . import fduk
from .model import DIVS, game, num

FIRST = 2015
CACHE = os.path.join("cache", "fduk")
REF_NOW = "https://raw.githubusercontent.com/bena23022008/betting-bot/data/data/rozhodci/rozhodci.json"
REF_OLD = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/games.csv.gz"
TM_DIV = {"GB1": "E0", "IT1": "I1", "ES1": "SP1", "L1": "D1", "FR1": "F1", "NL1": "N1", "PO1": "P1", "BE1": "B1", "TR1": "T1"}


def seasons(today=None):
    today = today or date.today()
    last = today.year if today.month >= 7 else today.year - 1
    return [f"{y % 100:02d}{(y + 1) % 100:02d}" for y in range(FIRST, last + 1)]


def _rows(code, div, current):
    """CSV z mezipaměti; aktuální sezóna se stahuje vždy znovu."""
    path = os.path.join(CACHE, f"{code}-{div}.json")
    if not current and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    rows = fduk._csv(f"{fduk.BASE}/mmz4281/{code}/{div}.csv")
    os.makedirs(CACHE, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f)
    return rows


def _implied(row, keys):
    o = [num(row.get(k)) for k in keys]
    if None in o or min(o) <= 1:
        return None
    s = sum(1 / x for x in o)
    return [1 / x / s for x in o]


def _try_rows(job):
    """Bez jedné z pomocných lig model počítá dál (jen o chlup hůř odhadne nováčky), bez předpovídané ne."""
    code, div, current = job
    try:
        return _rows(code, div, current)
    except OSError as e:
        if div in fduk.LEAGUES:
            raise
        print(f"  ! {div} {code}: {e!r}")
        return []


def load(codes=None, divs=DIVS):
    """Zápasy po dnech. Model potřebuje všechny ligy (divs), vyhodnocení si vybere fduk.LEAGUES."""
    out, codes = [], codes or seasons()
    jobs = [(code, div, code == codes[-1]) for code in codes for div in divs]
    with ThreadPoolExecutor(4) as ex:
        for (code, div, _), rows in zip(jobs, ex.map(_try_rows, jobs)):
            for r in rows:
                dt = fduk._dt(r)
                if not dt or num(r.get("FTHG")) is None:
                    continue
                g = game(r, div, code, dt)
                g["day"] = dt.date().isoformat()
                g["p1x2"] = _implied(r, ("AvgCH", "AvgCD", "AvgCA")) or _implied(r, ("AvgH", "AvgD", "AvgA"))
                ou = _implied(r, ("AvgC>2.5", "AvgC<2.5")) or _implied(r, ("Avg>2.5", "Avg<2.5"))
                g["pou"] = ou[0] if ou else None
                out.append(g)
    out.sort(key=lambda g: (g["day"], g["div"], g["h"]))
    return out


def by_day(games):
    """Zápasy jednoho dne se předpoví všechny, teprve pak se z nich model učí."""
    for _, d in groupby(games, key=lambda g: g["day"]):
        yield list(d)


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "betting-bot (personal use)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def referees_now():
    """Letošní zápasy s rozhodčím: [(div, den, id domácích, id hostů, góly d., góly h., rozhodčí)]; góly None = nehráno."""
    return [(div, *r) for div, rows in json.loads(_get(REF_NOW)).items() for r in rows]


def referees_old():
    """Totéž pro starší sezóny (jen učení modelu)."""
    path = os.path.join("cache", "tm", "games.csv.gz")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(_get(REF_OLD))
    with gzip.open(path) as f:
        rows = csv.DictReader(io.TextIOWrapper(f, "utf-8"))
        return [(TM_DIV[r["competition_id"]], r["date"], r["home_club_id"], r["away_club_id"], num(r["home_club_goals"]),
                 num(r["away_club_goals"]), r["referee"]) for r in rows if r["competition_id"] in TM_DIV and r["date"] >= f"{FIRST}-07-01"]


def add_referees(games, rows):
    """Doplní rozhodčí do zápasů, které ho nemají. Kluby páruje hlasováním podle dne a skóre.
    Vrací {(div, klub v CSV): id klubu ve zdroji}."""
    by_score, by_teams = defaultdict(list), {}
    for div, day, h, a, gh, ga, ref in rows:
        if gh is not None:
            by_score[(div, day, gh, ga)].append((h, a))
        by_teams[(div, day, h, a)] = ref
    votes = defaultdict(Counter)
    for g in games:
        c = by_score.get((g["div"], g["day"], *g["y"]["g"]), [])
        for h, a in c:
            votes[(g["div"], g["h"])][h] += 1 / len(c)
            votes[(g["div"], g["a"])][a] += 1 / len(c)
    ids = {k: v.most_common(1)[0][0] for k, v in votes.items()}
    for g in games:
        if not g["ref"]:
            g["ref"] = by_teams.get((g["div"], g["day"], ids.get((g["div"], g["h"])), ids.get((g["div"], g["a"])))) or ""
    return ids
