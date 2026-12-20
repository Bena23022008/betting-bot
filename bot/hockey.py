"""NHL: value sázky ve stylu tipéra NHL God (kurzy ~1,8–4, vklad 4–6/10).

Trhy (podle veřejných tipů NHL Goda): hráč dá gól, hráč získá kanadský bod, hráč NEzíská bod, střely hráče na bránu,
vítěz zápasu, počet gólů, střely týmu, střely v zápase, tresty (každý tým 3+ trestů).

Data:
- statistiky po zápasech: MoneyPuck.com (zdarma pro nekomerční použití, s uvedením zdroje; jen soubor, který
  MoneyPuck nabízí na moneypuck.com/data.htm, jednou denně),
- zápasy a kurzy: OddsPapi (Pinnacle; Betano NHL nemá). Kde kurz chybí (střely týmů, tresty), počítáme jen
  „minimální kurz“, od kterého se sázka vyplatí, a uživatel ho porovná se svou sázkovkou.

Value = naše šance × kurz > 1. Naše šance je směs modelu a trhu (Pinnacle je ostrá sázkovka, model sám přeceňuje).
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

ODDS_MIN, ODDS_MAX = 1.80, 4.00     # pásmo kurzů jako NHL God (průměr ~2,25)
EDGE_MIN, EDGE_MAX = 0.05, 0.22     # výhoda proti kurzu; víc než 25 % = spíš chyba modelu
W_MODEL = 0.4                       # váha modelu proti trhu (zbytek = šance podle Pinnacle bez marže)
MAX_TIPS = 5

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
    """players {pid: {name, team, pos, games: [(date, gid, toi, g, a, pts, sog, opp, pen)]}},
    teams {team: [(date, gid, gf, ga, sf, sa, pen, pen_opp)]} (seřazeno podle data)"""
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, f"moneypuck_skaters_{SEASON}.zip")
    if not os.path.exists(path) or time.time() - os.path.getmtime(path) > 20 * 3600:
        req = urllib.request.Request(MP_URL, headers={"User-Agent": "betting-bot (personal, non-commercial; data MoneyPuck.com)"})
        with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
            f.write(r.read())
    zf = zipfile.ZipFile(path)
    players = {}
    tg = defaultdict(lambda: {"date": "", "opp": "", "g": 0, "sog": 0, "pen": 0})
    with zf.open(zf.namelist()[0]) as fh:
        for row in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8")):
            if row.get("situation") != "all":
                continue
            pid, team, opp, gid, d = row["playerId"], row["playerTeam"], row["opposingTeam"], row["gameId"], row["gameDate"]
            num = lambda k: int(float(row.get(k) or 0))
            g, a = num("I_F_goals"), num("I_F_primaryAssists") + num("I_F_secondaryAssists")
            sog, pen = num("I_F_shotsOnGoal"), num("penalties")
            toi = float(row["icetime"] or 0) / 60
            p = players.setdefault(pid, {"name": row["name"], "team": team, "pos": row["position"], "games": []})
            p["team"] = team
            p["games"].append((d, gid, toi, g, a, g + a, sog, opp, pen, float(row.get("I_F_xGoals") or 0)))
            t = tg[(team, gid)]
            t["date"], t["opp"] = d, opp
            t["g"] += g
            t["sog"] += sog
            t["pen"] += pen
    for p in players.values():
        p["games"].sort()
    teams = defaultdict(list)
    for (team, gid), t in tg.items():
        o = tg.get((t["opp"], gid))
        if not o:
            continue
        teams[team].append((t["date"], gid, t["g"], o["g"], t["sog"], o["sog"], t["pen"], o["pen"]))
    for v in teams.values():
        v.sort()
    return players, teams


def _avg(vals):
    return sum(vals) / len(vals) if vals else 0.0


def _blend(rows, i, recent=15):
    """průměr: půl celá sezóna, půl posledních `recent` zápasů"""
    return 0.5 * _avg([r[i] for r in rows]) + 0.5 * _avg([r[i] for r in rows[-recent:]])


PEN_2MIN_ADJ = 0.03  # Betano počítá jen dvouminutové tresty, MoneyPuck všechny


def _pois(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def _pois_ge(lam, k):
    return 1 - sum(_pois(lam, i) for i in range(k))


def _nb_ge(mu, k, r=8):
    """negativně binomické P(X >= k): střely mají větší rozptyl než Poisson (zpětný test 14. 12. 2026)."""
    q = r / (r + mu)
    return 1 - sum(math.comb(i + r - 1, i) * q ** r * (1 - q) ** i for i in range(k))


def calib(p, table):
    """přepočet šance podle kalibrační tabulky ze zpětného testu [(předpověď, skutečnost), …]"""
    if p <= table[0][0]:
        return table[0][1] * p / table[0][0] if table[0][0] else table[0][1]
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if p <= x1:
            return y0 + (y1 - y0) * (p - x0) / (x1 - x0)
    return table[-1][1]


# zpětný test MoneyPuck 2025/26 + 2026/27 (42 294 zápasů hráčů): body podle sezónního průměru jsou nahoře přecenění
CAL_POINTS = [(0.067, 0.217), (0.16, 0.224), (0.253, 0.282), (0.349, 0.344), (0.448, 0.434), (0.547, 0.534),
              (0.645, 0.62), (0.734, 0.685), (0.825, 0.786)]
CAL_SOG3 = [(0.064, 0.085), (0.148, 0.152), (0.247, 0.248), (0.349, 0.342), (0.445, 0.438), (0.544, 0.519),
            (0.642, 0.633), (0.737, 0.693)]


CAL = {"Bod": CAL_POINTS, "SOG 3+": CAL_SOG3}
try:   # nejnovější kalibrace z nočního zpětného testu (cache/calib_nhl.json z větve data)
    for _k, _v in json.load(open(os.path.join(CACHE_DIR, "calib_nhl.json"), encoding="utf-8")).items():
        if len(_v) >= 4:
            CAL[_k] = [tuple(x) for x in _v]
except (OSError, ValueError):
    pass


def _cal(p, key):
    return calib(p, CAL[key]) if key in CAL else p


def _norm_over(mu, sd, line):
    """P(X > line) pro normální rozdělení (střely)."""
    return 0.5 * math.erfc((line - mu) / (sd * math.sqrt(2)))


# ---------- OddsPapi ----------

def fixtures_and_odds(key):
    api = Odds(key)
    sports = api.cached("sports", 30, "sports")
    sports = sports if isinstance(sports, list) else sports.get("data", [])
    sid = next((s.get("sportId") or s.get("id") for s in sports
                if "ice hockey" in _norm(s.get("sportName") or s.get("name") or s.get("slug"))
                or _norm(s.get("slug")) in ("icehockey", "ice hockey")), None)
    tours = api.cached("tournaments_hockey", 7, "tournaments", sportId=sid)
    nhl = [t for t in tours if _norm(t.get("tournamentName")) == "nhl"] or \
          [t for t in tours if "nhl" in _norm(t.get("tournamentName"))]
    if not nhl:
        raise RuntimeError("OddsPapi: nenašel jsem soutěž NHL")
    tid = nhl[0]["tournamentId"]
    parts = api.cached("participants_hockey", 7, "participants", sportId=sid)
    books = _pick_books(api.cached("bookmakers", 30, "bookmakers"))
    fixtures, book = [], ""
    # Pinnacle první: má hráčské trhy u všech zápasů a je to nejostřejší kurz (Betano NHL často bez hráčů)
    for slug, bname in [("pinnacle", "Pinnacle")] + books[:1]:
        try:
            data = api.get("odds-by-tournaments", tournamentIds=str(tid), bookmaker=slug)
        except RuntimeError as e:
            print(f"  ! {bname}: {str(e)[:100]}")
            continue
        fixtures = data if isinstance(data, list) else data.get("data", [])
        print(f"  NHL kurzy z {bname}: {len(fixtures)} zápasů")
        if fixtures:
            book = bname.replace(" CZ", "")
            break
    markets = {m["marketId"]: m for m in api.cached("markets", 30, "markets")}
    out, types = [], defaultdict(int)
    for fx in fixtures:
        team, player = {}, {}
        for bo in (fx.get("bookmakerOdds") or {}).values():
            for mid, mk in (bo.get("markets") or {}).items():
                meta = markets.get(int(mid)) or {}
                ocs = {str(o.get("outcomeId")): (o.get("outcomeName") or "") for o in meta.get("outcomes") or []}
                mt, per, hc = (meta.get("marketType") or "").lower(), meta.get("period"), float(meta.get("handicap") or 0)
                types[f"{mt}|{per}"] += 1
                for oid, oc in (mk.get("outcomes") or {}).items():
                    side = ocs.get(str(oid), "").lower()
                    for plid, pl in (oc.get("players") or {}).items():
                        if not pl.get("price") or not pl.get("active", True):
                            continue
                        if plid == "0":
                            team[(mt, per, hc, side)] = float(pl["price"])
                        elif meta.get("playerProp"):
                            nm = pl.get("playerName") or pl.get("name")
                            if nm:
                                player[(nm, mt, hc, side)] = float(pl["price"])
            break
        out.append({"home": parts.get(str(fx.get("participant1Id")), ""), "away": parts.get(str(fx.get("participant2Id")), ""),
                    "start": fx.get("startTime"), "team": team, "players": player, "book": book})
    print("  trhy NHL: " + ", ".join(f"{k}" for k in sorted(types)))
    print(f"  OddsPapi NHL: {len(out)} zápasů, dotazů tento měsíc {api.quota['used']}")
    return out


def _pp(prices, player, mt, hc, side):
    """kurz hráčského trhu; jména u kurzů jsou „Příjmení, Jméno“."""
    parts = _norm(player).split()
    for (nm, t, h, s), pr in prices.items():
        n = _norm(nm.replace(",", " ")).split()
        if t == mt and abs(h - hc) < 0.01 and s == side and parts[-1] in n and any(x.startswith(parts[0][:3]) for x in n):
            return pr
    return None


def _novig(p1, p2):
    if p1 and p2:
        a, b = 1 / p1, 1 / p2
        return a / (a + b)
    return (1 / p1) / 1.05 if p1 else None


# ---------- kandidáti ----------

def candidates(h, a, f, players, teams):
    out = []
    th, ta = teams.get(h, []), teams.get(a, [])
    if len(th) < 8 or len(ta) < 8:
        return out
    lg = [r for v in teams.values() for r in v]
    lg_g, lg_s = _avg([r[2] for r in lg]), _avg([r[4] for r in lg])
    # očekávané góly, střely a tresty (útok týmu × obrana soupeře / liga), malá výhoda domácích
    gh = _blend(th, 2) * _blend(ta, 3) / lg_g * 1.04
    ga = _blend(ta, 2) * _blend(th, 3) / lg_g * 0.96
    sh = _blend(th, 4) * _blend(ta, 5) / lg_s * 1.02
    sa = _blend(ta, 4) * _blend(th, 5) / lg_s * 0.98
    ph = 0.5 * (_blend(th, 6) + _blend(ta, 7))     # tresty domácích: kolik berou + kolik soupeř vynucuje
    pa = 0.5 * (_blend(ta, 6) + _blend(th, 7))
    T = f["team"]
    name = {h: f["home"], a: f["away"]}

    def add(kind, label, p_model, odds=None, p_market=None, why="", form="", settle=None):
        p = p_model if p_market is None else W_MODEL * p_model + (1 - W_MODEL) * p_market
        out.append({"kind": kind, "tip": label, "p": p, "p_model": p_model, "odds": odds, "why": why, "form": form,
                    "fair": 1 / p if p > 0 else None, "settle": settle})

    # vítěz vč. prodloužení (z Poissonova modelu gólů)
    pr = [[_pois(gh, i) * _pois(ga, j) for j in range(12)] for i in range(12)]
    p_h = sum(pr[i][j] for i in range(12) for j in range(12) if i > j)
    p_a = sum(pr[i][j] for i in range(12) for j in range(12) if j > i)
    p_d = 1 - p_h - p_a
    for side, pm, lab in (("1", p_h + 0.52 * p_d, f"Vítěz zápasu vč. prodloužení: {f['home']}"),
                          ("2", p_a + 0.48 * p_d, f"Vítěz zápasu vč. prodloužení: {f['away']}")):
        o, o2 = T.get(("moneyline", "result", 0.0, side)), T.get(("moneyline", "result", 0.0, "2" if side == "1" else "1"))
        if o:
            add("Vítěz", lab, pm, o, _novig(o, o2), f"Očekávané góly {gh:.1f}:{ga:.1f}".replace(".", ",") + ".",
                settle={"t": "win", "team": h if side == "1" else a})
    # počet gólů v zápase
    for (mt, per, hc, side), o in list(T.items()):
        if mt == "totals" and per == "result" and side in ("over", "under") and abs(hc % 1 - 0.5) < 0.01:
            tot = gh + ga
            p_over = 1 - sum(_pois(tot, k) for k in range(int(math.floor(hc)) + 1))
            pm = p_over if side == "over" else 1 - p_over
            o2 = T.get((mt, per, hc, "under" if side == "over" else "over"))
            add("Góly", f"{'Více' if side == 'over' else 'Méně'} než {hc:g} gólů v zápase".replace(".", ","), pm, o,
                _novig(o, o2), f"Očekávané góly {gh:.1f}:{ga:.1f} (součet {tot:.1f}).".replace(".", ",").rstrip(",") + ".",
                settle={"t": "tot", "team": h, "line": hc, "side": side})
    # střely týmů a zápasu (Pinnacle je obvykle nemá -> minimální kurz)
    for lab, mu, back, who in ((f"střel na bránu {name[h]}", sh, 1.5, h), (f"střel na bránu {name[a]}", sa, 1.5, a),
                               ("střel na bránu v zápase", sh + sa, 2.5, None)):
        line = math.floor(mu) - back
        # zpětný test týmů 20. 12. 2026: rozptyl týmových střel ≈ NB r=81 (zápas r≈380), Betano čáry „X+“
        pm = _nb_ge(mu, int(line + 0.5), r=81 if who else 380)
        add("Střely", f"Více než {line:g} {lab}".replace(".", ","), pm, None, None, f"Očekávám {mu:.1f}".replace(".", ",") + f" ({lab}).",
            settle={"t": "sog", "team": h, "who": who, "line": line})
    # tresty: každý tým 3+ trestů
    add("Tresty", "Každý tým 3+ trestů", _pois_ge(ph, 3) * _pois_ge(pa, 3), None, None,
        f"Očekávané tresty {ph:.1f} a {pa:.1f}.", settle={"t": "pen", "team": h, "n": 3})
    # Betano nabízí „Počet 2minutových trestů“ týmu 2+/3+ a zápasu 5+/6+ (jen více, 20. 12. 2026).
    # Zpětný test: tým 2+ trestů vyjde 88 %, zápas 5+ 78 %; naše data počítají všechny tresty → −3 pb.
    for team, lam in ((h, ph), (a, pa)):
        for n in (2, 3):
            add("Tresty", f"{name[team]} {n}+ trestů", max(0.0, _pois_ge(lam, n) - PEN_2MIN_ADJ), None, None,
                f"Očekávám {lam:.1f} trestu ({name[team]}).".replace(".", ",", 1),
                settle={"t": "pen1", "team": team, "n": n})
    for n in (5, 6):
        add("Tresty", f"{n}+ trestů v zápase", max(0.0, _nb_ge(ph + pa, n, r=10) - PEN_2MIN_ADJ), None, None,
            f"Očekávám {ph + pa:.1f} trestu v zápase.".replace(".", ",", 1), settle={"t": "pent", "team": h, "n": n})

    # hráči
    P = f["players"]
    for team, opp in ((h, a), (a, h)):
        last_gid = (th if team == h else ta)[-1][1]
        topp = teams.get(opp, [])
        f_g = min(1.2, max(0.85, _avg([r[3] for r in topp[-15:]]) / lg_g)) if topp else 1.0
        f_s = min(1.15, max(0.88, _avg([r[5] for r in topp[-15:]]) / lg_s)) if topp else 1.0
        for pid, p in players.items():
            gs = p["games"]
            if p["team"] != team or len(gs) < 10 or gs[-1][1] != last_gid:
                continue   # málo zápasů, nebo nehrál poslední zápas týmu (zranění, mimo sestavu)
            if _avg([x[2] for x in gs[-10:]]) < (15 if p["pos"] == "D" else 12):
                continue
            nm = p["name"]
            l5 = lambda i: "-".join(str(x[i]) for x in gs[-5:])
            # model podle zpětného testu (14. 12. 2026): celá sezóna je lepší než forma posledních zápasů,
            # soupeř jen poloviční vliv, venku a druhý zápas za dvě noci méně střel, góly podle xG, body kalibrované
            from datetime import date as _date
            dd = lambda s_: _date(int(s_[:4]), int(s_[4:6]), int(s_[6:8]))
            nxt = (datetime.fromisoformat(f["start"].replace("Z", "+00:00")) - timedelta(hours=6)).date()
            b2b = (nxt - dd(gs[-1][0])).days == 1
            home = team == h
            lam_g = _avg([x[9] for x in gs]) * (1 + (f_s - 1) * 0.5)
            lam_p = _avg([x[5] for x in gs])
            lam_s = _avg([x[6] for x in gs]) * (1 + (f_s - 1) * 0.5) * (1.015 if home else 0.985) * (0.97 if b2b else 1.0)
            o = _pp(P, nm, "playertotals-goals", 0.5, "over") or _pp(P, nm, "players-anytimegoalscorer", 0.0, "yes")
            if o:
                add("Gól", f"{nm} dá gól", _cal(1 - math.exp(-lam_g), "Gól"), o, _novig(o, None),
                    f"{sum(x[3] for x in gs)} gólů v {len(gs)} zápasech,", f"góly posl. 5: {l5(3)}",
                    settle={"t": "p", "pid": pid, "team": team, "i": 3, "line": 0.5, "side": "over"})
            o, o2 = _pp(P, nm, "playertotals-points", 0.5, "over"), _pp(P, nm, "playertotals-points", 0.5, "under")
            pp = _cal(1 - math.exp(-lam_p), "Bod")
            if o:
                add("Bod", f"{nm} získá kanadský bod", pp, o, _novig(o, o2),
                    f"{sum(x[5] for x in gs)} bodů v {len(gs)} zápasech,", f"body posl. 5: {l5(5)}",
                    settle={"t": "p", "pid": pid, "team": team, "i": 5, "line": 0.5, "side": "over"})
            if o2:
                add("Bez bodu", f"{nm} NEzíská bod", 1 - pp, o2, _novig(o2, o),
                    f"{sum(x[5] for x in gs)} bodů v {len(gs)} zápasech, bez bodu v {sum(1 for x in gs if x[5] == 0)},",
                    f"body posl. 5: {l5(5)}",
                    settle={"t": "p", "pid": pid, "team": team, "i": 5, "line": 0.5, "side": "under"})
            for hc in (1.5, 2.5, 3.5, 4.5):
                o, o2 = _pp(P, nm, "playertotals-shotsongoal", hc, "over"), _pp(P, nm, "playertotals-shotsongoal", hc, "under")
                if o:
                    add("Střely hráče", f"{nm} více než {hc:g} střel na bránu".replace(".", ","),
                        _cal(_nb_ge(lam_s, int(hc + 0.5)), f"SOG {int(hc + 0.5)}+"),
                        o, _novig(o, o2),
                        f"průměr {_avg([x[6] for x in gs]):.1f} střel na bránu,".replace(".", ","), f"posl. 5: {l5(6)}",
                        settle={"t": "p", "pid": pid, "team": team, "i": 6, "line": hc, "side": "over"})
    return out


def build(key, now=None):
    now = now or datetime.now(timezone.utc)
    players, teams = load_games()
    known = set(teams)
    games, cands = [], []
    for f in fixtures_and_odds(key):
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
        for c in candidates(h, a, f, players, teams):
            c["match"] = f"{f['home']} – {f['away']}"
            c["time"] = st.astimezone(PRAGUE).strftime("%H:%M")
            c["book"] = f["book"] or "sázkovka"
            c["start"] = st.isoformat()
            cands.append(c)
    return games, cands


def select(cands, adj=None):
    """s kurzem: výhoda 4–25 % a kurz 1,8–4; bez kurzu: férový kurz 1,5–3,5 a šance ≥ 30 % (uživatel porovná s Tipsportem)."""
    with_odds, no_odds = [], []
    adj = adj or {}
    for c in cands:
        if c["kind"] in adj and adj[c["kind"]] is None:
            continue   # typ dlouhodobě prodělává -> vypnutý (bot/nhl_eval.py)
        extra = adj.get(c["kind"]) or 0.0
        if c["odds"]:
            edge = c["p"] * c["odds"] - 1
            if ODDS_MIN <= c["odds"] <= ODDS_MAX and EDGE_MIN + extra <= edge <= EDGE_MAX:
                c["edge"] = edge
                c["stake"] = 6 if edge >= 0.12 else 5 if edge >= 0.08 else 4
                with_odds.append(c)
        elif c["fair"] and 1.5 <= c["fair"] <= 3.5:
            c["edge"] = 0.0
            c["min_odds"] = max(ODDS_MIN, round(c["fair"] * 1.06, 2))
            c["stake"] = 4
            no_odds.append(c)
    with_odds.sort(key=lambda c: -c["edge"])
    no_odds.sort(key=lambda c: -c["p"])
    out, per_match = [], defaultdict(int)
    for c in with_odds[:MAX_TIPS - 1] + no_odds[:1] + with_odds[MAX_TIPS - 1:]:
        if per_match[c["match"]] >= 2 or len(out) >= MAX_TIPS:
            continue
        out.append(c)
        per_match[c["match"]] += 1
    return out


def _fmt(x):
    return f"{x:.2f}".replace(".", ",")


def markdown(games, picks):
    night = (datetime.now(PRAGUE) + timedelta(days=1)).strftime("%-d. %-m.")
    lines = [f"# 🏒 NHL: value tipy (noc na {night})"]
    if not games:
        return lines[0] + "\nDnes v noci se NHL nehraje nebo zápasy nejsou v nabídce.\n"
    if not picks:
        return lines[0] + "\nDnes jsem nenašel sázku s výhodou. Lepší nesázet.\n"
    lines.append("Sázky s výhodou proti kurzu (kurz 1,8–4). Vklad x/10 = jakou část běžné sázky dát.")
    for i, c in enumerate(picks, 1):
        if c["odds"]:
            pr = f"kurz {c['book']} {_fmt(c['odds'])}, výhoda ~{c['edge'] * 100:.0f} %, vklad {c['stake']}/10"
        else:
            pr = f"kurz nemám: sázej jen za kurz **aspoň {_fmt(c['min_odds'])}**, vklad 4/10"
        why = c["why"].rstrip(",. ") + (f"; {c['form']}" if c["form"] else "") + "."
        lines.append(f"**{i}. {c['tip']}** · {c['match']} {c['time']}\n↳ {why} "
                     f"Naše šance ~{c['p'] * 100:.0f} % ({pr}).")
    lines.append("_Statistiky: MoneyPuck.com, kurzy: Pinnacle. Brankáře a sestavy si ověř před zápasem. Žádná záruka._")
    return "\n".join(lines) + "\n"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "site/hokej.md"
    key = os.environ.get("ODDSPAPI_KEY", "").strip()
    if not key:
        print("Chybí ODDSPAPI_KEY.")
        sys.exit(1)
    games, cands = build(key)
    # poučení z minulých tipů (historie z větve data stažená workflowem do NHL_HIST)
    from . import nhl_eval
    players, teams = load_games()
    hist = os.environ.get("NHL_HIST", "hist")
    rows, by = nhl_eval.evaluate(hist, players, teams) if os.path.isdir(hist) else ([], {})
    adj = nhl_eval.adjustments(by)
    bil = nhl_eval.markdown(rows, by, adj)
    print(bil)
    print("  ukázka data MoneyPuck:", next(iter(teams.values()))[-1][:2] if teams else "-")
    for st, f, h, a in games:
        print(f"== {f['home']} – {f['away']} ({h}–{a}) {st.astimezone(PRAGUE):%d.%m. %H:%M}, "
              f"týmových kurzů {len(f['team'])}, hráčských {len(f['players'])}")
    for c in sorted(cands, key=lambda c: -((c["p"] * c["odds"] - 1) if c["odds"] else -1))[:30]:
        e = f"edge {c['p'] * c['odds'] - 1:+.2f}" if c["odds"] else f"fair {c['fair']:.2f}"
        print(f"  {c['kind']:12} {c['tip'][:50]:50} p={c['p']:.2f} (model {c['p_model']:.2f}) odds={c['odds']} {e}")
    print("== Bez bodu podle šance:")
    for c in sorted((c for c in cands if c["kind"] == "Bez bodu"), key=lambda c: -c["p"]):
        print(f"  NB p={c['p']:.2f} (model {c['p_model']:.2f}) odds={c['odds']} | {c['tip']} | {c.get('match')} {c.get('time')} | {c['why']} {c['form']}")
    picks = select(cands, adj)
    md = markdown(games, picks)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(md)
    with open(os.path.join(os.path.dirname(out) or ".", "hokej.json"), "w", encoding="utf-8") as fh:
        json.dump({"generated": datetime.now(timezone.utc).isoformat(), "source": "MoneyPuck.com + OddsPapi (Pinnacle)",
                   "games": [{"match": f"{f['home']} – {f['away']}", "start_prague": st.astimezone(PRAGUE).strftime("%d.%m. %H:%M")}
                             for st, f, h, a in games],
                   "picks": picks, "candidates": sorted(cands, key=lambda c: -c["p"])[:150]}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(out) or ".", "nhl_bilance.md"), "w", encoding="utf-8") as fh:
        fh.write(bil)
    with open(os.path.join(os.path.dirname(out) or ".", "nhl_bilance.json"), "w", encoding="utf-8") as fh:
        json.dump({"rows": rows, "by_kind": by, "adjustments": adj}, fh, ensure_ascii=False, indent=1)
    print(md)


if __name__ == "__main__":
    main()
