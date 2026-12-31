"""Čisté předpovědi bez tiketů (uživatel 24. 12. 2026 23:36: „chci abys čistě předpovídal,
jak ty predikce na různé věci vyjdou nebo ne“).

Z čísel modelu (cisla-<den>.json: záznamy s "sance_nad") vybere pro každý zápas, statistiku a stranu
linky v pásmech 55–65, 65–75, 75–85 a 85–95 % (nad i pod), po zápasech je vyhodnotí ze skutečných
čísel football-data.co.uk a spočítá kalibraci (čekaná vs. skutečná úspěšnost po pásmech a trzích).

  python -m bot.predikce zapis <cisla.json> <predikce.json> [predikce.md]
  python -m bot.predikce vyhodnot <predikce.json> [predikce.md]
  python -m bot.predikce den <cisla.json> <YYYY-MM-DD> <složka>   jen zápasy dne → <složka>/<den>.json + .md (nepřepisuje)
  python -m bot.predikce zapasy <YYYY-MM-DD> <složka> "E0:Hull:Leeds,P1:Benfica:Sp Lisbon"
                                                                když fixtures.csv chybí/je starý: čísla přímo z modelu
  python -m bot.predikce vse <složka>                             vyhodnotí všechny nevyhodnocené soubory
"""
import glob
import os
import json
import sys

PASMA = [(0.55, 0.65), (0.65, 0.75), (0.75, 0.85), (0.85, 0.95), (0.95, 0.99)]
# Jistoty = pásmo 95–99 %. Zpětný test 28.12 (výběr na 2025/26, test 2026/27, bez sestav):
# 2025/26 čekali 96,1 % vyšlo 96,1 % (79 824), 2026/27 čekali 96,1 % vyšlo 95,6 % (35 290);
# všechny trhy 94–97 %, žádný není potřeba vyřadit (výsledek 1X jen 36 kusů).
JISTOTY = "95–99 %"
JISTOT_NA_ZAPAS = 6
NAZEV = {"vysledek": "výsledek a oba dají gól", "g": "góly", "s": "střely", "sot": "střely na branku", "off": "střely mimo",
         "c": "rohy", "f": "fauly", "y": "žluté karty"}
STRANA = {"h": "domácí", "a": "hosté", "t": "celkem"}
# sloupce football-data.co.uk (domácí, hosté)
SLOUPCE = {"g": ("FTHG", "FTAG"), "s": ("HS", "AS"), "sot": ("HST", "AST"), "c": ("HC", "AC"),
           "f": ("HF", "AF"), "y": ("HY", "AY")}


def _pasmo(p):
    for lo, hi in PASMA:
        if lo <= p < hi:
            return f"{round(lo * 100)}–{round(hi * 100)} %"
    return None


def vyber(rec):
    """Předpovědi jednoho zápasu: v každém pásmu nejvýš 1 linka na (statistiku, stranu, směr)."""
    out = []
    for stat, strany in (rec.get("sance_nad") or {}).items():
        for side, linky in (strany or {}).items():
            for smer in ("nad", "pod"):
                best = {}
                for line, p_nad in linky.items():
                    p = p_nad if smer == "nad" else 1 - p_nad
                    b = _pasmo(p)
                    if not b:
                        continue
                    lo, hi = next(x for x in PASMA if _pasmo(x[0]) == b)
                    d = abs(p - (lo + hi) / 2)
                    if b not in best or d < best[b][0]:
                        best[b] = (d, float(line), round(p, 3))
                for b, (_, line, p) in sorted(best.items()):
                    out.append({"div": rec.get("div"), "den": rec.get("den"), "domaci": rec.get("domaci"),
                                "hoste": rec.get("hoste"), "stat": stat, "strana": side, "smer": smer,
                                "linka": line, "p": p, "pasmo": b})
    return out + vyber_vysledek(rec)


VYSLEDKY = {"1": "výhra {h}", "x": "remíza", "2": "výhra {a}", "1x": "{h} neprohraje", "x2": "{a} neprohraje",
            "12": "někdo vyhraje", "btts": "oba dají gól", "nebtts": "nedají gól oba"}


