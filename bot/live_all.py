"""Živě i zápasy, které nejsou v tiketech (uživatel 20. 12.: „chci, aby mi to ukazovalo i zápasy, které nemusíme
mít na tiketu… teď se hraje Premier League a ty tam máš tipy“).

Vezme dnešní tips.json (zápasy s tipy), u těch, co právě běží (nebo nedávno skončily), stáhne PitchAPI /live
a uloží stav do data/<den>/live_vse.json: skóre, minuta, rohy, karty a u každého tipu průběžnou hodnotu.
Klíč "posledni" drží poslední známý stav každého zápasu celý den (dohrané se z "matches" mažou).
Stránka tikety.html z toho kreslí tabulku „Živě – zápasy s tipy“.

Použití: python -m bot.live_all <složka s data/> <den>
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

from . import live_parse, pitch
from .tickets import load, save

RUN_MIN = 150          # jak dlouho po výkopu zápas sledujeme
SHOW_DONE_MIN = 150    # dohrané zápasy necháme na stránce ještě chvíli (konečný stav)


def _now():
    return datetime.fromisoformat(os.environ["LIVE_NOW"]) if os.environ.get("LIVE_NOW") else datetime.now(timezone.utc)


def _num(s):
    return float(s.replace(",", "."))


def parse_tip(tip, home="", away=""):
    """Text tipu → noha pro live_parse.value (market, line, side, player/team), nebo None."""
    tip = (tip or "").strip()
    m = re.match(r"^(Nad|Pod) ([\d,]+) rohů(?: (.+))?$", tip)
    if m:
        leg = {"market": "team_corners" if m.group(3) else "total_corners", "line": _num(m.group(2)),
               "side": "over" if m.group(1) == "Nad" else "under"}
        if m.group(3):
            leg["team"] = m.group(3)
        return leg
    m = re.match(r"^(Nad|Pod) ([\d,]+) (?:žlutých )?karet(?: (.+))?$", tip)
    if m:
        leg = {"market": "team_cards" if m.group(3) else "total_cards", "line": _num(m.group(2)),
               "side": "over" if m.group(1) == "Nad" else "under"}
        if m.group(3):
            leg["team"] = m.group(3)
        return leg
    m = re.match(r"^(\d+)\+ střel[ay]? na branku: (.+)$", tip)
    if m:
        return {"market": "player_sot", "line": int(m.group(1)) - 0.5, "side": "over", "player": m.group(2)}
    m = re.match(r"^(\d+)\+ střel[ay]?: (.+)$", tip)
    if m:
        return {"market": "player_shots", "line": int(m.group(1)) - 0.5, "side": "over", "player": m.group(2)}
    m = re.match(r"^Gól: (.+)$", tip)
    if m:
        return {"market": "player_goal", "line": 0.5, "side": "over", "player": m.group(1)}
    return None


def matches_with_tips(tips_json):
    """Zápasy s tipy bez duplicit (stejný zápas pod dvěma názvy → jeden, tipy sloučené)."""
    from .main import fixture_groups
    rs = [r for r in tips_json.get("matches") or [] if r.get("tips")]
    group = fixture_groups(tips_json.get("matches") or [])
    out = {}
    for r in tips_json.get("matches") or []:
        g = group[id(r)]
        cur = out.setdefault(g, {"match": g, "home": r.get("home"), "away": r.get("away"), "kickoff": r.get("kickoff"), "tips": []})
        have = {t["tip"] for t in cur["tips"]}
        cur["tips"] += [{"tip": t["tip"], "odds": t.get("odds_txt"), "p": t.get("strength")} for t in r.get("tips") or [] if t["tip"] not in have]
    return [m for m in out.values() if m["tips"]] if rs else []


def _state(d, finished):
    return {"score": f"{d.get('score_home') if d.get('score_home') is not None else '?'}:{d.get('score_away') if d.get('score_away') is not None else '?'}",
            "minute": "konec" if finished else (((d.get("clock") or {}).get("display")) or f"{live_parse.minute(d)}'"),
            "corners": list(live_parse.team_stats(d).get("corners") or []) or None,
            "cards": list(live_parse.cards(d) or []) or None,
            "at": _now().isoformat(timespec="seconds")}


def run(root, day):
    tips = load(os.path.join(root, "data", day, "tips.json"))
    if not tips:
        print(f"{day}: žádné tips.json")
        return {}
    now = _now()
    want = {}
    for m in matches_with_tips(tips):
        try:
            ko = datetime.fromisoformat(str(m["kickoff"]).replace("Z", "+00:00"))
        except (TypeError, ValueError):
            continue
        if ko - timedelta(minutes=5) <= now <= ko + timedelta(minutes=RUN_MIN):
            want[m["match"]] = m | {"ko": ko}
    path = os.path.join(root, "data", day, "live_vse.json")
    out = load(path) or {"ids": {}, "matches": {}}
    # dohrané zápasy necháme jen chvíli
    for k in list(out["matches"]):
        try:
            ko = datetime.fromisoformat(str(out["matches"][k].get("kickoff")).replace("Z", "+00:00"))
        except (TypeError, ValueError):
            continue
        if now > ko + timedelta(minutes=SHOW_DONE_MIN):
            out.setdefault("posledni", {}).setdefault(k, out["matches"][k])
            del out["matches"][k]
    if not want:
        print("Teď neběží žádný zápas s tipy.")
        save(path, out)
        return out
    api = pitch.Pitch(os.environ.get("PITCHAPI_KEY", ""))
    missing = {k: (w.get("home") or k.split(" – ")[0], w.get("away") or k.split(" – ")[-1], w["ko"])
               for k, w in want.items() if k not in out["ids"]}
    if missing:
        from .live import _find_ids
        for k, info in _find_ids(api, missing).items():
            out["ids"][k] = info["id"]
    for key, w in want.items():
        mid = out["ids"].get(key)
        if not mid:
            print(f"  {key}: zápas v PitchAPI nenalezen")
            continue
        try:
            d = (api.get(f"matches/{mid}/live") or {}).get("data") or {}
        except RuntimeError as e:
            print(f"  ! {key}: {e}")
            continue
        finished = d.get("status") == "finished"
        prev = out["matches"].get(key) or {}
        if not d.get("stats") and not finished:
            print(f"  {key}: zatím bez živých dat ({d.get('status')})")
            continue
        if finished and not d.get("stats") and prev:
            prev["minute"] = "konec"
            prev["score"] = f"{d.get('score_home')}:{d.get('score_away')}" if d.get("score_home") is not None else prev.get("score")
            out.setdefault("posledni", {})[key] = prev
            continue
        st = _state(d, finished)
        rows = []
        for t in w["tips"]:
            leg = parse_tip(t["tip"], w.get("home"), w.get("away"))
            val = live_parse.value(d, leg) if leg else None
            row = {"tip": t["tip"], "odds": t.get("odds"), "p": t.get("p")}
            if leg and val not in (None, "void"):
                over = leg["side"] == "over"
                crossed = val > leg["line"]
                row.update(value=val, line=leg["line"], side=leg["side"],
                           result=("win" if crossed == over else "loss") if (crossed or finished) else None)
            elif val == "void":
                row["result"] = "void"
            rows.append(row)
        out["matches"][key] = st | {"kickoff": w["kickoff"], "tips": rows}
        # poslední známý stav zůstává celý den (večerní vyhodnocení rohů a karet)
        out.setdefault("posledni", {})[key] = out["matches"][key]
        print(f"  {key}: {st['minute']} {st['score']} · tipů {len(rows)}")
    save(path, out)
    return out


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
    print(json.dumps({"ok": True}))
