import json, os
from collections import Counter
from datetime import datetime
from bot.odds import Odds, _pick_books
api = Odds(os.environ["ODDSPAPI_KEY"])
mk = [m for m in api.cached("markets", 30, "markets") if m.get("sportId") == 12]
print("MARKETS", len(mk))
seen = {}
for m in mk:
    seen.setdefault((m.get("marketType"), m.get("period"), bool(m.get("playerProp"))), []).append(m)
for k, v in seen.items():
    print(k, len(v), json.dumps(v[0], ensure_ascii=False)[:420], [x.get("handicap") for x in v][:8])
tours = api.cached("tournaments_tennis", 7, "tournaments", sportId=12)
print("TOUR", len(tours), json.dumps(tours[:2], ensure_ascii=False)); print(Counter(t.get("categoryName") for t in tours))
act = [t for t in tours if (t.get("upcomingFixtures") or 0) + (t.get("futureFixtures") or 0) > 0]
for t in act[:60]: print(json.dumps(t, ensure_ascii=False))
books = _pick_books(api.cached("bookmakers", 30, "bookmakers")); print(books, api.quota)
main = [t for t in act if t.get("categoryName") in ("ATP", "WTA") and "oubles" not in t["tournamentName"]] or act
ids = ",".join(str(t["tournamentId"]) for t in main[:5])
if ids:
    for slug in ("betano.cz" if False else books[0][0], "pinnacle"):
        try:
            d = api.get("odds-by-tournaments", tournamentIds=ids, bookmaker=slug)
        except RuntimeError as e:
            print(slug, e); continue
        d = d if isinstance(d, list) else d.get("data", [])
        print(slug, len(d)); print(json.dumps(d[:1], ensure_ascii=False)[:2500])
        ix = {m["marketId"]: m for m in mk}
        c = Counter()
        for f in d:
            for bo in (f.get("bookmakerOdds") or {}).values():
                for mid in bo.get("markets") or {}: c[(ix.get(int(mid)) or {}).get("marketType"), (ix.get(int(mid)) or {}).get("period")] += 1
        print(c)
print(api.quota)
