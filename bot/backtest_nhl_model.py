"""Výběr nastavení a zpětný test bot/nhl_model.py.

  python -m bot.backtest_nhl_model uc     vybere nastavení na starších sezónách → site/nhl_params.json, pak test
  python -m bot.backtest_nhl_model test   jen test aktuální sezóny → site/backtest_nhl_model.md

Nastavení se vybírá na sezónách 2024/25 a 2025/26 (2023/24 je jen rozjezd), test = 2026/27.
"""
import copy
import json
import math
import os
import sys
from collections import defaultdict

from . import backtest_nhl as B
from . import nhl_model as M
from .nhl_predikce import LINKY, LINKY_HRAC, pasmo

SEZONY = [2023, 2024, 2025, 2026]
TEST = 2026


def dev(mu, x):
    """Poissonova odchylka (menší = lepší)."""
    mu = max(mu, 1e-4)
    return 2 * ((x * math.log(x / mu) if x > 0 else 0.0) - (x - mu))


def ztrata_tym(z, stat, p):
    t, s, n = M.Tymy(stat, p), 0.0, 0
    for i, (sez, zs) in enumerate(z):
        if i:
            t.nova_sezona()
        for m in zs:
            d = M.den(m["date"])
            if i:
                for me, o, doma in ((m["h"], m["a"], True), (m["a"], m["h"], False)):
                    s += dev(t.cekam(me, o, doma, d), m["t"][me][stat])
                    n += 1
            t.uc(m, d)
    return s / n


def ztrata_hrac(z, stat, p, tym_p):
    """z = [(sezóna, zápasy)]; soupeř z Tymy s už vybraným nastavením."""
    o_ = M.HRAC[stat]
    t, h, s, n = M.Tymy(o_, tym_p), M.Hraci(stat, p), 0.0, 0
    toi, poc = {}, {}
    for i, (sez, zs) in enumerate(z):
        if i:
            t.nova_sezona()
            h.nova_sezona()
            poc = {}
        for m in zs:
            d = M.den(m["date"])
            vl = {m["h"]: t.soupere(m["h"], m["a"], True, d), m["a"]: t.soupere(m["a"], m["h"], False, d)}
            pom = t.liga / t.liga_xg
            for g in m["hraci"]:
                pid, v = g["pid"], vl[g["team"]]
                if i and poc.get(pid, 0) >= 8 and toi[pid] >= (16 if g["pos"] == "D" else 12):
                    s += dev(h.cekam(pid, "D" if g["pos"] == "D" else "F", toi[pid], v), M._x(stat, g))
                    n += 1
                h.uc(g, v, pom)
                toi[pid] = toi.get(pid, g["toi"]) * 0.9 + 0.1 * g["toi"]
                poc[pid] = poc.get(pid, 0) + 1
            t.uc(m, d)
    return s / n


def hledej(f, p, mrizka, kol=2):
    """Po jednom parametru, dvě kola."""
    best = f(p)
    zac = best
    for _ in range(kol):
        zmena = False
        for k, hodnoty in mrizka.items():
            for v in hodnoty:
                if v == p[k]:
                    continue
                q = dict(p, **{k: v})
                e = f(q)
                if e < best - 1e-7:
                    best, p, zmena = e, q, True
        if not zmena:
            break
    return p, zac, best


def uc(z):
    train = [x for x in z if x[0] < TEST]
    ted = M.nacti_params()
    par = {"tym": {}, "hrac": {}, "r": {}, **({"br": ted["br"]} if "br" in ted else {})}   # brankáři a skóre: bot/uceni_nhl.py
    for s in M.TYM:
        g = {"decay": [0.96, 0.97, 0.98, 0.985, 0.99, 0.995], "k": [5.0, 10.0, 15.0, 25.0, 40.0], "carry": [0.2, 0.35, 0.5, 0.7, 0.9],
             "home": [0.97, 0.98, 1.0, 1.01, 1.02, 1.03], "b2b": [0.95, 0.97, 0.985, 1.0],
             "b2b_o": [1.0, 1.02, 1.04, 1.06], "liga_v": [0.001, 0.002, 0.004, 0.008]}
        if s == "g":
            g["xg"] = [0.0, 0.3, 0.5, 0.7, 0.9]
        par["tym"][s], a, b = hledej(lambda q, s=s: ztrata_tym(train, s, q), dict(M.DEF_TYM, b2b_o=1.0, liga_v=0.002), g)
        print(s, par["tym"][s], f"{a:.5f} → {b:.5f}", flush=True)
    for s, o in M.HRAC.items():
        g = {"decay": [0.97, 0.98, 0.99, 0.995, 1.0], "k": [5.0, 10.0, 15.0, 25.0, 40.0], "carry": [0.3, 0.6, 0.9], "beta": [0.0, 0.5, 1.0]}
        if s in ("gol", "bod"):
            g["xg"] = [0.0, 0.3, 0.6, 0.9] if s == "gol" else [0.0]
        par["hrac"][s], a, b = hledej(lambda q, s=s, o=o: ztrata_hrac(train, s, q, par["tym"][o]), dict(M.DEF_HRAC), g)
        print(s, par["hrac"][s], f"{a:.5f} → {b:.5f}", flush=True)
    pary, _ = projdi(train, par, od=train[1][0])
    par["r"] = {k: M.tvar_r(v) for k, v in pary.items()}
    par["r"].update({k: v for k, v in ted["r"].items() if k.startswith("skore")})
    print("r", par["r"])
    return par


