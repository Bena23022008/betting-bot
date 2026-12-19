"""Skutečné kurzy sázkovek z OddsPapi (free tarif: 250 dotazů měsíčně). Klíč v proměnné ODDSPAPI_KEY.

Šetří dotazy:
- seznam trhů, sázkovek, soutěží a týmů se drží v cache (týden až měsíc),
- kurzy se stahují jen při večerním běhu (tipy na zítřek), max. 5 soutěží v jednom dotazu,
- počet dotazů v měsíci se hlídá v cache/oddspapi_quota.json.
"""
import difflib
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

from .names import match_team

BASE = "https://api.oddspapi.io/v4"
CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
MONTHLY_LIMIT = 230
SOCCER = 10
# preferované sázkovky (hledá se podle názvu, česká verze má přednost)
WANTED = ["tipsport", "fortuna", "betano"]
MAX_BOOKS = 2

# ligy: id z API-Football -> (země, název) pro spárování se soutěžemi OddsPapi
TOURNAMENTS = {
    39: ("England", "Premier League"), 135: ("Italy", "Serie A"), 140: ("Spain", "LaLiga"),
    78: ("Germany", "Bundesliga"), 61: ("France", "Ligue 1"), 88: ("Netherlands", "Eredivisie"),
    94: ("Portugal", "Liga Portugal"), 144: ("Belgium", "Pro League"), 203: ("Turkey", "Super Lig"),
    345: ("Czechia", "Chance Liga"), 2: ("International Clubs", "UEFA Champions League"),
    3: ("International Clubs", "UEFA Europa League"), 848: ("International Clubs", "UEFA Conference League"),
    5: ("International", "UEFA Nations League"), 4: ("International", "UEFA Euro"),
    960: ("International", "UEFA Euro Qualification"), 1: ("International", "World Cup"),
    32: ("International", "World Cup Qualification UEFA"), 15: ("International Clubs", "FIFA Club World Cup"),
}
FDUK_TO_AF = {"E0": 39, "I1": 135, "SP1": 140, "D1": 78, "F1": 61, "N1": 88, "P1": 94, "B1": 144, "T1": 203}


class Odds:
    def __init__(self, key):
        self.key = key
        self._last = 0.0
        os.makedirs(CACHE_DIR, exist_ok=True)
        self.qpath = os.path.join(CACHE_DIR, "oddspapi_quota.json")
        month = datetime.now(timezone.utc).strftime("%Y-%m")
        q = {}
        if os.path.exists(self.qpath):
            with open(self.qpath, encoding="utf-8") as f:
                q = json.load(f)
        self.quota = q if q.get("month") == month else {"month": month, "used": 0}

    def _save_quota(self):
        with open(self.qpath, "w", encoding="utf-8") as f:
            json.dump(self.quota, f)

    def get(self, path, **params):
        if self.quota["used"] >= MONTHLY_LIMIT:
            raise RuntimeError("došel měsíční limit OddsPapi")
        wait = 1.3 - (time.time() - self._last)
        if wait > 0:
            time.sleep(wait)
        params["apiKey"] = self.key
        url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url, headers={"User-Agent": "betting-bot (personal use)"})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.loads(r.read().decode("utf-8"))
                break
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < 2:
                    time.sleep(3)
                    continue
                body = e.read().decode("utf-8", "replace")[:300]
                raise RuntimeError(f"OddsPapi {path}: HTTP {e.code} {body}")
        self._last = time.time()
        self.quota["used"] += 1
        self._save_quota()
        return data

    def cached(self, name, days, path, **params):
        p = os.path.join(CACHE_DIR, f"oddspapi_{name}.json")
        if os.path.exists(p) and time.time() - os.path.getmtime(p) < days * 86400:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        data = self.get(path, **params)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return data


def _norm(s):
    return (s or "").lower().replace("-", " ").replace(".", " ").strip()


def _pick_books(books):
    """Najde slugy Tipsportu, Fortuny a Betana (česká verze má přednost)."""
    out = []
    for want in WANTED:
        cands = [b for b in books if want in _norm(b.get("slug")) or want in _norm(b.get("bookmakerName"))]
        cands.sort(key=lambda b: (not any(x in _norm(b["slug"]) for x in ("cz", "czech")), len(b["slug"])))
        if cands:
            out.append((cands[0]["slug"], cands[0].get("bookmakerName") or cands[0]["slug"]))
    if not out:
        out = [("pinnacle", "Pinnacle")]
    out.sort(key=lambda x: not any(c in _norm(x[0]) for c in ("cz", "czech")))  # české verze první
    return out[:MAX_BOOKS]


