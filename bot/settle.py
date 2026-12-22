"""Vyhodnocení noh tiketů z odehraných zápasů (cache PitchAPI) + ruční doplnění od uživatele.

Použití: python -m bot.settle <složka s data/> <den>
 - čte data/<den>/tikety.json a data/<den>/doplneni.json (ruční čísla, hlavně rohy),
 - doplní "actual" a "result" u noh, které jdou spočítat (střely, střely na bránu, góly, karty, fauly),
 - zapíše zpět tikety.json a data/<den>/chybi.txt = co chybí (to se pak napíše uživateli).

doplneni.json: {"rohy": {"AC Milan – Como": [3, 5]}, "legs": {"L7": 9}}
 (rohy = [domácí, hosté]; "legs" = přímo skutečná hodnota pro danou nohu)
PitchAPI nemá rohy, proto rohy vždy z doplnění. Červená karta se počítá jako 2 (tak to počítá Betano).
"""
import glob
import json
import os
import sys

from .names import match_team
from .pitch import CACHE_DIR, _fouls
from .tickets import load, save, same_player, label


def _matches(day):
    out = []
    for path in glob.glob(os.path.join(CACHE_DIR, "pitchv5_m_*.json")):
        m = load(path)
        if m and str(m.get("date") or "").startswith(day):
            out.append(m)
    return out


def _find(matches, leg):
    for m in matches:
        names = list((m.get("teams") or {}).values())
        h, a = match_team(leg.get("home") or "", names), match_team(leg.get("away") or "", names)
        if h and a and h != a:
            return m
    return None


def _tid(m, team):
    names = {n: t for t, n in (m.get("teams") or {}).items()}
    hit = match_team(team or "", list(names))
    return names.get(hit)


def _cards(x):
    """Karty hráče. Dvě žluté bez červené nejdou (druhá žlutá = červená) → v datech je to duplicita
    (20. 12. Getafe–Levante: PitchAPI dalo 14 místo 7), počítáme 1."""
    yc, rc = int(x.get("yc") or 0), int(x.get("rc") or 0)
    if rc == 0:
        yc = min(yc, 1)
    return yc + 2 * rc


def _value(m, leg):
    """Skutečná hodnota pro nohu z dat zápasu; None = nejde spočítat; "void" = hráč nenastoupil."""
    mk = leg.get("market") or ""
    players = list((m.get("players") or {}).values())
    if mk.startswith("player_"):
        p = next((x for x in players if same_player(x.get("name"), leg.get("player"))), None)
        if not p:
            return "void"
        return {"player_sot": p.get("sot", 0), "player_shots": p.get("shots", 0),
                "player_goal": int((p.get("st") or {}).get("goals") or 0),
                "player_fouls": _fouls(p.get("st") or {}) or 0}.get(mk)
    tid = _tid(m, leg.get("team")) if mk.startswith("team_") else None
    rows = [x for x in players if tid is None or x.get("tid") == tid]
    if mk.endswith("_cards"):
        return sum(_cards(x) for x in rows)
    if mk.endswith("_fouls"):
        return sum(_fouls(x.get("st") or {}) or 0 for x in rows)
    if mk == "total_goals":
        return sum(int((x.get("st") or {}).get("goals") or 0) for x in players)
    if mk in ("team_goals", "team_goal_diff") and tid:
        mine = sum(int((x.get("st") or {}).get("goals") or 0) for x in players if x.get("tid") == tid)
        if mk == "team_goals":
            return mine
        return mine - sum(int((x.get("st") or {}).get("goals") or 0) for x in players if x.get("tid") != tid)
    if mk == "team_sot":
        return (m.get("team_shots") or {}).get(tid, [0, 0])[1] if tid else None
    return None  # rohy – PitchAPI je nemá


def _manual(extra, leg, lid):
    if lid in (extra.get("legs") or {}):
        return extra["legs"][lid]
    mk = leg.get("market") or ""
    if "corners" in mk:
        c = (extra.get("rohy") or {}).get(leg.get("match"))
        if c and len(c) == 2:
            if mk == "total_corners":
                return c[0] + c[1]
            return c[0] if match_team(leg.get("team") or "", [leg.get("home") or ""]) else c[1]
    return None


