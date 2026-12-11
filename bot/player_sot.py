"""Střely na branku a góly jednotlivých hráčů zápas po zápase z cache API-Football (cache/af_<id>.json).

Free tarif dává detaily jen čerstvě odehraných zápasů, bot si je každý den ukládá, takže historie
hráčů se nabaluje postupně (od 10. 12. 2026). Tip na hráče až od MIN_APPS odehraných zápasů.
"""
import glob
import json
import os

from .scorers import _strict

CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
MIN_APPS = 5


def load():
    """{team_id: {"name": jméno týmu, "players": {pid: {"name", "games": [(datum, sot, góly), …] od nejnovějšího}}}}"""
    teams = {}
    for path in glob.glob(os.path.join(CACHE_DIR, "af_[0-9]*.json")):
        try:
            with open(path, encoding="utf-8") as f:
                fx = json.load(f)
        except (OSError, ValueError):
            continue
        date = ((fx.get("fixture") or {}).get("date") or "")[:10]
        for block in fx.get("players") or []:
            team = block.get("team") or {}
            t = teams.setdefault(team.get("id"), {"name": team.get("name") or "", "players": {}})
            for p in block.get("players") or []:
                st = (p.get("statistics") or [{}])[0]
                if not (st.get("games") or {}).get("minutes"):
                    continue
                pid = (p.get("player") or {}).get("id")
                d = t["players"].setdefault(pid, {"name": (p.get("player") or {}).get("name") or "?", "games": []})
                sot = (st.get("shots") or {}).get("on") or 0
                goals = (st.get("goals") or {}).get("total") or 0
                d["games"].append((date, int(sot), int(goals)))
    for t in teams.values():
        for d in t["players"].values():
            d["games"].sort(reverse=True)
    return teams


def for_team(db, team_id=None, *names):
    """Hráči týmu podle id z API-Football, jinak podle jména (přísné párování)."""
    t = db.get(team_id) if team_id is not None else None
    if t is None and names:
        by_name = {v["name"]: [{"tid": k}] for k, v in db.items() if v["name"]}
        hit = _strict(list(names), by_name)
        t = db.get(by_name[hit][0]["tid"]) if hit else None
    if not t:
        return []
    out = []
    for pid, d in t["players"].items():
        g = d["games"]
        if not g:
            continue
        out.append({"id": pid, "name": d["name"], "apps": len(g),
                    "sot": [x[1] for x in g], "goals": [x[2] for x in g]})
    return sorted(out, key=lambda p: (sum(p["sot"]) / p["apps"], p["apps"]), reverse=True)
