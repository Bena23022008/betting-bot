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
from datetime import datetime, timedelta, timezone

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


KEEP = ("minutes_played", "goals", "assists", "total_shots", "expected_goals", "expected_assists", "chances_created",
        "rating", "touches", "dribbles", "offsides")
KEEP_PARTS = ("foul", "card", "shot", "offside", "tackle", "duel", "dribbl", "cross")


def _stats(line):
    st = {}
    for grp in line.get("stats") or []:
        for v in (grp.get("stats") or {}).values():
            if isinstance(v, dict) and v.get("key"):
                k = v["key"]
                if k in KEEP or any(x in k for x in KEEP_PARTS):
                    val = (v.get("stat") or {}).get("value")
                    if isinstance(val, (int, float)):
                        st[k] = val
    return st


def _events(j):
    data = j.get("data", j) if isinstance(j, dict) else j
    evs = _items(data) if not isinstance(data, list) else data
    if isinstance(data, dict) and not evs:
        for k in ("events", "timeline"):
            if isinstance(data.get(k), list):
                evs = data[k]
    return [e for e in evs if isinstance(e, dict)]


def _pid(x):
    if isinstance(x, dict):
        return str(_g(x, "id", "player_id") or "")
    return str(x or "")


def _fetch_match(api, info):
    """Na zápas 3 dotazy: hráči (statistiky), střely, události (karty, střídání)."""
    pl = api.get(f"matches/{info['id']}/players")
    api.show("players", pl)
    sh = api.get(f"matches/{info['id']}/shots")
    ev = api.get(f"matches/{info['id']}/events")
    api.show("events", ev)
    players = {}
    for line in _items(pl):
        p = line.get("player") or {}
        pid = _pid(p)
        if not pid:
            continue
        st = _stats(line)
        if not st.get("minutes_played"):
            continue  # nenastoupil
        players[pid] = {"name": _g(p, "name") or "?", "tid": str(_g(line, "team_id")), "st": st,
                        "sot": 0, "off": 0, "blk": 0, "shots": 0, "yc": 0, "rc": 0, "sub": 0}
    data = sh.get("data", sh) if isinstance(sh, dict) else {}
    shots = [x for per in (data.get("periods") or []) for x in (per.get("shots") or [])] or _items(sh)
    team_sh = {}
    for s in shots:
        if s.get("is_own_goal"):
            continue
        pid = _pid(s.get("player")) or str(_g(s, "player_id") or "")
        tid = str(_g(s, "team_id"))
        ev_t = str(s.get("event_type") or "").lower()
        on = bool(s.get("is_on_target")) and not s.get("is_blocked") and ev_t in ("goal", "attemptsaved")
        t = team_sh.setdefault(tid, [0, 0])
        t[0] += 1
        t[1] += 1 if on else 0
        d = players.get(pid)
        if not d:
            continue
        d["shots"] += 1
        if on:
            d["sot"] += 1
        elif s.get("is_blocked"):
            d["blk"] += 1
        else:
            d["off"] += 1  # mimo branku / tyč
    seen_cards = set()  # 20. 12.: Getafe–Levante ukázalo 14 karet místo 7 → stejná karta v událostech dvakrát
    for e in _events(ev):
        typ = str(_g(e, "type", "event_type", "kind") or "").lower().replace("_", "").replace(" ", "")
        if typ in ("yellowcard", "redcard", "card"):
            cpid = _pid(e.get("player")) or str(_g(e, "player_id") or "")
            is_red = typ == "redcard" or "red" in str(_g(e, "card", "card_type", "color") or "").lower()
            key = (cpid, is_red, str(_g(e, "minute", "min", "time") or ""))
            if key in seen_cards:
                continue
            seen_cards.add(key)
            d = players.get(cpid)
            if d:
                if typ == "redcard" or "red" in str(_g(e, "card", "card_type", "color") or "").lower():
                    d["rc"] += 1
                else:
                    d["yc"] += 1
        elif typ in ("substitution", "sub"):
            d = players.get(_pid(e.get("sub_in_player")) or str(_g(e, "sub_in_player_id") or ""))
            if d:
                d["sub"] = 1
    return {"date": info["date"], "teams": info["teams"], "players": players, "team_shots": team_sh}


