"""Naše % vs. šance z kurzu (uživatel 30. 12.: „nauč se porovnávat kurzy s předpověďmi“).

Pravidlo „nejdřív čísla, pak kurz“ platí dál: kurz NIKDY nemění naše čísla, jen se vedle nich ukáže
a večer se spočítá, kdo měl pravdu.

  python -m bot.kurzy zpetne [sezóna=2627]          → site/kurzy_zpetne.md + .json (výsledek 1/X/2 a góly 2,5 z football-data.co.uk)
  python -m bot.kurzy pripoj <predikce.json> <kurzy.json>   → ke každé předpovědi „kurz“ a „p_kurz“ (šance z kurzu bez marže)
  python -m bot.kurzy stahni <predikce.json>       → kurzy z OddsPapi (ODDSPAPI_KEY) a p_kurz rovnou do souboru
  python -m bot.kurzy srovnej <predikce.json> [...]  → tabulka po trzích: Brier naše vs. kurz, kdo měl pravdu při rozdílu ≥ 5 pp
"""
import json
import os
import sys

ROZDIL = 0.05  # „lišíme se“ = aspoň 5 procentních bodů


def bez_marze(*kurzy):
    """Kurzy všech výsledků jednoho trhu → šance bez marže (stejný poměr jako 1/kurz)."""
    inv = [1 / float(k) for k in kurzy]
    s = sum(inv)
    return [x / s for x in inv]


def fduk_sance(row):
    """Řádek football-data.co.uk → {klíč: šance z kurzu}: vysledek 1/x/2/1x/x2/12 a góly nad/pod 2,5."""
    out = {}
    for pref in ("Avg", "B365", "PS"):
        try:
            h, d, a = bez_marze(row[pref + "H"], row[pref + "D"], row[pref + "A"])
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            continue
        out.update({"1": h, "x": d, "2": a, "1x": h + d, "x2": d + a, "12": h + a})
        break
    for pref in ("Avg", "B365", "P"):
        try:
            o, u = bez_marze(row[pref + ">2.5"], row[pref + "<2.5"])
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            continue
        out.update({"g_nad_2.5": o, "g_pod_2.5": u})
        break
    return out


def klic(x):
    """Předpověď z predikce.py → klíč trhu, pro který umíme najít kurz (nebo None)."""
    if x["stat"] == "vysledek":
        return x["smer"]
    if x["strana"] == "t" and x["stat"] in ("g", "c", "y"):
        return f"{x['stat']}_{x['smer']}_{float(x['linka']):g}"
    if x["strana"] in ("h", "a") and x["stat"] in ("g", "c", "y"):  # týmové linky (Betano má rohy po týmech)
        return f"{x['stat']}_{x['strana']}_{x['smer']}_{float(x['linka']):g}"
    return None


def nazev_trhu(k):
    if k in ("1", "x", "2", "1x", "x2", "12"):
        return "výsledek"
    if k in ("btts", "nebtts"):
        return "oba dají gól"
    return {"g": "góly", "c": "rohy", "y": "žluté karty"}.get(k.split("_")[0], k)


def odds_sance(prices):
    """Kurzy z bot.odds.fetch (prices {(typ, perioda, čára, výsledek): kurz}) → {klíč: šance bez marže}."""
    from .odds import price_for
    out = {}
    h, d, a = (price_for(prices, "1x2", side=s) for s in ("1", "x", "2"))
    if h and d and a:
        ph, pd, pa = bez_marze(h, d, a)
        out.update({"1": ph, "x": pd, "2": pa, "1x": ph + pd, "x2": pd + pa, "12": ph + pa})
    y, n = price_for(prices, "bothteamsscore", side="yes"), price_for(prices, "bothteamsscore", side="no")
    if y and n:
        out["btts"], out["nebtts"] = bez_marze(y, n)
    lines = {}
    for (mt, per, hc, oc) in prices or {}:
        if per in ("fulltime", "ft", "regular", None) and mt in ("totals", "totals-corners", "totals-yellow-cards"):
            lines.setdefault(mt, set()).add(hc)
    stat = {"totals": "g", "totals-corners": "c", "totals-yellow-cards": "y"}
    for mt, hcs in lines.items():
        for hc in hcs:
            o, u = price_for(prices, mt, hc, "over"), price_for(prices, mt, hc, "under")
            if o and u:
                po, pu = bez_marze(o, u)
                out[f"{stat[mt]}_nad_{hc:g}"], out[f"{stat[mt]}_pod_{hc:g}"] = po, pu
    return out


