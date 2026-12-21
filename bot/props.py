"""Tipy na jednotlivé hráče: gól, asistence, gól nebo asistence, střely na branku, střely celkem,
střely mimo branku, žlutá karta, fauly.

Data: PitchAPI (každý zápas sezóny: minuty, start/střídání, góly, asistence, střely rozdělené na
na branku / mimo / zblokované, karty, fauly) + předpokládaná nebo potvrzená sestava zápasu.

Pravděpodobnost = Poissonův odhad z průměru na start (celá sezóna, jen zápasy v základu) × soupeř (kolik střel /
střel na branku pouští), přepočtený kalibrační tabulkou ze zpětného testu (CALIB). Forma posl. 5 jen jako filtr.
Safe tip  = kurz 1,30–1,60 a v posledních 5 startech vyšel aspoň 4×, nesměl selhat ve 2 posledních po sobě.
Value tip = kurz 1,80–3,00, v posledních 5 startech aspoň 2×, nesměl selhat ve 2 posledních po sobě.
Se skutečným kurzem sázkovky musí safe mít p × kurz ≥ 0,97, value výhodu 5–40 %.
"""
import math

from . import selfcalib

from .scorers import _strict

# Dolní hranice 1,01 (hodina 20. 12. 17:11): tikety od 20. 12. berou jen nohy ≥ 80 %, jenže se starou dolní
# hranicí 1,30 (≈ šance ≤ 77 %) hráčské tipy nad 80 % nikdy nevznikly – proto dnes žádní střelci v tiketech.
SAFE_ODDS = (1.01, 1.60)
VALUE_ODDS = (1.80, 3.00)
MIN_STARTS = 5        # value tip
MIN_STARTS_SAFE = 12  # safe tip (uživatel 21. 12.: jistota až od 12+ zápasů, při méně model přestřeluje)
PER_FAMILY = 2        # max. tipů stejného druhu (např. fauly) v jednom zápase
RECENT = 5

# (název trhu, funkce počtu z detailu zápasu, práh, faktor soupeře: "shots"/"sot"/None, strop p)
MARKETS = [  # jen trhy, které uživatel sází (13. 12. 2026): gól, 1+/2+ střely na bránu, 3+ střely
    ("Gól", lambda g: g["goals"], 1, "sot", 0.65),
    ("1+ střela na branku", lambda g: g["sot"], 1, "sot", 0.85),
    ("2+ střely na branku", lambda g: g["sot"], 2, "sot", 0.75),
    ("2+ střely", lambda g: g["shots"], 2, "shots", 0.85),   # Betano nabízí 2+ střely, 1+ střelu ne (20. 12.)
    ("3+ střely", lambda g: g["shots"], 3, "shots", 0.80),
]
# Kalibrace ze zpětného testu 14. 12. 2026 (PitchAPI, celá sezóna, 9 102 startů hráčů): model „Poisson z průměru
# na start × soupeř“ je nejpřesnější, ale nahoře přeceňuje (např. 75 % → ve skutečnosti 61 %). Proto přepočet.
# Hit rate z posledních 5 zápasů (forma) se ukázal jako nejhorší ukazatel → už se nepoužívá do šance.
CALIB = {
    "1+ střela na branku": [(0.029, 0.08), (0.149, 0.183), (0.247, 0.241), (0.349, 0.326), (0.45, 0.421), (0.548, 0.528),
                            (0.646, 0.599), (0.746, 0.614), (0.835, 0.754), (0.928, 0.903)],
    "2+ střely na branku": [(0.025, 0.03), (0.144, 0.152), (0.247, 0.229), (0.347, 0.26), (0.446, 0.311), (0.539, 0.418)],
    "3+ střely": [(0.027, 0.042), (0.146, 0.17), (0.247, 0.25), (0.349, 0.328), (0.445, 0.431), (0.548, 0.476),
                  (0.642, 0.555), (0.745, 0.64), (0.845, 0.80)],
    # z nočního zpětného testu 20. 12. (data/backtest/calib_fotbal.json); bez kalibrace by 93 % bylo ve skutečnosti 86 %
    "2+ střely": [(0.034, 0.07), (0.146, 0.175), (0.248, 0.257), (0.349, 0.351), (0.448, 0.443), (0.549, 0.511),
                  (0.649, 0.609), (0.749, 0.695), (0.843, 0.784), (0.932, 0.863)],
    "Gól": [(0.026, 0.047), (0.144, 0.131), (0.245, 0.191), (0.349, 0.288), (0.449, 0.337), (0.543, 0.357), (0.639, 0.492)],
}