def _pick_tournaments(tours, wanted_ids):
    out = {}
    for lid in wanted_ids:
        if lid not in TOURNAMENTS:
            continue
        cat, name = TOURNAMENTS[lid]
        pool = [t for t in tours if _norm(cat) in _norm(t.get("categoryName")) or _norm(t.get("categoryName")) in _norm(cat)] or tours
        names = {_norm(t["tournamentName"]): t for t in pool}
        hit = difflib.get_close_matches(_norm(name), list(names), n=1, cutoff=0.55)
        if hit:
            out[lid] = names[hit[0]]["tournamentId"]
            print(f"  OddsPapi soutěž {name} -> {names[hit[0]]['tournamentName']} ({names[hit[0]].get('categoryName')})")
        else:
            print(f"  ! OddsPapi: nenašel jsem soutěž {cat} {name}")
    return out


def _player_market(mtype, handicap, outcome):
    """Hráčský trh OddsPapi -> náš název trhu (props.MARKETS), nebo None."""
    t, o = (mtype or "").lower(), (outcome or "").lower().replace(" ", "")
    if t == "players-anytimegoalscorer" and o in ("yes", "ano"):
        return "Gól"
    if t == "players-cards" and o in ("yes", "ano"):
        return "Žlutá karta"
    counts = {"players-shotsongoal": ("1+ střela na branku", "2+ střely na branku", None),
              "players-shots": ("1+ střela", "2+ střely", "3+ střely"),
              "players-assists": ("Asistence", None, None),
              "players-fouls": ("1+ faul", "2+ fauly", None), "players-foulscommitted": ("1+ faul", "2+ fauly", None)}
    totals = {"playertotals-shotsongoal": counts["players-shotsongoal"], "playertotals-shots": counts["players-shots"],
              "playertotals-assists": counts["players-assists"], "playertotals-fouls": counts["players-fouls"],
              "playertotals-foulscommitted": counts["players-fouls"]}
    if t in counts and o in ("1+", "2+", "3+"):
        return counts[t][int(o[0]) - 1]
    if t in totals and o in ("over", "nad") and handicap in (0.5, 1.5, 2.5):
        return totals[t][int(handicap)]
    return None


def _market_index(markets):
    idx = {}
    for mk in markets:
        if mk.get("sportId") not in (SOCCER, None):
            continue
        if mk.get("playerProp"):
            for oc in mk.get("outcomes") or []:
                ours = _player_market(mk.get("marketType"), float(mk.get("handicap") or 0), oc.get("outcomeName"))
                if ours and mk.get("period") in ("fulltime", None):
                    idx[(mk["marketId"], oc["outcomeId"])] = ("PLAYER", ours)
            continue
        for oc in mk.get("outcomes") or []:
            idx[(mk["marketId"], oc["outcomeId"])] = (mk.get("marketType"), mk.get("period"),
                                                     float(mk.get("handicap") or 0), _norm(oc.get("outcomeName")))
    return idx


_DEBUG = {"left": 4}