def pripoj(preds, sance_zapasu):
    """sance_zapasu: {(domácí, hosté): {klíč: šance}} → doplní p_kurz (naše p se nemění). Vrací počet spárovaných."""
    n = 0
    for x in preds:
        s = sance_zapasu.get((x["domaci"], x["hoste"])) or {}
        k = klic(x)
        if k and k in s:
            x["p_kurz"] = round(s[k], 3)
            n += 1
    return n


def srovnej(trojice):
    """[(naše p, p z kurzu, vyšlo 0/1)] → Brier obou, a kdo měl pravdu, když se lišíme o ≥ 5 pp."""
    t = [(p, q, float(y)) for p, q, y in trojice if p is not None and q is not None and y is not None]
    n = len(t)
    if not n:
        return {"n": 0}
    out = {"n": n, "brier_nase": round(sum((p - y) ** 2 for p, q, y in t) / n, 4),
           "brier_kurz": round(sum((q - y) ** 2 for p, q, y in t) / n, 4)}
    for nazev, sub in (("my_vys", [r for r in t if r[0] - r[1] >= ROZDIL]),
                       ("my_niz", [r for r in t if r[1] - r[0] >= ROZDIL])):
        m = len(sub)
        out[nazev] = {"n": m, "nase": round(sum(r[0] for r in sub) / m, 3) if m else None,
                      "kurz": round(sum(r[1] for r in sub) / m, 3) if m else None,
                      "vyslo": round(sum(r[2] for r in sub) / m, 3) if m else None}
    # nejlepší směs jen pro poučení (naše čísla se tím NEmění)
    best = min((sum(((w * p + (1 - w) * q) - y) ** 2 for p, q, y in t) / n, w) for w in [i / 10 for i in range(11)])
    out["nejlepsi_vaha_nase"] = best[1]
    return out


def srovnani_predikci(preds):
    """Vyhodnocené předpovědi s p_kurz → {trh: srovnej(...)} + „vše“."""
    po = {}
    for x in preds:
        if "p_kurz" in x and "vyslo" in x and x["vyslo"] is not None:
            k = klic(x)
            if not k:
                continue
            po.setdefault(nazev_trhu(k) + (" (tým)" if x["strana"] in ("h", "a") else ""), []).append((x["p"], x["p_kurz"], x["vyslo"]))
    out = {k: srovnej(v) for k, v in sorted(po.items())}
    out["vše"] = srovnej([r for v in po.values() for r in v])
    return out


def md_srovnani(s, nadpis="Naše % vs. kurz"):
    L = [f"## {nadpis}", "", "Brierovo skóre: menší = lepší. „My výš“ = naše % aspoň o 5 bodů nad kurzem.", "",
         "| trh | počet | Brier my | Brier kurz | my výš: my / kurz / vyšlo | my níž: my / kurz / vyšlo |",
         "|---|---|---|---|---|---|"]

    def f(d):
        if not d or not d.get("n"):
            return "–"
        return f"{d['n']}× {d['nase']:.0%} / {d['kurz']:.0%} / {d['vyslo']:.0%}"
    for k, v in s.items():
        if v.get("n"):
            L.append(f"| {k} | {v['n']} | {v['brier_nase']} | {v['brier_kurz']} | {f(v.get('my_vys'))} | {f(v.get('my_niz'))} |")
    return "\n".join(L) + "\n"


