"""Tabulka zápasu podle Béňovy šablony: Domácí vs Hosté, bloky Góly / Rohy / Střely na branku / Karty /
Fauly / Poločas, v každém průměry obou týmů a pod tím safe tip a value tip.

Kurz se odhadne z historie (domácí doma + hosté venku): kurz = 1 / úspěšnost.
Safe tip  = kurz 1,30–1,60, ve směru očekávání a musí držet i v posledních 5 zápasech obou týmů.
Value tip = kurz 1,80–3,00 ve směru, kam ukazuje očekávání proti soupeři.
Řádky: [popis, domácí, hosté, druh]; druh: "" = čísla, "sec" = nadpis bloku, "safe"/"value" = tip přes oba sloupce.
"""
import math

from .names import full_name
from . import selfcalib
from .rules import _mix, _rate, fmt

SAFE_ODDS = (1.30, 1.60)
VALUE_ODDS = (1.80, 3.00)
MIN_SAMPLE = 6
SCORER_MIN_APPS = 5
SCORER_MIN_GOALS = 3
PLAYER_MIN_APPS = 5
SCORER_MAX_P = 0.65  # ani nejlepší střelec nedá gól častěji než ~65 % zápasů (kurz ~1,54)


def _pct(x):
    return "–" if x is None else f"{x:.0%}".replace("%", " %")


def _line(x):
    return f"{x:.1f}".replace(".", ",")


def _sum_stat(m, key):
    vals = [s.get(key) for s in (m.get("stats") or {}).values()]
    return None if len(vals) < 2 or None in vals else sum(vals)


def _goals(m):
    return None if m.get("home_score") is None or m.get("away_score") is None else m["home_score"] + m["away_score"]


def _ht_goals(m):
    return None if m.get("ht_home") is None or m.get("ht_away") is None else m["ht_home"] + m["ht_away"]


def _odds(p):
    return f"{1 / p:.2f}".replace(".", ",")


_CTX = {}
RECENT_N = 5


def _recent(test):
    """Posledních 5 zápasů každého týmu (doma i venku): (vyšlo, z kolika, selhalo v obou posledních 2 u některého týmu)."""
    ok = n = 0
    both_last2_failed = False
    for hist in (_CTX.get("hh", []), _CTX.get("ah", [])):
        res = [r for r in (test(x) for x in hist[:RECENT_N]) if r is not None]
        ok += sum(res)
        n += len(res)
        if len(res) >= 2 and not res[0] and not res[1]:
            both_last2_failed = True
    return ok, n, both_last2_failed


def _fails(test):
    hid, aid = _CTX.get("hid"), _CTX.get("aid")
    sample = [x for x in _CTX.get("hh", []) if x["home_id"] == hid] + [x for x in _CTX.get("ah", []) if x["away_id"] == aid]
    return [f"{full_name(x['home'])}–{full_name(x['away'])} ({x['date'][8:10]}.{x['date'][5:7]}.)"
            for x in sample if test(x) is False]


# Situace zápasu podle kurzu 1X2 (zpětný test 9 lig × 2 sezóny, data/backtest/backtest_tymy.md „Situace“,
# n≈760 na skupinu): u silného favorita (šance ≥ 65 %) padá méně karet a faulů a víc rohů,
# ve vyrovnaném zápase (favorit < 45 %) naopak víc karet i faulů. Hodnoty jsou posun šance (body / 100),
# lehce pod naměřeným rozdílem, aby to nepřestřelilo. Pořadí: (silný favorit, vyrovnaný zápas).
SITU = {
    ("karty", "Nad"): (-0.06, +0.07), ("karty", "Pod"): (+0.07, -0.05),
    ("rohy", "Nad"): (+0.06, 0.0), ("rohy", "Pod"): (-0.04, +0.02),
    ("fauly", "Nad"): (-0.07, +0.05), ("fauly", "Pod"): (+0.08, -0.02),
}
FAV_STRONG, FAV_CLOSE = 0.65, 0.45
# Liga a fauly (zpětný test, situace „liga“, n≈320 na ligu): Bundesliga má výrazně méně faulů, než čeká model
# (nad 21,5 −8,7 b., nad 23,5 −12,9 b., pod 24,5 +12,7 b.), Süper Lig víc (+8,3 / +6,5 / −5,1). Ostatní ligy ±4 b. → nechat.
# Posun (nad, pod) zhruba poloviční, aby to nepřestřelilo.
LEAGUE_FOULS = {"Bundesliga": (-0.06, +0.06), "Süper Lig": (+0.05, -0.04)}


