"""NHL: tipy na jednotlivé hráče (gól, kanadský bod, střely na bránu, vyloučení).

Data:
- statistiky hráčů po zápasech: MoneyPuck.com (zdarma pro nekomerční použití, s uvedením zdroje;
  jen soubor, který MoneyPuck nabízí ke stažení na moneypuck.com/data.htm, jednou denně),
- dnešní zápasy a kurzy: OddsPapi (stejný klíč ODDSPAPI_KEY jako u fotbalu).

Výstup: Markdown s výběrem tipů (stejný styl jako fotbalový vyber.md) do Discordu.
Použití: python -m bot.hockey [výstup.md]
"""
import csv
import io
import json
import math
import os
import sys
import time
import urllib.request
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from .odds import Odds, _norm, _pick_books

CACHE_DIR = os.environ.get("BOT_CACHE_DIR", "cache")
SEASON = int(os.environ.get("NHL_SEASON", "2026"))   # MoneyPuck: rok začátku sezóny
MP_URL = f"https://peter-tanner.com/moneypuck/downloads/seasonPlayersSummary/skaters/{SEASON}.zip"
PRAGUE = timezone(timedelta(hours=1))

TEAMS = {  # název týmu (jak ho píšou sázkovky) -> zkratka MoneyPuck
    "anaheim ducks": "ANA", "boston bruins": "BOS", "buffalo sabres": "BUF", "carolina hurricanes": "CAR",
    "columbus blue jackets": "CBJ", "calgary flames": "CGY", "chicago blackhawks": "CHI", "colorado avalanche": "COL",
    "dallas stars": "DAL", "detroit red wings": "DET", "edmonton oilers": "EDM", "florida panthers": "FLA",
    "los angeles kings": "L.A", "minnesota wild": "MIN", "montreal canadiens": "MTL", "new jersey devils": "N.J",
    "nashville predators": "NSH", "new york islanders": "NYI", "new york rangers": "NYR", "ottawa senators": "OTT",
    "philadelphia flyers": "PHI", "pittsburgh penguins": "PIT", "san jose sharks": "S.J", "seattle kraken": "SEA",
    "st louis blues": "STL", "tampa bay lightning": "T.B", "toronto maple leafs": "TOR", "utah mammoth": "UTA",
    "utah hockey club": "UTA", "vancouver canucks": "VAN", "vegas golden knights": "VGK", "winnipeg jets": "WPG",
    "washington capitals": "WSH",
}
ALT = {"L.A": "LAK", "N.J": "NJD", "S.J": "SJS", "T.B": "TBL"}


def _abbr(name, known):
    n = _norm(name).replace("é", "e")
    for full, ab in TEAMS.items():
        if full in n or n in full or full.split()[-1] == n.split()[-1]:
            if ab in known:
                return ab
            if ALT.get(ab) in known:
                return ALT[ab]
    return None


# ---------- MoneyPuck ----------

def load_games():
    """{(team): {gameId: date}}, {playerId: {name, team, pos, games: [(date, gameId, toi, g, a, pts, sog, opp)]}},
    {team: [(date, gameId, goals_against, sog_against)]}"""
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"moneypuck_skaters_{SEASON}.zip")
    if not os.path.exists(path) or time.time() - os.path.getmtime(path) > 6 * 3600:
        req = urllib.request.Request(MP_URL, headers={"User-Agent": "betting-bot (personal, non-commercial; data MoneyPuck.com)"})
        with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
            f.write(r.read())
    zf = zipfile.ZipFile(path)
    name = zf.namelist()[0]
    players = {}
    team_games = defaultdict(dict)
    against = defaultdict(lambda: defaultdict(lambda: [0, 0]))   # opp team -> gameId -> [goals, sog] proti
    with zf.open(name) as fh:
        for row in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8")):
            if row.get("situation") != "all":
                continue
            pid, team, opp, gid = row["playerId"], row["playerTeam"], row["opposingTeam"], row["gameId"]
            d = row["gameDate"]
            g = int(float(row["I_F_goals"] or 0))
            a = int(float(row["I_F_primaryAssists"] or 0)) + int(float(row["I_F_secondaryAssists"] or 0))
            sog = int(float(row["I_F_shotsOnGoal"] or 0))
            pen = int(float(row.get("penalties") or 0))
            toi = float(row["icetime"] or 0) / 60
            p = players.setdefault(pid, {"name": row["name"], "team": team, "pos": row["position"], "games": []})
            p["team"] = team
            p["games"].append((d, gid, toi, g, a, g + a, sog, opp, pen))
            team_games[team][gid] = d
            against[opp][gid][0] += g
            against[opp][gid][1] += sog
    for p in players.values():
        p["games"].sort()
    defence = {t: [(team_games[t].get(gid, ""), gid, v[0], v[1]) for gid, v in gm.items()] for t, gm in against.items()}
    return team_games, players, defence


