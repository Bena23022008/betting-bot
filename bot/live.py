"""Živé sledování tiketů (body 5 a 6): během zápasů stáhne průběžné statistiky z PitchAPI a do Discordu pošle
 - ✅ když hráčská / kartová noha už vyšla (např. „Raphinha už má střelu na bránu“),
 - ❌ když noha už prohrála (např. „méně než 5,5 karty“ a padla 6. karta),
 - 💸 tip na cash-out, když tiketu zbývá poslední noha a po 70. minutě to s ní vypadá špatně.
Zdroj: PitchAPI /matches/{id}/live (rohy, střely, karty, fauly, hráči). Poslední snímek před koncem zápasu
se ukládá a rohy z něj jdou rovnou do doplneni.json, takže je uživatel nemusí psát.

Použití: python -m bot.live <složka s data/> <den>    (stav v data/<den>/live_stav.json)
"""
import os
import sys
from datetime import datetime, timedelta, timezone

from . import live_parse, pitch
from .names import match_team
from .notify import post_text
from .tickets import add_log, label, load, save, ticket_result

LIVE_MARKETS = ("player_sot", "player_shots", "player_goal", "player_fouls", "team_sot", "team_cards", "total_cards",
                "total_goals", "total_fouls", "team_corners", "total_corners")


LIVE_WINDOW = 150   # min od výkopu; 22. 12. Sporting skončil po 127 min a živá data zamrzla na 90+2'
LIVE_WINDOW_MAX = 180  # zápas bez „konec“ sledujeme ještě déle (dlouhá nastavení, přerušení)


def _running(legs, live_matches=None):
    live_matches = live_matches or {}
    now = datetime.fromisoformat(os.environ["LIVE_NOW"]) if os.environ.get("LIVE_NOW") else datetime.now(timezone.utc)
    out = {}
    for leg in legs.values():
        try:
            ko = datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
        except ValueError:
            continue
        lm = live_matches.get(leg.get("match")) or {}
        limit = LIVE_WINDOW_MAX if lm and lm.get("minute") != "konec" else LIVE_WINDOW
        if ko <= now <= ko + timedelta(minutes=limit):
            out[leg["match"]] = (leg.get("home") or "", leg.get("away") or "", ko)
    return out


def _find_ids(api, want):
    ids = {}
    for lg in pitch._cached_leagues(api):
        if len(ids) == len(want):
            break
        for status in ("upcoming", "played"):  # PitchAPI zná jen played, upcoming, all
            try:
                j = api.get(f"leagues/{lg['id']}/matches", status=status)
            except RuntimeError as e:
                print(f"  ! {lg.get('name')} status={status}: {str(e)[:300]}")
                continue
            for m in pitch._items(j):
                info = pitch._match_info(m)
                names = [n for n in info["teams"].values() if n]
                for key, (h, a, ko) in want.items():
                    if key in ids:
                        continue
                    hh, aa = match_team(h, names), match_team(a, names)
                    if hh and aa and hh != aa and info["date"] == ko.date().isoformat():
                        ids[key] = info
            if len(ids) == len(want):
                break
    return ids