def projdi(z, par, od, goly=None):
    """Dvojice (čekání, skutečnost) pro každý trh od sezóny `od`; vyhry = [(p, vyšlo)] bez nájezdů.
    Do `goly` přidá (čekání domácí, hosté, góly domácí, hosté)."""
    mod, pary, vyhry = M.Model(copy.deepcopy(par)), defaultdict(list), []
    goly = [] if goly is None else goly
    for i, (sez, zs) in enumerate(z):
        if i:
            mod.nova_sezona()
        odehr = defaultdict(int)
        for m in zs:
            h, a = m["h"], m["a"]
            if sez >= od and min(odehr[h], odehr[a]) >= 5:
                d = M.den(m["date"])
                br = {t: b[0] for t, b in m.get("br", {}).items()}
                c = mod.tymy(h, a, d, br)
                goly.append((*c["g"], m["t"][h]["g"], m["t"][a]["g"]))
                for s in M.TYM:
                    x, y = m["t"][h][s], m["t"][a][s]
                    pary[s] += [(c[s][0], x), (c[s][1], y)]
                    pary[s + "_t"].append((sum(c[s]), x + y))
                if m["t"][h]["g"] != m["t"][a]["g"]:
                    vyhry.append((M.vyhra(*c["g"], par["r"].get("skore")), m["t"][h]["g"] > m["t"][a]["g"]))
                vl = {h: mod.vlivy(h, a, True, d, br), a: mod.vlivy(a, h, False, d, br)}
                for g in m["hraci"]:
                    if mod.pouzitelny(g["pid"]):
                        for s, mu in mod.hrac(g["pid"], vl[g["team"]]).items():
                            pary["h_" + s].append((mu, M._x(s, g)))
            mod.uc(m)
            odehr[h] += 1
            odehr[a] += 1
    return pary, vyhry


def sance(k, mu, l, r, g=None):
    """Šance na víc než l: u gólů z přesného skóre g = (čekání domácí, hosté, strana), jinak z rozdělení."""
    if g and r.get("skore"):
        return M.goly_nad(g[0], g[1], g[2], l, r["skore"])[0]
    return M.nb_nad(mu, l, r.get(k))


def radky(pary, goly):
    """(trh, čekání, skutečnost, g pro sance())"""
    for k, v in pary.items():
        if k not in ("g", "g_t"):
            for mu, x in v:
                yield k, mu, x, None
    for h, a, x, y in goly:
        yield "g", h, x, (h, a, "h")
        yield "g", a, y, (h, a, "a")
        yield "g_t", h + a, x + y, (h, a, "t")


def test(z, par):
    goly = []
    pary, vyhry = projdi(z, par, od=TEST, goly=goly)
    out = ["# NHL model – zpětný test na sezóně 2026/27 (nastavení vybrané jen na 2024/25 a 2025/26)", "",
           "Data: MoneyPuck.com. S prodloužením, bez nájezdů.", "", "| co | počet | čekáme ⌀ | bylo ⌀ | chyba ⌀ |", "|---|---|---|---|---|"]
    for k, v in pary.items():
        n = len(v)
        out.append(f"| {k} | {n} | {sum(a for a, _ in v) / n:.2f} | {sum(b for _, b in v) / n:.2f} | {sum(abs(a - b) for a, b in v) / n:.2f} |")
    kal = defaultdict(lambda: [0, 0.0, 0])
    for k, mu, x, g in radky(pary, goly):
        linky = LINKY_HRAC[k[2:]] if k.startswith("h_") else LINKY[k]
        for l in linky:
            p = sance(k, mu, l, par["r"], g)
            for smer, q, ok in (("nad", p, x > l), ("pod", 1 - p, x < l)):
                b = pasmo(q)
                if b:
                    for klic in ((k, b), ("vše tým" if not k.startswith("h_") else "vše hráči", b), (f"{k} {smer} {l:g}", "80 %+" if q >= .8 else "")):
                        if klic[1]:
                            c = kal[klic]
                            c[0] += 1
                            c[1] += q
                            c[2] += ok
    for p, w in vyhry:
        for q, ok in ((p, w), (1 - p, not w)):
            b = pasmo(q)
            if b:
                c = kal[("výhra", b)]
                c[0] += 1
                c[1] += q
                c[2] += ok
    out += ["", "## Kalibrace po pásmech", "", "| trh | pásmo | počet | čekáme | vyšlo |", "|---|---|---|---|---|"]
    for (k, b), (n, s, w) in sorted(kal.items()):
        if b != "80 %+":
            out.append(f"| {k} | {b} | {n} | {s / n:.1%} | {w / n:.1%} |")
    out += ["", "## Linky, když dáváme 80 %+", "", "| linka | počet | čekáme | vyšlo |", "|---|---|---|---|"]
    for (k, b), (n, s, w) in sorted(kal.items()):
        if b == "80 %+" and n >= 30:
            out.append(f"| {k} | {n} | {s / n:.1%} | {w / n:.1%} |")
    return "\n".join(out) + "\n"


def main(argv):
    z = [(s, M.zapasy_z_hracu(B.load(s)[0], B.load_brankari(s))) for s in SEZONY]
    print({s: len(x) for s, x in z}, flush=True)
    os.makedirs("site", exist_ok=True)
    par = uc(z) if argv[:1] == ["uc"] else M.nacti_params()
    if argv[:1] == ["uc"]:
        json.dump(par, open("site/nhl_params.json", "w"), indent=1)
        print("PARAMS", json.dumps(par))
    txt = test(z, par)
    open("site/backtest_nhl_model.md", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main(sys.argv[1:])
