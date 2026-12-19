"""Jednorázový test: jak vypadá PitchAPI /matches/{id}/live a jestli jde volat z prohlížeče (CORS)."""
import glob
import json
import os
import urllib.request

from . import pitch

KEY = os.environ.get("PITCHAPI_KEY", "")


def shape(x, depth=0, maxd=5):
    pad = "  " * depth
    if depth > maxd:
        return
    if isinstance(x, dict):
        for k, v in list(x.items())[:40]:
            t = type(v).__name__
            sample = "" if isinstance(v, (dict, list)) else f" = {str(v)[:60]}"
            print(f"{pad}{k}: {t}{sample}")
            shape(v, depth + 1, maxd)
    elif isinstance(x, list) and x:
        print(f"{pad}[{len(x)} položek], první:")
        shape(x[0], depth + 1, maxd)


def headers(method, url, extra):
    req = urllib.request.Request(url, method=method, headers={"Origin": "https://bena23022008.github.io", "User-Agent": "betting-bot/1.0", **extra})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            st, h = r.status, dict(r.headers)
    except urllib.error.HTTPError as e:
        st, h = e.code, dict(e.headers)
    print(f"{method} {url.split('?')[0]} -> {st}")
    for k, v in h.items():
        if k.lower().startswith("access-control") or k.lower() in ("cache-control", "x-ratelimit-remaining", "ratelimit-remaining"):
            print(f"   {k}: {v}")


def listing():
    api = pitch.Pitch(KEY)
    rows = []
    for lg in pitch._cached_leagues(api):
        try:
            j = api.get(f"leagues/{lg['id']}/matches", status="upcoming")
        except RuntimeError as e:
            continue
        for m in pitch._items(j):
            t = str(pitch._g(m, "time_utc", "date", "kickoff", "start_time") or "")
            if t[:10] in (os.environ.get("LIST_DAY", ""), ):
                info = pitch._match_info(m)
                rows.append((t, lg.get("name"), " – ".join(str(x) for x in info["teams"].values()), info["id"]))
    for r in sorted(rows):
        print(*r, sep=" | ")


def capture():
    """Počká do LIVE_AT (UTC ISO), pak N× stáhne /live a uloží do out/live_*.json (artefakt)."""
    import time
    from datetime import datetime, timezone
    at = datetime.fromisoformat(os.environ["LIVE_AT"])
    wait = (at - datetime.now(timezone.utc)).total_seconds()
    print(f"Čekám {wait / 60:.0f} min")
    if wait > 0:
        time.sleep(wait)
    api = pitch.Pitch(KEY)
    os.makedirs("out", exist_ok=True)
    mids = os.environ["LIVE_ID"].split(",")
    for i in range(int(os.environ.get("LIVE_N", "52"))):
        for mid in mids:
            try:
                j = api.get(f"matches/{mid}/live")
            except RuntimeError as e:
                print(i, mid, e)
                continue
            json.dump(j, open(f"out/live_{mid}_{i}.json", "w"), ensure_ascii=False, indent=1)
            d = j.get("data") or {}
            print(i, mid, d.get("status"), d.get("clock"), d.get("score_home"), d.get("score_away"), "stats", len(d.get("stats") or []), "events", len(d.get("events") or []), "age", d.get("age_seconds"))
            if i == 0:
                shape(j, maxd=6)
        time.sleep(int(os.environ.get("LIVE_EVERY", "120")))


def main():
    if os.environ.get("LIST_DAY"):
        return listing()
    if os.environ.get("LIVE_AT"):
        return capture()
    mid = os.environ.get("LIVE_ID")
    if not mid:
        for f in sorted(glob.glob("cache/pitchv5_m_*.json")):
            d = json.load(open(f))
            if d.get("date") == os.environ.get("LIVE_DAY", "2026-12-18") and "Bayern" in str(d.get("teams")):
                mid = "m_" + f.split("_m_")[1].split(".")[0]
                print("Zápas:", d.get("teams"), mid)
                break
    api = pitch.Pitch(KEY)
    j = api.get(f"matches/{mid}/live")
    print("=== tvar odpovědi /live ===")
    shape(j)
    d = j.get("data") or {}
    print("=== všechny týmové statistiky (key | title | domácí | hosté) ===")
    for x in d.get("stats") or []:
        print("STAT", x.get("group"), "|", x.get("key"), "|", x.get("title"), "|", x.get("home"), "|", x.get("away"))
    print("=== statistiky hráčů (první 3 hráči každého týmu) ===")
    for side in ("home", "away"):
        for p in ((d.get("lineups") or {}).get(side) or {}).get("starters", [])[:3]:
            print("HRAC", side, p.get("name"), json.dumps(p.get("stats"), ensure_ascii=False)[:1500])
    print("=== události ===")
    for e in d.get("events") or []:
        print("EVENT", json.dumps(e, ensure_ascii=False)[:300])
    print("=== surově (zkráceno) ===")
    print(json.dumps(j, ensure_ascii=False)[:6000])
    base = f"{pitch.BASE}/matches/{mid}/live"
    print("=== CORS ===")
    headers("OPTIONS", base, {"Access-Control-Request-Method": "GET", "Access-Control-Request-Headers": "x-api-key"})
    headers("GET", base, {"X-API-KEY": KEY})
    for p in ("api_key", "apikey", "key"):
        headers("GET", f"{base}?{p}={KEY}", {})


if __name__ == "__main__":
    main()