def fetch(key, matches, day, all_books=False):
    """matches: zápasy cílového dne (league / fduk_div, home, away, date).
    Vrací {index zápasu: {"book": název, "prices": {(typ, perioda, čára, výsledek): kurz}}} a zprávu do logu."""
    api = Odds(key)
    books = _pick_books(api.cached("bookmakers", 30, "bookmakers"))
    print("  OddsPapi sázkovky: " + ", ".join(f"{n} ({s})" for s, n in books))
    markets = _market_index(api.cached("markets", 30, "markets"))
    tours = api.cached("tournaments", 7, "tournaments", sportId=SOCCER)
    parts = api.cached("participants", 7, "participants", sportId=SOCCER)

    lids = []
    for m in matches:
        lid = m.get("league") or FDUK_TO_AF.get(m.get("fduk_div") or str(m.get("home_id", "")).split(":")[0])
        m["_lid"] = lid
        if lid and lid not in lids:
            lids.append(lid)
    tmap = _pick_tournaments(tours, lids)
    tids = sorted(set(tmap.values()))
    result = {}
    for slug, bname in books:
        if len(result) == len(matches) and not all_books:
            break  # všechny zápasy už mají kurzy, další sázkovka by jen pálila dotazy
        fixtures = []
        for i in range(0, len(tids), 5):
            try:
                data = api.get("odds-by-tournaments", tournamentIds=",".join(map(str, tids[i:i + 5])), bookmaker=slug)
            except Exception as e:
                print(f"  ! OddsPapi {bname}: {e}")
                continue
            fixtures += data if isinstance(data, list) else data.get("data", [])
        for idx, m in enumerate(matches):
            if idx in result and not all_books:
                continue
            tid = tmap.get(m.get("_lid"))
            fx = _find_fixture(fixtures, m, tid, parts)
            if not fx:
                continue
            prices, pprices, slips = {}, {}, {}
            bo = (fx.get("bookmakerOdds") or {}).get(slug) or next(iter((fx.get("bookmakerOdds") or {}).values()), {})
            for mid, mk in (bo.get("markets") or {}).items():
                for oid, oc in (mk.get("outcomes") or {}).items():
                    meta = markets.get((int(mid), int(oid)))
                    if meta and meta[0] == "PLAYER":
                        for plid, pl in (oc.get("players") or {}).items():
                            if plid == "0" or not pl.get("price") or not pl.get("active", True):
                                continue
                            name = pl.get("playerName") or pl.get("name") or pl.get("participantName") or pl.get("label")
                            if _DEBUG["left"] > 0:
                                _DEBUG["left"] -= 1
                                print(f"      [hráčský kurz] {meta[1]} {plid}: {json.dumps(pl, ensure_ascii=False)[:300]}")
                            if name:
                                pprices[(name, meta[1])] = float(pl["price"])
                                if pl.get("betslip"):
                                    slips[f"{name}|{meta[1]}"] = pl["betslip"]
                        continue
                    pl = (oc.get("players") or {}).get("0")
                    if pl and meta and pl.get("active", True) and pl.get("price"):
                        prices[meta] = float(pl["price"])
                        if pl.get("betslip"):
                            slips["|".join(map(str, meta))] = pl["betslip"]
            if (prices or pprices) and idx in result:
                result[idx].setdefault("other_books", {})[bname.replace(" CZ", "")] = prices
                print(f"      srovnání: {bname} {len(prices)} kurzů")
                continue
            if prices or pprices:
                # odkaz na zápas u sázkovky (fixturePath) a případné odkazy na tiket (betslip) pro jednotlivé sázky
                result[idx] = {"book": bname.replace(" CZ", ""), "prices": prices, "players": pprices,
                               "url": bo.get("fixturePath") or "", "slips": slips}
                print(f"      odkaz {bname}: {bo.get('fixturePath') or '–'}, odkazů na tiket: {len(slips)}")
                if pprices:
                    from collections import Counter
                    cnt = Counter(k[1] for k in pprices)
                    print(f"      hráčské kurzy: {len(pprices)} ({', '.join(f'{a} {b}' for a, b in cnt.most_common())})")
                kinds = sorted({f"{k[0]}/{k[1]}" for k in prices if (k[0] or "").startswith("totals")})
                print(f"      {bname}: {len(prices)} kurzů, trhy: {', '.join(kinds)[:300]}")
    print(f"  OddsPapi: kurzy pro {len(result)} z {len(matches)} zápasů, dotazů tento měsíc {api.quota['used']}/{MONTHLY_LIMIT}")
    return result


def _find_fixture(fixtures, m, tid, parts):
    try:
        ko = datetime.fromisoformat(str(m["date"]).replace("Z", "+00:00"))
    except ValueError:
        ko = None
    rows = []
    for fx in fixtures:
        if tid and fx.get("tournamentId") not in (tid, None):
            continue
        h = parts.get(str(fx.get("participant1Id")), "")
        a = parts.get(str(fx.get("participant2Id")), "")
        if h and a:
            rows.append((h, a, fx))
    hit_h = match_team(m["home"], [r[0] for r in rows])
    if not hit_h:
        return None
    rest = [r for r in rows if r[0] == hit_h]
    hit_a = match_team(m["away"], [r[1] for r in rest])
    for h, a, fx in rest:
        if a != hit_a:
            continue
        if ko and fx.get("startTime"):
            st = datetime.fromisoformat(fx["startTime"].replace("Z", "+00:00"))
            if abs((st - ko).total_seconds()) > 6 * 3600:
                continue
        print(f"    OddsPapi: {m['home']} – {m['away']} = {h} – {a}")
        return fx
    return None


def price_for(prices, market, line=None, side=None, period="fulltime"):
    """market: totals / totals-corners / totals-yellow-cards / bothteamsscore / 1x2; side: over/under/yes/no/x."""
    if not prices:
        return None
    for (mt, per, hc, oc), pr in prices.items():
        if mt != market:
            continue
        if (period == "fulltime") != (per in ("fulltime", "ft", "regular", None)):
            continue
        if period != "fulltime" and per not in (period, "p1", "1h", "firsthalf", "1sthalf"):
            continue
        if line is not None and abs(hc - line) > 0.01:
            continue
        if side and not (oc == side or oc.startswith(side) or (side == "x" and oc in ("x", "draw"))):
            continue
        return pr
    return None