def _fav_strength(prices):
    """Šance favorita bez marže z kurzu 1X2 na celý zápas, nebo None, když kurz chybí."""
    if not prices:
        return None
    draw, sides = None, []
    for (mt, per, hc, oc), pr in prices.items():
        if mt != "1x2" or per not in ("fulltime", "ft", "regular", None) or not pr or pr <= 1:
            continue
        if oc in ("x", "draw"):
            draw = draw or pr
        elif len(sides) < 2:
            sides.append(pr)
    if draw is None or len(sides) != 2:
        return None
    inv = [1 / sides[0], 1 / sides[1], 1 / draw]
    return max(inv[:2]) / sum(inv)


ML_MIN_P = 0.80      # uživatel 21. 12.: výhra / neprohra / bez remízy jen u jasného favorita, nohy ≥ 80 %
ML_SAFETY = 0.02     # srážka z tržní šance (bez marže), trh u favoritů mírně přeceňuje


def _ml_probs(prices):
    """(domácí, remíza, hosté) bez marže z kurzu 1X2 na celý zápas + skutečné kurzy, nebo None."""
    if not prices:
        return None
    got = {}
    for (mt, per, hc, oc), pr in prices.items():
        if mt != "1x2" or per not in ("fulltime", "ft", "regular", None) or not pr or pr <= 1:
            continue
        side = {"1": "h", "home": "h", "x": "x", "draw": "x", "2": "a", "away": "a"}.get(oc)
        if side and side not in got:
            got[side] = pr
    if len(got) != 3:
        return None
    inv = {k: 1 / v for k, v in got.items()}
    tot = sum(inv.values())
    return {k: inv[k] / tot for k in inv}, got


def result_tips(H, A, hist_h, hist_a, hid, aid, prices):
    """Výhra favorita / neprohra / bez remízy (uživatel 21. 12.), jen když šance po srážce ≥ 80 %."""
    r = _ml_probs(prices)
    if not r:
        return []
    p, odds = r
    out = []

    def record(hist, tid):
        res = []
        for m in hist:
            home = m["home_id"] == tid
            gf, ga = (m["home_score"], m["away_score"]) if home else (m["away_score"], m["home_score"])
            if gf is not None and ga is not None:
                res.append((gf > ga, gf >= ga))
        return res

    for side, name, other, hist, tid in (("h", H, A, hist_h, hid), ("a", A, H, hist_a, aid)):
        rec = record(hist, tid)
        n = len(rec)
        if n < 6:
            continue
        wins, unbeaten = sum(w for w, _ in rec), sum(u for _, u in rec)
        w5 = sum(w for w, _ in rec[:5])
        cands = [(f"Výhra {name}", p[side] - ML_SAFETY, odds[side], wins, True),
                 (f"Neprohra {name}", p[side] + p["x"] - ML_SAFETY, None, unbeaten, False),
                 (f"Bez remízy ({name} – {other})", 1 - p["x"] - ML_SAFETY, None, None, False)]
        for tip, pp, real, ok, is_real in cands:
            if pp < ML_MIN_P or (tip.startswith("Bez remízy") and side == "a"):
                continue
            # jen nejvyšší sázka z rodiny: výhru když drží, jinak neprohru / bez remízy
            if out and tip.startswith(("Neprohra", "Bez remízy")) and any(o["tip"].startswith(("Výhra", "Neprohra")) for o in out):
                continue
            ok = ok if ok is not None else sum(1 for w, u in rec if w or not u)
            out.append({"kind": "safe", "block": "Výsledek", "tip": tip, "p": round(pp, 3), "ok": ok, "n": n,
                        "form": f"{w5}/{min(5, n)}", "odds": _odds(1 / real) if real else _odds(pp),
                        "real": bool(real and is_real), "book": _CTX.get("book") if real else None,
                        "price": real or 1 / pp,
                        "why": f"Trh dává {name} šanci {p[side]:.0%} na výhru (remíza {p['x']:.0%}); "
                               f"{name} vyhrál {wins}/{n}, neprohrál {unbeaten}/{n}, posl. 5: {w5} výher. "
                               f"Šance po srážce {pp:.0%}."})
    # z jedné rodiny jen nejsilnější tip: výhra > neprohra > bez remízy (21. 12. Rio Ave–Benfica měla obojí)
    for pref in ("Výhra", "Neprohra"):
        best = [o for o in out if o["tip"].startswith(pref)]
        if best:
            return best[:1]
    return out[:1]


def _situ_delta(kind, text, fav):
    if fav is None or kind is None:
        return 0.0
    d = SITU.get((kind, text.split(" ")[0]))
    if not d:
        return 0.0
    if fav >= FAV_STRONG:
        return d[0]
    if fav < FAV_CLOSE:
        return d[1]
    return 0.0


