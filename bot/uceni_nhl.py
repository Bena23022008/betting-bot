"""Pokusy s NHL modelem: co zpřesní předpovědi. Vybírá se jen na 2024/25 a 2025/26, 2026/27 je test.
  python -m bot.uceni_nhl → site/uceni_nhl.md
  python -m bot.uceni_nhl porovnej → dřívější nastavení proti nhl_params.json na všech trzích
"""
import copy
import math
import os
import sys
from collections import defaultdict
from multiprocessing import Pool

from . import backtest_nhl as B
from . import backtest_nhl_model as T
from . import nhl_model as M
from .nhl_predikce import LINKY, LINKY_HRAC


def ll(p, ok):
    p = min(max(p, 1e-6), 1 - 1e-6)
    return -math.log(p if ok else 1 - p)


def ztrata_r(pary, linky, r):
    return sum(ll(M.nb_nad(mu, l, r), x > l) for mu, x in pary for l in linky) / len(pary) / len(linky)


def tvar(arg):
    """Nejlepší r (záporné = užší než Poisson) podle linek."""
    k, tr, te, r0 = arg
    L = LINKY[k]
    hi = max(m for m, _ in tr + te)
    kand = [None] + [1 / v for v in (-.06, -.045, -.035, -.025, -.018, -.012, -.006, -.003, .0015, .003, .006, .012, .02, .03, .045, .06, .08, .1) if v > 0 or -1 / v > 2 * hi]
    r = min(kand, key=lambda q: ztrata_r(tr, L, q))
    return f"| tvar {k} | r {r0} → {r and round(r, 1)} | {ztrata_r(tr, L, r0):.5f} → {ztrata_r(tr, L, r):.5f} | {ztrata_r(te, L, r0):.5f} → {ztrata_r(te, L, r):.5f} |"


def skore_ll(data, par):
    return sum(-math.log(max(M.skore(h, a, *par)[1][x][y], 1e-9)) for (h, a), (x, y) in data if x < M.NG and y < M.NG) / len(data)


def linky_skore(data, par):
    """Log-loss na gólových linkách: (starý Poisson, matice skóre) pro tým a součet."""
    s = defaultdict(lambda: [0.0, 0.0, 0])
    for (h, a), (x, y) in data:
        m = M.skore(h, a, *par)[1]
        for k, mu, v, f in (("g", h, x, lambda i, j: i), ("g", a, y, lambda i, j: j), ("g_t", h + a, x + y, lambda i, j: i + j)):
            roz = defaultdict(float)
            for i, row in enumerate(m):
                for j, p in enumerate(row):
                    roz[f(i, j)] += p
            for l in LINKY[k]:
                c = s[(k, l)]
                c[0] += ll(M.nb_nad(mu, l, None), v > l)
                c[1] += ll(sum(p for q, p in roz.items() if q > l), v > l)
                c[2] += 1
    return s


def hledej_skore(tr):
    return min((_hledej_skore(tr, p) for p in ([0.1, 0.65, 0.1], [0.5, 0.65, 0.2])), key=lambda q: skore_ll(tr, q))


def _hledej_skore(tr, par):
    best = skore_ll(tr, par)
    for krok in (0.1, 0.05):
        for _ in range(3):
            z = False
            for i in range(3):
                for s in (-krok, krok):
                    q = list(par)
                    q[i] = round(q[i] + s, 3)
                    if q[i] < 0 or (i and q[i] > 0.95):
                        continue
                    e = skore_ll(tr, q)
                    if e < best - 1e-7:
                        par, best, z = q, e, True
            if not z:
                break
    return par


def stredy(arg):
    z, stat, par = arg
    g = {"b2b_o": [1.0, 1.02, 1.04, 1.06], "liga_v": [0.001, 0.002, 0.004, 0.008, 0.015]}
    p0 = dict(par, b2b_o=1.0, liga_v=0.002)
    tr = [x for x in z if x[0] < T.TEST]
    p, a, b = T.hledej(lambda q: T.ztrata_tym(tr, stat, q), p0, g)
    ta, tb = jen_test(z, stat, p0), jen_test(z, stat, p)
    return f"| střed {stat} | b2b soupeře {p['b2b_o']}, rychlost ligy {p['liga_v']} | {a:.5f} → {b:.5f} | {ta:.5f} → {tb:.5f} |"


