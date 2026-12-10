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


def collect_fd(key, now, tz):
    from . import footballdata as FD
    today = now.astimezone(tz).date()
    upcoming, team_hist = FD.collect(key, today, C.HISTORY_DAYS, C.TEAM_LAST_N)
    upcoming = [m for m in upcoming if now < parse_dt(m["date"]) <= now + timedelta(hours=C.HOURS_AHEAD)]
    warning = ("Záložní zdroj football-data.org: jen tipy na góly a jen hlavní ligy a LM "
               "(rohy, karty a střely vyžadují API-Football).")
    return upcoming, team_hist, upcoming, warning, None, None


def collect_fduk(now, tz):
    from . import fduk
    today = now.astimezone(tz).date()
    hist = fduk.history(today)
    team_hist = {}
    for x in sorted(hist, key=lambda x: x["date"], reverse=True):
        for t in (x["home_id"], x["away_id"]):
            lst = team_hist.setdefault(t, [])
            if len(lst) < C.TEAM_LAST_N:
                lst.append(x)
    up = [m for m in fduk.upcoming() if now < parse_dt(m["date"]) <= now + timedelta(hours=C.HOURS_AHEAD)]
    print(f"football-data.co.uk: nadcházejících {len(up)}, odehraných {len(hist)}")
    return up, team_hist


def collect_af(key, now, tz):
    budget = AF.Budget(C.DAILY_BUDGET)
    api = AF.Client(key, budget)
    warning = None

    # 1) zápasy dnes a zítra (2 dotazy), jen sledované soutěže, v příštích N hodinách
    upcoming = []
    local_today = now.astimezone(tz).date()
    for d in (local_today, local_today + timedelta(days=1)):
        for fx in api.fixtures_on(d.isoformat(), C.TIMEZONE):
            lid = fx["league"]["id"]
            if lid not in C.COMPETITIONS or lid in C.FDUK_LEAGUE_IDS:
                continue
            m = AF.to_match(fx)
            kick = parse_dt(m["date"])
            if m["status"] in ("NS", "TBD") and now < kick <= now + timedelta(hours=C.HOURS_AHEAD):
                m["competition"] = C.COMPETITIONS[lid]
                upcoming.append(m)
    upcoming.sort(key=lambda m: m["date"])
    print(f"Nadcházejících zápasů: {len(upcoming)}")

    # 2) historie: free tarif dovolí zápasy jen od včerejška, takže si bot každý den
    #    uloží včerejší výsledky do cache a historie se postupně nabaluje.
    history = {}
    days_cached = 0
    for back in range(1, C.HISTORY_DAYS + 1):
        d = (local_today - timedelta(days=back)).isoformat()
        cached = os.path.exists(os.path.join(AF.CACHE_DIR, f"af_date_{d}.json"))
        if not cached and back > 1:
            continue  # starší dny free tarif nepustí
        try:
            day = api.fixtures_on(d, C.TIMEZONE, cache=True)
        except Exception as e:
            print(f"! historie {d}: {e}")
            continue
        days_cached += 1
        for fx in day:
            x = AF.to_match(fx)
            if x["status"] in AF.FINISHED:
                history[x["id"]] = x
    # detaily (rohy, karty, střely) pro včerejší zápasy sledovaných soutěží hned,
    # dokud je API ještě vydá
    yday = [x["id"] for x in history.values()
            if x["league"] in C.COMPETITIONS and x["date"][:10] >= (local_today - timedelta(days=2)).isoformat()]
    try:
        api.details(yday)
    except Exception as e:
        print(f"! detaily včerejška: {e}")
    if days_cached < 14:
        warning = (f"Evropské poháry: historie se teprve sbírá ({days_cached} dní), střely hráčů "
                   f"a tipy na poháry naběhnou postupně. Domácí ligy mají data za celou sezónu.")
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
            if ids and not budget.can(len(ids)):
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
    return upcoming, team_hist, analysed, warning, budget.used, budget.remaining


def main():
    tz = ZoneInfo(C.TIMEZONE)
    now = datetime.now(timezone.utc)
    af_key, fd_key = os.environ.get("API_FOOTBALL_KEY"), os.environ.get("FOOTBALL_DATA_KEY")
    data = None
    if not af_key and not fd_key:
        data = ([], {}, [], "Chybí klíč API-Football: evropské poháry se přeskočí.", None, None)
    if af_key:
        try:
            data = collect_af(af_key, now, tz)
        except Exception as e:
            print(f"! API-Football nefunguje: {e}")
            if not fd_key:
                data = ([], {}, [], f"API-Football nefunguje ({e}), evropské poháry přeskočeny.", None, None)
    if data is None:
        data = collect_fd(fd_key, now, tz)
    upcoming, team_hist, analysed, warning, used, remaining = data

    # domácí ligy z football-data.co.uk (rohy, karty, střely týmů za celou sezónu)
    try:
        up_uk, hist_uk = collect_fduk(now, tz)
        upcoming = upcoming + up_uk
        analysed = analysed + up_uk
        team_hist = {**team_hist, **hist_uk}
    except Exception as e:
        print(f"! football-data.co.uk: {e}")
    analysed.sort(key=lambda m: m["date"])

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
               "requests_used": used, "requests_remaining": remaining}
    write(payload)
    print(f"Hotovo: {len(results)} zápasů, {len(top)} top tipů, dotazů {used} (zbývá {remaining}).")


if __name__ == "__main__":
    main()