def _pick(cands, n_needed=MIN_SAMPLE):
    """cands: (text, ok, n, ve_smeru_ocekavani, test, skutečný_kurz|None).
    p = pravděpodobnost z historie (mírně opatrná), kurz = skutečný kurz sázkovky, jinak odhad 1/p.
    Safe  = kurz 1,30–1,60, ve směru očekávání, drží ve formě (posl. 5 zápasů obou týmů ≥ 70 %,
            u žádného týmu nepadl v obou posledních 2) a sázkovka ho nepodceňuje (p × kurz ≥ 0,97).
    Value = kurz 1,80+ ve směru očekávání, forma ≥ 50 % a u skutečného kurzu výhoda 5–40 %
            (víc než 40 % většinou znamená, že statistika a trh počítají něco jiného, např. karty)."""
    good = []
    for t, ok, n, d, test, real in cands:
        if n >= n_needed:
            p = (ok + 0.5) / (n + 1)
            adj = (_CTX.get("adj") or {}).get(t, 0.0)
            p = max(0.01, min(0.97, p + adj))
            cat = (_CTX.get("cat") or {}).get(t)
            if cat:   # samoučení z vlastní bilance (data/calib_legs.json), stejně jako u hráčů v props.py
                p = selfcalib.adjust(p, cat)
            rok, rn, last2 = _recent(test)
            good.append({"t": t, "ok": ok, "n": n, "along": d, "p": p, "adj": adj, "rok": rok, "rn": rn, "last2": last2,
                         "test": test, "real": real, "o": real or 1 / p})
    form = lambda c, x: c["rn"] and c["rok"] / c["rn"] >= x
    safe_c = [c for c in good if SAFE_ODDS[0] <= c["o"] <= SAFE_ODDS[1] and c["along"] and form(c, 0.7)
              and not c["last2"] and (not c["real"] or c["p"] * c["real"] >= 0.97)]
    safe = min(safe_c, key=lambda c: (not c["real"], abs(c["o"] - 1.45))) if safe_c else None
    val_c = [c for c in good if VALUE_ODDS[0] <= c["o"] <= VALUE_ODDS[1] and c["along"] and form(c, 0.5)
             and (not c["real"] or 1.05 <= c["p"] * c["real"] <= 1.40)]  # výhoda nad 40 % = spíš chyba v datech
    value = max(val_c, key=lambda c: (c["p"] * c["o"], c["p"])) if val_c else None

    def txt(c):
        if not c:
            return "– žádná sázka, která by držela"
        if c["real"]:
            return f"{c['t']} · {_CTX.get('book')} {_odds(1 / c['real'])} · {c['ok']}/{c['n']} · forma {c['rok']}/{c['rn']}"
        return f"{c['t']} · ~{_odds(c['p'])} odhad · {c['ok']}/{c['n']} · forma {c['rok']}/{c['rn']}"
    return txt(safe), txt(value), safe, value


def _real(market, line=None, side=None, period="fulltime"):
    from .odds import price_for
    return price_for(_CTX.get("prices"), market, line, side, period)


def _totals(hh, ah, hid, aid, value_of, lines, proj, noun, market=None, period="fulltime", h2h=None, kind=None):
    """h2h = (⌀ ve vzájemných zápasech, počet): „pod“ nad průměrem vzájemných zápasů se nenabízí
    (20. 12. 2026 Getafe–Levante pod 6,5 karet, vzájemné ⌀ 7,2 → padlo 7)."""
    cands = []
    h2h_avg = h2h[0] if h2h and h2h[1] >= 3 else None
    for L in lines:
        over = lambda m, L=L: None if value_of(m) is None else value_of(m) > L
        under = lambda m, L=L: None if value_of(m) is None else value_of(m) < L
        ok, n = _rate(hh, ah, hid, aid, over)
        cands.append((f"Nad {_line(L)} {noun}", ok, n, proj is not None and proj > L, over,
                      _real(market, L, "over", period) if market else None))
        if h2h_avg is not None and h2h_avg > L:
            continue
        ok, n = _rate(hh, ah, hid, aid, under)
        cands.append((f"Pod {_line(L)} {noun}", ok, n, proj is not None and proj < L, under,
                      _real(market, L, "under", period) if market else None))
    if kind:
        fav = _CTX.get("fav")
        adj = _CTX.setdefault("adj", {})
        cat = _CTX.setdefault("cat", {})
        for c in cands:
            adj[c[0]] = _situ_delta(kind, c[0], fav)
            if kind == "fauly" and _CTX.get("league") in LEAGUE_FOULS:
                lo = LEAGUE_FOULS[_CTX["league"]]
                adj[c[0]] += lo[0] if c[0].startswith("Nad") else lo[1]
            cat[c[0]] = f"{kind} celkem {'více' if c[0].startswith('Nad') else 'méně'}"
    return cands