def decide(leg, val):
    if val == "void":
        return "void"
    line, side = float(leg.get("line") or 0.5), leg.get("side") or "over"
    return "win" if (val > line) == (side == "over") else "loss"


def _score(txt):
    """„3:2“ → (3, 2); jinak None."""
    try:
        h, a = str(txt or "").split(":")
        return int(h), int(a)
    except ValueError:
        return None


def _live_final(data, leg):
    """Konečný počet karet/rohů z živého sledování (live_matches, minuta „konec“), jinak None."""
    mk = leg.get("market") or ""
    if mk not in ("total_cards", "total_corners", "team_corners", "team_cards",
                  "total_goals", "team_goals", "team_goal_diff"):
        return None
    lm = (data.get("live_matches") or {}).get(leg.get("match")) or {}
    if lm.get("minute") != "konec":
        return None
    if "goals" in mk or mk == "team_goal_diff":
        # 21. 12.: góly z hráčských statistik neznají vlastní góly → konečné skóre z živých dat je přesnější
        sc = _score(lm.get("score"))
        if not sc:
            return None
        if mk == "total_goals":
            return sc[0] + sc[1]
        home = bool(match_team(leg.get("team") or "", [leg.get("home") or ""]))
        mine, theirs = (sc[0], sc[1]) if home else (sc[1], sc[0])
        return mine if mk == "team_goals" else mine - theirs
    v = lm.get("cards" if mk.endswith("_cards") else "corners")
    if isinstance(v, list) and len(v) == 2 and all(isinstance(x, int) for x in v):
        if mk.startswith("team_"):
            # 22. 12.: týmové rohy zůstaly na hodnotě z chvíle splnění (Braga 3 místo 10)
            home = bool(match_team(leg.get("team") or "", [leg.get("home") or ""]))
            return v[0] if home else v[1]
        return v[0] + v[1]
    return None


def settle_day(root, day):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        print(f"{day}: žádné tikety.json")
        return None, []
    extra = load(os.path.join(root, "data", day, "doplneni.json")) or {}
    matches = _matches(day)
    missing = []
    for lid, leg in (data.get("legs") or {}).items():
        val = _manual(extra, leg, lid)
        live_res = leg.get("result_src") == "živě"
        if val is None and leg.get("result") in ("win", "loss", "void") and not live_res:
            continue
        if val is None:
            m = _find(matches, leg)
            val = _value(m, leg) if m else None
            lv = _live_final(data, leg)
            if lv is not None and val not in (None, "void") and val != lv:
                # 20. 12.: PitchAPI dalo Schalke–Gladbach 0 karet, živá data 4 → bereme živý konečný stav
                # a necháme to ověřit v druhém zdroji
                missing.append(f"{leg.get('match')}: {label(leg)} – zdroje se liší ({val} vs. živě {lv}), ověř")
                val = lv
            elif val is None and lv is not None:
                val = lv
        if val is None and live_res:
            continue  # výsledek z živých dat zůstává, dokud nejsou oficiální statistiky
        if val is None:
            missing.append(f"{leg.get('match')}: {label(leg)}" + (" (rohy obou týmů)" if "corners" in (leg.get("market") or "") else ""))
            continue
        leg["actual"] = val if val != "void" else None
        leg["result"] = decide(leg, val)
        leg.pop("result_src", None)
    save(path, data)
    uniq = sorted(set(missing))
    with open(os.path.join(root, "data", day, "chybi.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(uniq) + ("\n" if uniq else ""))
    done = sum(1 for l in data["legs"].values() if l.get("result"))
    print(f"{day}: vyhodnoceno {done}/{len(data['legs'])} noh, chybí {len(uniq)}")
    for x in uniq:
        print("  chybí:", x)
    return data, uniq


if __name__ == "__main__":
    settle_day(sys.argv[1], sys.argv[2])
