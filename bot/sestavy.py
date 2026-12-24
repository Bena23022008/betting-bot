"""Letošní sestavy a hráči z PitchAPI pro bot/model.py (síla základní jedenáctky). Bez kurzů.

Ukládá site/sestavy.json (workflow sestavy.yml ho dá do větve data jako data/sestavy/sestavy.json):
  {"cas", "hraci": {pid: jméno},
   "zapasy": [[den, id domácích, id hostů, [řádky domácích], [řádky hostů]]]   řádek = [pid, minuty, góly, asistence, žluté, základ 1/0]
   "tymy": {id: jméno},
   "dalsi": [[výkop UTC, id domácích, id hostů, [pid domácích], [pid hostů], potvrzená 1/0]]}
Odehrané zápasy bere z cache, kterou plní backtest.yml; chybějící dotáhne pitch.sync.
Použití: python -m bot.sestavy
"""
import glob
import json
import os
from datetime import datetime, timezone

from . import pitch


def radky(m, tid):
    out = []
    for pid, p in (m.get("players") or {}).items():
        if str(p.get("tid")) == tid:
            st = p.get("st") or {}
            out.append([pid, int(st.get("minutes_played") or 0), int(st.get("goals") or 0), int(st.get("assists") or 0),
                        int(p.get("yc") or 0), 0 if p.get("sub") else 1])
    return out


def odehrane(cache=None):
    zapasy, hraci, tymy = [], {}, {}
    for path in sorted(glob.glob(os.path.join(cache or pitch.CACHE_DIR, "pitchv5_m_*.json"))):
        try:
            with open(path, encoding="utf-8") as f:
                m = json.load(f)
        except (OSError, ValueError):
            continue
        tids = [str(t) for t in m.get("teams") or {}]
        if len(tids) != 2 or not m.get("date"):
            continue
        tymy.update({t: n for t, n in m["teams"].items() if n})
        hraci.update({pid: p.get("name") or "" for pid, p in (m.get("players") or {}).items()})
        zapasy.append([m["date"], tids[0], tids[1], radky(m, tids[0]), radky(m, tids[1])])
    zapasy.sort(key=lambda z: z[0])
    return zapasy, hraci, tymy


def nadchazejici(key, hraci, tymy, days=2):
    out = []
    for u in pitch.upcoming(key, days):
        h, a = u["home_id"], u["away_id"]
        tymy.update({h: u["home"] or "", a: u["away"] or ""})
        for side, tid in (("home", h), ("away", a)):
            hraci.update({p: n for p, n in zip(u["lineup"].get(tid) or [], u.get("lineup_names_" + side) or []) if n})
        out.append([u["time_utc"], h, a, u["lineup"].get(h) or [], u["lineup"].get(a) or [], int(u["confirmed"])])
    return out


def main():
    key = os.environ.get("PITCHAPI_KEY", "")
    if not key:
        raise SystemExit("Chybí PITCHAPI_KEY")
    pitch.sync(key)
    zapasy, hraci, tymy = odehrane()
    dalsi = nadchazejici(key, hraci, tymy)
    os.makedirs("site", exist_ok=True)
    with open("site/sestavy.json", "w", encoding="utf-8") as f:
        json.dump({"cas": datetime.now(timezone.utc).isoformat(timespec="minutes"), "hraci": hraci, "tymy": tymy, "zapasy": zapasy, "dalsi": dalsi},
                  f, ensure_ascii=False, separators=(",", ":"))
    print(f"sestavy: {len(zapasy)} odehraných, {len(hraci)} hráčů, {len(dalsi)} nadcházejících ({sum(z[5] for z in dalsi)} potvrzených)")


if __name__ == "__main__":
    main()