def _h2h_team(rows, key, names):
    """Průměr týmu ve vzájemných zápasech (key = ft/corners/…)."""
    vals = []
    for r in rows or []:
        try:
            a, b = (int(x) for x in (r.get(key) or "").split(":"))
        except ValueError:
            continue
        vals.append(a if r["home"] in names else b)
    return (sum(vals) / len(vals)) if vals else None


def _h2h_total(rows, key):
    vals = []
    for r in rows or []:
        try:
            vals.append(sum(int(x) for x in (r.get(key) or "").split(":")))
        except ValueError:
            continue
    return ((sum(vals) / len(vals)), len(vals)) if vals else (None, 0)


def build(m, hp, ap, exp, h2h_rows, home_names, away_names, odds=None):
    """Vrací (řádky tabulky, odůvodnění tipů [(druh, blok, tip, text)])."""
    hh, ah = hp.get("history", []), ap.get("history", [])
    hid, aid = m["home_id"], m["away_id"]
    H, A = m["home"], m["away"]
    R, WHY = [], []
    _CTX.update(hh=hh, ah=ah, hid=hid, aid=aid, prices=(odds or {}).get("prices"), book=(odds or {}).get("book"))
    _CTX["adj"] = {}
    _CTX["cat"] = {}
    _CTX["league"] = m.get("league")
    _CTX["fav"] = _fav_strength(_CTX.get("prices"))

    def h2h_note(key, noun):
        avg, k = _h2h_total(h2h_rows, key)
        return f" Ve vzájemných zápasech padá ⌀ {fmt(avg)} {noun} (posl. {k})." if k else ""

    def proj_note(p, noun):
        return f" Po srovnání útoku s obranou soupeře čekám {fmt(p)} {noun}." if p is not None else ""

    def row(label, a, b, f=fmt):
        R.append([label, f(a), f(b), ""])

    def sec(label):
        R.append([label, None, None, "sec"])

    def tips(block, ctx, picked, proj=None):
        safe, value, sc, vc = picked
        R.append(["Safe tip", safe, None, "safe"])
        R.append(["Value tip", value, None, "value"])
        for kind, c in (("safe", sc), ("value", vc)):
            if not c:
                continue
            t, ok, n, p, rok, rn, test = c["t"], c["ok"], c["n"], c["p"], c["rok"], c["rn"], c["test"]
            why = ctx + (f" Tip vyšel v {ok} z {n} zápasů ({H} doma + {A} venku), v posledních 5 zápasech obou týmů "
                         f"{rok}/{rn}, férový kurz podle statistiky ~{_odds(p)}.")
            if c["real"]:
                edge = (p * c["real"] - 1) * 100
                why += f" {_CTX.get('book')} vypisuje {_odds(1 / c['real'])}, výhoda {edge:+.0f} %."
                if block == "Karty":
                    why += " Pozor: sázkovka počítá všechny karty (i červené), statistika jen žluté."
            if c.get("adj"):
                fav = _CTX.get("fav") or 0
                sit = f"silný favorit ({fav:.0%})" if fav >= FAV_STRONG else f"vyrovnaný zápas (favorit {fav:.0%})"
                why += f" Situace: {sit} → šance upravena o {c['adj'] * 100:+.0f} b. podle zpětného testu."
            fails = _fails(test)
            if fails:
                why += " Nevyšel v: " + ", ".join(fails[:4]) + ("…" if len(fails) > 4 else "") + "."
            if kind == "safe":
                why += " Čára s rezervou ve směru očekávání."
            else:
                why += " Odvážnější čára ve směru očekávání, kurz je vyšší, než by odpovídalo statistice." if c["real"] \
                    else " Odvážnější čára ve směru očekávání, proto vyšší kurz."
            WHY.append({"kind": kind, "block": block, "tip": t, "why": why, "p": p, "ok": ok, "n": n,
                        "form": f"{rok}/{rn}", "odds": _odds(1 / c["real"]) if c["real"] else _odds(p),
                        "real": bool(c["real"]), "book": _CTX.get("book") if c["real"] else None, "price": c["o"]})

    # GÓLY
    eg = exp.get("goals") or (None, None)
    proj_g = None if None in eg else sum(eg)
    sec("GÓLY")
    row("⌀ vstřelených g.", hp.get("goals_for_home"), ap.get("goals_for_away"))
    row("⌀ obdržených g.", hp.get("goals_against_home"), ap.get("goals_against_away"))
    row("⌀ gólů h2h", _h2h_team(h2h_rows, "ft", home_names), _h2h_team(h2h_rows, "ft", away_names))
    c = _totals(hh, ah, hid, aid, _goals, [0.5, 1.5, 2.5, 3.5, 4.5], proj_g, "gólů", "totals")
    btts = lambda m: None if _goals(m) is None else (m["home_score"] > 0 and m["away_score"] > 0)
    ok, n = _rate(hh, ah, hid, aid, btts)
    both = (hp.get("score_rate") or 0) > 0.7 and (ap.get("score_rate") or 0) > 0.7
    nbtts = lambda m: None if btts(m) is None else not btts(m)
    c += [("Oba týmy dají gól", ok, n, both, btts, _real("bothteamsscore", None, "yes")),
          ("Oba týmy nedají gól", n - ok, n, not both, nbtts, _real("bothteamsscore", None, "no"))]
    ctx = (f"{H} doma dává ⌀ {fmt(hp.get('goals_for_home'))} a dostává {fmt(hp.get('goals_against_home'))}, "
           f"{A} venku dává {fmt(ap.get('goals_for_away'))} a dostává {fmt(ap.get('goals_against_away'))}. "
           f"Skóruje {H} v {_pct(hp.get('score_rate'))} a {A} v {_pct(ap.get('score_rate'))} zápasů."
           + proj_note(proj_g, "gólů") + h2h_note("ft", "gólů"))
    tips("Góly", ctx, _pick(c))
    row("% vstřelení gólu", hp.get("score_rate"), ap.get("score_rate"), f=_pct)

    # ROHY
    ec = exp.get("corners") or (None, None)
    sec("ROHY")
    row("⌀ rohů doma", hp.get("corners_for_home"), ap.get("corners_for_home"))
    row("⌀ rohů venku", hp.get("corners_for_away"), ap.get("corners_for_away"))
    row("⌀ rohů h2h", _h2h_team(h2h_rows, "corners", home_names), _h2h_team(h2h_rows, "corners", away_names))
    pc = None if None in ec else sum(ec)
    ctx = (f"{H} doma kope ⌀ {fmt(hp.get('corners_for_home'))} rohů a soupeři mu kopou {fmt(hp.get('corners_against_home'))}, "
           f"{A} venku kope {fmt(ap.get('corners_for_away'))} a povoluje {fmt(ap.get('corners_against_away'))}."
           + proj_note(pc, "rohů") + h2h_note("corners", "rohů"))
    tips("Rohy", ctx, _pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "corners"),
                        [6.5, 7.5, 8.5, 9.5, 10.5, 11.5, 12.5], None if None in ec else sum(ec), "rohů", "totals-corners", kind="rohy")))

    # STŘELY NA BRANKU
    proj_s = None
    if None not in (hp.get("sot_for_home"), ap.get("sot_for_away")):
        proj_s = _mix(hp.get("sot_for_home"), ap.get("sot_against_away")) + \
                 _mix(ap.get("sot_for_away"), hp.get("sot_against_home"))
    sec("STŘELY NA BRANKU")
    row("⌀ střel doma", hp.get("sot_for_home"), ap.get("sot_for_home"))
    row("⌀ střel venku", hp.get("sot_for_away"), ap.get("sot_for_away"))
    ctx = (f"{H} doma ⌀ {fmt(hp.get('sot_for_home'))} střel na branku, soupeři mu pouští {fmt(hp.get('sot_against_home'))}; "
           f"{A} venku {fmt(ap.get('sot_for_away'))}, obrana pouští {fmt(ap.get('sot_against_away'))}."
           + proj_note(proj_s, "střel na branku") + h2h_note("sot", "střel na branku"))
    tips("Střely na branku", ctx, _pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "sot"),
                        [5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 11.5], proj_s, "střel na branku")))

    # KARTY
    proj_y = exp.get("yellow")
    sec("KARTY")
    row("⌀ karet doma", hp.get("yellow_home"), ap.get("yellow_home"))
    row("⌀ karet venku", hp.get("yellow_away"), ap.get("yellow_away"))
    ctx = (f"{H} má doma ⌀ {fmt(hp.get('yellow_home'))} žlutých, {A} venku {fmt(ap.get('yellow_away'))}."
           + proj_note(proj_y, "žlutých karet") + h2h_note("yellow", "žlutých"))
    tips("Karty", ctx, _pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "yellow"),
                        [1.5, 2.5, 3.5, 4.5, 5.5, 6.5], proj_y, "žlutých karet", "totals-bookings",
                        h2h=_h2h_total(h2h_rows, "yellow"), kind="karty")))

    # FAULY
    ef = exp.get("fouls") or (None, None)
    sec("FAULY")
    row("⌀ faulů", hp.get("fouls"), ap.get("fouls"))
    row("⌀ faulován soupeřem", hp.get("fouls_drawn"), ap.get("fouls_drawn"))
    pf = None if None in ef else sum(ef)
    ctx = (f"{H} fauluje ⌀ {fmt(hp.get('fouls'))} a soupeři na něm {fmt(hp.get('fouls_drawn'))}, "
           f"{A} fauluje {fmt(ap.get('fouls'))} a na něm {fmt(ap.get('fouls_drawn'))}."
           + proj_note(pf, "faulů") + h2h_note("fouls", "faulů"))
    tips("Fauly", ctx, _pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "fouls"),
                        [17.5, 19.5, 21.5, 23.5, 25.5, 27.5, 29.5], None if None in ef else sum(ef), "faulů", kind="fauly")))

    # VÝSLEDEK (uživatel 21. 12.: moneyline / neprohra / bez remízy u jasných favoritů)
    WHY.extend(result_tips(H, A, hh, ah, hid, aid, _CTX.get("prices")))

    # POLOČAS
    sec("POLOČAS")
    row("⌀ remíza (%)", hp.get("ht_draw_rate"), ap.get("ht_draw_rate"), f=_pct)
    row("⌀ gólů v poločase", hp.get("ht_goals"), ap.get("ht_goals"))
    hg = [x for x in (hp.get("ht_goals"), ap.get("ht_goals")) if x is not None]
    proj_h = sum(hg) / len(hg) if hg else None
    c = _totals(hh, ah, hid, aid, _ht_goals, [0.5, 1.5, 2.5], proj_h, "gólů v 1. poločase", "totals", "p1")
    draw = lambda m: None if m.get("ht_home") is None or m.get("ht_away") is None else m["ht_home"] == m["ht_away"]
    ok, n = _rate(hh, ah, hid, aid, draw)
    dr = [x for x in (hp.get("ht_draw_rate"), ap.get("ht_draw_rate")) if x is not None]
    c.append(("Remíza v poločase", ok, n, bool(dr) and sum(dr) / len(dr) >= 0.45, draw, _real("1x2", None, "x", "p1")))
    htd = sum(1 for r in h2h_rows or [] if r.get("ht") and len(set(r["ht"].split(":"))) == 1)
    ctx = (f"Remíza po 1. poločase: {H} v {_pct(hp.get('ht_draw_rate'))}, {A} v {_pct(ap.get('ht_draw_rate'))} zápasů. "
           f"V 1. poločase padá ⌀ {fmt(hp.get('ht_goals'))} a {fmt(ap.get('ht_goals'))} gólu."
           + (f" Ve vzájemných zápasech remíza v poločase {htd}/{len(h2h_rows)}." if h2h_rows else ""))
    tips("Poločas", ctx, _pick(c))

    # STŘELCI (tabulka střelců za sezónu z football-data.org + forma týmu, soupeřova obrana)
    sc = m.get("scorers") or {}
    if sc.get("home") or sc.get("away"):
        sec("STŘELCI")
        cands = []
        best = {}
        for side, prof, opp, hist, tid, ha in (("home", hp, ap, hh, hid, 1.1), ("away", ap, hp, ah, aid, 0.9)):
            gf = [(x["home_score"] if x["home_id"] == tid else x["away_score"]) for x in hist
                  if x.get("home_score") is not None and x.get("away_score") is not None]
            season = sum(gf) / len(gf) if gf else None
            last5 = gf[:RECENT_N]
            att = 1.0 if not season or len(last5) < 3 else min(1.25, max(0.75, (sum(last5) / len(last5)) / season))
            scored5 = sum(1 for g in last5 if g > 0)
            opp_conc = opp.get("goals_against_away" if side == "home" else "goals_against_home")
            dfn = 1.0 if opp_conc is None else min(1.4, max(0.7, opp_conc / 1.35))
            team = full_name(H if side == "home" else A)
            for pl in sc.get(side) or []:
                if pl["apps"] < SCORER_MIN_APPS or pl["goals"] < SCORER_MIN_GOALS:
                    continue
                rate = (pl["goals"] + 0.75) / (pl["apps"] + 3)  # opatrně: přitažení k průměru 0,25 gólu/zápas
                rec = pl.get("recent")
                if rec:
                    rate = 0.6 * rate + 0.4 * rec[0] / max(rec[1], 1)
                lam = rate * math.sqrt(att * dfn) * ha
                p = min(SCORER_MAX_P, 1 - math.exp(-lam))
                c = {"pl": pl, "team": team, "p": p, "o": 1 / p, "rate": pl["goals"] / pl["apps"], "rec": rec,
                     "scored5": scored5, "n5": len(last5), "att": att, "dfn": dfn, "conc": opp_conc}
                cands.append(c)
                best.setdefault(side, c)
        hb, ab = best.get("home"), best.get("away")
        R.append(["Nejlepší střelec", f"{hb['pl']['name']} {hb['pl']['goals']} g." if hb else "–",
                  f"{ab['pl']['name']} {ab['pl']['goals']} g." if ab else "–", ""])
        row("⌀ gólů hráče na zápas", hb and hb["rate"], ab and ab["rate"], f=lambda x: "–" if x is None else f"{x:.2f}".replace(".", ","))
        row("Šance, že dá gól", hb and hb["p"], ab and ab["p"], f=_pct)
        if (hb and hb["rec"]) or (ab and ab["rec"]):
            R.append(["Góly v posl. 5 z.", f"{hb['rec'][0]}" if hb and hb["rec"] else "–",
                      f"{ab['rec'][0]}" if ab and ab["rec"] else "–", ""])

        def form_ok(c, need):
            if c["rec"] is not None and c["rec"][0] == 0:
                return False  # hráč nedal gól v posledních 5 zápasech
            return c["n5"] >= 3 and c["scored5"] >= need

        # safe tip na střelce jen se známou formou hráče (góly v posl. 5 zápasech z denních snímků)
        safe_c = [c for c in cands if SAFE_ODDS[0] <= c["o"] <= SAFE_ODDS[1] and form_ok(c, 4)
                  and c["rec"] is not None and c["rec"][0] >= 3]
        val_c = [c for c in cands if VALUE_ODDS[0] <= c["o"] <= VALUE_ODDS[1] and form_ok(c, 3)]
        sc_pick = max(safe_c, key=lambda c: c["p"]) if safe_c else None
        vc_pick = max(val_c, key=lambda c: c["p"]) if val_c else None

        def txt(c):
            if not c:
                return "– žádný střelec, který by držel"
            return f"Gól: {c['pl']['name']} · ~{_odds(c['p'])} odhad · {c['pl']['goals']} g./{c['pl']['apps']} z."
        R.append(["Safe tip", txt(sc_pick), None, "safe"])
        R.append(["Value tip", txt(vc_pick), None, "value"])
        for kind, c in (("safe", sc_pick), ("value", vc_pick)):
            if not c:
                continue
            pl = c["pl"]
            rate_txt = f"{c['rate']:.2f}".replace(".", ",")
            why = (f"{pl['name']} dal v sezóně {pl['goals']} gólů v {pl['apps']} zápasech (⌀ {rate_txt}"
                   + (f", z toho {pl['pens']} z penalt" if pl.get("pens") else "") + ").")
            why += f" Hraje za {c['team']}, ten skóroval v {c['scored5']} z posledních {c['n5']} zápasů"
            why += (", útok je teď v lepší formě než za sezónu." if c["att"] > 1.05 else
                    ", útok je teď slabší než za sezónu." if c["att"] < 0.95 else ".")
            if c["conc"] is not None:
                why += f" Soupeř inkasuje ⌀ {fmt(c['conc'])} gólu."
            if c["rec"]:
                why += f" Hráč dal v posledních {c['rec'][1]} zápasech {c['rec'][0]} gólů."
            else:
                why += " Formu hráče v posledních zápasech a jeho start v sestavě ověřuje AI."
            why += f" Odhad šance na gól {_pct(c['p'])}, férový kurz ~{_odds(c['p'])} (sázkovka kurz na střelce nevypisuje v našich datech)."
            t = txt(c).split(" · ")[0]
            WHY.append({"kind": kind, "block": "Střelci", "tip": t, "why": why, "p": c["p"], "ok": pl["goals"], "n": pl["apps"],
                        "form": f"{c['rec'][0]}/{c['rec'][1]}" if c["rec"] else f"{c['scored5']}/{c['n5']}",
                        "odds": _odds(c["p"]), "real": False, "book": None, "price": c["o"]})

    # STŘELY HRÁČŮ (1+ / 2+ střely na branku, zápas po zápase z API-Football)
    sh = m.get("shooters")
    if sh is not None:
        sec("STŘELY HRÁČŮ NA BRANKU")
        cands, best, most = [], {}, 0
        for side, opp, where in (("home", ap, "away"), ("away", hp, "home")):
            opp_sot = opp.get(f"sot_against_{where}") or opp.get("sot_against")
            f = 1.0 if not opp_sot else min(1.3, max(0.75, opp_sot / 4.2))
            team = full_name(H if side == "home" else A)
            for pl in (sh.get(side) or [])[:4]:
                most = max(most, pl["apps"])
                if pl["apps"] < PLAYER_MIN_APPS:
                    continue
                avg = sum(pl["sot"]) / pl["apps"]
                lam = avg * math.sqrt(f)
                best.setdefault(side, {"pl": pl, "avg": avg, "hits": sum(1 for x in pl["sot"] if x >= 1)})
                for k, word in ((1, "1+ střela na branku"), (2, "2+ střely na branku")):
                    ok = sum(1 for x in pl["sot"] if x >= k)
                    p_emp = (ok + 0.5) / (pl["apps"] + 1)
                    p_pois = 1 - math.exp(-lam) * (1 if k == 1 else 1 + lam)
                    p = min(0.85, (p_emp + p_pois) / 2)
                    last = [x >= k for x in pl["sot"][:RECENT_N]]
                    cands.append({"t": f"{word}: {pl['name']}", "pl": pl, "team": team, "p": p, "o": 1 / p, "ok": ok,
                                  "k": k, "rok": sum(last), "rn": len(last), "last2": len(last) >= 2 and not last[0] and not last[1],
                                  "avg": avg, "f": f, "opp_sot": opp_sot})
        hb, ab = best.get("home"), best.get("away")
        nm = lambda b: f"{b['pl']['name']}" if b else "–"
        R.append(["Nejvíc střílí", nm(hb), nm(ab), ""])
        row("⌀ SnB hráče", hb and hb["avg"], ab and ab["avg"])
        R.append(["Zápasy s 1+ SnB", f"{hb['hits']}/{hb['pl']['apps']}" if hb else "–",
                  f"{ab['hits']}/{ab['pl']['apps']}" if ab else "–", ""])
        safe_c = [c for c in cands if SAFE_ODDS[0] <= c["o"] <= SAFE_ODDS[1] and c["rn"] >= 5 and c["rok"] >= 4 and not c["last2"]]
        val_c = [c for c in cands if VALUE_ODDS[0] <= c["o"] <= VALUE_ODDS[1] and c["rn"] >= 5 and c["rok"] >= 2 and not c["last2"]]
        spk = max(safe_c, key=lambda c: c["p"]) if safe_c else None
        vpk = max(val_c, key=lambda c: c["p"]) if val_c else None

        def txt2(c):
            if not c:
                if not cands:
                    return f"– data o hráčích se teprve sbírají (zatím max. {most} z {PLAYER_MIN_APPS} zápasů)"
                return "– žádný hráč, který by držel"
            return f"{c['t']} · ~{_odds(c['p'])} odhad · {c['ok']}/{c['pl']['apps']} · forma {c['rok']}/{c['rn']}"
        R.append(["Safe tip", txt2(spk), None, "safe"])
        R.append(["Value tip", txt2(vpk), None, "value"])
        for kind, c in (("safe", spk), ("value", vpk)):
            if not c:
                continue
            pl = c["pl"]
            why = (f"{pl['name']} ({c['team']}) má ⌀ {fmt(c['avg'])} střel na branku na zápas, "
                   f"{'1+ střelu' if c['k'] == 1 else '2+ střely'} na branku měl v {c['ok']} z {pl['apps']} zápasů, v posledních {c['rn']} v {c['rok']}"
                   f" (posledně: {', '.join(str(x) for x in pl['sot'][:5])}).")
            if c["opp_sot"]:
                why += f" Soupeř pouští ⌀ {fmt(c['opp_sot'])} střel na branku" + (
                    " – víc než průměr." if c["f"] > 1.05 else " – míň než průměr." if c["f"] < 0.95 else ".")
            why += f" Odhad šance {_pct(c['p'])}, férový kurz ~{_odds(c['p'])} (kurz sázkovky na hráče v datech nemáme)."
            why += " Start v sestavě ověřuje AI."
            WHY.append({"kind": kind, "block": "Střely hráčů", "tip": c["t"], "why": why, "p": c["p"], "ok": c["ok"],
                        "n": pl["apps"], "form": f"{c['rok']}/{c['rn']}", "odds": _odds(c["p"]), "real": False,
                        "book": None, "price": c["o"]})
    return R, WHY