def upcoming(key, days=2, strict=False):
    """Nadcházející zápasy sledovaných soutěží s předpokládanou/potvrzenou sestavou.
    strict=True: výpadek zdroje vyhodí chybu místo neúplného seznamu.
    Vrací seznam {id, date, time_utc, teams{tid: jméno}, home, away, lineup{tid: [pid…]}, confirmed}."""
    api = Pitch(key)
    out = []
    try:
        for lg in _cached_leagues(api):
            j = api.get(f"leagues/{lg['id']}/matches", status="upcoming")
            for m in _items(j)[:40]:
                info = _match_info(m)
                if not info["id"] or not info["date"]:
                    continue
                if info["date"] > (datetime.now(timezone.utc).date() + timedelta(days=days)).isoformat():
                    continue
                home, away = _team(_g(m, "home", "home_team") or {}), _team(_g(m, "away", "away_team") or {})
                info.update(home=home[1], away=away[1], home_id=str(home[0]), away_id=str(away[0]),
                            time_utc=_g(m, "time_utc"), league=lg["name"], lineup={}, confirmed=False)
                try:
                    lu = api.get(f"matches/{info['id']}/lineups")
                    api.show("lineups", lu)
                    data = lu.get("data", lu) if isinstance(lu, dict) else {}
                    for side, tid in (("home", info["home_id"]), ("away", info["away_id"])):
                        sheet = data.get(side) or {}
                        starters = sheet.get("starters") or []
                        info["lineup"][tid] = [_pid(x.get("player") if isinstance(x.get("player"), dict) else x) for x in starters]
                        info.setdefault("gk", []).extend(_pid(x) for x in starters if x.get("position_id") == 11)
                        info["lineup_names_" + side] = [str(_g(x.get("player") if isinstance(x.get("player"), dict) else x, "name") or "") for x in starters]
                        info["confirmed"] = info["confirmed"] or bool(sheet.get("confirmed"))
                except RuntimeError as e:
                    print(f"  ! sestava {info['id']}: {e}")
                out.append(info)
    except RuntimeError as e:
        if strict:
            raise
        print(f"  ! PitchAPI nadcházející: {e}")
    print(f"PitchAPI: {len(out)} nadcházejících zápasů se sestavou, dotazů {api.used}")
    return out


def _cached_leagues(api):
    p = os.path.join(CACHE_DIR, "pitchv5_leagues.json")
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
                path = os.path.join(CACHE_DIR, f"pitchv5_{info['id']}.json")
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


def _fouls(st):
    for k, v in st.items():
        if "foul" in k and not any(x in k for x in ("was", "won", "drawn", "suffer")):
            return v
    return None


def load():
    """Hráčská data ze všech uložených zápasů PitchAPI.
    {"p:<tid>": {"name", "players": {pid: {"name", "games": [(datum, sot, góly, detail), …]}}, "conc": [(střely, sot) soupeře]}}
    detail = {min, start, goals, assists, shots, sot, off, blk, yc, rc, fouls, opp}"""
    teams = {}
    for path in glob.glob(os.path.join(CACHE_DIR, "pitchv5_m_*.json")):
        try:
            with open(path, encoding="utf-8") as f:
                m = json.load(f)
        except (OSError, ValueError):
            continue
        tids = list((m.get("teams") or {}).keys())
        ts = m.get("team_shots") or {}
        for tid in tids:
            opp = next((x for x in tids if x != tid), None)
            t = teams.setdefault(f"p:{tid}", {"name": (m.get("teams") or {}).get(tid) or "", "players": {}, "conc": []})
            if opp in ts:
                t["conc"].append((m.get("date") or "", ts[opp][0], ts[opp][1]))
        for pid, p in (m.get("players") or {}).items():
            tid = p.get("tid")
            t = teams.setdefault(f"p:{tid}", {"name": (m.get("teams") or {}).get(tid) or "", "players": {}, "conc": []})
            st = p.get("st") or {}
            opp = next((x for x in tids if x != tid), None)
            det = {"min": st.get("minutes_played") or 0, "start": 0 if p.get("sub") else 1,
                   "goals": int(st.get("goals") or 0), "assists": int(st.get("assists") or 0),
                   "shots": int(p.get("shots") or 0), "sot": int(p.get("sot") or 0), "off": int(p.get("off") or 0),
                   "blk": int(p.get("blk") or 0), "yc": int(p.get("yc") or 0), "rc": int(p.get("rc") or 0),
                   "fouls": _fouls(st), "opp": f"p:{opp}"}
            d = t["players"].setdefault(pid, {"name": p.get("name") or "?", "games": []})
            d["games"].append((m.get("date") or "", det["sot"], det["goals"], det))
    for t in teams.values():
        t["conc"].sort(reverse=True)
        for d in t["players"].values():
            d["games"].sort(key=lambda g: g[0], reverse=True)
    return teams
