"""Stahování dat z veřejného (neoficiálního) JSON rozhraní ESPN. Bez klíče, zdarma."""
import json
import os
import time
import urllib.error
import urllib.request

BASE = "https://site.api.espn.com/apis/site/v2/sports/soccer"
CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
UA = "Mozilla/5.0 (compatible; betting-bot/1.0)"


def _get(url, retries=3):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            last = e
        except Exception as e:  # síť, timeout, rozbitý JSON
            last = e
        time.sleep(1.5 * (attempt + 1))
    print(f"  ! nepodařilo se stáhnout {url}: {last}")
    return None


def scoreboard(league, start, end):
    """Zápasy soutěže mezi daty (date objekty)."""
    url = f"{BASE}/{league}/scoreboard?dates={start:%Y%m%d}-{end:%Y%m%d}&limit=1000"
    data = _get(url)
    if not data:
        return []
    return data.get("events", []) or []


def summary(league, event_id, finished):
    """Detail zápasu. Odehrané zápasy se ukládají do cache, nemění se."""
    path = os.path.join(CACHE_DIR, f"{event_id}.json")
    if finished and os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    data = _get(f"{BASE}/{league}/summary?event={event_id}")
    time.sleep(0.15)
    if data and finished:
        os.makedirs(CACHE_DIR, exist_ok=True)
        slim = {"boxscore": data.get("boxscore"), "rosters": data.get("rosters")}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(slim, f)
        return slim
    return data


# ---------- parsování ----------

def _num(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None


def parse_event(ev, league):
    comp = (ev.get("competitions") or [{}])[0]
    teams = {c.get("homeAway"): c for c in comp.get("competitors", [])}
    home, away = teams.get("home"), teams.get("away")
    if not home or not away:
        return None
    status = (ev.get("status") or comp.get("status") or {}).get("type", {})
    odds = (comp.get("odds") or [{}])[0] if comp.get("odds") else {}
    return {
        "id": ev.get("id"),
        "league": league,
        "date": ev.get("date"),
        "state": status.get("state"),          # pre / in / post
        "completed": bool(status.get("completed")),
        "home_id": home["team"]["id"],
        "away_id": away["team"]["id"],
        "home": home["team"].get("displayName") or home["team"].get("name"),
        "away": away["team"].get("displayName") or away["team"].get("name"),
        "home_score": _num(home.get("score")),
        "away_score": _num(away.get("score")),
        "odds_over_under": _num(odds.get("overUnder")),
        "odds_details": odds.get("details"),
    }


def _stat(stats, *names):
    for s in stats or []:
        if s.get("name") in names:
            v = s.get("value")
            if v is None:
                v = s.get("displayValue")
            return _num(v)
    return None


def parse_summary(data):
    """Vrátí {team_id: {corners, yellow, sot}} a {team_id: [hráči se statistikou]}."""
    teams, players = {}, {}
    if not data:
        return teams, players
    for t in (data.get("boxscore") or {}).get("teams", []) or []:
        tid = (t.get("team") or {}).get("id")
        st = t.get("statistics")
        teams[tid] = {
            "corners": _stat(st, "wonCorners", "cornerKicks", "corners"),
            "yellow": _stat(st, "yellowCards"),
            "sot": _stat(st, "shotsOnTarget", "shotsOnGoal"),
        }
    for r in data.get("rosters", []) or []:
        tid = (r.get("team") or {}).get("id")
        lst = []
        for p in r.get("roster", []) or []:
            played = p.get("starter") or p.get("subbedIn")
            if isinstance(played, dict):
                played = played.get("didSub") or played.get("value")
            if not played:
                continue
            sot = _stat(p.get("stats"), "shotsOnTarget", "shotsOnGoal")
            if sot is None:
                continue
            ath = p.get("athlete") or {}
            lst.append({"id": ath.get("id"), "name": ath.get("displayName") or ath.get("shortName"),
                        "sot": sot, "goals": _stat(p.get("stats"), "totalGoals", "goals") or 0})
        players[tid] = lst
    return teams, players
