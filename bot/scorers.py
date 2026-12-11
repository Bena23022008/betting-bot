"""Střelci: tabulky střelců za celou sezónu z football-data.org (free, klíč FOOTBALL_DATA_KEY).

- 1 dotaz na soutěž a den (free limit 10/min), výsledek se drží v cache/fdorg_scorers.json.
- Každý den se uloží snímek (hráč -> góly, zápasy). Z rozdílů snímků se postupně skládá forma hráče
  (kolik gólů dal v posledních 5 zápasech). Dokud snímky nejsou, formu hráče ověřuje AI v kroku 2.
"""
import json
import os
import time
import urllib.error
import urllib.request

import difflib
import re
import unicodedata

from .names import STOP, full_name

BASE = "https://api.football-data.org/v4"
CODES = ["PL", "PD", "BL1", "SA", "FL1", "DED", "PPL", "CL"]
CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
PATH = os.path.join(CACHE_DIR, "fdorg_scorers.json")
SNAP_KEEP = 60  # dní snímků


def _get(key, path):
    req = urllib.request.Request(f"{BASE}/{path}", headers={"X-Auth-Token": key})
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(65)
                continue
            raise RuntimeError(f"football-data.org {e.code}: {e.read()[:200]!r}")
    raise RuntimeError("football-data.org: opakovaně překročen limit")


def load(key, day):
    """Vrací {"teams": {název týmu: [hráči]}, "snaps": {...}}. day = ISO datum (klíč snímku)."""
    try:
        with open(PATH, encoding="utf-8") as f:
            db = json.load(f)
    except (OSError, ValueError):
        db = {}
    if db.get("day") == day and db.get("teams"):
        return db
    teams = {}
    for code in CODES:
        try:
            data = _get(key, f"competitions/{code}/scorers?limit=100")
        except Exception as e:
            print(f"  ! střelci {code}: {e}")
            continue
        played = {}
        if any(not s.get("playedMatches") for s in data.get("scorers", [])):
            try:  # bez počtu zápasů hráče vezmu odehrané zápasy týmu (opatrnější odhad)
                time.sleep(6.5)
                for st in _get(key, f"competitions/{code}/standings").get("standings", []):
                    if st.get("type") == "TOTAL":
                        played = {r["team"]["id"]: r.get("playedGames") for r in st.get("table", [])}
            except Exception as e:
                print(f"  ! tabulka {code}: {e}")
        for s in data.get("scorers", []):
            t, p = s.get("team") or {}, s.get("player") or {}
            names = [x for x in (t.get("shortName"), t.get("name")) if x]
            if not names or not p.get("name"):
                continue
            row = {"id": p.get("id"), "tid": t.get("id"), "team": t.get("name"), "name": p["name"], "goals": s.get("goals") or 0,
                   "apps": s.get("playedMatches") or played.get(t.get("id")) or 0, "pens": s.get("penalties") or 0, "comp": code}
            for n in names:
                teams.setdefault(code, {}).setdefault(n, []).append(row)
        print(f"  střelci {code}: {len(data.get('scorers', []))} hráčů")
        time.sleep(6.5)
    if not teams:
        return db
    snaps = db.get("snaps", {})
    snaps[day] = {str(p["id"]): [p["goals"], p["apps"]]
                  for code, by_team in teams.items() if code != "CL" for lst in by_team.values() for p in lst}
    for d in sorted(snaps)[:-SNAP_KEEP]:
        snaps.pop(d)
    db = {"day": day, "teams": teams, "snaps": snaps}
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)
    return db


def recent_form(db, pid, n=5):
    """Góly hráče v posledních n zápasech podle denních snímků: (góly, zápasy) nebo None, když snímků není dost."""
    seq = [v for _, s in sorted(db.get("snaps", {}).items()) if (v := s.get(str(pid)))]
    if len(seq) < 2:
        return None
    cur = seq[-1]
    older = [v for v in seq if v[1] <= cur[1] - n]
    if not older:
        return None
    base = older[-1]
    return cur[0] - base[0], cur[1] - base[1]


DIV_CODE = {"E0": "PL", "SP1": "PD", "D1": "BL1", "I1": "SA", "F1": "FL1", "N1": "DED", "P1": "PPL"}


def code_for(m):
    """Kód soutěže football-data.org pro zápas (domácí liga podle football-data.co.uk, jinak Liga mistrů)."""
    if m.get("fduk_div"):
        return DIV_CODE.get(m["fduk_div"])
    if "mistr" in (m.get("competition") or "").lower() or "champions" in (m.get("competition") or "").lower():
        return "CL"
    return None


def _plain(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join(w for w in re.split(r"[\s\-\.']+", s) if w and w not in STOP)


def _strict(queries, by_team):
    """Přísné párování týmu: přesná shoda, jinak jednoznačná podshoda, jinak velmi blízká shoda.
    Když by to mohl být víc než jeden tým (např. Paris FC × Paris Saint-Germain), radši nic."""
    cands = {name: _plain(name) for name in by_team}
    tid = lambda name: (by_team[name][0].get("tid") if by_team[name] else name)
    qs = [_plain(q) for q in queries if q]
    for q in qs:
        hit = {tid(n): n for n, c in cands.items() if c == q}
        if len(hit) == 1:
            return next(iter(hit.values()))
    for q in qs:
        hit = {tid(n): n for n, c in cands.items() if c and q and (c in q.split() or q in c.split()
                                                                  or (len(c) > 4 and c in q) or (len(q) > 4 and q in c))}
        if len(hit) == 1:
            return next(iter(hit.values()))
    for q in qs:
        close = difflib.get_close_matches(q, list(cands.values()), n=3, cutoff=0.8)
        hit = {tid(n): n for n, c in cands.items() if c in close}
        if len(hit) == 1:
            return next(iter(hit.values()))
    return None


def for_team(db, code, *names):
    by_team = ((db or {}).get("teams") or {}).get(code) or {}
    hit = _strict([*names, *(full_name(n) for n in names if n)], by_team) if by_team else None
    lst = by_team.get(hit, []) if hit else []
    return hit, sorted(lst, key=lambda p: (p["goals"] / max(p["apps"], 1), p["goals"]), reverse=True)
