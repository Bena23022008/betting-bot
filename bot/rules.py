"""Pravidla podle Béňova rozboru Konferenční ligy.

Princip: každé číslo týmu se porovná s tím, co soupeř povoluje.
Čekané rohy domácích = průměr (kolik domácí kopou doma, kolik hosté povolují venku). Stejně střely,
góly i fauly. U střelců se průměr hráče upraví podle toho, kolik střel na branku pouští obrana soupeře.
U každého tipu se navíc spočítá, jak často by v historii obou týmů vyšel (trefa X z Y), a z toho
minimální kurz, od kterého má sázka smysl.
"""
from statistics import mean

from . import config as C


def fmt(x, d=1):
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",")


def _m(vals):
    vals = [v for v in vals if v is not None]
    return mean(vals) if vals else None


def _mix(a, b):
    """Průměr útoku a obrany soupeře; když jedno chybí, vezme druhé."""
    if a is None:
        return b
    if b is None:
        return a
    return (a + b) / 2


def _or(a, b):
    return a if a is not None else b


def _side(m, tid):
    home = m["home_id"] == tid
    opp_id = m["away_id"] if home else m["home_id"]
    own = m["stats"].get(tid, {})
    opp = m["stats"].get(opp_id, {})
    gf, ga = (m["home_score"], m["away_score"]) if home else (m["away_score"], m["home_score"])
    hf, ha = (m.get("ht_home"), m.get("ht_away")) if home else (m.get("ht_away"), m.get("ht_home"))
    return home, own, opp, gf, ga, hf, ha


def team_profile(tid, history):
    """history: odehrané zápasy týmu, nejnovější první (max. TEAM_LAST_N)."""
    P = {"n": len(history), "history": history}
    rows = [_side(m, tid) for m in history]

    def pick(rs, where):
        return [r for r in rs if where is None or (where == "home") == r[0]]

    for where in (None, "home", "away"):
        sfx = "" if where is None else "_" + where
        rs = pick(rows, where)
        P["corners_for" + sfx] = _m([r[1].get("corners") for r in rs])
        P["corners_against" + sfx] = _m([r[2].get("corners") for r in rs])
        P["sot_for" + sfx] = _m([r[1].get("sot") for r in rs])
        P["sot_against" + sfx] = _m([r[2].get("sot") for r in rs])
        P["goals_for" + sfx] = _m([r[3] for r in rs])
        P["goals_against" + sfx] = _m([r[4] for r in rs])
        P["yellow" + sfx] = _m([r[1].get("yellow") for r in rs])
        P["fouls" + sfx] = _m([r[1].get("fouls") for r in rs])
        P["fouls_drawn" + sfx] = _m([r[2].get("fouls") for r in rs])
    P["yellow"] = _m([r[1].get("yellow") for r in rows])
    P["fouls"] = _m([r[1].get("fouls") for r in rows])
    P["fouls_drawn"] = _m([r[2].get("fouls") for r in rows])
    ht = [(r[5], r[6]) for r in rows if r[5] is not None and r[6] is not None]
    P["ht_n"] = len(ht)
    P["ht_draw_rate"] = (sum(a == b for a, b in ht) / len(ht)) if ht else None
    P["ht_goals"] = _m([a + b for a, b in ht])
    P["ht_lead_rate"] = (sum(a > b for a, b in ht) / len(ht)) if ht else None
    P["ht_trail_rate"] = (sum(a < b for a, b in ht) / len(ht)) if ht else None
    res = [r for r in rows if r[3] is not None and r[4] is not None]
    P["score_rate"] = (sum(r[3] > 0 for r in res) / len(res)) if res else None
    P["concede_rate"] = (sum(r[4] > 0 for r in res) / len(res)) if res else None

    per = {}
    for m in history:
        for p in m.get("players", {}).get(tid, []):
            d = per.setdefault(p["id"] or p["name"], {"name": p["name"], "sot": [], "goals": 0.0})
            d["sot"].append(p["sot"])
            d["goals"] += p.get("goals") or 0
    players = []
    for d in per.values():
        n = len(d["sot"])
        players.append({"name": d["name"], "apps": n, "avg": sum(d["sot"]) / n,
                        "hits": sum(1 for s in d["sot"] if s >= 1), "goals": int(d["goals"]),
                        "goal_rate": d["goals"] / n})
    P["shooters"] = sorted((p for p in players if p["apps"] >= C.SOT_MIN_APPS), key=lambda p: p["avg"], reverse=True)
    P["scorers"] = sorted((p for p in players if p["goals"] > 0), key=lambda p: p["goals"], reverse=True)[:3]
    return P


