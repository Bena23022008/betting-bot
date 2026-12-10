"""Pravidla z Béňova sheetu „Konferenční liga – 5. kolo – rozbor a tipy“."""
from statistics import mean

from . import config as C


def fmt(x, d=1):
    return "–" if x is None else f"{x:.{d}f}".replace(".", ",")


def _avg(vals):
    vals = [v for v in vals if v is not None]
    return (mean(vals), len(vals)) if vals else (None, 0)


def team_profile(tid, history):
    """history: seznam odehraných zápasů týmu (nejnovější první) s doplněnými statistikami."""
    corners_home = [m["stats"].get(tid, {}).get("corners") for m in history if m["home_id"] == tid]
    corners_away = [m["stats"].get(tid, {}).get("corners") for m in history if m["away_id"] == tid]
    corners_all = corners_home + corners_away
    yellow = [m["stats"].get(tid, {}).get("yellow") for m in history[: C.CARDS_LAST_N]]
    scored, conceded, totals = [], [], []
    for m in history:
        if m["home_score"] is None or m["away_score"] is None:
            continue
        own, opp = (m["home_score"], m["away_score"]) if m["home_id"] == tid else (m["away_score"], m["home_score"])
        scored.append(own > 0)
        conceded.append(opp > 0)
        totals.append(own + opp)

    # hráči: střely na branku
    per_player = {}
    for m in history:
        for p in m["players"].get(tid, []):
            d = per_player.setdefault(p["id"] or p["name"], {"name": p["name"], "sot": [], "goals": 0})
            d["sot"].append(p["sot"])
            d["goals"] += p.get("goals") or 0
    shooters = []
    for d in per_player.values():
        n = len(d["sot"])
        if n < C.SOT_MIN_APPS:
            continue
        avg = sum(d["sot"]) / n
        hits = sum(1 for s in d["sot"] if s >= 1)
        shooters.append({"name": d["name"], "avg": avg, "hits": hits, "apps": n, "goals": d["goals"]})
    shooters.sort(key=lambda s: s["avg"], reverse=True)
    scorers = sorted(({"name": d["name"], "goals": int(d["goals"])} for d in per_player.values() if d["goals"] > 0),
                     key=lambda x: x["goals"], reverse=True)[:3]

    return {
        "n": len(history),
        "corners_home": _avg(corners_home)[0],
        "corners_away": _avg(corners_away)[0],
        "corners_all": _avg(corners_all)[0],
        "yellow": _avg(yellow)[0],
        "score_rate": (sum(scored) / len(scored)) if scored else None,
        "concede_rate": (sum(conceded) / len(conceded)) if conceded else None,
        "avg_total_goals": (sum(totals) / len(totals)) if totals else None,
        "shooters": shooters,
        "scorers": scorers,
    }


def evaluate(match, hp, ap):
    """Vrátí seznam tipů pro zápas. Každý tip má 'strength' 0–1 pro řazení."""
    tips = []
    if hp["n"] < C.MIN_MATCHES or ap["n"] < C.MIN_MATCHES:
        return tips
    H, A = match["home"], match["away"]

    # --- Rohy ---
    ch = hp["corners_home"] if hp["corners_home"] is not None else hp["corners_all"]
    ca = ap["corners_away"] if ap["corners_away"] is not None else ap["corners_all"]
    if ch is not None and ca is not None:
        total = ch + ca
        if total <= C.CORNERS_UNDER_MAX_TOTAL:
            tips.append({"tip": f"Rohy pod {fmt(C.CORNERS_UNDER_LINE)}", "market": "rohy",
                         "why": f"{H} doma {fmt(ch)} rohu, {A} venku {fmt(ca)}",
                         "strength": min(1, (C.CORNERS_UNDER_LINE - total) / 4)})
        for name, val, where in ((H, ch, "doma"), (A, ca, "venku")):
            if val >= C.CORNERS_TEAM_OVER_MIN:
                tips.append({"tip": f"Rohy {name} nad {fmt(C.CORNERS_TEAM_OVER_LINE)}", "market": "rohy",
                             "why": f"{name} {where} {fmt(val)} rohu na zápas",
                             "strength": min(1, (val - C.CORNERS_TEAM_OVER_LINE) / 5)})

    # --- Karty ---
    if hp["yellow"] is not None and ap["yellow"] is not None:
        tot = hp["yellow"] + ap["yellow"]
        why = f"{H} {fmt(hp['yellow'])} a {A} {fmt(ap['yellow'])} žluté na zápas (posl. {C.CARDS_LAST_N})"
        if tot >= C.CARDS_OVER_MIN_TOTAL:
            tips.append({"tip": f"Karty nad {fmt(C.CARDS_LINE)}", "market": "karty", "why": why,
                         "strength": min(1, (tot - C.CARDS_LINE) / 2.5)})
        elif tot <= C.CARDS_UNDER_MAX_TOTAL:
            tips.append({"tip": f"Karty pod {fmt(C.CARDS_LINE)}", "market": "karty", "why": why,
                         "strength": min(1, (C.CARDS_LINE - tot) / 2.5)})

    # --- Střelec 1+ střela na branku (max. jeden za tým, nejlepší) ---
    for prof in (hp, ap):
        for s in prof["shooters"]:
            rate = s["hits"] / s["apps"]
            if s["avg"] >= C.SOT_MIN_AVG and rate >= C.SOT_MIN_HIT_RATE:
                tips.append({"tip": f"{s['name']} 1+ střela na branku", "market": "střely",
                             "why": f"{fmt(s['avg'], 2)} SnB na zápas, alespoň jednu v {s['hits']} z {s['apps']} zápasů",
                             "strength": min(1, 0.5 * (s["avg"] - 1) + rate - 0.5)})
                break

    # --- Góly ---
    if hp["avg_total_goals"] is not None and ap["avg_total_goals"] is not None:
        avg_t = (hp["avg_total_goals"] + ap["avg_total_goals"]) / 2
        if avg_t <= C.UNDER25_MAX_AVG_TOTAL:
            tips.append({"tip": "Pod 2,5 gólu", "market": "góly",
                         "why": f"zápasy {H} mají v průměru {fmt(hp['avg_total_goals'])} gólu, {A} {fmt(ap['avg_total_goals'])}",
                         "strength": min(1, (2.5 - avg_t) / 1.2)})
    rates = [hp["score_rate"], ap["score_rate"], hp["concede_rate"], ap["concede_rate"]]
    if None not in rates:
        if (hp["score_rate"] >= C.BTTS_MIN_SCORE_RATE and ap["score_rate"] >= C.BTTS_MIN_SCORE_RATE
                and hp["concede_rate"] >= C.BTTS_MIN_CONCEDE_RATE and ap["concede_rate"] >= C.BTTS_MIN_CONCEDE_RATE):
            tips.append({"tip": "Oba dají gól", "market": "góly",
                         "why": f"{H} skóruje v {hp['score_rate']:.0%} zápasů, {A} v {ap['score_rate']:.0%}; oba často inkasují",
                         "strength": min(1, (hp["score_rate"] + ap["score_rate"]) / 2 - 0.5)})

    for t in tips:
        t["strength"] = round(max(0.0, t["strength"]), 3)
    tips.sort(key=lambda t: t["strength"], reverse=True)
    return tips
