"""Společný formát tiketů: data/<den>/tikety.json (větev data).

Píše ho AI úloha (16:12) nebo vlákno s uživatelem, čtou ho vyhodnocení (bilance), hlídání kurzů a kontrola sestav.

{
  "day": "2026-12-19",
  "tickets": [{"id": "T1", "name": "Jistotka", "legs": ["L1", "L2"], "stake": 100, "placed": null, "odds": null}],
  "legs": {
    "L1": {"match": "AC Milan – Como", "home": "AC Milan", "away": "Como", "league": "Serie A",
           "kickoff": "2026-12-19T17:00:00Z", "market": "player_shots", "player": "Nico Paz", "team": "Como",
           "line": 1.5, "side": "over", "odds": 1.23, "p": 0.9, "book": "Betano",
           "alt": [{"player": "Anastasios Douvikas", "market": "player_shots", "line": 1.5, "side": "over", "odds": 1.40, "p": 0.83}],
           "result": null, "actual": null}
  }
}

market: player_sot | player_shots | player_goal | player_fouls | team_sot | team_corners | team_cards |
        total_corners | total_cards | total_goals | total_fouls
side: over / under.  team: u team_* trhů tým, u hráčských jeho tým (pomáhá kontrole sestav).
result: win / loss / void / null (zatím nevyhodnoceno).  "placed": true = uživatel vsadil, false = nevsadil, null = nevíme.
"""
import json
import os
import unicodedata
from zoneinfo import ZoneInfo

PRAHA = ZoneInfo("Europe/Prague")

MARKET_CZ = {
    "player_sot": "hráč střely na bránu", "player_shots": "hráč střely", "player_goal": "hráč gól",
    "player_fouls": "hráč fauly", "team_sot": "tým střely na bránu", "team_corners": "tým rohy",
    "team_cards": "tým karty", "total_corners": "rohy celkem", "total_cards": "karty celkem",
    "total_goals": "góly celkem", "total_fouls": "fauly celkem",
    "team_goals": "tým góly", "team_goal_diff": "tým rozdíl gólů",
}
SIDE_CZ = {"over": "více", "under": "méně"}


def category(leg):
    """Skupina pro bilanci a samoučení, např. „karty celkem méně“."""
    return f"{MARKET_CZ.get(leg.get('market'), leg.get('market') or '?')} {SIDE_CZ.get(leg.get('side'), leg.get('side') or '')}".strip()


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def same_player(a, b):
    """„Nico Paz“ ~ „Nicolás Paz“, „Pepe“ ~ „Nicolas Pépé“: shoda příjmení a (pokud jde) prvního písmene jména."""
    x, y = norm(a).split(), norm(b).split()
    if not x or not y:
        return False
    if x == y:
        return True
    if x[-1] != y[-1]:
        return " ".join(x) in " ".join(y) or " ".join(y) in " ".join(x)
    if len(x) == 1 or len(y) == 1:
        return True
    return x[0][0] == y[0][0]


def label(leg):
    """Čitelný popis nohy po česku: „Nico Paz 2+ střely“, „Méně než 5,5 karty“."""
    m, line, side = leg.get("market"), leg.get("line"), leg.get("side")
    n = int(float(line) + 0.5) if line is not None else 1
    num = str(line).replace(".", ",") if line is not None else ""
    if m and m.startswith("player_"):
        what = {"player_sot": "na bránu", "player_shots": "střely", "player_goal": "gól", "player_fouls": "fauly"}[m]
        if side == "under":
            return f"{leg.get('player')} méně než {num} ({what})"
        return f"{leg.get('player')} {n}+ {what}" if m != "player_goal" else f"{leg.get('player')} dá gól"
    what = {"team_sot": "střely na bránu", "total_sot": "střely na bránu", "team_corners": "rohu", "team_cards": "karty", "total_corners": "rohu",
            "total_cards": "karty", "total_goals": "gólu", "total_fouls": "faulu"}.get(m, m)
    who = f"{leg.get('team')} " if m and m.startswith("team_") else ""
    txt = f"{who}{'více' if side == 'over' else 'méně'} než {num} {what}".strip()
    return txt[:1].upper() + txt[1:]


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def save(path, data):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def ticket_odds(t, legs):
    """Kurz tiketu: zadaný (builder ho Betano sníží), jinak součin kurzů nevyhodnocených/vyhraných noh (void = 1)."""
    if t.get("odds"):
        return float(t["odds"])
    o = 1.0
    for lid in t.get("legs") or []:
        leg = legs.get(lid) or {}
        if leg.get("result") == "void":
            continue
        o *= float(leg.get("odds") or 1)
    return round(o, 2)


def ticket_result(t, legs):
    res = [(legs.get(lid) or {}).get("result") for lid in t.get("legs") or []]
    if "loss" in res:
        return "loss"
    if res and all(r in ("win", "void") for r in res):
        return "win"
    return None


def ticket_return(t, legs):
    """Kolik tiket skutečně vrátil (Kč), nebo None, když ještě běží.
    "cashout": částka = uživatel tiket předčasně vybral; "payout": skutečně vyplacená výhra (Betano u builderu kurz krátí)."""
    if t.get("cashout") is not None:
        return float(t["cashout"])
    res = ticket_result(t, legs)
    if res is None:
        return None
    if res == "win":
        return float(t["payout"]) if t.get("payout") is not None else float(t.get("stake") or 100) * ticket_odds(t, legs)
    return 0.0


def add_log(data, lines):
    """Zprávy pro web (oprava sestav, pohyb kurzů, živě) – stránka tikety.html je ukazuje nahoře."""
    from datetime import datetime, timedelta, timezone
    t = datetime.now(PRAHA).strftime("%H:%M")
    data.setdefault("log", []).extend({"t": t, "text": x} for x in lines)
