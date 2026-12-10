"""Tabulka zápasu podle Béňovy šablony: Domácí vs Hosté, bloky Góly / Rohy / Střely na branku / Karty /
Fauly / Poločas, v každém průměry obou týmů a pod tím safe tip a value tip.

Kurz se odhadne z historie (domácí doma + hosté venku): kurz = 1 / úspěšnost.
Safe tip  = kurz 1,30–1,60.
Value tip = kurz 1,80–3,00 ve směru, kam ukazuje očekávání proti soupeři.
Řádky: [popis, domácí, hosté, druh]; druh: "" = čísla, "sec" = nadpis bloku, "safe"/"value" = tip přes oba sloupce.
"""
from .rules import _mix, _rate, fmt

SAFE_ODDS = (1.30, 1.60)
VALUE_ODDS = (1.80, 3.00)
MIN_SAMPLE = 6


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


def _pick(cands, n_needed=MIN_SAMPLE):
    """cands: (text, ok, n, ve_smeru_ocekavani). Kurz = 1 / pravděpodobnost z historie (mírně opatrná).
    Safe = kurz 1,30–1,60 (nejblíž 1,45), value = kurz 1,80 a víc, ve směru očekávání (nejpravděpodobnější)."""
    good = []
    for t, ok, n, d in cands:
        if n >= n_needed:
            p = (ok + 0.5) / (n + 1)
            good.append((t, ok, n, d, p))
    safe_c = [c for c in good if SAFE_ODDS[0] <= 1 / c[4] <= SAFE_ODDS[1]]
    safe = min(safe_c, key=lambda c: (not c[3], abs(1 / c[4] - 1.45))) if safe_c else None
    val_c = [c for c in good if VALUE_ODDS[0] <= 1 / c[4] <= VALUE_ODDS[1] and c[3]]
    value = max(val_c, key=lambda c: c[4]) if val_c else None

    def txt(c):
        if not c:
            return "– (žádná sázka v tomhle kurzu)"
        return f"{c[0]}  ·  kurz ~{_odds(c[4])}  ·  {c[1]}/{c[2]}"
    return txt(safe), txt(value)


def _totals(hh, ah, hid, aid, value_of, lines, proj, noun):
    cands = []
    for L in lines:
        ok, n = _rate(hh, ah, hid, aid, lambda m: None if value_of(m) is None else value_of(m) > L)
        cands.append((f"Nad {_line(L)} {noun}", ok, n, proj is not None and proj > L))
        ok, n = _rate(hh, ah, hid, aid, lambda m: None if value_of(m) is None else value_of(m) < L)
        cands.append((f"Pod {_line(L)} {noun}", ok, n, proj is not None and proj < L))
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


def build(m, hp, ap, exp, h2h_rows, home_names, away_names):
    hh, ah = hp.get("history", []), ap.get("history", [])
    hid, aid = m["home_id"], m["away_id"]
    R = []

    def row(label, a, b, f=fmt):
        R.append([label, f(a), f(b), ""])

    def sec(label):
        R.append([label, None, None, "sec"])

    def tips(safe, value):
        R.append(["Safe tip", safe, None, "safe"])
        R.append(["Value tip", value, None, "value"])

    # GÓLY
    eg = exp.get("goals") or (None, None)
    proj_g = None if None in eg else sum(eg)
    sec("GÓLY")
    row("⌀ vstřelených g.", hp.get("goals_for_home"), ap.get("goals_for_away"))
    row("⌀ obdržených g.", hp.get("goals_against_home"), ap.get("goals_against_away"))
    row("⌀ gólů h2h", _h2h_team(h2h_rows, "ft", home_names), _h2h_team(h2h_rows, "ft", away_names))
    c = _totals(hh, ah, hid, aid, _goals, [0.5, 1.5, 2.5, 3.5, 4.5], proj_g, "gólů")
    btts = lambda m: None if _goals(m) is None else (m["home_score"] > 0 and m["away_score"] > 0)
    ok, n = _rate(hh, ah, hid, aid, btts)
    both = (hp.get("score_rate") or 0) > 0.7 and (ap.get("score_rate") or 0) > 0.7
    c += [("Oba týmy dají gól", ok, n, both),
          ("Oba týmy nedají gól", n - ok, n, not both)]
    tips(*_pick(c))
    row("% vstřelení gólu", hp.get("score_rate"), ap.get("score_rate"), f=_pct)

    # ROHY
    ec = exp.get("corners") or (None, None)
    sec("ROHY")
    row("⌀ rohů doma", hp.get("corners_for_home"), ap.get("corners_for_home"))
    row("⌀ rohů venku", hp.get("corners_for_away"), ap.get("corners_for_away"))
    row("⌀ rohů h2h", _h2h_team(h2h_rows, "corners", home_names), _h2h_team(h2h_rows, "corners", away_names))
    tips(*_pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "corners"),
                        [6.5, 7.5, 8.5, 9.5, 10.5, 11.5, 12.5], None if None in ec else sum(ec), "rohů")))

    # STŘELY NA BRANKU
    proj_s = None
    if None not in (hp.get("sot_for_home"), ap.get("sot_for_away")):
        proj_s = _mix(hp.get("sot_for_home"), ap.get("sot_against_away")) + \
                 _mix(ap.get("sot_for_away"), hp.get("sot_against_home"))
    sec("STŘELY NA BRANKU")
    row("⌀ střel doma", hp.get("sot_for_home"), ap.get("sot_for_home"))
    row("⌀ střel venku", hp.get("sot_for_away"), ap.get("sot_for_away"))
    tips(*_pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "sot"),
                        [5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 11.5], proj_s, "střel na branku")))

    # KARTY
    proj_y = exp.get("yellow")
    sec("KARTY")
    row("⌀ karet doma", hp.get("yellow_home"), ap.get("yellow_home"))
    row("⌀ karet venku", hp.get("yellow_away"), ap.get("yellow_away"))
    tips(*_pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "yellow"),
                        [1.5, 2.5, 3.5, 4.5, 5.5, 6.5], proj_y, "žlutých karet")))

    # FAULY
    ef = exp.get("fouls") or (None, None)
    sec("FAULY")
    row("⌀ faulů", hp.get("fouls"), ap.get("fouls"))
    row("⌀ faulován soupeřem", hp.get("fouls_drawn"), ap.get("fouls_drawn"))
    tips(*_pick(_totals(hh, ah, hid, aid, lambda m: _sum_stat(m, "fouls"),
                        [17.5, 19.5, 21.5, 23.5, 25.5, 27.5, 29.5], None if None in ef else sum(ef), "faulů")))

    # POLOČAS
    sec("POLOČAS")
    row("⌀ remíza (%)", hp.get("ht_draw_rate"), ap.get("ht_draw_rate"), f=_pct)
    row("⌀ gólů v poločase", hp.get("ht_goals"), ap.get("ht_goals"))
    hg = [x for x in (hp.get("ht_goals"), ap.get("ht_goals")) if x is not None]
    proj_h = sum(hg) / len(hg) if hg else None
    c = _totals(hh, ah, hid, aid, _ht_goals, [0.5, 1.5, 2.5], proj_h, "gólů v 1. poločase")
    draw = lambda m: None if m.get("ht_home") is None or m.get("ht_away") is None else m["ht_home"] == m["ht_away"]
    ok, n = _rate(hh, ah, hid, aid, draw)
    dr = [x for x in (hp.get("ht_draw_rate"), ap.get("ht_draw_rate")) if x is not None]
    c.append(("Remíza v poločase", ok, n, bool(dr) and sum(dr) / len(dr) >= 0.45))
    tips(*_pick(c))
    return R