def _rate(vals):
    return sum(vals) / len(vals) if vals else 0.0


def _pois_ge(lam, k):
    return 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k))


MARKETS = [  # (název, index ve hře, práh, druh, cap) – trhy, které uživatel sází: gól, kanadský bod, střely na bránu, vyloučení
    ("Kanadský bod", 5, 1, "safe", 0.80),
    ("Gól", 3, 1, "safe", 0.80),
    ("Gól", 3, 1, "value", 0.60),
    ("Vyloučení", 8, 1, "safe", 0.80),
    ("2+ střely na bránu", 6, 2, "safe", 0.80),
    ("3+ střely na bránu", 6, 3, "safe", 0.80),
    ("3+ střely na bránu", 6, 3, "value", 0.56),
    ("4+ střely na bránu", 6, 4, "value", 0.56),
    ("Vyloučení", 8, 1, "value", 0.56),
]


def analyse(home, away, team_games, players, defence):
    lg_ga = _rate([x[2] for t in defence.values() for x in t])
    lg_sa = _rate([x[3] for t in defence.values() for x in t])
    out = []
    for team, opp in ((home, away), (away, home)):
        last_gid = max(team_games[team].items(), key=lambda kv: kv[1])[0] if team_games.get(team) else None
        dg = defence.get(opp, [])
        f_goal = min(1.2, max(0.85, _rate([x[2] for x in dg[-15:]]) / lg_ga)) if dg and lg_ga else 1.0
        f_sog = min(1.15, max(0.88, _rate([x[3] for x in dg[-15:]]) / lg_sa)) if dg and lg_sa else 1.0
        for pid, p in players.items():
            gs = p["games"]
            if p["team"] != team or len(gs) < 10 or gs[-1][1] != last_gid:
                continue   # málo zápasů, nebo nehrál poslední zápas týmu (zranění, mimo sestavu)
            last10 = gs[-10:]
            toi = _rate([x[2] for x in last10])
            if toi < (15 if p["pos"] == "D" else 13):
                continue
            for mname, i, k, kind, cap in MARKETS:
                lam = 0.45 * _rate([x[i] for x in gs]) + 0.55 * _rate([x[i] for x in last10])
                lam *= 1.0 if i == 8 else (f_sog if i == 6 else f_goal)
                prob = min(cap, _pois_ge(lam, k))
                hits10 = sum(1 for x in last10 if x[i] >= k)
                hits5 = sum(1 for x in gs[-5:] if x[i] >= k)
                emp = sum(1 for x in gs if x[i] >= k) / len(gs)
                prob = min(cap, 0.6 * prob + 0.4 * emp)
                # safe = kurz zhruba 1,25–1,60 (šance 63–80 %), value = kurz 1,80+ (šance 33–55 %)
                if kind == "safe" and not (0.63 <= prob <= 0.80 and hits10 >= 6 and hits5 >= 3):
                    continue
                if kind == "value" and not (0.33 <= prob <= 0.56 and hits10 >= 4 and hits5 >= 2):
                    continue
                out.append({
                    "player": p["name"], "team": team, "opp": opp, "market": mname, "kind": kind, "prob": prob,
                    "hits10": hits10, "n": len(gs), "toi": toi,
                    "season": sum(x[i] for x in gs), "avg": _rate([x[i] for x in gs]),
                    "last5": [x[i] for x in gs[-5:]], "f": 1.0 if i == 8 else (f_sog if i == 6 else f_goal),
                })
    return out


