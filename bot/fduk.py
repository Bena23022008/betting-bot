"""football-data.co.uk – CSV soubory zdarma pro soukromé použití.
Pro domácí ligy dává hned celou sezónu: rohy, žluté karty, fauly, střely na branku týmů, góly i poločasy.
Hráčské statistiky nemá."""
import csv
import io
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

from .names import full_name

BASE = "https://www.football-data.co.uk"
UK = ZoneInfo("Europe/London")

# kód divize -> český název (top ligy podle koeficientu, které web pokrývá; Česko tam není)
LEAGUES = {
    "E0": "Premier League", "I1": "Serie A", "SP1": "La Liga", "D1": "Bundesliga",
    "F1": "Ligue 1", "N1": "Eredivisie", "P1": "Liga Portugal", "B1": "Jupiler Pro League",
    "T1": "Süper Lig",
}


def _csv(url):
    req = urllib.request.Request(url, headers={"User-Agent": "betting-bot (personal use)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        raw = r.read()
    for enc in ("utf-8-sig", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    return [row for row in csv.DictReader(io.StringIO(text)) if row.get("HomeTeam")]


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _dt(row):
    d = row.get("Date", "")
    t = row.get("Time") or "15:00"
    for fmt in ("%d/%m/%Y %H:%M", "%d/%m/%y %H:%M"):
        try:
            return datetime.strptime(f"{d} {t}", fmt).replace(tzinfo=UK)
        except ValueError:
            continue
    return None


def season_code(today):
    y = today.year if today.month >= 7 else today.year - 1
    return f"{y % 100:02d}{(y + 1) % 100:02d}"


def history(today, back=0):
    """Odehrané zápasy aktuální sezóny všech lig (back=1 → předchozí sezóna…), ve formátu pro pravidla."""
    out = []
    code = season_code(today.replace(year=today.year - back, day=min(today.day, 28)))
    for div in LEAGUES:
        try:
            rows = _csv(f"{BASE}/mmz4281/{code}/{div}.csv")
        except Exception as e:
            print(f"  ! football-data.co.uk {div}: {e}")
            continue
        for r in rows:
            dt = _dt(r)
            if not dt or _f(r.get("FTHG")) is None:
                continue
            h, a = f"{div}:{r['HomeTeam']}", f"{div}:{r['AwayTeam']}"
            out.append({
                "id": f"{div}-{r['Date']}-{r['HomeTeam']}",
                "date": dt.isoformat(), "home_id": h, "away_id": a,
                "home": r["HomeTeam"], "away": r["AwayTeam"],
                "home_score": _f(r.get("FTHG")), "away_score": _f(r.get("FTAG")),
                "ht_home": _f(r.get("HTHG")), "ht_away": _f(r.get("HTAG")),
                "stats": {
                    h: {"corners": _f(r.get("HC")), "yellow": _f(r.get("HY")), "sot": _f(r.get("HST")),
                        "fouls": _f(r.get("HF"))},
                    a: {"corners": _f(r.get("AC")), "yellow": _f(r.get("AY")), "sot": _f(r.get("AST")),
                        "fouls": _f(r.get("AF"))},
                },
                "players": {},
            })
        print(f"  football-data.co.uk {LEAGUES[div]}: {len(rows)} zápasů")
    return out


def upcoming():
    """Nadcházející zápasy z fixtures.csv (vychází v úterý a v pátek)."""
    out = []
    try:
        rows = _csv(f"{BASE}/fixtures.csv")
    except Exception as e:
        print(f"  ! football-data.co.uk fixtures: {e}")
        return out
    for r in rows:
        div = r.get("Div") or r.get("﻿Div")
        if div not in LEAGUES:
            continue
        dt = _dt(r)
        if not dt:
            continue
        out.append({
            "id": f"{div}-{r['Date']}-{r['HomeTeam']}", "date": dt.isoformat(),
            "home_id": f"{div}:{r['HomeTeam']}", "away_id": f"{div}:{r['AwayTeam']}",
            "home": full_name(r["HomeTeam"]), "away": full_name(r["AwayTeam"]), "competition": LEAGUES[div],
        })
    return out
