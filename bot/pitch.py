"""Střely na branku a góly hráčů za celou sezónu z PitchAPI (pitchapi.dev, free 15 000 dotazů/den,
klíč PITCHAPI_KEY). Podmínky: data lze použít na cokoliv, i zveřejnit odvozené výsledky.

Na zápas 2 dotazy: /matches/{id}/players (kdo hrál) a /matches/{id}/shots (střely s is_on_target).
Odehrané zápasy se ukládají do cache/pitch_<id>.json, takže se stahují jen jednou.
Výstup má stejný tvar jako player_sot.load(): {klíč týmu: {"name", "players": {pid: {"name", "games"}}}}.
"""
import glob
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE = "https://api.pitchapi.dev/v1"
CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
MAX_REQ = int(os.environ.get("PITCH_MAX_REQ", "6000"))

# naše soutěže -> (název, země) jak je asi pojmenuje PitchAPI; párování je volné (obsahuje)
WANTED = [  # (část názvu, kódy zemí; prázdné = jakákoliv)
    ("premier league", {"ENG"}), ("laliga", {"ESP"}), ("la liga", {"ESP"}), ("bundesliga", {"GER", "DEU"}),
    ("serie a", {"ITA"}), ("ligue 1", {"FRA"}), ("eredivisie", {"NED", "NLD"}), ("liga portugal", {"POR", "PRT"}),
    ("primeira liga", {"POR", "PRT"}), ("pro league", {"BEL"}), ("first division a", {"BEL"}),
    ("super lig", {"TUR"}), ("süper lig", {"TUR"}), ("1. liga", {"CZE"}), ("chance liga", {"CZE"}),
    ("champions league", set()), ("europa league", set()), ("conference league", set()),
]


class Pitch:
    def __init__(self, key):
        self.key, self.used = key.strip(), 0
        self.debug_left = 6

    def get(self, path, **params):
        if self.used >= MAX_REQ:
            raise RuntimeError("limit dotazů pro tento běh")
        q = "&".join(f"{k}={urllib.request.quote(str(v))}" for k, v in params.items())
        req = urllib.request.Request(f"{BASE}/{path}" + (f"?{q}" if q else ""),
                                     headers={"X-API-KEY": self.key, "User-Agent": "betting-bot/1.0"})
        for attempt in range(4):
            try:
                self.used += 1
                with urllib.request.urlopen(req, timeout=40) as r:
                    return json.loads(r.read().decode("utf-8"))
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(5 * (attempt + 1))
                    continue
                raise RuntimeError(f"PitchAPI {path} {e.code}: {e.read()[:200]!r}")
        raise RuntimeError(f"PitchAPI {path}: opakovaně 429")

    def show(self, label, j):
        """Na prvních pár odpovědí vypíše tvar dat do logu (kvůli kontrole formátu)."""
        if self.debug_left > 0:
            self.debug_left -= 1
            print(f"  [PitchAPI {label}] {json.dumps(j, ensure_ascii=False)[:700]}")


def _items(j):
    """Seznam z odpovědi, ať je obálka jakákoliv ({data: […]}, {matches: […]}, […])."""
    if isinstance(j, list):
        return j
    if isinstance(j, dict):
        for k in ("data", "items", "results", "matches", "leagues", "players", "shots"):
            v = j.get(k)
            if isinstance(v, list):
                return v
            if isinstance(v, dict):
                inner = _items(v)
                if inner:
                    return inner
        for v in j.values():
            if isinstance(v, list) and v and isinstance(v[0], dict):
                return v
    return []


def _g(d, *keys):
    for k in keys:
        if isinstance(d, dict) and d.get(k) not in (None, ""):
            return d[k]
    return None


def _team(side):
    if isinstance(side, dict):
        return _g(side, "id", "team_id"), _g(side, "name", "short_name", "display_name")
    return None, None


def _match_info(m):
    home = _g(m, "home", "home_team", "homeTeam") or {}
    away = _g(m, "away", "away_team", "awayTeam") or {}
    (hid, hn), (aid, an) = _team(home), _team(away)
    hid = hid or _g(m, "home_team_id", "home_id")
    aid = aid or _g(m, "away_team_id", "away_id")
    hn = hn or _g(m, "home_team_name", "home_name")
    an = an or _g(m, "away_team_name", "away_name")
    date = str(_g(m, "time_utc", "date", "kickoff", "start_time") or "")[:10]
    return {"id": _g(m, "id", "match_id"), "date": date, "teams": {str(hid): hn, str(aid): an},
            "status": str(_g(m, "status") or "").lower()}


def _players(j, teams):
    """[(pid, jméno, tid)] ze sestavy zápasu; zvládne seznam řádků i rozdělení home/away."""
    out = []
    data = j.get("data", j) if isinstance(j, dict) else j
    groups = []
    if isinstance(data, dict) and any(k in data for k in ("home", "away")):
        ids = list(teams)
        for i, side in enumerate(("home", "away")):
            groups.append((ids[i] if i < len(ids) else None, _items(data.get(side)) or data.get(side) or []))
    else:
        groups.append((None, _items(data)))
    for tid, lst in groups:
        for line in lst if isinstance(lst, list) else []:
            p = line.get("player") if isinstance(line.get("player"), dict) else line
            pid, name = _g(p, "id", "player_id"), _g(p, "name", "player_name", "short_name")
            t = _g(line, "team_id") or _g(p, "team_id") or (_g(line.get("team"), "id") if isinstance(line.get("team"), dict) else None) or tid
            if pid is not None and name:
                out.append((str(pid), name, str(t)))
    return out


