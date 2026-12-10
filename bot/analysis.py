"""Tabulka statistik a slovní rozbor ke každému zápasu (styl Béňova rozboru Konferenční ligy)."""
from . import config as C
from .rules import fmt


def _pair(a, b, d=1):
    return f"{fmt(a, d)}/{fmt(b, d)}"


def _pct(x):
    return "–" if x is None else f"{x:.0%}"


def stats_table(hp, ap):
    """Řádky [popis, domácí, hosté] z posledních až 15 zápasů."""
    return [
        ["Zápasů", str(hp["n"]), str(ap["n"])],
        ["Góly dal/dost", _pair(hp["goals_for"], hp["goals_against"]), _pair(ap["goals_for"], ap["goals_against"])],
        ["Góly D|V dal/dost", _pair(hp["goals_for_home"], hp["goals_against_home"]),
         _pair(ap["goals_for_away"], ap["goals_against_away"])],
        ["Rohy kope/pov", _pair(hp["corners_for"], hp["corners_against"]), _pair(ap["corners_for"], ap["corners_against"])],
        ["Rohy D|V kope/pov", _pair(hp["corners_for_home"], hp["corners_against_home"]),
         _pair(ap["corners_for_away"], ap["corners_against_away"])],
        ["SnB dal/pov", _pair(hp["sot_for"], hp["sot_against"]), _pair(ap["sot_for"], ap["sot_against"])],
        ["Žluté karty", fmt(hp["yellow"]), fmt(ap["yellow"])],
        ["Fauly / na něm", _pair(hp["fouls"], hp["fouls_drawn"]), _pair(ap["fouls"], ap["fouls_drawn"])],
        ["Dal/dostal gól %", f"{_pct(hp['score_rate'])}/{_pct(hp['concede_rate'])}",
         f"{_pct(ap['score_rate'])}/{_pct(ap['concede_rate'])}"],
        ["Remíza v poloč.", _pct(hp["ht_draw_rate"]), _pct(ap["ht_draw_rate"])],
        ["Góly 1. poloč.", fmt(hp["ht_goals"]), fmt(ap["ht_goals"])],
    ]


def _cmp(att, dfn):
    """Slovní srovnání útoku s obranou soupeře."""
    if att is None or dfn is None:
        return ""
    if dfn >= att * 1.15:
        return "proti obraně, která pouští víc, než je zvyklý"
    if dfn <= att * 0.85:
        return "proti obraně, která pouští méně"
    return "obrana soupeře zhruba odpovídá"


def write_analysis(m, hp, ap, exp, compare, tips):
    H, A = m["home"], m["away"]
    if hp["n"] < C.MIN_MATCHES or ap["n"] < C.MIN_MATCHES:
        return [f"Málo dat ({hp['n']} a {ap['n']} zápasů), zápas zatím nehodnotím."]
    L = []
    eh, ea = exp.get("corners", (None, None))
    L.append(f"Rohy: {H} doma kope {fmt(hp['corners_for_home'])} a povoluje {fmt(hp['corners_against_home'])}. "
             f"{A} venku kope {fmt(ap['corners_for_away'])} a povoluje {fmt(ap['corners_against_away'])}. "
             + (f"Po srovnání útoku s obranou čekám {fmt(eh)} + {fmt(ea)} = {fmt(eh + ea)} rohů."
                if eh is not None and ea is not None else ""))
    if exp.get("yellow") is not None:
        L.append(f"Karty: {H} {fmt(hp['yellow'])}, {A} {fmt(ap['yellow'])} žluté na zápas, součet {fmt(exp['yellow'])}.")
    if exp.get("fouls"):
        fh, fa = exp["fouls"]
        L.append(f"Fauly: {H} fauluje {fmt(hp['fouls'])} (soupeři na něm {fmt(hp['fouls_drawn'])}), "
                 f"{A} {fmt(ap['fouls'])} (na něm {fmt(ap['fouls_drawn'])}). Čekám {fmt(fh + fa)} faulů.")
    h_att, a_def = hp["sot_for_home"], ap["sot_against_away"]
    a_att, h_def = ap["sot_for_away"], hp["sot_against_home"]
    L.append(f"Střely na branku: {H} doma {fmt(h_att)}, {A} venku pouští {fmt(a_def)} ({_cmp(h_att, a_def)}). "
             f"{A} venku {fmt(a_att)}, {H} doma pouští {fmt(h_def)} ({_cmp(a_att, h_def)}).".replace(" ()", ""))
    if exp.get("goals"):
        gh, ga = exp["goals"]
        L.append(f"Góly: čekám zhruba {fmt(gh)} : {fmt(ga)}. {H} skóroval v {_pct(hp['score_rate'])} zápasů, "
                 f"{A} inkasoval v {_pct(ap['concede_rate'])}.")
    if hp["ht_n"] and ap["ht_n"]:
        L.append(f"Poločas: remíza po 1. poločase u {H} v {_pct(hp['ht_draw_rate'])}, u {A} v {_pct(ap['ht_draw_rate'])}. "
                 f"V 1. poločase padá {fmt(hp['ht_goals'])} a {fmt(ap['ht_goals'])} gólu.")
    sc = lambda p: ", ".join(f"{s['name']} {s['goals']}" for s in p["scorers"]) or "bez dat"
    if hp["scorers"] or ap["scorers"]:
        L.append(f"Střelci (posl. {C.TEAM_LAST_N}): {H}: {sc(hp)}. {A}: {sc(ap)}.")
    if compare:
        L.append("SnB hráčů proti obraně soupeře: " + "; ".join(
            f"{c['name']} {fmt(c['avg'], 2)} ({c['hits']} z {c['apps']}) vs {c['opp']} {fmt(c['opp_sot'])} → {c['label']}"
            for c in compare) + ".")
    elif not hp["shooters"] and not ap["shooters"]:
        L.append("Střelci a střely hráčů: pro tyto týmy zatím data o hráčích nemám.")
    if tips:
        L.append("👉 Tip: " + ", ".join(f"{t['tip']} {t['stars']}" for t in tips[:4]) + ".")
    else:
        L.append("👉 Tip: nic výrazného, zápas bych vynechal.")
    return L