def _load_calib():
    """nejnovější kalibrace z nočního zpětného testu (cache/calib_fotbal.json z větve data); jinak tabulka výše"""
    import json, os
    path = os.path.join(os.environ.get("BOT_CACHE_DIR", "cache"), "calib_fotbal.json")
    try:
        new = json.load(open(path, encoding="utf-8"))
        for k, v in new.items():
            if len(v) >= 4:
                CALIB[k] = [tuple(x) for x in v]
        print(f"  kalibrace fotbal: noční zpětný test ({', '.join(new)})")
    except (OSError, ValueError):
        pass


_load_calib()


def calib(p, table):
    if p <= table[0][0]:
        return table[0][1]
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if p <= x1:
            return y0 + (y1 - y0) * (p - x0) / (x1 - x0)
    return table[-1][1]


# které trhy na sebe navazují (u jednoho hráče stačí ten nejlepší z rodiny)
FAMILY = {"Gól": "g", "Asistence": "a", "Gól nebo asistence": "ga", "Žlutá karta": "yc"}


SMALL_N = 12   # pod tolik startů nevěříme modelu víc než skutečnému hit rate (+ 5 pp)


def small_sample_cap(p, ok, n):
    """Poučení 20. 12. (van Hooijdonk: model 80 %, ve skutečnosti 6/8 = 75 %): u málo startů model přestřelí.
    Strop = Laplaceův hit rate (ok+1)/(n+2) + 5 pp; od SMALL_N startů se model nechá být."""
    if n >= SMALL_N or n <= 0:
        return p
    return min(p, (ok + 1) / (n + 2) + 0.05)


def _fam(name):
    if name in FAMILY:
        return FAMILY[name]
    if "na branku" in name:
        return "sot"
    if "mimo" in name:
        return "off"
    if "faul" in name:
        return "fouls"
    return "shots"


def _norm(n):
    import unicodedata
    n = unicodedata.normalize("NFKD", n or "").encode("ascii", "ignore").decode().lower()
    if "," in n:  # sázkovka píše „Příjmení, Jméno“
        last, _, first = n.partition(",")
        n = f"{first} {last}"
    return " ".join(w for w in n.replace("-", " ").replace(".", " ").split() if w)


def _price(prices, player, market):
    """Kurz sázkovky pro hráče a trh; jméno se páruje přesně, jinak podle příjmení a iniciály (jen jednoznačně)."""
    if not prices:
        return None
    if (player, market) in prices:
        return prices[(player, market)]
    pn = _norm(player).split()
    if not pn:
        return None
    hits = []
    for (name, mk), v in prices.items():
        if mk != market:
            continue
        nn = _norm(name).split()
        if not nn:
            continue
        if nn == pn or (nn[-1] == pn[-1] and nn[0][0] == pn[0][0]) or (len(pn) == 1 and pn[0] in nn) or (len(nn) == 1 and nn[0] in pn):
            hits.append(v)
    return hits[0] if len(hits) == 1 else None


def _odds(p):
    return f"{1 / p:.2f}".replace(".", ",")


def _fmt(x, d=1):
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",")


def find_match(m, upcoming):
    """Najde zápas v nadcházejících zápasech PitchAPI podle jmen týmů a data."""
    day = str(m.get("date") or "")[:10]
    best = None
    for u in upcoming or []:
        if day and u.get("date") and abs((_d(u["date"]) - _d(day))) > 1:
            continue
        hit_h = _strict([m["home"]], {u["home"]: [{"tid": "h"}]}) if u.get("home") else None
        hit_a = _strict([m["away"]], {u["away"]: [{"tid": "a"}]}) if u.get("away") else None
        if hit_h and hit_a:
            best = u
            break
    return best


def _d(s):
    from datetime import date
    return date.fromisoformat(str(s)[:10]).toordinal()


def _team_key(db, tid, name):
    if tid and f"p:{tid}" in db:
        return f"p:{tid}"
    by_name = {v["name"]: [{"tid": k}] for k, v in db.items() if v.get("name")}
    hit = _strict([name], by_name)
    return by_name[hit][0]["tid"] if hit else None


def _league_avg(db):
    sh = [c[1] for t in db.values() for c in t.get("conc", [])[:15]]
    so = [c[2] for t in db.values() for c in t.get("conc", [])[:15]]
    return (sum(sh) / len(sh) if sh else 12.0), (sum(so) / len(so) if so else 4.2)


def _opp_factor(db, opp_key, avg):
    conc = (db.get(opp_key) or {}).get("conc", [])[:15]
    if len(conc) < 4:
        return {"shots": 1.0, "sot": 1.0}, None, None
    sh = sum(c[1] for c in conc) / len(conc)
    so = sum(c[2] for c in conc) / len(conc)
    return ({"shots": min(1.3, max(0.75, sh / avg[0])), "sot": min(1.35, max(0.7, so / avg[1]))}, sh, so)


