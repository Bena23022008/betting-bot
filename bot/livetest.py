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


def main():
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
