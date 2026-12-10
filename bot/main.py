"""Spuštění: python -m bot.main  -> vytvoří site/index.html a site/tips.json"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import apifootball as AF
from . import config as C
from .render import render_html
from .rules import evaluate, team_profile

OUT = os.environ.get("BOT_OUT_DIR", "site")


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def write(payload):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "tips.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_html(payload))


def main():
    key = os.environ.get("API_FOOTBALL_KEY")
    if not key:
        sys.exit("Chybí API_FOOTBALL_KEY (tajný klíč v GitHubu).")
    tz = ZoneInfo(C.TIMEZONE)
    now = datetime.now(timezone.utc)
    budget = AF.Budget(C.DAILY_BUDGET)
    api = AF.Client(key, budget)
    warning = None

    # 1) zápasy dnes a zítra (2 dotazy), jen sledované soutěže, v příštích N hodinách
    upcoming = []
    local_today = now.astimezone(tz).date()
    for d in (local_today, local_today + timedelta(days=1)):
        for fx in api.fixtures_on(d.isoformat(), C.TIMEZONE):
            lid = fx["league"]["id"]
            if lid not in C.COMPETITIONS:
                continue
            m = AF.to_match(fx)
            kick = parse_dt(m["date"])
            if m["status"] in ("NS", "TBD") and now < kick <= now + timedelta(hours=C.HOURS_AHEAD):
                m["competition"] = C.COMPETITIONS[lid]
                upcoming.append(m)
    upcoming.sort(key=lambda m: m["date"])
    print(f"Nadcházejících zápasů: {len(upcoming)}")

    # 2) historie: odehrané zápasy z minulých dní (free tarif nepovoluje dotaz na tým
    #    v aktuální sezóně, ale dotaz na datum ano). Každý den se stáhne jen jednou.
    history = {}
    try:
        for back in range(1, C.HISTORY_DAYS + 1):
            d = (local_today - timedelta(days=back)).isoformat()
            if not budget.can(10):  # nech rezervu na detaily
                warning = f"Historie stažena jen {back - 1} dní zpět (denní limit), doplní se zítra."
                break
            for fx in api.fixtures_on(d, C.TIMEZONE, cache=True):
                x = AF.to_match(fx)
                if x["status"] in AF.FINISHED:
                    history[x["id"]] = x
    except AF.PlanError as e:
        warning = f"Free tarif API-Football nepovoluje historii: {e}"
        print("!", warning)
    except Exception as e:
        warning = f"Chyba při stahování historie: {e}"
        print("!", warning)
    print(f"Odehraných zápasů v historii: {len(history)}")

    team_hist = {}
    for x in sorted(history.values(), key=lambda x: x["date"], reverse=True):
        for t in (x["home_id"], x["away_id"]):
            lst = team_hist.setdefault(t, [])
            if len(lst) < C.TEAM_LAST_N:
                lst.append(x)

    # 3) detaily (rohy, karty, střely hráčů) pro zápasy, dokud stačí limit
    analysed = []
    try:
        for m in upcoming:
            ids = [x["id"] for t in (m["home_id"], m["away_id"]) for x in team_hist.get(t, []) if "stats" not in x]
            if ids and not budget.can((len(ids) + 19) // 20):
                warning = f"Kvůli dennímu limitu free API rozebráno jen {len(analysed)} z {len(upcoming)} zápasů."
                break
            if ids:
                det = api.details(ids)
                for t in (m["home_id"], m["away_id"]):
                    for x in team_hist.get(t, []):
                        if x["id"] in det:
                            AF.add_details(x, det[x["id"]])
            analysed.append(m)
    except AF.PlanError as e:
        warning = f"Free tarif API-Football nepovoluje detaily zápasů: {e}"
        print("!", warning)
    except Exception as e:
        warning = f"Chyba při stahování detailů: {e}"
        print("!", warning)

    results = []
    for m in analysed:
        hh = sorted((x for x in team_hist.get(m["home_id"], []) if "stats" in x), key=lambda x: x["date"], reverse=True)
        ah = sorted((x for x in team_hist.get(m["away_id"], []) if "stats" in x), key=lambda x: x["date"], reverse=True)
        hp, ap = team_profile(m["home_id"], hh), team_profile(m["away_id"], ah)
        tips = evaluate(m, hp, ap)
        results.append({
            "match": f"{m['home']} – {m['away']}",
            "competition": m["competition"],
            "kickoff": parse_dt(m["date"]).astimezone(tz).isoformat(),
            "home": m["home"], "away": m["away"],
            "home_profile": {k: v for k, v in hp.items() if k != "shooters"} | {"shooters": hp["shooters"][:2]},
            "away_profile": {k: v for k, v in ap.items() if k != "shooters"} | {"shooters": ap["shooters"][:2]},
            "tips": tips,
        })

    top = sorted(({**t, "match": r["match"], "kickoff": r["kickoff"], "competition": r["competition"]}
                  for r in results for t in r["tips"]), key=lambda t: t["strength"], reverse=True)[: C.TOP_TIPS]
    comps = sorted({m["competition"] for m in upcoming})
    payload = {"generated": now.astimezone(tz).isoformat(), "competitions": comps or ["dnes nic"],
               "matches": results, "top": top, "warning": warning,
               "requests_used": budget.used, "requests_remaining": budget.remaining}
    write(payload)
    print(f"Hotovo: {len(results)} zápasů, {len(top)} top tipů, dotazů {budget.used} (zbývá {budget.remaining}).")


if __name__ == "__main__":
    main()
