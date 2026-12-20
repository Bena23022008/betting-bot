"""Automatická kontrola sestav: po zveřejnění oficiální sestavy (PitchAPI /matches/{id}/lineups, confirmed)
zkontroluje hráčské nohy dnešních tiketů. Kdo nehraje v základu, toho nahradí náhradníkem z "alt"
(jen pokud ten v základu je), jinak nohu z tiketu vyřadí. Opravené tikety pošle do Discordu.

Použití: python -m bot.lineupcheck <složka s data/> <den>
Stav (které zápasy už jsou zkontrolované) je v data/<den>/sestavy_stav.json, aby se nic neposílalo dvakrát.
"""
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import pitch
from .names import match_team
from .notify import post_text
from .tickets import add_log, label, load, same_player, save, ticket_odds

LOOKAHEAD_H = float(os.environ.get("LINEUP_LOOKAHEAD_H", "2.5"))
PRAHA = ZoneInfo("Europe/Prague")


def _upcoming_lineups(api, legs):
    """{zápas (text): {"confirmed": bool, "starters": [jména]}} jen pro zápasy z tiketů, které brzy začínají."""
    now = datetime.now(timezone.utc)
    want = {}
    for leg in legs.values():
        try:
            ko = datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
        except ValueError:
            ko = None
        if ko and not (now - timedelta(minutes=30) <= ko <= now + timedelta(hours=LOOKAHEAD_H)):
            continue
        want[leg["match"]] = (leg.get("home") or "", leg.get("away") or "")
    out = {}
    if not want:
        return out
    for lg in pitch._cached_leagues(api):
        if len(out) == len(want):
            break
        try:
            j = api.get(f"leagues/{lg['id']}/matches", status="upcoming")
        except RuntimeError as e:
            print("  !", e)
            continue
        for m in pitch._items(j)[:40]:
            info = pitch._match_info(m)
            names = [n for n in info["teams"].values() if n]
            for key, (h, a) in want.items():
                if key in out:
                    continue
                if match_team(h, names) and match_team(a, names) and match_team(h, names) != match_team(a, names):
                    try:
                        lu = api.get(f"matches/{info['id']}/lineups")
                    except RuntimeError as e:
                        print("  !", e)
                        continue
                    data = lu.get("data", lu) if isinstance(lu, dict) else {}
                    starters, conf = [], False
                    for side in ("home", "away"):
                        sheet = data.get(side) or {}
                        conf = conf or bool(sheet.get("confirmed"))
                        for x in sheet.get("starters") or []:
                            p = x.get("player") if isinstance(x.get("player"), dict) else x
                            starters.append(str(pitch._g(p, "name") or ""))
                    out[key] = {"confirmed": conf, "starters": starters}
                    print(f"  {key}: sestava {'POTVRZENÁ' if conf else 'předpokládaná'} ({len(starters)} hráčů)")
    return out


def check(root, day, send=True):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        print(f"{day}: žádné tikety.json")
        return []
    legs = data["legs"]
    state_path = os.path.join(root, "data", day, "sestavy_stav.json")
    state = load(state_path) or {"done": []}
    key = os.environ.get("PITCHAPI_KEY", "")
    if not key:
        print("Chybí PITCHAPI_KEY")
        return []
    api = pitch.Pitch(key)
    # uživatel 20. 12.: „celý zápas vyhodnoť vždycky po sestavách“ → sestavu hlídáme u všech zápasů z tiketů,
    # nejen u hráčských noh; po potvrzené sestavě dostane každá noha zápasu značku „ověřeno“.
    pending = {k: v for k, v in legs.items() if v["match"] not in state["done"] and not v.get("removed")}
    todo = {k: v for k, v in pending.items() if (v.get("market") or "").startswith("player_")}
    lus = _upcoming_lineups(api, pending)
    changes = []
    for lid, leg in todo.items():
        lu = lus.get(leg["match"])
        if not lu or not lu["confirmed"] or not lu["starters"]:
            continue
        if any(same_player(s, leg.get("player")) for s in lu["starters"]):
            leg["starter"] = True  # potvrzeno v základní sestavě – stránka to už neukazuje (uživatel nechce)
            continue
        alt = next((a for a in leg.get("alt") or [] if any(same_player(s, a.get("player")) for s in lu["starters"])), None)
        old = label(leg)
        if any(t.get("placed") and lid in (t.get("legs") or []) for t in data.get("tickets") or []):
            # tiket už je vsazený – nic neměníme (bilance musí sedět se sázkovkou), jen upozornění
            leg["benched"] = True
            changes.append(f"⚠️ {old} ({leg['match']}) – {leg.get('player')} NENÍ v základu, tiket už je vsazený. "
                           + (f"Pokud ještě jde upravit, náhrada: {label(alt)} · {alt.get('odds')}. " if alt else "")
                           + "Když hráč vůbec nenastoupí, sázkovka nohu obvykle vrací (ověř v pravidlech).")
            continue
        if alt:
            leg["replaced"] = {k: leg.get(k) for k in ("player", "market", "line", "side", "odds", "p")}
            leg.update({k: alt[k] for k in ("player", "market", "line", "side", "odds", "p") if k in alt})
            changes.append(f"🔁 {old} → **{label(leg)}** · {leg.get('odds')} ({leg['match']}) – {leg['replaced']['player']} nehraje v základu")
        else:
            leg["removed"] = True
            for t in data.get("tickets") or []:
                if lid in (t.get("legs") or []):
                    t["legs"].remove(lid)
                    t.setdefault("removed_legs", []).append(lid)
                    t["odds"] = None
            changes.append(f"❌ {old} ({leg['match']}) – nehraje v základu, noha vyřazena (náhrada není)")
    stamp = datetime.now(timezone.utc).astimezone(PRAHA).strftime("%H:%M")
    for m, lu in lus.items():
        if lu["confirmed"] and lu["starters"] and m not in state["done"]:
            state["done"].append(m)
            for leg in legs.values():
                if leg["match"] == m and not leg.get("removed") and not leg.get("benched"):
                    leg["overeno"] = stamp
    if changes:
        add_log(data, changes)
    save(path, data)
    save(state_path, state)
    if changes:
        msg = ["⚠️ **Sestavy u tiketů**", *changes, ""]
        for t in data.get("tickets") or []:
            msg.append(f"**{t.get('name')}** · kurz ≈ {ticket_odds(t, legs)}")
            msg += [f"- {label(legs[l])} · {legs[l].get('odds')} · {legs[l]['match']}" for l in t.get("legs") or []]
        msg.append("Žádná záruka.")
        text = "\n".join(msg)
        print(text)
        if send:
            post_text(text)
    else:
        print("Sestavy: žádná změna potřeba" + (f" (zkontrolováno: {', '.join(state['done'])})" if state["done"] else ""))
    return changes


if __name__ == "__main__":
    check(sys.argv[1], sys.argv[2], send=os.environ.get("LINEUP_SEND", "1") == "1")
