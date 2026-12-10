"""Klient pro API-Football (v3.football.api-sports.io). Klíč v proměnné API_FOOTBALL_KEY.

Free tarif: 100 dotazů denně, proto se šetří:
- zápasy dne = 1 dotaz na den (všechny soutěže najednou),
- posledních N zápasů týmu = 1 dotaz na tým,
- detaily odehraných zápasů (rohy, karty, střely hráčů) po 20 kusech v jednom dotazu
  a ukládají se do cache, takže se stahují jen jednou.
"""
import json
import os
import time
import urllib.parse
import urllib.request

BASE = "https://v3.football.api-sports.io"
CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
FINISHED = {"FT", "AET", "PEN", "AWD", "WO"}


class Budget:
    def __init__(self, limit):
        self.limit = limit
        self.used = 0
        self.remaining = None  # podle hlavičky API

    def can(self, n=1):
        if self.remaining is not None and self.remaining - n < 0:
            return False
        return self.used + n <= self.limit


class PlanError(Exception):
    pass


class Client:
    def __init__(self, key, budget):
        self.key = key
        self.budget = budget
        self._last = 0.0

    def get(self, path, **params):
        if not self.budget.can():
            raise RuntimeError("došel denní limit dotazů")
        # free tarif: max ~10 dotazů za minutu
        wait = 6.5 - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url, headers={"x-apisports-key": self.key})
        with urllib.request.urlopen(req, timeout=40) as r:
            rem = r.headers.get("x-ratelimit-requests-remaining")
            data = json.loads(r.read().decode("utf-8"))
        self._last = time.time()
        self.budget.used += 1
        if rem is not None:
            try:
                self.budget.remaining = int(rem)
            except ValueError:
                pass
        errors = data.get("errors")
        if errors:
            msg = json.dumps(errors, ensure_ascii=False)
            if "plan" in msg.lower() or "season" in msg.lower():
                raise PlanError(msg)
            raise RuntimeError(f"API chyba {path}: {msg}")
        return data.get("response", [])

    # --- dotazy ---
    def fixtures_on(self, date_str, tz, cache=False):
        """Všechny zápasy dne. Minulé dny se ukládají do cache (už se nemění)."""
        p = os.path.join(CACHE_DIR, f"af_date_{date_str}.json")
        if cache and os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        resp = self.get("fixtures", date=date_str, timezone=tz)
        if cache:
            os.makedirs(CACHE_DIR, exist_ok=True)
            slim = [{k: fx.get(k) for k in ("fixture", "league", "teams", "goals", "score")} for fx in resp]
            with open(p, "w", encoding="utf-8") as f:
                json.dump(slim, f)
        return resp

    def team_recent(self, team_id, season, date_from, date_to):
        """Odehrané zápasy týmu v sezóně mezi daty (free tarif nepovoluje parametr last)."""
        return self.get("fixtures", team=team_id, season=season,
                        **{"from": date_from, "to": date_to})

    def details(self, ids):
        """Detaily odehraných zápasů, z cache nebo po 20 v jednom dotazu."""
        out, missing = {}, []
        os.makedirs(CACHE_DIR, exist_ok=True)
        for fid in ids:
            p = os.path.join(CACHE_DIR, f"af_{fid}.json")
            if os.path.exists(p):
                with open(p, encoding="utf-8") as f:
                    out[fid] = json.load(f)
            else:
                missing.append(fid)
        # free tarif nepovoluje ids=…, proto po jednom (id=…), 1 dotaz na zápas
        for i, fid_req in enumerate(missing):
            if not self.budget.can():
                print(f"  ! limit dotazů: {len(missing) - i} detailů nestaženo")
                break
            for fx in self.get("fixtures", id=fid_req):
                fid = fx["fixture"]["id"]
                slim = {k: fx.get(k) for k in ("fixture", "league", "teams", "goals", "score", "statistics", "players")}
                out[fid] = slim
                if (fx["fixture"].get("status") or {}).get("short") in FINISHED:
                    with open(os.path.join(CACHE_DIR, f"af_{fid}.json"), "w", encoding="utf-8") as f:
                        json.dump(slim, f)
        return out


# ---------- převod na formát, se kterým pracují pravidla ----------

def _n(v):
    if v is None:
        return None
    try:
        return float(str(v).rstrip("%"))
    except ValueError:
        return None


def to_match(fx):
    f, t, g = fx["fixture"], fx["teams"], fx.get("goals") or {}
    ht = ((fx.get("score") or {}).get("halftime")) or {}
    return {
        "id": f["id"],
        "league": (fx.get("league") or {}).get("id"),
        "season": (fx.get("league") or {}).get("season"),
        "date": f["date"],
        "status": (f.get("status") or {}).get("short"),
        "home_id": t["home"]["id"], "away_id": t["away"]["id"],
        "home": t["home"]["name"], "away": t["away"]["name"],
        "home_score": _n(g.get("home")), "away_score": _n(g.get("away")),
        "ht_home": _n(ht.get("home")), "ht_away": _n(ht.get("away")),
        "odds_over_under": None,
    }


def add_details(match, fx):
    stats, players = {}, {}
    for block in fx.get("statistics") or []:
        tid = block["team"]["id"]
        vals = {s.get("type"): s.get("value") for s in block.get("statistics") or []}
        stats[tid] = {
            "corners": _n(vals.get("Corner Kicks")) if vals.get("Corner Kicks") is not None else (0.0 if vals else None),
            "yellow": _n(vals.get("Yellow Cards")) if vals.get("Yellow Cards") is not None else (0.0 if vals else None),
            "sot": _n(vals.get("Shots on Goal")),
            "fouls": _n(vals.get("Fouls")),
        }
    for block in fx.get("players") or []:
        tid = block["team"]["id"]
        lst = []
        for p in block.get("players") or []:
            st = (p.get("statistics") or [{}])[0]
            mins = (st.get("games") or {}).get("minutes")
            if not mins:
                continue
            lst.append({"id": p["player"]["id"], "name": p["player"]["name"],
                        "sot": _n((st.get("shots") or {}).get("on")) or 0.0,
                        "goals": _n((st.get("goals") or {}).get("total")) or 0.0})
        players[tid] = lst
    match["stats"], match["players"] = stats, players
    return match