# ---------- OddsPapi: dnešní zápasy NHL + kurzy ----------

def fixtures_and_odds(key):
    api = Odds(key)
    sports = api.cached("sports", 30, "sports")
    sports = sports if isinstance(sports, list) else sports.get("data", [])
    sid = next((s.get("sportId") or s.get("id") for s in sports
                if "ice hockey" in _norm(s.get("sportName") or s.get("name") or s.get("slug"))
                or _norm(s.get("slug")) in ("icehockey", "ice hockey")), None)
    print(f"  OddsPapi hokej sportId={sid}")
    tours = api.cached("tournaments_hockey", 7, "tournaments", sportId=sid)
    nhl = [t for t in tours if _norm(t.get("tournamentName")) == "nhl"] or \
          [t for t in tours if "nhl" in _norm(t.get("tournamentName"))]
    if not nhl:
        raise RuntimeError("OddsPapi: nenašel jsem soutěž NHL")
    tid = nhl[0]["tournamentId"]
    print(f"  NHL = {nhl[0].get('tournamentName')} ({nhl[0].get('categoryName')}), id {tid}")
    parts = api.cached("participants_hockey", 7, "participants", sportId=sid)
    books = _pick_books(api.cached("bookmakers", 30, "bookmakers"))
    fixtures, book = [], ""
    for slug, bname in books[:1] + [("pinnacle", "Pinnacle")]:
        try:
            data = api.get("odds-by-tournaments", tournamentIds=str(tid), bookmaker=slug)
        except RuntimeError as e:
            print(f"  ! {bname}: {str(e)[:120]}")
            continue
        fixtures = data if isinstance(data, list) else data.get("data", [])
        print(f"  NHL kurzy z {bname}: {len(fixtures)} zápasů")
        if fixtures:
            book = bname.replace(" CZ", "")
            break
    markets = {m["marketId"]: m for m in api.cached("markets", 30, "markets")}
    out = []
    seen_types = defaultdict(int)
    for fx in fixtures:
        h = parts.get(str(fx.get("participant1Id")), "")
        a = parts.get(str(fx.get("participant2Id")), "")
        st = fx.get("startTime")
        pprices = {}
        for bo in (fx.get("bookmakerOdds") or {}).values():
            for mid, mk in (bo.get("markets") or {}).items():
                meta = markets.get(int(mid)) or {}
                if not meta.get("playerProp"):
                    continue
                seen_types[f"{meta.get('marketType')} {meta.get('handicap')}"] += 1
                for oid, oc in (mk.get("outcomes") or {}).items():
                    ocn = next((o.get("outcomeName") for o in meta.get("outcomes") or [] if str(o.get("outcomeId")) == str(oid)), "")
                    ours = _hockey_market(meta.get("marketType"), float(meta.get("handicap") or 0), ocn)
                    if not ours:
                        continue
                    for plid, pl in (oc.get("players") or {}).items():
                        nm = pl.get("playerName") or pl.get("name")
                        if plid != "0" and nm and pl.get("price") and pl.get("active", True):
                            pprices[(nm, ours)] = float(pl["price"])
            break
        out.append({"home": h, "away": a, "start": st, "players": pprices, "book": book})
    sample = [k[0] for f in out for k in f["players"]][:6]
    print(f"  ukázka jmen u kurzů: {sample}")
    team_types = defaultdict(int)
    for fx_ in fixtures[:2]:
        for bo in (fx_.get("bookmakerOdds") or {}).values():
            for mid, mk in (bo.get("markets") or {}).items():
                meta = markets.get(int(mid)) or {}
                if meta.get("playerProp"):
                    continue
                ocs = {str(o.get("outcomeId")): o.get("outcomeName") for o in meta.get("outcomes") or []}
                for oid, oc in (mk.get("outcomes") or {}).items():
                    pr = ((oc.get("players") or {}).get("0") or {}).get("price")
                    team_types[f"{meta.get('marketType')}|{meta.get('period')}|{meta.get('handicap')}|{ocs.get(str(oid))}={pr}"] += 1
            break
    print("  týmové trhy NHL (ukázka): " + " ; ".join(sorted(team_types)[:80]))
    if seen_types:
        print("  hráčské trhy NHL: " + ", ".join(f"{k} ({v})" for k, v in sorted(seen_types.items())[:20]))
    print(f"  OddsPapi NHL: {len(out)} zápasů, dotazů tento měsíc {api.quota['used']}")
    return out


