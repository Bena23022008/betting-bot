"""Tabulka statistik a slovní rozbor ke každému zápasu (styl Béňova rozboru Konferenční ligy)."""
from . import config as C
from .rules import fmt


def _pair(a, b, d=1):
    return f"{fmt(a, d)}/{fmt(b, d)}"


def _pct(x):
    return "–" if x is None else f"{x:.0%}"


def stats_table(hp, ap, exp=None):
    """Řádky [popis, domácí, hosté, součet]; řádek se samým názvem bloku je nadpis.
    Domácí tým = jeho domácí zápasy, hosté = jejich venkovní (kde jsou data), jinak všechny."""
    exp = exp or {}

    def hv(key):  # domácí doma, hosté venku
        return (hp.get(key + "_home") if hp.get(key + "_home") is not None else hp.get(key),
                ap.get(key + "_away") if ap.get(key + "_away") is not None else ap.get(key))

    def row(label, a, b, tot=None, f=fmt):
        en = lambda v: v.replace(",", ".")  # tabulka je anglicky
        return [label, en(f(a)), en(f(b)), "" if tot is None else en(fmt(tot))]

    eg = exp.get("goals") or (None, None)
    ec = exp.get("corners") or (None, None)
    ef = exp.get("fouls") or (None, None)
    gf, ga = hv("goals_for"), hv("goals_against")
    cf, ca = hv("corners_for"), hv("corners_against")
    sf, sa = hv("sot_for"), hv("sot_against")
    s = lambda x, y: None if x is None or y is None else x + y
    return [
        ["Matches played", str(hp["n"]), str(ap["n"]), ""],
        ["Goals · home / away", None, None, None],
        row("Goals scored / match", gf[0], gf[1]),
        row("Goals conceded / match", ga[0], ga[1]),
        row("Projected goals", eg[0], eg[1], s(*eg)),
        row("Matches scored in", hp["score_rate"], ap["score_rate"], f=_pct),
        ["Corner kicks · home / away", None, None, None],
        row("Corner kicks / match", cf[0], cf[1]),
        row("Corner kicks conceded", ca[0], ca[1]),
        row("Projected corners", ec[0], ec[1], s(*ec)),
        ["Shots on target", None, None, None],
        row("Shots on target / match", sf[0], sf[1]),
        row("Shots on target conceded", sa[0], sa[1]),
        ["Cards", None, None, None],
        row("Yellow cards / match", hp["yellow"], ap["yellow"], s(hp["yellow"], ap["yellow"])),
        ["Fouls", None, None, None],
        row("Fouls committed", hp["fouls"], ap["fouls"]),
        row("Fouls drawn", hp["fouls_drawn"], ap["fouls_drawn"]),
        row("Projected fouls", ef[0], ef[1], s(*ef)),
        ["Half-time", None, None, None],
        row("Draw at half-time", hp["ht_draw_rate"], ap["ht_draw_rate"], f=_pct),
        row("1st half goals / match", hp["ht_goals"], ap["ht_goals"]),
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
