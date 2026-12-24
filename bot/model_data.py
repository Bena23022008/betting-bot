"""Zápasy pro bot/model.py: 9 lig z football-data.co.uk, staré sezóny z mezipaměti, seřazené po dnech."""
import json
import os
from datetime import date
from itertools import groupby

from . import fduk
from .model import game, num

FIRST = 2018
CACHE = os.path.join("cache", "fduk")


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


def load(codes=None):
    out, codes = [], codes or seasons()
    for code in codes:
        for div in fduk.LEAGUES:
            for r in _rows(code, div, code == codes[-1]):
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
