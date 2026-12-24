"""Výsledky ATP a WTA od roku 1968 do minulého týdne: TennisCourtLog (GitHub, LuckyLoser91),
licence CC BY-NC-SA 4.0, původně Jeff Sackmann / Tennis Abstract a tennis-data.co.uk. Jen pro osobní, nevýdělečné použití.

Jeden CSV na rok a okruh: turnaj, datum, povrch, kolo, vítěz, poražený, skóre, body v žebříčku. Kurzy ani esa nemá.
Do roku 2024 je datum začátek turnaje, od roku 2025 skutečný den zápasu.
"""
import csv
import io
import os
import re
import unicodedata
import urllib.error
import urllib.request
from datetime import date, datetime, timezone

BASE = "https://media.githubusercontent.com/media/LuckyLoser91/TennisCourtLog/main"
CACHE = os.path.join(os.environ.get("BOT_CACHE_DIR", "cache"), "tenis")
TOURS = ("ATP", "WTA")
ROUNDS = {r: i for i, r in enumerate(("RR", "R128", "R64", "R32", "R16", "QF", "SF", "BR", "F"))}
LEVELS = {"GRAND SLAM": "Grand Slam", "MASTERS 1000": "1000", "ATP 1000": "1000", "WTA1000": "1000", "WTA 1000": "1000", "PM": "1000"}


def _text(tour, year, fresh):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"{tour.lower()}_{year}.csv")
    age = datetime.now(timezone.utc).timestamp() - os.path.getmtime(path) if os.path.exists(path) else None
    if age is None or (fresh and age > 20 * 3600):
        t = tour.lower()
        req = urllib.request.Request(f"{BASE}/tennis_{t}/{t}_matches_{year}.csv", headers={"User-Agent": "betting-bot (personal use)"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
            if b"winner_name" not in raw[:400]:
                raise ValueError("neočekávaný obsah")
            with open(path, "wb") as f:
                f.write(raw)
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            print(f"  ! tenis {tour} {year}: {e}")   # když už soubor máme, použije se starší
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def norm(name):
    s = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z ]", " ", s).split())


def _day(s):
    y, m, d = re.split(r"[-/]", s.strip())[:3]
    return date(int(y), int(m), int(d))


def parse_score(score):
    """'7-6(5) 2-0 RET' -> ([(7, 6), (2, 0)], False)"""
    sets = [(int(a), int(b)) for a, b in re.findall(r"(?<![\d\[])(\d{1,2})-(\d{1,2})", re.sub(r"\(\d+\)|\[.*?\]", "", score or ""))]
    return sets, not re.search(r"[A-Za-z]", score or "")


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def parse(text, tour):
    out = []
    for r in csv.DictReader(io.StringIO(text)):
        try:
            day = _day(r["tourney_date"])
        except (ValueError, TypeError, KeyError):
            continue
        sets, clean = parse_score(r.get("score"))
        bo = 5 if (r.get("best_of") or "").startswith("5") else 3
        won = sum(a > b for a, b in sets)
        lost = sum(b > a for a, b in sets)
        out.append({"tour": tour, "date": day, "tournament": r["tourney_name"], "level": LEVELS.get((r.get("tourney_level") or "").upper(), "ostatní"),
                    "surface": (r.get("surface") or "Hard").title(), "round": r.get("round") or "", "bo": bo,
                    "w": norm(r["winner_name"]), "l": norm(r["loser_name"]), "w_pts": _f(r.get("winner_rank_points")), "l_pts": _f(r.get("loser_rank_points")),
                    "sets": sets, "done": clean and won == bo // 2 + 1 and lost < won})
    return out


def load(first, today, tours=TOURS):
    """Všechny zápasy od roku first, seřazené podle data a kola. Starší roky z cache, poslední dva stahuje jednou denně."""
    out = []
    for tour in tours:
        for y in range(first, today.year + 1):
            ms = parse(_text(tour, y, fresh=y >= today.year - (today.month == 1)), tour)
            out += ms
    out.sort(key=lambda m: (m["date"], m["tour"], m["tournament"], ROUNDS.get(m["round"], 0)))
    if out:
        print(f"  tenis: {len(out)} zápasů {first}–{today.year}, poslední {out[-1]['date']}")
    return out
