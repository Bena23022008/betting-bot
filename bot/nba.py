"""NBA: kurzy Pinnacle z OddsPapi (zápasy, handicapy, součty, hráčské trhy) s šancí bez marže.
Výpis slouží jako podklad pro ruční rešerši (zranění, sestavy). Použití: python -m bot.nba"""
import os
from collections import defaultdict

from .odds import Odds, _norm


def main():
    api = Odds(os.environ["ODDSPAPI_KEY"].strip())
    sports = api.cached("sports", 30, "sports")
    sports = sports if isinstance(sports, list) else sports.get("data", [])
    sid = next((s.get("sportId") or s.get("id") for s in sports
                if _norm(s.get("sportName") or s.get("name") or s.get("slug") or "") == "basketball"), None)
    tours = api.cached("tournaments_basketball", 7, "tournaments", sportId=sid)
    nba = [t for t in tours if _norm(t.get("tournamentName")) == "nba"]
    print("sport", sid, "NBA", [(t["tournamentId"], t.get("categoryName")) for t in nba])
    parts = api.cached("participants_basketball", 7, "participants", sportId=sid)
    data = api.get("odds-by-tournaments", tournamentIds=str(nba[0]["tournamentId"]), bookmaker="pinnacle")
    fixtures = data if isinstance(data, list) else data.get("data", [])
    markets = {m["marketId"]: m for m in api.cached("markets", 30, "markets")}
    for fx in sorted(fixtures, key=lambda f: f.get("startTime") or ""):
        print(f"\n== {parts.get(str(fx.get('participant1Id')))} – {parts.get(str(fx.get('participant2Id')))} {fx.get('startTime')}")
        rows = defaultdict(dict)
        for bo in (fx.get("bookmakerOdds") or {}).values():
            for mid, mk in (bo.get("markets") or {}).items():
                meta = markets.get(int(mid)) or {}
                ocs = {str(o.get("outcomeId")): (o.get("outcomeName") or "") for o in meta.get("outcomes") or []}
                mt, per, hc = (meta.get("marketType") or "").lower(), meta.get("period"), meta.get("handicap")
                for oid, oc in (mk.get("outcomes") or {}).items():
                    for plid, pl in (oc.get("players") or {}).items():
                        if pl.get("price") and pl.get("active", True):
                            nm = "" if plid == "0" else (pl.get("playerName") or "")
                            rows[(mt, per, hc, nm)][ocs.get(str(oid), oid)] = float(pl["price"])
        for (mt, per, hc, nm), sides in sorted(rows.items(), key=lambda kv: (kv[0][3], kv[0][0], str(kv[0][1]), float(kv[0][2] or 0))):
            if per not in ("result", "fulltime", None):
                continue
            inv = sum(1 / p for p in sides.values())
            txt = "  ".join(f"{s}={p} ({1 / p / inv * 100:.0f}%)" for s, p in sides.items())
            print(f"  {nm or '-':28} {mt}|{per} {hc}: {txt}")
    print("dotazů tento měsíc", api.quota["used"])


if __name__ == "__main__":
    main()
