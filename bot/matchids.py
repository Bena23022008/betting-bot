"""Doplní do tikety.json PitchAPI id zápasů (data["match_ids"]), aby stránka tikety.html mohla živě
stahovat stav zápasu přes malý proxy server (worker/). Pouští se se sestavami (každých 30 min), jen pro
zápasy bez id, takže stojí pár dotazů denně.

Použití: python -m bot.matchids <složka s data/> <den>
"""
import os
import sys
from datetime import datetime

from . import pitch
from .live import _find_ids
from .names import match_team
from .tickets import load, save


def fill(root, day):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        print(f"{day}: žádné tikety.json")
        return {}
    ids = data.setdefault("match_ids", {})
    want = {}
    for leg in data["legs"].values():
        if leg["match"] in ids:
            continue
        try:
            ko = datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
        except ValueError:
            continue
        want[leg["match"]] = (leg.get("home") or "", leg.get("away") or "", ko)
    if not want:
        print("Všechny zápasy už id mají.")
        return ids
    key = os.environ.get("PITCHAPI_KEY", "")
    if not key:
        print("Chybí PITCHAPI_KEY")
        return ids
    found = _find_ids(pitch.Pitch(key), want)
    for m, info in found.items():
        h, a, _ = want[m]
        names = {tid: n for tid, n in info["teams"].items() if n}
        side = {}
        for tid, n in names.items():
            side[tid] = "home" if match_team(h, [n]) else ("away" if match_team(a, [n]) else "?")
        ids[m] = {"id": info["id"], "teams": names, "side": side}
        print(f"  {m}: {info['id']}")
    for m in want:
        if m not in found:
            print(f"  {m}: id nenalezeno")
    save(path, data)
    return ids


if __name__ == "__main__":
    fill(sys.argv[1], sys.argv[2])
