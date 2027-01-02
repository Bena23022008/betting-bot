"""MS hokej do 20 let: síla týmů z výsledků a střel turnajů (bot/u20_data.csv), stejný výpočet jako bot/nhl_model.Tymy.

Hráči se každý rok mění, proto z minulého turnaje zůstává jen část. Dat je málo → méně přesné než NHL.
  python -m bot.u20_model test                       výběr nastavení na turnajích do 1/2024, test 2025–2027
  python -m bot.u20_model den <YYYY-MM-DD> <složka> "FIN:SUI@2027-01-02T18:00Z,..."   přidá předpovědi do <složka>/<den>.json
Nové výsledky: <složka>/u20_vysledky.json = [{"den", "h", "a", "g": [h, a], "sog": [h, a], "ot": true/false, "sn": "1"/"2"}]
(den = americký, góly bez nájezdů, ot = padl gól v prodloužení, sn = kdo vyhrál nájezdy).
"""
import csv
import json
import os
import sys
from collections import defaultdict

from . import nhl_model as M
from . import nhl_predikce as P

DATA = os.path.join(os.path.dirname(__file__), "u20_data.csv")
TYMY = {"CAN": "Kanada U20", "USA": "USA U20", "SWE": "Švédsko U20", "FIN": "Finsko U20", "CZE": "Česko U20", "SVK": "Slovensko U20",
        "SUI": "Švýcarsko U20", "GER": "Německo U20", "LAT": "Lotyšsko U20", "NOR": "Norsko U20", "DEN": "Dánsko U20"}
# vybráno na turnajích do 1/2024 (viz test)
PARAMS = {"g": {"decay": 1.0, "k": 1.0, "carry": 0.7, "xg": 0.25, "home": 1.0, "b2b": 1.0},
          "sog": {"decay": 1.0, "k": 1.0, "carry": 0.5, "xg": 0.0, "home": 1.0, "b2b": 1.0}}
R = {"g": 12.7, "g_t": 40.85, "sog": 32.98, "sog_t": 169.66}
BEZ = ("sog_t",)   # součet střel v testu 2025–2027 přestřeloval (80 % → 72 %), proto ho nepředpovídáme


def turnaj(d):
    return d[:4] + "-08" if d[5:7] == "08" else str(int(d[:4]) + (d[5:7] == "12"))


def zapasy(navic=()):
    """[{date, h, a, t: {tým: {g, sog, xg}}}]; xg = střely přepočtené na góly (pomáhá odhadu gólů)."""
    rad = [r for r in csv.DictReader(l for l in open(DATA, encoding="utf-8") if not l.startswith("#"))]
    v = [{"date": r["den"], "h": r["h"], "a": r["a"], "g": [int(r["gh"]), int(r["ga"])], "sog": [int(r["sh"]), int(r["sa"])]} for r in rad]
    mam = {(x["date"], x["h"], x["a"]) for x in v}
    v += [{"date": x["den"], "h": x["h"], "a": x["a"], "g": x["g"], "sog": x["sog"]} for x in navic
          if x.get("g") and x.get("sog") and (x["den"], x["h"], x["a"]) not in mam]
    for x in v:
        x["t"] = {t: {"g": x["g"][i], "sog": x["sog"][i], "xg": float(x["sog"][i])} for i, t in enumerate((x["h"], x["a"]))}
    return sorted(v, key=lambda x: x["date"])


def novy(par):
    t = {s: M.Tymy(s, par[s]) for s in ("g", "sog")}
    t["g"].liga, t["g"].liga_xg, t["sog"].liga = 3.4, 30.0, 30.0
    return t