def jen_test(z, stat, p):
    n = {k: sum(len(y) for s, y in z[1:] if s < k) for k in (T.TEST, T.TEST + 1)}
    tr = [x for x in z if x[0] < T.TEST]
    return (T.ztrata_tym(z, stat, p) * n[T.TEST + 1] - T.ztrata_tym(tr, stat, p) * n[T.TEST]) / (n[T.TEST + 1] - n[T.TEST])


def brank(z, par, gol):
    """Předpověď gólů soupeře × (forma brankáře)^β; brankář = kdo opravdu chytal (před zápasem se ví)."""
    mod, rad = M.Tymy("g", par), []
    for i, (sez, zs) in enumerate(z):
        if i:
            mod.nova_sezona()
        for m in zs:
            d, gg = M.den(m["date"]), gol[sez].get(m["gid"], {})
            for me, o, doma in ((m["h"], m["a"], True), (m["a"], m["h"], False)):
                if o in gg:
                    rad.append((sez, mod.cekam(me, o, doma, d), m["t"][me]["g"], gg[o], o))
            mod.uc(m, d)

    def zkus(k, dec, beta, rel):
        s, t, e = {}, {}, defaultdict(lambda: [0.0, 0])
        for sez, mu, x, (pid, _, xg, gg), tym in rad:
            f = lambda q: (q[0] + k) / (q[1] + k)
            b = f(s.get(pid, (0, 0)))
            tt = t.get(tym, 1.0)
            if sez > T.SEZONY[0]:
                c = e[sez]
                c[0] += T.dev(mu * (b / (tt if rel else 1)) ** beta, x)
                c[1] += 1
            q = s.get(pid, (0, 0))
            s[pid] = (q[0] * dec + gg, q[1] * dec + xg)
            t[tym] = tt + 0.05 * (b - tt)
        tr = [e[y] for y in e if y < T.TEST]
        return sum(a for a, _ in tr) / sum(n for _, n in tr), e[T.TEST][0] / e[T.TEST][1]
    zaklad = zkus(50, 1, 0, False)
    v = {(k, dec, b, rel): zkus(k, dec, b, rel) for k in (30, 60, 120, 240) for dec in (0.99, 1.0) for b in (0.5, 1.0) for rel in (False, True)}
    nej = min(v, key=lambda q: v[q][0])
    return [f"| brankář | k {nej[0]}, zapomínání {nej[1]}, síla {nej[2]}, proti týmu {nej[3]} | {zaklad[0]:.5f} → {v[nej][0]:.5f} | {zaklad[1]:.5f} → {v[nej][1]:.5f} |"]


def puvodni():
    """Nastavení před 2. 1. 2027 01:50, pro srovnání."""
    p = copy.deepcopy(M.nacti_params())
    p.pop("br", None)
    for t in p["tym"].values():
        t.pop("b2b_o", None)
        t.pop("liga_v", None)
    p["r"].update(pen=None, pen_t=12.92)
    p["r"].pop("skore", None)
    return p


def chyby(arg):
    """{(trh, test?): [log-loss, počet, 80–99 %: čekáme, vyšlo, počet]}"""
    z, par = arg
    s = defaultdict(lambda: [0.0, 0, 0.0, 0, 0])
    for test, od, zz in ((0, T.SEZONY[1], [x for x in z if x[0] < T.TEST]), (1, T.TEST, z)):
        goly = []
        pary, vyhry = T.projdi(zz, par, od=od, goly=goly)
        for k, mu, x, g in T.radky(pary, goly):
            for l in (LINKY_HRAC[k[2:]] if k.startswith("h_") else LINKY[k]):
                p = T.sance(k, mu, l, par["r"], g)
                c = s[(k, test)]
                c[0] += ll(p, x > l)
                c[1] += 1
                for q, ok in ((p, x > l), (1 - p, x < l)):
                    if .8 <= q < .99:
                        c[2] += q
                        c[3] += ok
                        c[4] += 1
        for p, ok in vyhry:
            s[("výhra", test)][0] += ll(p, ok)
            s[("výhra", test)][1] += 1
    return dict(s)