def _fetch_match(api, info):
    pl = api.get(f"matches/{info['id']}/players")
    api.show("players", pl)
    sh = api.get(f"matches/{info['id']}/shots")
    api.show("shots", sh)
    players = {}
    for line in _items(pl):
        p = line.get("player") or {}
        pid = str(_g(p, "id") or "")
        if not pid:
            continue
        st = {}
        for grp in line.get("stats") or []:
            for v in (grp.get("stats") or {}).values():
                if isinstance(v, dict) and v.get("key"):
                    st[v["key"]] = (v.get("stat") or {}).get("value")
        if st and not st.get("minutes_played"):
            continue  # nenastoupil
        players[pid] = {"name": _g(p, "name") or "?", "tid": str(_g(line, "team_id")), "sot": 0,
                        "goals": int(st.get("goals") or 0), "goals_from_stats": "goals" in st}
    data = sh.get("data", sh) if isinstance(sh, dict) else {}
    shots = [x for per in (data.get("periods") or []) for x in (per.get("shots") or [])] or _items(sh)
    for s in shots:
        p = s.get("player") or {}
        pid = str(_g(p, "id") or _g(s, "player_id") or "")
        if not pid:
            continue
        d = players.setdefault(pid, {"name": _g(p, "name") or "?", "tid": str(_g(s, "team_id")), "sot": 0, "goals": 0})
        if d.get("tid") in (None, "None"):
            d["tid"] = str(_g(s, "team_id"))
        own = bool(s.get("is_own_goal"))
        ev = str(s.get("event_type") or "").lower()
        # střela na branku = gól nebo chycená střela, ne zablokovaná obráncem (počítá se jako zblokovaná)
        if s.get("is_on_target") and not own and not s.get("is_blocked") and ev in ("goal", "attemptsaved"):
            d["sot"] += 1
        d.setdefault("raw", []).append([1 if s.get("is_on_target") else 0, 1 if s.get("is_blocked") else 0, ev[:12]])
        if str(s.get("event_type") or "").lower() == "goal" and not own and not d.get("goals_from_stats"):
            d["goals"] += 1
    return {"date": info["date"], "teams": info["teams"], "players": players}


def _cached_leagues(api):
    p = os.path.join(CACHE_DIR, "pitchv4_leagues.json")
    try:
        if time.time() - os.path.getmtime(p) < 7 * 86400:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
    except OSError:
        pass
    j = api.get("leagues")
    api.show("leagues", j)
    chosen = []
    for lg in _items(j):
        name = str(_g(lg, "name") or "").lower()
        cc = str(_g(lg, "country_code") or "").upper()
        for wn, codes in WANTED:
            rest = name.replace(wn, "", 1).strip()
            if wn in name and len(rest) <= 10 and not any(ch.isdigit() for ch in rest):
                if (not codes or cc in codes) and "women" not in name and "u2" not in name and "qualif" not in name and "challenger" not in name:
                    chosen.append({"id": _g(lg, "id"), "name": _g(lg, "name"), "country": cc})
                    break
    os.makedirs(CACHE_DIR, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(chosen, f, ensure_ascii=False)
    print("  PitchAPI soutěže: " + ", ".join(f"{c['name']} ({c['country']})" for c in chosen))
    return chosen


def sync(key):
    """Stáhne chybějící odehrané zápasy sledovaných soutěží (aktuální sezóna) do cache."""
    api = Pitch(key)
    os.makedirs(CACHE_DIR, exist_ok=True)
    new = 0
    try:
        for lg in _cached_leagues(api):
            j = api.get(f"leagues/{lg['id']}/matches", status="played")
            if api.debug_left > 0:
                api.show("matches", j)
            for m in _items(j):
                info = _match_info(m)
                if not info["id"]:
                    continue
                path = os.path.join(CACHE_DIR, f"pitchv4_{info['id']}.json")
                if os.path.exists(path):
                    continue
                try:
                    data = _fetch_match(api, info)
                except RuntimeError as e:
                    if "limit" in str(e):
                        raise
                    print(f"  ! PitchAPI zápas {info['id']}: {e}")
                    continue
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False)
                new += 1
    except RuntimeError as e:
        print(f"  ! PitchAPI: {e}")
    print(f"PitchAPI: nově staženo {new} zápasů, dotazů {api.used}")


def load():
    """Hráčská data ze všech uložených zápasů PitchAPI (stejný tvar jako player_sot.load)."""
    teams = {}
    for path in glob.glob(os.path.join(CACHE_DIR, "pitchv4_m_*.json")):
        try:
            with open(path, encoding="utf-8") as f:
                m = json.load(f)
        except (OSError, ValueError):
            continue
        for pid, p in (m.get("players") or {}).items():
            tid = p.get("tid")
            tname = (m.get("teams") or {}).get(tid) or ""
            t = teams.setdefault(f"p:{tid}", {"name": tname, "players": {}})
            if not t["name"] and tname:
                t["name"] = tname
            d = t["players"].setdefault(pid, {"name": p.get("name") or "?", "games": []})
            d["games"].append((m.get("date") or "", int(p.get("sot") or 0), int(p.get("goals") or 0)))
    for t in teams.values():
        for d in t["players"].values():
            d["games"].sort(reverse=True)
    return teams