def vyber_vysledek(rec):
    """Výsledek zápasu a oba dají gól (z rec["vysledek"]), jen v pásmech 55–95 %."""
    v = rec.get("vysledek") or {}
    if not all(k in v for k in ("1", "x", "2")):
        return []
    p = {"1": v["1"], "x": v["x"], "2": v["2"], "1x": v["1"] + v["x"], "x2": v["x"] + v["2"], "12": v["1"] + v["2"]}
    if "btts" in v:
        p.update(btts=v["btts"], nebtts=1 - v["btts"])
    out = []
    for k, q in p.items():
        b = _pasmo(q)
        if b:
            out.append({"div": rec.get("div"), "den": rec.get("den"), "domaci": rec.get("domaci"), "hoste": rec.get("hoste"),
                        "stat": "vysledek", "strana": "t", "smer": k, "linka": 0, "p": round(q, 3), "pasmo": b})
    return out


def skut(x):
    v = x.get("skutecne")
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


def popis(x):
    if x["stat"] == "vysledek":
        return VYSLEDKY[x["smer"]].format(h=x["domaci"], a=x["hoste"])
    tym = {"h": x["domaci"], "a": x["hoste"], "t": "zápas"}[x["strana"]]
    slovo = "víc než" if x["smer"] == "nad" else "méně než"
    return f"{tym}: {slovo} {str(x['linka']).replace('.', ',')} {NAZEV.get(x['stat'], x['stat'])}"


def skutecnost(stat, side, row):
    """Skutečné číslo z řádku football-data.co.uk (nebo None)."""
    def f(k):
        try:
            return float(row.get(k))
        except (TypeError, ValueError):
            return None
    if stat == "off":
        s, sot = skutecnost("s", side, row), skutecnost("sot", side, row)
        return None if s is None or sot is None else s - sot
    cols = SLOUPCE.get(stat)
    if not cols:
        return None
    h, a = f(cols[0]), f(cols[1])
    if side == "h":
        return h
    if side == "a":
        return a
    return None if h is None or a is None else h + a


def vyhodnot(preds, rows):
    """Doplní "skutecne" a "vyslo" podle řádků football-data.co.uk {(div, domácí, hosté): řádek}."""
    for x in preds:
        row = rows.get((x["div"], x["domaci"], x["hoste"]))
        if not row:
            continue
        if x["stat"] == "vysledek":
            h, a = skutecnost("g", "h", row), skutecnost("g", "a", row)
            if h is None or a is None:
                continue
            ok = {"1": h > a, "x": h == a, "2": h < a, "1x": h >= a, "x2": h <= a, "12": h != a,
                  "btts": h > 0 and a > 0, "nebtts": not (h > 0 and a > 0)}[x["smer"]]
            x["skutecne"], x["vyslo"] = f"{h:g}:{a:g}", ok
            continue
        v = skutecnost(x["stat"], x["strana"], row)
        if v is None:
            continue
        x["skutecne"] = v
        x["vyslo"] = (v > x["linka"]) if x["smer"] == "nad" else (v < x["linka"])
    return preds


def souhrn(preds):
    """Kalibrace: {"pasma": {pásmo: (n, čekaná, skutečná)}, "trhy": {stat: (n, čekaná, skutečná)}}."""
    def agg(key):
        g = {}
        for x in preds:
            if "vyslo" not in x:
                continue
            k = key(x)
            n, e, w = g.get(k, (0, 0.0, 0))
            g[k] = (n + 1, e + x["p"], w + bool(x["vyslo"]))
        return {k: (n, round(e / n, 3), round(w / n, 3)) for k, (n, e, w) in sorted(g.items())}
    return {"pasma": agg(lambda x: x["pasmo"]), "trhy": agg(lambda x: x["stat"])}


def hlavni(preds):
    """Pro čtení: na (zápas, statistiku, stranu) jen 1 linka nejblíž 80 % (celý seznam zůstává v json)."""
    best = {}
    for x in preds:
        k = (x["domaci"], x["stat"], x["strana"])
        if k not in best or abs(x["p"] - 0.8) < abs(best[k]["p"] - 0.8):
            best[k] = x
    return list(best.values())


def jistoty(preds, n=JISTOT_NA_ZAPAS):
    """Filtr jistot: jen pásmo 95–99 %, na zápas n nejtěžších (šance nejblíž 95 %), 1 na (statistiku, stranu)."""
    out, zap = [], {}
    for x in preds:
        if x.get("pasmo") == JISTOTY:
            zap.setdefault((x["domaci"], x["hoste"]), []).append(x)
    for xs in zap.values():
        seen, vyb = set(), []
        for x in sorted(xs, key=lambda x: x["p"]):
            k = (x["stat"], x["strana"])
            if k not in seen and x["stat"] != "vysledek":
                seen.add(k)
                vyb.append(x)
        out += vyb[:n]
    return out