def zpetne(sezona="2627"):
    """Celá sezóna z football-data.co.uk: naše % (cisla.zpetne, jen data před zápasem) vs. průměrný kurz."""
    from . import cisla, fduk
    preds = cisla.zpetne((sezona,))
    rows = {}
    for div in fduk.LEAGUES:
        try:
            for r in fduk._csv(f"{fduk.BASE}/mmz4281/{sezona}/{div}.csv"):
                rows[(div, r["HomeTeam"], r["AwayTeam"])] = r
        except Exception as e:
            print(f"  ! {div}: {e}")
    po = {}
    for (div, _day, h, a), p in preds.items():
        r = rows.get((div, h, a))
        if not r:
            continue
        try:
            hg, ag = int(r["FTHG"]), int(r["FTAG"])
        except (KeyError, ValueError):
            continue
        q = fduk_sance(r)
        rec = cisla.zaznam(p)
        v = rec.get("vysledek") or {}
        if all(k in v for k in ("1", "x", "2")) and "1" in q:
            nase = {"1": v["1"], "x": v["x"], "2": v["2"]}
            hit = {"1": hg > ag, "x": hg == ag, "2": hg < ag}
            for k in nase:
                po.setdefault(f"výsledek {k}", []).append((nase[k], q[k], hit[k]))
        m = ((rec.get("sance_nad") or {}).get("g") or {}).get("t", {}).get("2.5")
        if m is not None and "g_nad_2.5" in q:
            po.setdefault("góly víc než 2,5", []).append((m, q["g_nad_2.5"], hg + ag > 2.5))
    out = {k: srovnej(v) for k, v in sorted(po.items())}
    out["vše"] = srovnej([r for v in po.values() for r in v])
    return out


def main(argv):
    if argv and argv[0] == "zpetne":
        sezona = argv[1] if len(argv) > 1 else "2627"
        s = zpetne(sezona)
        txt = f"# Naše % vs. kurz – sezóna {sezona} (průměr sázkovek, bez marže)\n\n" + md_srovnani(s, "Výsledek a góly 2,5")
        os.makedirs("site", exist_ok=True)
        open("site/kurzy_zpetne.md", "w").write(txt)
        json.dump(s, open("site/kurzy_zpetne.json", "w"), ensure_ascii=False, indent=1)
        print(txt)
    elif len(argv) >= 3 and argv[0] == "pripoj":
        preds, kurzy = json.load(open(argv[1])), json.load(open(argv[2]))
        sance = {tuple(k.split("|")): v for k, v in kurzy.items()}
        n = pripoj(preds, sance)
        json.dump(preds, open(argv[1], "w"), ensure_ascii=False, indent=1)
        print(f"kurz u {n} z {len(preds)} předpovědí")
    elif len(argv) >= 2 and argv[0] == "stahni":
        # kurzy z OddsPapi (klíč ODDSPAPI_KEY jen v GitHub Actions) k zápasům v souboru předpovědí
        key = os.environ.get("ODDSPAPI_KEY")
        if not key or not os.path.exists(argv[1]):
            print("bez klíče nebo bez předpovědí – kurzy nestahuji")
            return
        preds = json.load(open(argv[1]))
        zapasy = sorted({(x["div"], x["den"], x["domaci"], x["hoste"]) for x in preds})
        from .odds import fetch
        matches = [{"fduk_div": d, "home": h, "away": a, "date": f"{den}T18:00:00+00:00"} for d, den, h, a in zapasy]
        res = fetch(key, matches, zapasy[0][1] if zapasy else "")
        sance = {(matches[i]["home"], matches[i]["away"]): odds_sance(r.get("prices")) for i, r in res.items()}
        n = pripoj(preds, sance)
        json.dump(preds, open(argv[1], "w"), ensure_ascii=False, indent=1)
        print(f"kurz u {n} z {len(preds)} předpovědí ({len(sance)} z {len(zapasy)} zápasů)")
    elif len(argv) >= 2 and argv[0] == "srovnej":
        preds = [x for f in argv[1:] for x in json.load(open(f))]
        print(md_srovnani(srovnani_predikci(preds)))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
