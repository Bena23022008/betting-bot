"""Záložní zdroj: football-data.org (free, klíč FOOTBALL_DATA_KEY).
Má jen výsledky zápasů, takže z pravidel fungují jen tipy na góly."""
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta

BASE = "https://api.football-data.org/v4"
COMPETITIONS = {
    "PL": "Premier League", "SA": "Serie A", "PD": "La Liga", "BL1": "Bundesliga",
    "FL1": "Ligue 1", "DED": "Eredivisie", "PPL": "Liga Portugal",
    "CL": "Liga mistrů", "EC": "Mistrovství Evropy", "WC": "Mistrovství světa",
}


def _get(key, path, **params):
    q = "&".join(f"{k}={v}" for k, v in params.items())
    req = urllib.request.Request(f"{BASE}/{path}?{q}", headers={"X-Auth-Token": key})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:  # free: 10 dotazů za minutu
                time.sleep(65)
                continue
            raise RuntimeError(f"football-data.org {e.code}: {e.read()[:200]!r}")
    raise RuntimeError("football-data.org: opakovaně překročen limit")


def _to_match(m):
    ft = (m.get("score") or {}).get("fullTime") or {}
    return {
        "id": m["id"], "date": m["utcDate"], "status": m.get("status"),
        "code": (m.get("competition") or {}).get("code"),
        "home_id": m["homeTeam"]["id"], "away_id": m["awayTeam"]["id"],
        "home": m["homeTeam"].get("shortName") or m["homeTeam"].get("name"),
        "away": m["awayTeam"].get("shortName") or m["awayTeam"].get("name"),
        "home_score": ft.get("home"), "away_score": ft.get("away"),
        "stats": {}, "players": {},
    }


def collect(key, today, history_days, last_n):
    """Vrátí (nadcházející zápasy, historie po týmech)."""
    comps = ",".join(COMPETITIONS)
    upcoming = []
    for m in _get(key, "matches", competitions=comps, dateFrom=today.isoformat(),
                  dateTo=(today + timedelta(days=1)).isoformat()).get("matches", []):
        x = _to_match(m)
        if x["status"] in ("SCHEDULED", "TIMED"):
            x["competition"] = COMPETITIONS.get(x["code"], x["code"])
            upcoming.append(x)

    finished = {}
    end = today - timedelta(days=1)
    start = today - timedelta(days=history_days)
    cur = start
    while cur <= end:  # API dovolí max. 10 dní na dotaz
        stop = min(end, cur + timedelta(days=9))
        for m in _get(key, "matches", competitions=comps, dateFrom=cur.isoformat(),
                      dateTo=stop.isoformat(), status="FINISHED").get("matches", []):
            finished[m["id"]] = _to_match(m)
        cur = stop + timedelta(days=1)
        time.sleep(6.5)

    team_hist = {}
    for x in sorted(finished.values(), key=lambda x: x["date"], reverse=True):
        for t in (x["home_id"], x["away_id"]):
            lst = team_hist.setdefault(t, [])
            if len(lst) < last_n:
                lst.append(x)
    upcoming.sort(key=lambda m: m["date"])
    return upcoming, team_hist