def kurz_120(preds, min_kurz=1.20, min_p=0.80):
    """Uživatel 30. 12.: „hledej jistoty, kde je kurz 1,2+“ – naše p ≥ 80 % a skutečný kurz ≥ 1,20, podle náskoku."""
    q = [x for x in preds if x.get("kurz") and x["kurz"] >= min_kurz and x["p"] >= min_p and x.get("stat") != "vysledek"]
    return sorted(q, key=lambda x: -(x["p"] - 1 / x["kurz"]))


def md(preds):
    lines = ["# Předpovědi (bez tiketů, jen test přesnosti) – Žádná záruka", "",
             f"Celkem {len(preds)} předpovědí (všechna pásma 55–99 % v json); níže na každý trh jedna linka nejblíž 80 %."]
    zapas = None
    for x in sorted(hlavni(preds), key=lambda x: (x["domaci"], -x["p"])):
        if x["domaci"] != zapas:
            zapas = x["domaci"]
            lines += ["", f"## {x['domaci']} – {x['hoste']}", ""]
        stav = "" if "vyslo" not in x else (" ✅" if x["vyslo"] else " ❌") + f" ({skut(x)})"
        kurz = f" (kurz říká {round(x['p_kurz'] * 100)} %)" if "p_kurz" in x else ""
        lines.append(f"- {popis(x)} – {round(x['p'] * 100)} %{kurz}{stav}")
    j = jistoty(preds)
    if j:
        lines += ["", "## Jistoty (95 %+)", "", "Zpětný test na 35 290 předpovědích: čekali 96 %, vyšlo 95,6 %.", ""]
        zapas = None
        for x in j:
            if x["domaci"] != zapas:
                zapas = x["domaci"]
                lines.append(f"**{x['domaci']} – {x['hoste']}**")
            stav = "" if "vyslo" not in x else (" ✅" if x["vyslo"] else " ❌") + f" ({skut(x)})"
            lines.append(f"- {popis(x)} – {round(x['p'] * 100)} %{stav}")
    k = kurz_120(preds)
    if k:
        lines += ["", "## Kurz 1,20+ a naše šance 80 %+", "",
                  "Potřeba = kolik % kurz potřebuje, aby se neprodělalo (1/kurz). Kurz naše % nemění.", ""]
        for x in k:
            stav = "" if "vyslo" not in x else (" ✅" if x["vyslo"] else " ❌") + f" ({skut(x)})"
            kz = f"{x['kurz']:.2f}".replace(".", ",")
            lines.append(f"- {x['domaci']} – {x['hoste']}: {popis(x)} – my {round(x['p'] * 100)} %, kurz {kz}, potřeba {round(100 / x['kurz'])} %{stav}")
        hot = [x for x in k if "vyslo" in x]
        if hot:
            zisk = sum((x["kurz"] - 1) * 100 if x["vyslo"] else -100 for x in hot)
            lines += ["", f"Vyšlo {sum(x['vyslo'] for x in hot)}/{len(hot)}; na papíře po 100 Kč: {zisk:+.0f} Kč (nesázeno)."]
    s = souhrn(preds)
    if s["pasma"]:
        lines += ["", "## Kalibrace", "", "| pásmo | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
        lines += [f"| {k} | {n} | {e:.0%} | {w:.0%} |" for k, (n, e, w) in s["pasma"].items()]
        lines += ["", "| trh | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
        lines += [f"| {NAZEV.get(k, k)} | {n} | {e:.0%} | {w:.0%} |" for k, (n, e, w) in s["trhy"].items()]
    if any("p_kurz" in x and "vyslo" in x for x in preds):
        from .kurzy import md_srovnani, srovnani_predikci
        lines += ["", md_srovnani(srovnani_predikci(preds)).rstrip()]
    return "\n".join(lines) + "\n"


def _fduk_rows(divs, den):
    from datetime import date
    from . import fduk
    code = fduk.season_code(date.fromisoformat(den))
    out = {}
    for div in divs:
        try:
            for r in fduk._csv(f"{fduk.BASE}/mmz4281/{code}/{div}.csv"):
                out[(div, r["HomeTeam"], r["AwayTeam"])] = r
        except Exception as e:
            print(f"  ! {div}: {e}")
    return out


def parse_zapasy(spec):
    """„E0:Hull:Leeds,P1:Benfica:Sp Lisbon“ → [(div, domácí, hosté)]."""
    out = []
    for kus in (spec or "").split(","):
        casti = [c.strip() for c in kus.split(":")]
        if len(casti) == 3 and all(casti):
            out.append(tuple(casti))
    return out


def zaznamy(zapasy, den):
    """Záznamy jako v cisla.json pro ručně zadané zápasy (29. 12.: fixtures.csv nebyl obnovený)."""
    from .cisla import Cisla, zaznam
    c, recs = Cisla(), []
    for div, h, a in zapasy:
        try:
            recs.append(zaznam(c.zapas(div, h, a, day=den), div=div, den=den, domaci=h, hoste=a, rozhodci=""))
        except Exception as e:  # neznámý tým apod. – ostatní zápasy pokračují
            print(f"! {h} – {a}: {e}")
    return recs


def bilance_kurz120(slozka):
    """Všechny dny: tipy s kurzem 1,20+ a naší šancí 80 %+ – kolik vyšlo a papírový zisk po 100 Kč (nesázeno)."""
    n = w = 0
    zisk = 0.0
    for f in sorted(os.listdir(slozka)):
        if not f.endswith(".json") or len(f) != 15:
            continue
        for x in kurz_120(json.load(open(os.path.join(slozka, f)))):
            if "vyslo" in x:
                n += 1
                w += bool(x["vyslo"])
                zisk += (x["kurz"] - 1) * 100 if x["vyslo"] else -100
    return {"n": n, "vyslo": w, "zisk": round(zisk)}


def main(argv):
    if len(argv) >= 2 and argv[0] == "kurz120":
        print(json.dumps(bilance_kurz120(argv[1]), ensure_ascii=False))
        return
    if len(argv) >= 3 and argv[0] == "zapis":
        recs = json.load(open(argv[1]))
        preds = [x for r in recs for x in vyber(r)]
        json.dump(preds, open(argv[2], "w"), ensure_ascii=False, indent=1)
        if len(argv) > 3:
            open(argv[3], "w").write(md(preds))
        print(f"{len(preds)} předpovědí z {len(recs)} zápasů")
    elif len(argv) >= 2 and argv[0] == "vyhodnot":
        preds = json.load(open(argv[1]))
        if preds:
            vyhodnot(preds, _fduk_rows({x["div"] for x in preds}, preds[0]["den"]))
        json.dump(preds, open(argv[1], "w"), ensure_ascii=False, indent=1)
        if len(argv) > 2:
            open(argv[2], "w").write(md(preds))
        print(json.dumps(souhrn(preds), ensure_ascii=False))
    elif len(argv) >= 4 and argv[0] == "zapasy":
        recs = zaznamy(parse_zapasy(argv[3]), argv[1])
        tmp = os.path.join(argv[2], f".zapasy-{argv[1]}.json")
        os.makedirs(argv[2], exist_ok=True)
        json.dump(recs, open(tmp, "w"), ensure_ascii=False)
        main(["den", tmp, argv[1], argv[2]])
        os.remove(tmp)
    elif len(argv) >= 4 and argv[0] == "den":
        out = os.path.join(argv[3], f"{argv[2]}.json")
        if os.path.exists(out):
            print(f"{out} už existuje – předpovědi se po zápise nemění")
            return
        recs = [r for r in json.load(open(argv[1])) if r.get("den") == argv[2]]
        preds = [x for r in recs for x in vyber(r)]
        if not preds:
            print("žádné zápasy dne")
            return
        os.makedirs(argv[3], exist_ok=True)
        json.dump(preds, open(out, "w"), ensure_ascii=False, indent=1)
        open(out[:-5] + ".md", "w").write(md(preds))
        print(f"{len(preds)} předpovědí z {len(recs)} zápasů → {out}")
    elif len(argv) >= 2 and argv[0] == "vse":
        for f in sorted(glob.glob(os.path.join(argv[1], "*.json"))):
            preds = json.load(open(f))
            if not preds or all("vyslo" in x for x in preds):
                continue
            vyhodnot(preds, _fduk_rows({x["div"] for x in preds}, preds[0]["den"]))
            json.dump(preds, open(f, "w"), ensure_ascii=False, indent=1)
            open(f[:-5] + ".md", "w").write(md(preds))
            n = sum("vyslo" in x for x in preds)
            print(f"{os.path.basename(f)}: vyhodnoceno {n}/{len(preds)} · {json.dumps(souhrn(preds)['pasma'], ensure_ascii=False)}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