def porovnej():
    z = [(s, M.zapasy_z_hracu(B.load(s)[0], B.load_brankari(s))) for s in T.SEZONY]
    with Pool(2) as pool:
        a, b = pool.map(chyby, [(z, puvodni()), (z, M.nacti_params())])
    f = lambda c: f"{c[2] / c[4]:.1%} / {c[3] / c[4]:.1%}" if c[4] else "–"
    out = ["# NHL model: dřív a teď", "", "Log-loss na všech linkách (menší = lepší). Test = 2026/27. Data: MoneyPuck.com.", "",
           "| trh | starší sezóny | test | test 80 %+ dřív: čekáme / vyšlo | teď |", "|---|---|---|---|---|"]
    for k in sorted({k for k, _ in a}):
        q = [v[(k, t)][0] / v[(k, t)][1] for t in (0, 1) for v in (a, b)]
        out.append(f"| {k} | {q[0]:.5f} → {q[1]:.5f} | {q[2]:.5f} → {q[3]:.5f} | {f(a[(k, 1)])} | {f(b[(k, 1)])} |")
    return "\n".join(out) + "\n"


def main():
    if sys.argv[1:] == ["porovnej"]:
        os.makedirs("site", exist_ok=True)
        txt = porovnej()
        open("site/uceni_nhl.md", "w", encoding="utf-8").write(txt)
        print(txt)
        return
    z = [(s, M.zapasy_z_hracu(B.load(s)[0], B.load_brankari(s))) for s in T.SEZONY]
    gol = {s: B.load_brankari(s) for s in T.SEZONY}
    par = M.nacti_params()
    tr = [x for x in z if x[0] < T.TEST]

    def skoruj(zz, od):
        mod, data = M.Model(par), []
        for i, (sez, zs) in enumerate(zz):
            if i:
                mod.nova_sezona()
            for m in zs:
                h, a = m["h"], m["a"]
                if sez >= od:
                    data.append((mod.tymy(h, a, M.den(m["date"]))["g"], (m["t"][h]["g"], m["t"][a]["g"])))
                mod.uc(m)
        return data
    ptr, pte = T.projdi(tr, par, od=T.SEZONY[1])[0], T.projdi(z, par, od=T.TEST)[0]
    out = ["# Učení NHL modelu", "", "Menší číslo = lepší. Vybráno na 2024/25 a 2025/26, test 2026/27. Data: MoneyPuck.com.", "",
           "| pokus | vybráno | starší sezóny | test |", "|---|---|---|---|"]
    with Pool(4) as pool:
        a = pool.map_async(tvar, [(k, ptr[k], pte[k], par["r"].get(k)) for k in ("g", "g_t", "sog", "sog_t", "pen", "pen_t")])
        b = pool.map_async(stredy, [(z, s, par["tym"][s]) for s in M.TYM])
        str_, ste = skoruj(tr, T.SEZONY[1]), skoruj(z, T.TEST)
        sp = hledej_skore(str_)
        out += a.get() + b.get()
    str_remiz = sum(x == y for _, (x, y) in str_) / len(str_)
    out.append(f"| skóre | remízy {sp[0]}, gól v prodloužení {sp[1]}, prázdná branka {sp[2]} | {skore_ll(str_, [0, 0, 0]):.5f} → {skore_ll(str_, sp):.5f} | {skore_ll(ste, [0, 0, 0]):.5f} → {skore_ll(ste, sp):.5f} |")
    if all(gol.values()):
        out += brank(z, par["tym"]["g"], gol)
    out += ["", f"Nájezdy ve starších sezónách: {str_remiz:.1%}", "", "| góly, linka | starší: dřív → skóre | test: dřív → skóre |", "|---|---|---|"]
    a, b = linky_skore(str_, sp), linky_skore(ste, sp)
    for k in sorted(a):
        out.append(f"| {k[0]} {k[1]:g} | {a[k][0] / a[k][2]:.5f} → {a[k][1] / a[k][2]:.5f} | {b[k][0] / b[k][2]:.5f} → {b[k][1] / b[k][2]:.5f} |")
    txt = "\n".join(out) + "\n"
    os.makedirs("site", exist_ok=True)
    open("site/uceni_nhl.md", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