MIN_FULL_RATE = 0.6  # podíl startů, kdy hráč odehrál 75+ minut
SAFE_FULL_RATE = 0.7  # u jistoty přísněji (21. 12.: van Hooijdonk 1 střela)
# Zpětný test 21. 12. (backtest_fotbal.md): brzké střídání v posl. 3 startech šanci NEsnižuje (1+ střela +3,8 b.),
# proto se netrestá. Únava (≤ 3 dny od minulého zápasu týmu) ubírá ~1,5–2 b. navíc u všech hráčských trhů.
TIRED_DAYS = 3
TIRED_PEN = 0.02


def _rest_days(team, day):
    """Dny od posledního zápasu týmu před `day` (podle team["conc"] = [(datum, střely, sot) soupeře]), nebo None."""
    day = str(day or "")[:10]
    past = [str(c[0])[:10] for c in team.get("conc", []) if c and c[0] and str(c[0])[:10] < day]
    if not day or not past:
        return None
    return _d(day) - _d(max(past))


def _starters(team, lineup_ids, gk=()):
    """Hráči do rozboru: ze sestavy (předpokládané/potvrzené), jinak kdo startoval aspoň 3 z posledních 5. Bez brankářů."""
    pl = team.get("players", {})
    if lineup_ids:
        return [pid for pid in lineup_ids if pid in pl and pid not in gk], True
    recent = {}
    for pid, d in pl.items():
        starts = [g for g in d["games"][:8] if g[3]["start"]]
        if len(starts) >= 3:
            recent[pid] = sum(g[3]["min"] for g in d["games"][:5])
    return sorted(recent, key=lambda p: -recent[p])[:11], False