def baselines(profiles):
    """Průměry ze všech načtených týmů (pro porovnání obran)."""
    return {"sot": _m([p.get("sot_for") for p in profiles]) or 4.2,
            "goals": _m([p.get("goals_for") for p in profiles]) or 1.4}


# ---------- trefy v historii ----------

def _rate(h_hist, a_hist, hid, aid, test):
    """Kolikrát by tip vyšel v zápasech domácích doma a hostů venku."""
    sample = [m for m in h_hist if m["home_id"] == hid] + [m for m in a_hist if m["away_id"] == aid]
    if len(sample) < 6:
        sample = h_hist + a_hist
    ok = n = 0
    for m in sample:
        r = test(m)
        if r is None:
            continue
        n += 1
        ok += bool(r)
    return ok, n


def _tot(m, key):
    vals = [s.get(key) for s in m["stats"].values()]
    return None if len(vals) < 2 or None in vals else sum(vals)


def _team_val(m, tid, key):
    return (m["stats"].get(tid) or {}).get(key)


def _goals(m):
    return None if m["home_score"] is None or m["away_score"] is None else m["home_score"] + m["away_score"]


def _ht(m):
    return None if m.get("ht_home") is None or m.get("ht_away") is None else (m["ht_home"], m["ht_away"])


def stars(strength):
    return "⭐⭐⭐" if strength >= 0.66 else "⭐⭐" if strength >= 0.4 else "⭐"


def min_odds(ok, n):
    if not n:
        return None
    p = (ok + 0.5) / (n + 1)  # mírně opatrný odhad
    return round(1 / p * 1.05, 2)


