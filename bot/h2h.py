"""Vzájemné zápasy (H2H) – posledních 10.

Domácí ligy: football-data.co.uk, aktuální + 6 starších sezón (rohy, karty, střely, fauly i poločas).
Poháry a Chance Liga: API-Football fixtures/headtohead (jen výsledek a poločas, 1 dotaz na zápas).
"""
import json
import os
from datetime import date

from . import fduk
from .names import full_name

CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
SEASONS_BACK = 6
N = 10


def _season_rows(div, code, current):
    p = os.path.join(CACHE_DIR, f"fduk_{code}_{div}.json")
    if not current and os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    rows = fduk._csv(f"{fduk.BASE}/mmz4281/{code}/{div}.csv")
    keep = ("Date", "Time", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "HTHG", "HTAG",
            "HC", "AC", "HY", "AY", "HST", "AST", "HF", "AF")
    rows = [{k: r.get(k) for k in keep} for r in rows]
    if not current:
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(rows, f)
    return rows


_pool = {}


def _div_rows(div, today):
    if div in _pool:
        return _pool[div]
    y = today.year if today.month >= 7 else today.year - 1
    rows = []
    for back in range(SEASONS_BACK + 1):
        yy = y - back
        code = f"{yy % 100:02d}{(yy + 1) % 100:02d}"
        try:
            rows += _season_rows(div, code, back == 0)
        except Exception as e:
            print(f"  ! H2H {div} {code}: {e}")
    _pool[div] = rows
    return rows


def _pair(a, b):
    a = "" if a is None or a == "" else a
    b = "" if b is None or b == "" else b
    if a == "" or b == "":
        return ""
    return f"{int(float(a))}:{int(float(b))}"


def from_fduk(div, home, away, today):
    """home/away = názvy týmů tak, jak je píše football-data.co.uk."""
    out = []
    for r in _div_rows(div, today):
        if {r.get("HomeTeam"), r.get("AwayTeam")} != {home, away} or r.get("FTHG") in (None, ""):
            continue
        dt = fduk._dt(r)
        if not dt:
            continue
        out.append({
            "date": dt.date().isoformat(), "home": full_name(r["HomeTeam"]), "away": full_name(r["AwayTeam"]),
            "ft": _pair(r["FTHG"], r["FTAG"]), "ht": _pair(r.get("HTHG"), r.get("HTAG")),
            "corners": _pair(r.get("HC"), r.get("AC")), "yellow": _pair(r.get("HY"), r.get("AY")),
            "sot": _pair(r.get("HST"), r.get("AST")), "fouls": _pair(r.get("HF"), r.get("AF")),
        })
    out.sort(key=lambda x: x["date"], reverse=True)
    return out[:N]


def from_af(api, home_id, away_id, today):
    a, b = sorted((int(home_id), int(away_id)))
    p = os.path.join(CACHE_DIR, f"af_h2h_{a}_{b}.json")
    data = None
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            cached = json.load(f)
        if cached.get("day") == today.isoformat() or (date.fromisoformat(cached.get("day", "2000-01-01")) - today).days > -7:
            data = cached["rows"]
    if data is None:
        resp = api.get("fixtures/headtohead", h2h=f"{a}-{b}")
        data = []
        for fx in resp:
            st = ((fx.get("fixture") or {}).get("status") or {}).get("short")
            if st not in ("FT", "AET", "PEN"):
                continue
            g, ht = fx.get("goals") or {}, ((fx.get("score") or {}).get("halftime")) or {}
            data.append({
                "date": fx["fixture"]["date"][:10],
                "home": fx["teams"]["home"]["name"], "away": fx["teams"]["away"]["name"],
                "ft": _pair(g.get("home"), g.get("away")), "ht": _pair(ht.get("home"), ht.get("away")),
                "corners": "", "yellow": "", "sot": "", "fouls": "",
            })
        data.sort(key=lambda x: x["date"], reverse=True)
        os.makedirs(CACHE_DIR, exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump({"day": today.isoformat(), "rows": data}, f)
    return data[:N]


def _sum(s):
    try:
        x, y = s.split(":")
        return int(x) + int(y)
    except (ValueError, AttributeError):
        return None


def _avg(vals):
    vals = [v for v in vals if v is not None]
    return (sum(vals) / len(vals), len(vals)) if vals else (None, 0)


def _num(v):
    return f"{v:.1f}".replace(".", ",")


def summary(rows, home_name, home_aliases=()):
    """Krátké shrnutí z pohledu domácího týmu nadcházejícího zápasu."""
    if not rows:
        return None
    names = {home_name, *home_aliases}
    w = d = l = 0
    for r in rows:
        try:
            hg, ag = (int(x) for x in r["ft"].split(":"))
        except ValueError:
            continue
        mine, theirs = (hg, ag) if r["home"] in names else (ag, hg)
        w, d, l = w + (mine > theirs), d + (mine == theirs), l + (mine < theirs)
    n = len(rows)
    goals = [_sum(r["ft"]) for r in rows]
    btts = sum(1 for r in rows if r["ft"] and all(int(x) > 0 for x in r["ft"].split(":")))
    over = sum(1 for g in goals if g is not None and g > 2.5)
    htd = sum(1 for r in rows if r["ht"] and len(set(r["ht"].split(":"))) == 1)
    parts = [f"{home_name} {w}V {d}R {l}P", f"góly ⌀ {_num(_avg(goals)[0])}",
             f"oba dají {btts}/{n}", f"nad 2,5 {over}/{n}"]
    if any(r["ht"] for r in rows):
        parts.append(f"remíza v poločase {htd}/{n}")
    for key, label in (("corners", "rohy"), ("yellow", "žluté"), ("sot", "střely na branku"), ("fouls", "fauly")):
        a, k = _avg(_sum(r[key]) for r in rows)
        if k:
            parts.append(f"{label} ⌀ {_num(a)}")
    return f"H2H (posl. {n}): " + ", ".join(parts) + "."