def _hockey_market(mtype, hc, outcome):
    t, o = (mtype or "").lower(), (outcome or "").lower()
    if t == "players-anytimegoalscorer" and o in ("yes", "ano"):
        return "Gól"
    if o not in ("over", "nad"):
        return None
    if "points" in t:
        return {0.5: "Kanadský bod", 1.5: "2+ body"}.get(hc)
    if t == "playertotals-goals" and hc == 0.5:
        return "Gól"
    if "shotsongoal" in t:
        return {1.5: "2+ střely na bránu", 2.5: "3+ střely na bránu", 3.5: "4+ střely na bránu"}.get(hc)
    if "penalt" in t and hc == 0.5:
        return "Vyloučení"
    return None


def _price(pprices, player, market):
    last = _norm(player).split()[-1]
    for (nm, mk), pr in pprices.items():
        n = _norm(nm.replace(",", " "))
        if mk == market and last in n.split() and _norm(player).split()[0][:3] in n:
            return pr
    return None


# ---------- výběr ----------

def build(key, now=None):
    now = now or datetime.now(timezone.utc)
    team_games, players, defence = load_games()
    known = set(team_games)
    fx = fixtures_and_odds(key)
    games = []
    for f in fx:
        try:
            st = datetime.fromisoformat(f["start"].replace("Z", "+00:00"))
        except Exception:
            continue
        if not (now + timedelta(minutes=30) <= st <= now + timedelta(hours=20)):
            continue
        h, a = _abbr(f["home"], known), _abbr(f["away"], known)
        if not h or not a:
            print(f"  ! nespároval jsem tým: {f['home']} / {f['away']}")
            continue
        games.append((st, f, h, a))
    tips = []
    for st, f, h, a in sorted(games, key=lambda x: x[0]):
        for t in analyse(h, a, team_games, players, defence):
            t["match"] = f"{f['home']} – {f['away']}"
            t["time"] = st.astimezone(PRAGUE).strftime("%H:%M")
            t["odds"] = _price(f["players"], t["player"], t["market"])
            fam_of = lambda mk: "SnB" if "bránu" in mk else ("bod" if "bod" in mk else mk)
            offered = [mk for (nm, mk) in f["players"] if _price({(nm, mk): 1}, t["player"], mk)
                       and fam_of(mk) == fam_of(t["market"])]
            if offered and not t["odds"]:
                # sázkovka u hráče nabízí jinou hranici (typicky vyšší) -> tip na nižší hranici nejde vsadit
                print(f"  - {t['player']} {t['market']}: sázkovka nabízí jen {', '.join(sorted(set(offered)))}, vynechávám")
                continue
            t["book"] = f.get("book") or "sázkovka"
            tips.append(t)
    return games, tips


def _pick(tips, kind, n, used):
    hard = {(t["player"], t["kind"]) for t in tips if t["market"] == "3+ střely na bránu"}
    tips = [t for t in tips if not (t["market"] == "2+ střely na bránu" and (t["player"], t["kind"]) in hard)]
    out = []
    for t in sorted((t for t in tips if t["kind"] == kind), key=lambda t: -t["prob"]):
        if t["player"] in used:
            continue
        if t["odds"] and t["odds"] * t["prob"] < (0.97 if kind == "safe" else 1.05):
            continue   # sázkovka nabízí málo
        used.add(t["player"])
        out.append(t)
        if len(out) == n:
            break
    return out