def projdi(v, par, od):
    """(dvojice čekání/skutečnost, výhry) od turnaje `od`."""
    t, pary, vyh, posl = novy(par), defaultdict(list), [], None
    for m in v:
        if posl and turnaj(m["date"]) != posl:
            for x in t.values():
                x.nova_sezona()
        posl, d = turnaj(m["date"]), M.den(m["date"])
        if posl >= od:
            for s, mod in t.items():
                h, a = mod.cekam(m["h"], m["a"], True, d), mod.cekam(m["a"], m["h"], False, d)
                x, y = (m["t"][k][s] for k in (m["h"], m["a"]))
                pary[s] += [(h, x), (a, y)]
                pary[s + "_t"].append((h + a, x + y))
                if s == "g" and x != y:
                    vyh.append((M.vyhra(h, a), x > y))
        for x in t.values():
            x.uc(m, d)
    return pary, vyh, t


def test():
    from .backtest_nhl_model import dev, hledej
    v = zapasy()
    stare = [m for m in v if turnaj(m["date"]) <= "2024"]
    par = {s: dict(p) for s, p in PARAMS.items()}
    for s in ("g", "sog"):
        g = {"decay": [0.9, 0.95, 1.0], "k": [1.0, 2.0, 3.0, 4.0, 6.0, 9.0], "carry": [0.2, 0.35, 0.5, 0.7, 1.0], "xg": [0.0, 0.25, 0.5, 0.75] if s == "g" else [0.0]}

        def f(q, s=s):
            p = projdi(stare, dict(par, **{s: q}), "2020")[0][s]
            return sum(dev(a, b) for a, b in p) / len(p)
        par[s], a, b = hledej(f, par[s], g)
        print(s, par[s], f"{a:.4f} → {b:.4f}")
    r = {k: M.tvar_r(x) for k, x in projdi(stare, par, "2020")[0].items()}
    print("r", r)
    pary, vyh, _ = projdi(v, par, "2025")
    kal = defaultdict(lambda: [0, 0.0, 0])
    for k, x in pary.items():
        mu0 = sum(b for _, b in x) / len(x)
        print(f"{k}: {len(x)}×, čekáme {sum(a for a, _ in x) / len(x):.2f}, bylo {mu0:.2f}, chyba {sum(abs(a - b) for a, b in x) / len(x):.2f} "
              f"(jen průměr {sum(abs(mu0 - b) for _, b in x) / len(x):.2f})")
        for mu, b in x:
            for l in P.LINKY[k]:
                q = M.nb_nad(mu, l, r[k])
                for p, ok in ((q, b > l), (1 - q, b < l)):
                    if P.pasmo(p):
                        for kl in (k, "vše"):
                            c = kal[(kl, P.pasmo(p))]
                            c[0] += 1
                            c[1] += p
                            c[2] += ok
    for p, w in vyh:
        q, ok = (p, w) if p >= 0.5 else (1 - p, not w)
        if P.pasmo(q):
            c = kal[("výhra", P.pasmo(q))]
            c[0] += 1
            c[1] += q
            c[2] += ok
    for (k, b), (n, s, w) in sorted(kal.items()):
        print(f"{k:6} {b}: {n:5} čekáme {s / n:.1%} vyšlo {w / n:.1%}")


def den(d, slozka, spec):
    f = os.path.join(slozka, "u20_vysledky.json")
    navic = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    v = [m for m in zapasy(navic) if m["date"] < d]
    t = projdi(v, PARAMS, "9999")[2]
    nove, kdy = [], M.den(d)
    for h, a, start in P.parse_zapasy(spec):
        z = {"div": "U20", "den": d, "domaci": TYMY.get(h, h), "hoste": TYMY.get(a, a), "h": h, "a": a, "start": start}
        nove += P.tymove(z, {s: (m.cekam(h, a, True, kdy), m.cekam(a, h, False, kdy)) for s, m in t.items()}, R, BEZ)
    fd = os.path.join(slozka, f"{d}.json")
    preds = P.pridej(json.load(open(fd, encoding="utf-8")) if os.path.exists(fd) else [], nove)
    P.uloz(slozka, d, P.s_kurzy(slozka, d, preds))
    print(f"U20: {len(nove)} předpovědí, celkem v souboru {len(preds)}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["test"]:
        test()
    elif len(sys.argv) >= 5 and sys.argv[1] == "den":
        den(*sys.argv[2:5])
    else:
        print(__doc__)