def analyse(m, db, up, avg, prices=None):
    """Vrací (hráčské řádky pro tabulku, tipy [reason dict]) pro jeden zápas."""
    u = find_match(m, up)
    sides = []
    for side in ("home", "away"):
        tid = (u or {}).get(f"{side}_id")
        key = _team_key(db, tid, m[side])
        okey = _team_key(db, (u or {}).get("away_id" if side == "home" else "home_id"), m["away" if side == "home" else "home"])
        lineup = ((u or {}).get("lineup") or {}).get(tid) if tid else None
        sides.append((side, key, okey, lineup))
    rows, cands = {"home": [], "away": []}, []
    confirmed = bool((u or {}).get("confirmed"))
    for side, key, okey, lineup in sides:
        team = db.get(key) or {}
        pids, from_lineup = _starters(team, lineup, set((u or {}).get("gk") or []))
        fac, opp_sh, opp_so = _opp_factor(db, okey, avg)
        rest = _rest_days(team, m.get("date"))
        tired = rest is not None and rest <= TIRED_DAYS
        for pid in pids:
            d = team["players"].get(pid)
            if not d:
                continue
            starts = [g[3] for g in d["games"] if g[3]["start"] and g[3]["min"] >= 45]
            n = len(starts)
            if n == 0:
                continue
            avg_of = lambda f: sum((f(g) or 0) for g in starts) / n
            row = {"name": d["name"], "n": n, "goals": sum(g["goals"] for g in starts),
                   "assists": sum(g["assists"] for g in starts), "sot": avg_of(lambda g: g["sot"]),
                   "shots": avg_of(lambda g: g["shots"]), "off": avg_of(lambda g: g["off"]),
                   "yc": sum(g["yc"] for g in starts), "fouls": avg_of(lambda g: g["fouls"]) if any(g["fouls"] is not None for g in starts) else None,
                   "last5_sot": [g["sot"] for g in starts[:RECENT]], "lineup": from_lineup}
            if not from_lineup and row["shots"] == 0 and n >= 3:
                continue  # nejspíš brankář
            rows[side].append(row)
            if n < MIN_STARTS or row["shots"] == 0 and row["fouls"] is None:
                continue
            # Riziko střídání (video „shots on target pro“, 15. 12.): hráč, který v základu často nedohraje
            # aspoň 75 minut, je pro hráčské trhy křehký -> vyřadit.
            full_rate = sum(1 for g in starts if g["min"] >= 75) / n
            if full_rate < MIN_FULL_RATE:
                continue
            for name, fn, k, fk, cap in MARKETS:
                vals = [fn(g) for g in starts]
                if any(v is None for v in vals):
                    continue
                ok = sum(1 for v in vals if v >= k)
                last = [v >= k for v in vals[:RECENT]]
                ok5 = sum(last)
                lam = (sum(vals) / n) * (fac[fk] if fk else 1.0)
                p_pois = 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k))
                p = calib(p_pois, CALIB[name]) if name in CALIB else p_pois
                if name in selfcalib.PROPS_CAT:
                    p = selfcalib.adjust(p, selfcalib.PROPS_CAT[name])
                p = min(cap, p)
                p = small_sample_cap(p, ok, n)
                if tired:
                    p -= TIRED_PEN
                if p <= 0.05:
                    continue
                real = _price(prices, d["name"], name)
                cands.append({"side": side, "player": d["name"], "market": name, "fam": _fam(name), "p": p, "ok": ok, "n": n,
                              "ok5": ok5, "n5": len(last), "last2": len(last) >= 2 and not last[0] and not last[1],
                              "vals": vals[:RECENT], "real": real, "o": real or 1 / p, "fac": fac.get(fk) if fk else None,
                              "opp_sh": opp_sh, "opp_so": opp_so, "from_lineup": from_lineup, "k": k, "fk": fk,
                              "full": full_rate, "tired": tired})
    safe = [c for c in cands if SAFE_ODDS[0] <= c["o"] <= SAFE_ODDS[1] and c["n5"] >= RECENT and c["ok5"] >= 4 and c["n"] >= MIN_STARTS_SAFE
            and c["full"] >= SAFE_FULL_RATE and not c["last2"] and (not c["real"] or c["p"] * c["real"] >= 0.97)]
    value = [c for c in cands if VALUE_ODDS[0] <= c["o"] <= VALUE_ODDS[1] and c["n5"] >= RECENT and c["ok5"] >= 2
             and not c["last2"] and (not c["real"] or 1.05 <= c["p"] * c["real"] <= 1.40)]
    tips = []
    for kind, pool, key, limit in (("safe", safe, lambda c: (bool(c["real"]), c["p"]), 4),
                                   ("value", value, lambda c: (bool(c["real"]), c["p"] * c["o"], c["p"]), 3)):
        used = set()
        for c in sorted(pool, key=key, reverse=True):
            if (c["player"], kind) in used or (c["player"], c["fam"]) in {(t["player"], t["fam"]) for t in tips}:
                continue
            if sum(1 for t in tips if t["kind"] == kind and t["fam"] == c["fam"]) >= PER_FAMILY:
                continue
            used.add((c["player"], kind))
            tips.append({**c, "kind": kind})
            if sum(1 for t in tips if t["kind"] == kind) >= limit:
                break
    team_name = {"home": m["home"], "away": m["away"]}
    reasons = []
    for c in tips:
        tip = f"{c['market']}: {c['player']}"
        src = "v potvrzené sestavě" if confirmed and c["from_lineup"] else (
            "v předpokládané sestavě" if c["from_lineup"] else "pravidelně v základu")
        why = (f"{c['player']} ({team_name[c['side']]}, {src}): {c['market'].lower()} měl v {c['ok']} z {c['n']} zápasů, "
               f"kdy začínal, v posledních {c['n5']} v {c['ok5']} (posledně: {', '.join(str(v) for v in c['vals'])}).")
        if c["fac"] and c["market"] not in ("Žlutá karta",) and "faul" not in c["market"]:
            what = "střel na branku" if c["fk"] == "sot" else "střel"
            val = c["opp_so"] if what == "střel na branku" else c["opp_sh"]
            if val is not None:
                why += f" Soupeř pouští ⌀ {_fmt(val)} {what} na zápas" + (
                    " – víc než průměr ligy." if c["fac"] > 1.05 else " – míň než průměr ligy." if c["fac"] < 0.95 else ".")
        why += f" Odhad šance {c['p']:.0%}".replace("%", " %") + (
            f", Betano {_odds(1 / c['real'])} (výhoda {(c['p'] * c['real'] - 1) * 100:+.0f} %)." if c["real"]
            else f", férový kurz ~{_odds(c['p'])} (kurz sázkovky nemáme).")
        reasons.append({"kind": c["kind"], "block": "Hráči", "tip": tip, "why": why, "p": c["p"], "ok": c["ok"], "n": c["n"],
                        "form": f"{c['ok5']}/{c['n5']}", "odds": _odds(1 / c["real"]) if c["real"] else _odds(c["p"]),
                        "real": bool(c["real"]), "book": "Betano" if c["real"] else None, "price": c["o"],
                        "player": c["player"], "market": c["market"], "side": c["side"]})
    for side in rows:
        rows[side].sort(key=lambda r: (-(r["shots"] or 0), -r["n"]))
    info = {"lineup": "potvrzená" if confirmed else ("předpokládaná" if u else "podle posledních zápasů"),
            "found": bool(u)}
    return rows, reasons, info
