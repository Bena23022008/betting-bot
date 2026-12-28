"""Čtení odpovědi PitchAPI GET /v1/matches/{id}/live (tvar ověřen na živých zápasech 19. 12. 2026).

data: status (not_started/started/finished), live, clock{minute,display}, score_home/away,
home_team/away_team{id,name}, lineups{home,away}{starters,subs[{name,status,stats:[{key,title,value}]}]},
events[{type: goal|yellow_card|red_card|substitution, team_id, player{name}}],
stats[{key,title,home,away}] – klíče mj. corners, ShotsOnTarget, total_shots, fouls, yellow_cards, red_cards.
Po skončení zápasu API vrací prázdné stats → poslední živý snímek si ukládáme (live_posledni.json).
"""
import re

from .tickets import same_player

TEAM_KEYS = {"corners": "corners", "sot": "ShotsOnTarget", "shots": "total_shots", "fouls": "fouls",
             "yellow": "yellow_cards", "red": "red_cards"}


def _int(v):
    m = re.match(r"\s*(-?\d+)", str(v if v is not None else ""))
    return int(m.group(1)) if m else None


def team_stats(d):
    """{"corners": (domácí, hosté), …} z data.stats (jen celý zápas)."""
    by_key = {str(x.get("key")): x for x in d.get("stats") or []}
    out = {}
    for name, key in TEAM_KEYS.items():
        x = by_key.get(key)
        if x is not None:
            h, a = _int(x.get("home")), _int(x.get("away"))
            if h is not None or a is not None:
                out[name] = (h or 0, a or 0)
    return out


def side_of(d, team):
    for side in ("home", "away"):
        nm = (d.get(f"{side}_team") or {}).get("name") or ""
        if team and (same_player(nm, team) or team.lower() in nm.lower() or nm.lower() in team.lower()):
            return side
    return None


def _pstat(p, *patterns):
    for s in p.get("stats") or []:
        k, t = str(s.get("key") or ""), str(s.get("title") or "")
        for pat in patterns:
            if re.fullmatch(pat, k, re.I) or re.fullmatch(pat, t, re.I):
                return _int(s.get("value")) or 0
    return None


def player(d, name):
    for side in ("home", "away"):
        lu = (d.get("lineups") or {}).get(side) or {}
        for p in (lu.get("starters") or []) + (lu.get("subs") or []):
            if same_player(p.get("name"), name):
                return p
    return None


def cards(d):
    """Karty po týmech podle událostí (červená = 2, jak počítá Betano); jinak ze statistik."""
    ids = {(d.get("home_team") or {}).get("id"): 0, (d.get("away_team") or {}).get("id"): 1}
    c, any_ev = [0, 0], False
    for e in d.get("events") or []:
        t = str(e.get("type") or "")
        if t in ("yellow_card", "red_card", "second_yellow", "yellow_red_card") and e.get("team_id") in ids:
            any_ev = True
            c[ids[e["team_id"]]] += 2 if "red" in t else 1
    if any_ev:
        return tuple(c)
    ts = team_stats(d)
    if "yellow" in ts or "red" in ts:
        y, r = ts.get("yellow", (0, 0)), ts.get("red", (0, 0))
        return (y[0] + 2 * r[0], y[1] + 2 * r[1])
    return None


def value(d, leg):
    """Průběžná hodnota pro nohu tiketu; None = nejde zjistit; "void" = hráč není v sestavě."""
    mk = leg.get("market") or ""
    if mk.startswith("player_"):
        p = player(d, leg.get("player"))
        if p is None:
            confirmed = all(((d.get("lineups") or {}).get(s) or {}).get("confirmed") for s in ("home", "away"))
            return "void" if confirmed and d.get("lineups") else None
        if mk == "player_goal":
            goals = sum(1 for e in d.get("events") or [] if e.get("type") == "goal"
                        and same_player(((e.get("player") or {}).get("name")), leg.get("player")))
            return goals
        if mk == "player_sot":
            return _pstat(p, r"ShotsOnTarget", r"shots_on_target", r"Shots on target") or 0
        if mk == "player_shots":
            return _pstat(p, r"total_shots", r"Total shots", r"shots") or 0
        if mk == "player_fouls":
            return _pstat(p, r"fouls", r"Fouls committed") or 0
        return None
    if mk == "total_goals":
        h, a = _int(d.get("score_home")), _int(d.get("score_away"))
        return None if h is None else h + (a or 0)
    if mk.endswith("_cards"):
        c = cards(d)
    else:
        c = team_stats(d).get({"team_corners": "corners", "total_corners": "corners", "team_sot": "sot", "total_sot": "sot",
                                "total_fouls": "fouls"}.get(mk, ""))
    if c is None:
        return None
    if mk.startswith("total_"):
        return c[0] + c[1]
    s = side_of(d, leg.get("team"))
    return None if s is None else c[0 if s == "home" else 1]


def minute(d):
    return _int((d.get("clock") or {}).get("minute")) or 0