def _line(i, t):
    odds = f"{t['book']} {t['odds']:.2f}".replace(".", ",") if t["odds"] else "kurz si ověř"
    l5 = "-".join(str(x) for x in t["last5"])
    if "bránu" in t["market"]:
        stat = f"průměr {t['avg']:.1f} střel na bránu".replace(".", ",") + f", posledních 5: {l5}"
    elif t["market"] in ("Gól",):
        stat = f"{t['season']} gólů v {t['n']} zápasech, posledních 5: {l5}"
    elif t["market"] == "Vyloučení":
        stat = f"{t['season']}× vyloučen v {t['n']} zápasech, posledních 5: {l5}"
    else:
        stat = f"{t['season']} bodů v {t['n']} zápasech, posledních 5: {l5}"
    opp = "" if abs(t["f"] - 1) < 0.05 else (" Soupeř v posledních zápasech pouští víc než průměr ligy." if t["f"] > 1 else " Pozor, soupeř brání nadprůměrně.")
    return (f"**{i}. {t['player']} – {t['market']}** · {t['match']} {t['time']}\n"
            f"↳ {stat}, vyšlo {t['hits10']}/10, na ledě {t['toi']:.0f} min.{opp} Šance ~{int(t['prob'] * 100)} % ({odds}).")


def markdown(games, tips):
    day = datetime.now(PRAGUE).strftime("%-d. %-m.")
    lines = [f"# 🏒 NHL: tipy na hráče (noc na {(datetime.now(PRAGUE) + timedelta(days=1)).strftime('%-d. %-m.')})"]
    if not games:
        return lines[0] + "\nDnes v noci se NHL nehraje nebo zápasy nejsou v nabídce.\n"
    used = set()
    safe = _pick(tips, "safe", 5, used)
    value = _pick(tips, "value", 4, used)
    lines.append(f"{len(games)} zápasů. Hráč musí hrát poslední zápas týmu (jinak může být zraněný) a mít dost času na ledě.")
    lines.append("## ✅ Jistější")
    lines += [_line(i, t) for i, t in enumerate(safe, 1)] or ["Dnes nic dost jistého."]
    lines.append("## 💰 Odvážnější")
    lines += [_line(i, t) for i, t in enumerate(value, len(safe) + 1)] or ["Dnes nic."]
    tk, seen = [], set()
    for t in safe:
        if t["match"] not in seen:
            tk.append(t)
            seen.add(t["match"])
        if len(tk) == 3:
            break
    if len(tk) >= 2:
        p = math.prod(t["prob"] for t in tk)
        lines.append("## 🎟️ Tiket")
        lines.append(" + ".join(f"{t['player']} {t['market']}" for t in tk) + f" (šance ~{int(p * 100)} %)")
    lines.append(f"_Statistiky: MoneyPuck.com. Sestavy (hlavně brankáře a lajny) si ověř před zápasem. Žádná záruka._")
    return "\n".join(lines) + "\n"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "site/hokej.md"
    key = os.environ.get("ODDSPAPI_KEY", "").strip()
    if not key:
        print("Chybí ODDSPAPI_KEY.")
        sys.exit(1)
    games, tips = build(key)
    for st, f, h, a in games:
        print(f"== {f['home']} – {f['away']} ({h}–{a}) {st.astimezone(PRAGUE):%d.%m. %H:%M}, hráčských kurzů {len(f['players'])}")
    for t in sorted(tips, key=lambda t: -t["prob"])[:40]:
        print(f"  {t['kind']:5} {t['player']:24} {t['market']:20} p={t['prob']:.2f} {t['hits10']}/10 odds={t['odds']} {t['match']}")
    md = markdown(games, tips)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(os.path.join(os.path.dirname(out) or ".", "hokej.json"), "w", encoding="utf-8") as f:
        json.dump({"generated": datetime.now(timezone.utc).isoformat(), "source": "MoneyPuck.com + OddsPapi",
                   "games": [{"match": f"{f['home']} – {f['away']}", "teams": [h, a],
                              "start_prague": st.astimezone(PRAGUE).strftime("%d.%m. %H:%M")} for st, f, h, a in games],
                   "tips": sorted(tips, key=lambda t: -t["prob"])}, f, ensure_ascii=False, indent=1)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


if __name__ == "__main__":
    main()
