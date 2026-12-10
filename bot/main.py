"""Spuštění: python -m bot.main  -> vytvoří site/index.html a site/tips.json"""
import json
import os
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import config as C
from . import espn
from .render import render_html
from .rules import evaluate, team_profile

OUT = os.environ.get("BOT_OUT_DIR", "site")


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def main():
    tz = ZoneInfo(C.TIMEZONE)
    now = datetime.now(timezone.utc)
    today = now.astimezone(tz).date()

    upcoming, finished = [], {}
    active = []
    for league, name in C.COMPETITIONS.items():
        evs = espn.scoreboard(league, today - timedelta(days=C.HISTORY_DAYS), today + timedelta(days=C.DAYS_AHEAD))
        if not evs:
            print(f"- {name}: nic")
            continue
        active.append(name)
        n_up = 0
        for ev in evs:
            m = espn.parse_event(ev, league)
            if not m or not m["date"]:
                continue
            if m["completed"]:
                finished[m["id"]] = m
            elif m["state"] == "pre" and parse_dt(m["date"]) > now - timedelta(hours=2):
                m["competition"] = name
                upcoming.append(m)
                n_up += 1
        print(f"- {name}: {len(evs)} zápasů, nadcházejících {n_up}")

    # historie jen pro týmy, které budou hrát
    wanted = {m["home_id"] for m in upcoming} | {m["away_id"] for m in upcoming}
    by_team = {}
    for m in sorted(finished.values(), key=lambda x: x["date"], reverse=True):
        for tid in (m["home_id"], m["away_id"]):
            if tid in wanted:
                by_team.setdefault(tid, []).append(m)

    needed = {m["id"]: m for lst in by_team.values() for m in lst}
    print(f"Stahuji detaily {len(needed)} odehraných zápasů (z cache, co jde)…")
    for m in needed.values():
        stats, players = espn.parse_summary(espn.summary(m["league"], m["id"], True))
        m["stats"], m["players"] = stats, players

    results = []
    profiles = {}
    for m in sorted(upcoming, key=lambda x: x["date"]):
        for tid in (m["home_id"], m["away_id"]):
            if tid not in profiles:
                profiles[tid] = team_profile(tid, by_team.get(tid, []))
        hp, ap = profiles[m["home_id"]], profiles[m["away_id"]]
        tips = evaluate(m, hp, ap)
        local = parse_dt(m["date"]).astimezone(tz)
        results.append({
            "match": f"{m['home']} – {m['away']}",
            "competition": m["competition"],
            "kickoff": local.isoformat(),
            "home": m["home"], "away": m["away"],
            "home_profile": {k: v for k, v in hp.items() if k != "shooters"} | {"shooters": hp["shooters"][:2]},
            "away_profile": {k: v for k, v in ap.items() if k != "shooters"} | {"shooters": ap["shooters"][:2]},
            "odds_over_under": m["odds_over_under"],
            "tips": tips,
        })

    top = sorted(({**t, "match": r["match"], "kickoff": r["kickoff"], "competition": r["competition"]}
                  for r in results for t in r["tips"]), key=lambda t: t["strength"], reverse=True)[: C.TOP_TIPS]

    payload = {"generated": now.astimezone(tz).isoformat(), "competitions": active,
               "matches": results, "top": top}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "tips.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_html(payload))
    print(f"Hotovo: {len(results)} zápasů, {sum(len(r['tips']) for r in results)} tipů.")


if __name__ == "__main__":
    main()