def run(root, day, send=True):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        print(f"{day}: žádné tikety.json")
        return []
    legs = data["legs"]
    want = _running(legs, data.get("live_matches"))
    if not want:
        print("Teď neběží žádný zápas z tiketů.")
        return []
    api = pitch.Pitch(os.environ.get("PITCHAPI_KEY", ""))
    state_path = os.path.join(root, "data", day, "live_stav.json")
    state = load(state_path) or {"sent": []}
    known = data.get("match_ids") or {}
    ids = {k: {"id": known[k]["id"]} for k in want if (known.get(k) or {}).get("id")}
    if len(ids) < len(want):
        ids.update({k: v for k, v in _find_ids(api, {k: w for k, w in want.items() if k not in ids}).items()})
    last_path = os.path.join(root, "data", day, "live_posledni.json")
    last = load(last_path) or {}
    msgs = []
    minute_of = {}
    for key, info in ids.items():
        try:
            d = (api.get(f"matches/{info['id']}/live") or {}).get("data") or {}
        except RuntimeError as e:
            print(f"  ! {key}: {e}")
            continue
        finished = d.get("status") == "finished"
        if d.get("stats"):
            last[key] = {"minute": live_parse.minute(d), "status": d.get("status"), "data": d}
        elif finished and key in last:
            d = dict(last[key]["data"], status="finished", score_home=d.get("score_home"), score_away=d.get("score_away"))
        if not d.get("stats") and not d.get("lineups"):
            print(f"  {key}: zatím bez živých dat ({d.get('status')})")
            continue
        minute_of[key] = live_parse.minute(d) if not finished else 90
        data.setdefault("live_matches", {})[key] = {
            "score": f"{d.get('score_home') if d.get('score_home') is not None else '?'}:{d.get('score_away') if d.get('score_away') is not None else '?'}",
            "minute": "konec" if finished else (((d.get("clock") or {}).get("display")) or f"{minute_of[key]}'"),
            "corners": list(live_parse.team_stats(d).get("corners") or []) or None,
            "cards": list(live_parse.cards(d) or []) or None,
            "at": (datetime.fromisoformat(os.environ["LIVE_NOW"]) if os.environ.get("LIVE_NOW") else datetime.now(timezone.utc)).isoformat(timespec="seconds")}
        print(f"  {key}: {d.get('status')} {minute_of[key]}. min {d.get('score_home')}:{d.get('score_away')}")
        if finished and (last.get(key) or {}).get("minute", 0) >= 88:
            c = live_parse.team_stats(last[key]["data"]).get("corners")
            xp = os.path.join(root, "data", day, "doplneni.json")
            extra = load(xp) or {}
            if c and key not in (extra.get("rohy") or {}):
                extra.setdefault("rohy", {})[key] = list(c)
                extra.setdefault("rohy_zdroj", {})[key] = f"PitchAPI živě ({last[key]['minute']}. min)"
                save(xp, extra)
                print(f"  {key}: rohy {c[0]}:{c[1]} uloženy z posledního živého snímku")
        for lid, leg in legs.items():
            if leg["match"] != key or leg.get("market") not in LIVE_MARKETS or leg.get("removed"):
                continue
            val = live_parse.value(d, leg)
            if val in (None, "void"):
                continue
            leg["live"] = val
            leg["live_min"] = "konec" if finished else minute_of[key]
            over = (leg.get("side") or "over") == "over"
            done = val > float(leg.get("line") or 0.5)
            final = finished and (last.get(key) or {}).get("minute", 0) >= 88
            if not leg.get("result") and (done or final):
                # „více než“ přes hranici = vyšlo napořád, „méně než“ přes hranici = prohra; jinak až po konci zápasu
                leg["result"] = "win" if done == over else "loss"
                leg["actual"] = val
                leg["result_src"] = "živě"
            tag = f"{lid}:{'win' if over else 'loss'}"
            if done and tag not in state["sent"]:
                state["sent"].append(tag)
                msgs.append(("✅ " if over else "❌ ") + f"{label(leg)} – {'už vyšlo' if over else 'už nevyjde'} ({val}, {key}, {minute_of[key]}. min)")
    save(last_path, last)
    # 💸 cash-out: tiketu zbývá jedna noha a po 70. minutě není splněná
    for t in data.get("tickets") or []:
        if ticket_result(t, legs) == "loss":
            continue
        open_legs = [l for l in t.get("legs") or [] if not _decided(legs[l])]
        if len(open_legs) != 1:
            continue
        leg = legs[open_legs[0]]
        mnt = minute_of.get(leg["match"], 0)
        if mnt >= 70 and (leg.get("side") or "over") == "over" and leg.get("live") is not None:
            tag = f"cash:{t.get('id')}"
            if tag not in state["sent"]:
                state["sent"].append(tag)
                msgs.append(f"💸 **{t.get('name')}**: chybí už jen {label(leg)} ({leg['match']}, {mnt}. min, zatím {leg['live']}). "
                            f"Jestli ti Betano nabízí cash-out, je teď dobrá chvíle ho zvážit.")
    if msgs:
        add_log(data, msgs)
    save(path, data)
    save(state_path, state)
    if msgs:
        text = "\n".join(["⏱️ **Živě z tiketů**", *msgs])
        print(text)
        if send:
            post_text(text)
    else:
        print("Živě: nic nového.")
    return msgs


def _decided(leg):
    if leg.get("result") in ("win", "loss", "void"):
        return True
    v = leg.get("live")
    if v is None:
        return False
    over = (leg.get("side") or "over") == "over"
    return over and v > float(leg.get("line") or 0.5)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], send=os.environ.get("LIVE_SEND", "1") == "1")