def evaluate(match, hp, ap, base):
    """Vrátí (tipy, čekané hodnoty, srovnání hráčů s obranou soupeře)."""
    H, A = match["home"], match["away"]
    hid, aid = match["home_id"], match["away_id"]
    hh, ah = hp["history"], ap["history"]
    tips, exp = [], {}
    if hp["n"] < C.MIN_MATCHES or ap["n"] < C.MIN_MATCHES:
        return tips, exp, []

    def add(tip, market, why, strength, rate):
        ok, n = rate
        if n >= 4 and ok / n < 0.6:  # v historii nevycházel dost často -> vynech
            return
        strength = max(0.0, min(1.0, strength))
        if n:
            strength = 0.6 * strength + 0.4 * max(0.0, (ok / n - 0.5) * 2)
        tips.append({"tip": tip, "market": market, "why": why, "strength": round(strength, 3),
                     "stars": stars(strength), "hits": f"{ok} z {n}" if n else None,
                     "hit_rate": (ok / n) if n else None, "min_odds": min_odds(ok, n)})

    def total_test(key, line, over):
        def t(m):
            v = _tot(m, key)
            return None if v is None else (v > line if over else v < line)
        return t

    # --- Rohy: útok vs. obrana soupeře ---
    eh = _mix(_or(hp["corners_for_home"], hp["corners_for"]), _or(ap["corners_against_away"], ap["corners_against"]))
    ea = _mix(_or(ap["corners_for_away"], ap["corners_for"]), _or(hp["corners_against_home"], hp["corners_against"]))
    exp["corners"] = (eh, ea)
    if eh is not None and ea is not None:
        tot = eh + ea
        why = (f"{H} doma kope {fmt(hp['corners_for_home'])}, {A} venku povoluje {fmt(ap['corners_against_away'])}; "
               f"{A} venku kope {fmt(ap['corners_for_away'])}, {H} doma povoluje {fmt(hp['corners_against_home'])} "
               f"→ čekám {fmt(eh)} + {fmt(ea)} = {fmt(tot)}")
        L = C.CORNERS_UNDER_LINE
        if tot <= C.CORNERS_UNDER_MAX_TOTAL + 1:
            add(f"Rohy pod {fmt(L)}", "rohy", why, (L - tot) / 3, _rate(hh, ah, hid, aid, total_test("corners", L, False)))
        elif tot >= L + 1.5:
            add(f"Rohy nad {fmt(L)}", "rohy", why, (tot - L) / 3, _rate(hh, ah, hid, aid, total_test("corners", L, True)))
        for name, tid, val, own_hist in ((H, hid, eh, hh), (A, aid, ea, ah)):
            if val < C.CORNERS_TEAM_OVER_MIN - 1:
                continue
            line = 5.5 if val >= C.CORNERS_TEAM_OVER_MIN + 1 else C.CORNERS_TEAM_OVER_LINE
            add(f"Rohy {name} nad {fmt(line)}", "rohy", f"čekám {fmt(val)} rohu {name} (kope vs. soupeř povoluje)",
                (val - line) / 3,
                _rate(own_hist, [], tid, None,
                      lambda m, t=tid, l=line: None if _team_val(m, t, "corners") is None else _team_val(m, t, "corners") > l))

    # --- Karty ---
    if hp["yellow"] is not None and ap["yellow"] is not None:
        tot = hp["yellow"] + ap["yellow"]
        exp["yellow"] = tot
        why = f"{H} {fmt(hp['yellow'])} a {A} {fmt(ap['yellow'])} žluté na zápas → součet {fmt(tot)}"
        L = C.CARDS_LINE
        if tot >= C.CARDS_OVER_MIN_TOTAL:
            add(f"Karty nad {fmt(L)}", "karty", why, (tot - L) / 2, _rate(hh, ah, hid, aid, total_test("yellow", L, True)))
        elif tot <= C.CARDS_UNDER_MAX_TOTAL:
            add(f"Karty pod {fmt(L)}", "karty", why, (L - tot) / 2, _rate(hh, ah, hid, aid, total_test("yellow", L, False)))

    # --- Fauly: kolik tým fauluje vs. kolik faulů soupeř vybojuje ---
    fh, fa = _mix(hp["fouls"], ap["fouls_drawn"]), _mix(ap["fouls"], hp["fouls_drawn"])
    if fh is not None and fa is not None:
        tot = fh + fa
        exp["fouls"] = (fh, fa)
        why = (f"{H} fauluje {fmt(hp['fouls'])}, {A} {fmt(ap['fouls'])}; po srovnání s tím, kolik faulů "
               f"soupeř vybojuje, čekám {fmt(tot)}")
        L = C.FOULS_LINE
        if tot >= C.FOULS_OVER_MIN_TOTAL:
            add(f"Fauly nad {fmt(L)}", "fauly", why, (tot - L) / 5, _rate(hh, ah, hid, aid, total_test("fouls", L, True)))
        elif tot <= C.FOULS_UNDER_MAX_TOTAL:
            add(f"Fauly pod {fmt(L)}", "fauly", why, (L - tot) / 5, _rate(hh, ah, hid, aid, total_test("fouls", L, False)))

    # --- Góly: útok vs. obrana ---
    gh = _mix(_or(hp["goals_for_home"], hp["goals_for"]), _or(ap["goals_against_away"], ap["goals_against"]))
    ga = _mix(_or(ap["goals_for_away"], ap["goals_for"]), _or(hp["goals_against_home"], hp["goals_against"]))
    if gh is not None and ga is not None:
        tot = gh + ga
        exp["goals"] = (gh, ga)
        why = f"čekám {fmt(gh)} gólu {H} a {fmt(ga)} gólu {A} (útok vs. obrana soupeře) = {fmt(tot)}"
        if tot <= C.UNDER25_MAX_AVG_TOTAL:
            add("Pod 2,5 gólu", "góly", why, 2.5 - tot,
                _rate(hh, ah, hid, aid, lambda m: None if _goals(m) is None else _goals(m) < 2.5))
        elif tot >= 3.1:
            add("Nad 2,5 gólu", "góly", why, tot - 2.5,
                _rate(hh, ah, hid, aid, lambda m: None if _goals(m) is None else _goals(m) > 2.5))
        if tot >= 2.6:
            add("Nad 1,5 gólu", "góly", why, (tot - 1.5) / 2.5,
                _rate(hh, ah, hid, aid, lambda m: None if _goals(m) is None else _goals(m) > 1.5))
        if gh >= 1.2 and ga >= 1.2:
            add("Oba dají gól", "góly", why, (min(gh, ga) - 1.0) / 0.8,
                _rate(hh, ah, hid, aid, lambda m: None if _goals(m) is None else (m["home_score"] > 0 and m["away_score"] > 0)))

    # --- Poločas ---
    if hp["ht_n"] >= 4 and ap["ht_n"] >= 4:
        dr = (hp["ht_draw_rate"] + ap["ht_draw_rate"]) / 2
        if hp["ht_draw_rate"] >= C.HT_DRAW_MIN_RATE and ap["ht_draw_rate"] >= C.HT_DRAW_MIN_RATE:
            add("Remíza v poločase", "poločas",
                f"{H} remizuje v poločase v {hp['ht_draw_rate']:.0%} zápasů, {A} v {ap['ht_draw_rate']:.0%}",
                (dr - 0.4) / 0.3, _rate(hh, ah, hid, aid, lambda m: None if _ht(m) is None else _ht(m)[0] == _ht(m)[1]))
        if hp["ht_lead_rate"] >= C.HT_LEAD_MIN_RATE and ap["ht_trail_rate"] >= C.HT_LEAD_MIN_RATE - 0.1:
            def lead(m):
                h = _ht(m)
                if h is None:
                    return None
                own, opp = (h[0], h[1]) if m["home_id"] == hid else (h[1], h[0])
                return own > opp
            add(f"{H} vede v poločase", "poločas",
                f"{H} vede po poločase v {hp['ht_lead_rate']:.0%} zápasů, {A} prohrává v {ap['ht_trail_rate']:.0%}",
                ((hp["ht_lead_rate"] + ap["ht_trail_rate"]) / 2 - 0.4) / 0.3, _rate(hh, [], hid, None, lead))
        avg_ht = (hp["ht_goals"] + ap["ht_goals"]) / 2
        if avg_ht <= C.HT_UNDER15_MAX_AVG:
            add("1. poločas pod 1,5 gólu", "poločas",
                f"v 1. poločase zápasů {H} padá {fmt(hp['ht_goals'])} gólu, u {A} {fmt(ap['ht_goals'])}",
                1.5 - avg_ht, _rate(hh, ah, hid, aid, lambda m: None if _ht(m) is None else sum(_ht(m)) < 1.5))

    # --- Hráči: střely na branku a střelci proti obraně soupeře ---
    compare = []
    for team, prof, opp, opp_prof, where in ((H, hp, A, ap, "away"), (A, ap, H, hp, "home")):
        opp_sot = _or(opp_prof.get(f"sot_against_{where}"), opp_prof.get("sot_against"))
        opp_ga = _or(opp_prof.get(f"goals_against_{where}"), opp_prof.get("goals_against"))
        f_sot = max(0.7, min(1.35, (opp_sot or base["sot"]) / base["sot"]))
        f_g = max(0.6, min(1.5, (opp_ga or base["goals"]) / base["goals"]))
        label = "🟢 plus" if f_sot >= 1.1 else "🔴 mínus" if f_sot <= 0.9 else "⚪ průměr"
        for s in prof["shooters"][:3]:
            adj = s["avg"] * f_sot
            rate = s["hits"] / s["apps"]
            compare.append({"team": team, "name": s["name"], "avg": s["avg"], "adj": adj, "hits": s["hits"],
                            "apps": s["apps"], "opp": opp, "opp_sot": opp_sot, "label": label})
            if adj >= C.SOT_MIN_AVG and rate >= C.SOT_MIN_HIT_RATE:
                add(f"{s['name']} 1+ střela na branku", "střely",
                    f"{fmt(s['avg'], 2)} SnB na zápas, aspoň jednu v {s['hits']} z {s['apps']}; "
                    f"{opp} pouští {fmt(opp_sot)} SnB na zápas ({label})",
                    0.5 * (adj - 1) + rate - 0.45, (s["hits"], s["apps"]))
        best = max(prof["shooters"], key=lambda s: s["goal_rate"], default=None)
        if best and best["goal_rate"] * f_g >= C.SCORER_MIN_RATE:
            add(f"{best['name']} dá gól", "střelec",
                f"{best['goals']} gólů v {best['apps']} zápasech; {opp} dostává {fmt(opp_ga)} gólu na zápas",
                best["goal_rate"] * f_g - 0.1, (0, 0))

    tips.sort(key=lambda t: t["strength"], reverse=True)
    return tips, exp, compare


def bet_builder(tips):
    """Z nejlepších tipů jednoho zápasu (různé trhy) složí bet builder."""
    picked, markets = [], set()
    for t in tips:
        if t["stars"] == "⭐" or t["market"] in markets:
            continue
        picked.append(t)
        markets.add(t["market"])
        if len(picked) == 3:
            break
    if len(picked) < 2:
        return None
    p = 1.0
    for t in picked:
        p *= t["hit_rate"] or 0.6
    return {"legs": [t["tip"] for t in picked], "odds": round(1 / max(p, 0.05), 2),
            "stars": stars(min(t["strength"] for t in picked))}
