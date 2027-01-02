"""Předpovědi na hokej ve stylu fotbalu (bot/predikce.py): NHL a MS U20, jen % na linky, žádné tikety.

  python -m bot.nhl_predikce den <YYYY-MM-DD> <složka> ["FLA:MTL@2027-01-02T18:00Z,..."]
        předpovědi NHL na americký den → <složka>/<den>.json + .md (zápasy, které už začaly, se nemění);
        bez seznamu zápasů se vezmou z OddsPapi (1 dotaz, ODDSPAPI_KEY)
  python -m bot.nhl_predikce vse <složka>               vyhodnotí NHL z MoneyPuck a U20 z u20_vysledky.json, napíše bilance.md
  python -m bot.nhl_predikce kurzy <složka> <den>       přidá kurzy z <složka>/kurzy-<den>.json (naše % se nemění)
  python -m bot.nhl_predikce web <složka> <hokej.html>  starý odkaz, přesměruje na jistoty.html (tam je hokej přes web_jistoty)

kurzy-<den>.json = {"sazkovka": "Betano", "kurzy": [{"zapas": "Domácí|Hosté", "trh": "sog", "strana": "h|a|t|Jméno Hráče",
              "linka": 27.5, "nad": 1.85, "pod": 1.85}]}   (vítěz: trh "vysledek", strana "t", linka 0, nad = domácí, pod = hosté)
brankari-<den>.json = {"FLA": "Jméno Příjmení"}   kdo dnes chytá (nepovinné, mění naše číslo na góly)
Čísla NHL: bot/nhl_model.py (MoneyPuck.com). Počítá se s prodloužením, bez nájezdů. Kurz nikdy nemění naše číslo.
"""
import glob
import html
import json
import os
import sys
from datetime import datetime, timedelta, timezone

from . import nhl_model as M
from .predikce import JISTOTY, _pasmo as pasmo, souhrn as _souhrn

LINKY = {"g": [0.5, 1.5, 2.5, 3.5, 4.5, 5.5], "g_t": [3.5, 4.5, 5.5, 6.5, 7.5, 8.5, 9.5],
         "sog": [x + 0.5 for x in range(17, 42)], "sog_t": [x + 0.5 for x in range(42, 74)],
         "pen": [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5], "pen_t": [x + 0.5 for x in range(2, 13)]}
LINKY_HRAC = {"sog": [0.5, 1.5, 2.5, 3.5, 4.5], "bod": [0.5, 1.5], "gol": [0.5], "as": [0.5]}
NAZEV = {"g": "góly", "sog": "střely na bránu", "pen": "tresty", "h_sog": "střely hráčů", "h_bod": "body hráčů",
         "h_gol": "góly hráčů", "h_as": "asistence hráčů", "vysledek": "vítěz"}
SLOVO = {"g": "gólu", "sog": "střely na bránu", "pen": "trestu", "h_sog": "střely na bránu", "h_bod": "bodu", "h_gol": "gólu",
         "h_as": "asistence"}
# Sázkovky počítají góly jen v základní hrací době, my i s prodloužením. NHL: remíza po 60 min ~22 %, z toho ~2/3
# rozhodne gól v prodloužení (odhad, MoneyPuck to nerozlišuje); U20: 30 z 263 zápasů turnajů 2019–2027.
GOL_PRODL = {"NHL": 0.145, "U20": 0.11}
HRACU_NA_TYM = 9        # do předpovědí jen hráči s největší čekanou produkcí (ostatní sázkovky nenabízejí)
TYMY = {"ANA": "Anaheim Ducks", "BOS": "Boston Bruins", "BUF": "Buffalo Sabres", "CAR": "Carolina Hurricanes",
        "CBJ": "Columbus Blue Jackets", "CGY": "Calgary Flames", "CHI": "Chicago Blackhawks", "COL": "Colorado Avalanche",
        "DAL": "Dallas Stars", "DET": "Detroit Red Wings", "EDM": "Edmonton Oilers", "FLA": "Florida Panthers",
        "LAK": "Los Angeles Kings", "MIN": "Minnesota Wild", "MTL": "Montreal Canadiens", "NJD": "New Jersey Devils",
        "NSH": "Nashville Predators", "NYI": "New York Islanders", "NYR": "New York Rangers", "OTT": "Ottawa Senators",
        "PHI": "Philadelphia Flyers", "PIT": "Pittsburgh Penguins", "SJS": "San Jose Sharks", "SEA": "Seattle Kraken",
        "STL": "St. Louis Blues", "TBL": "Tampa Bay Lightning", "TOR": "Toronto Maple Leafs", "UTA": "Utah Mammoth",
        "VAN": "Vancouver Canucks", "VGK": "Vegas Golden Knights", "WPG": "Winnipeg Jets", "WSH": "Washington Capitals"}
PRAHA = timezone(timedelta(hours=1))   # předpovědi běží v zimě; od konce března posunout



def souhrn(preds):
    """Kalibrace bez linek dopočítaných podle nabídky sázkovky (jinak by se některé trhy počítaly víckrát)."""
    return _souhrn([x for x in preds if not x.get("navic")])


# ---------- předpovědi ----------

def linky(zaklad, stat, strana, mu, r, cary, nad=None):
    """Jako fotbal: v každém pásmu nejvýš 1 linka na (statistiku, stranu, směr). nad = vlastní výpočet šance na „víc než“."""
    best = {}
    for l in cary:
        p_nad = nad(l) if nad else M.nb_nad(mu, l, r)
        for smer, p in (("nad", p_nad), ("pod", 1 - p_nad)):
            b = pasmo(p)
            if b and not (stat.startswith("h_") and smer == "pod" and b == JISTOTY):   # „pod“ u hráčů 95 %+ nikdo nenabízí
                lo, hi = (float(x) / 100 for x in b.replace(" %", "").split("–"))
                d = abs(p - (lo + hi) / 2)
                if (smer, b) not in best or d < best[(smer, b)][0]:
                    best[(smer, b)] = (d, l, p)
    return [dict(zaklad, stat=stat, strana=strana, smer=smer, linka=l, p=round(p, 3), pasmo=b, cekame=round(mu, 2))
            for (smer, b), (_, l, p) in sorted(best.items())]


def goly_nad(div, mh, ma, strana, linka, r):
    """(šance na víc gólů i s prodloužením, po 60 minutách)."""
    if r.get("skore"):
        # remíz po 60 minutách je v NHL ~22 %, matice pro konečné skóre jich dává jen ~15 % → vlastní parametry (odhad)
        p = M.goly_nad(mh, ma, strana, linka, r["skore"])[0]
        return p, min(p, M.goly_nad(mh, ma, strana, linka, r.get("skore60", r["skore"]))[1])
    mu, q = {"h": (mh, .5), "a": (ma, .5), "t": (mh + ma, 1)}[strana]
    k = r.get("g_t" if strana == "t" else "g")
    return M.nb_nad(mu, linka, k), M.nb_nad(mu - GOL_PRODL[div] * q, linka, k)


def tymove(zaklad, c, r, bez=()):
    out = []
    for s, (h, a) in c.items():
        for strana, mu, k in (("h", h, s), ("a", a, s), ("t", h + a, s + "_t")):
            if k in bez:
                continue
            f = None
            if s == "g":   # (i s prodloužením, po 60 minutách); druhé číslo jen pro srovnání s kurzem
                f = lambda l, strana=strana: goly_nad(zaklad["div"], round(h, 2), round(a, 2), strana, l, r)
            nove = linky(zaklad, s, strana, mu, r.get(k), LINKY[k], f and (lambda l: f(l)[0]))
            if s == "g":
                for x in nove:
                    q = f(x["linka"])[1]
                    x["p_zakl"] = round(q if x["smer"] == "nad" else 1 - q, 3)
            out += nove
    w = M.vyhra(*c["g"], r.get("skore"))
    for smer, p in (("1", w), ("2", 1 - w)):
        if pasmo(p):
            out.append(dict(zaklad, stat="vysledek", strana="t", smer=smer, linka=0, p=round(p, 3), pasmo=pasmo(p)))
    return out


def predpovedi(mod, h, a, start, br=None):
    """Všechny předpovědi jednoho zápasu NHL; br = {tým: pid brankáře}."""
    r, d = mod.p["r"], us_den(start)
    z = {"div": "NHL", "den": d.isoformat(), "domaci": TYMY.get(h, h), "hoste": TYMY.get(a, a), "h": h, "a": a, "start": start}
    out = tymove(z, mod.tymy(h, a, d, br), r)
    for t, o, doma in ((h, a, True), (a, h, False)):
        vl = mod.vlivy(t, o, doma, d, br)
        lide = {p: mod.hrac(p, vl) for p in mod.sestava(t)}
        for p in sorted(lide, key=lambda p: -(lide[p]["sog"] / 2.2 + lide[p]["bod"] / 0.6))[:HRACU_NA_TYM]:
            for s, mu in lide[p].items():
                out += linky(dict(z, pid=p, tym=t), "h_" + s, mod.kdo[p]["name"], mu, r.get("h_" + s), LINKY_HRAC[s])
    return out


def us_den(start):
    return (datetime.fromisoformat(start.replace("Z", "+00:00")) - timedelta(hours=8)).date()


def parse_zapasy(spec):
    """„FLA:MTL@2027-01-02T18:00Z“ → [(domácí, hosté, začátek)]."""
    out = []
    for kus in (spec or "").split(","):
        if "@" in kus:
            tymy, start = kus.strip().split("@", 1)
            h, a = tymy.split(":")
            out.append((h.strip().upper(), a.strip().upper(), start.replace("Z", "+00:00")))
    return out


def zapasy_oddspapi(d):
    from .hockey import _abbr, fixtures_and_odds
    out = []
    for f in fixtures_and_odds(os.environ["ODDSPAPI_KEY"].strip()):
        if f.get("start") and us_den(f["start"]).isoformat() == d:
            h, a = (_abbr(f[k], set(TYMY)) for k in ("home", "away"))
            if h and a:
                out.append((h, a, f["start"].replace("Z", "+00:00")))
            else:
                print(f"  ! nespároval jsem tým: {f['home']} / {f['away']}")
    return out


def nacti_sezony():
    """Aktuální sezóna se stáhne znovu, jen když je soubor starší než dnešních 9:00 UTC (po nočních zápasech)."""
    from . import backtest_nhl as B
    akt = int(os.environ.get("NHL_SEASON", "2026"))
    now = datetime.now(timezone.utc)
    rano = now.replace(hour=9, minute=0, second=0).timestamp()
    for co in ("skaters", "goalies"):
        f = os.path.join(B.CACHE, f"moneypuck_{co}_{akt}.zip")
        if os.path.exists(f) and now.timestamp() >= rano > os.path.getmtime(f):
            os.remove(f)
    return B.load, [akt - 2, akt - 1, akt]


# ---------- vyhodnocení ----------

def klic(x):
    return (x["domaci"], x["hoste"])


def vyhodnot_nhl(preds, zapasy):
    """zapasy = {(den, domácí zkratka, hosté zkratka): zápas z nhl_model.zapasy_z_hracu}."""
    for x in preds:
        m = zapasy.get((x["den"], x.get("h"), x.get("a")))
        if x.get("div") != "NHL" or not m or "vyslo" in x:
            continue
        h, a = m["t"][x["h"]], m["t"][x["a"]]
        if x["stat"] == "vysledek":
            if h["g"] == a["g"]:
                x["nejde"] = "rozhodly nájezdy"
                continue
            x["skutecne"], x["vyslo"] = f"{h['g']}:{a['g']}", (h["g"] > a["g"]) == (x["smer"] == "1")
            continue
        if x["stat"].startswith("h_"):
            g = next((g for g in m["hraci"] if g["pid"] == x["pid"]), None)
            if not g:
                x["nejde"] = "nehrál"
                continue
            v = M._x(x["stat"][2:], g)
        else:
            v = {"h": h[x["stat"]], "a": a[x["stat"]], "t": h[x["stat"]] + a[x["stat"]]}[x["strana"]]
        oznac(x, v)
        if x["stat"] == "g":
            x["skore"] = [h["g"], a["g"]]
    return preds


def oznac(x, v):
    x["skutecne"] = v
    x["vyslo"] = v > x["linka"] if x["smer"] == "nad" else v < x["linka"]


def oznac_kurzy(preds, prodl):
    """U kurzu na góly platí jen základní hrací doba. prodl = {"den|h|a": bool}: padl gól v prodloužení?
    Když to nevíme a gól v prodloužení by výsledek linky změnil, zůstane bez vyhodnocení ("overit")."""
    for x in preds:
        if "kurz" not in x or "vyslo" not in x:
            continue
        x.pop("overit", None)
        if x["stat"] != "g":
            x["kurz_vyslo"] = x["vyslo"]
            continue
        g = x["skore"]
        if x.get("kurz_prodl"):
            # po nájezdech některé sázkovky připočítají vítězi gól
            if g[0] == g[1] and abs(x["skutecne"] - x["linka"]) == 0.5 and x["skutecne"] < x["linka"]:
                x["overit"] = "nájezdy: počítá sázkovka gól navíc?"
            else:
                x["kurz_vyslo"] = x["vyslo"]
            continue
        vyhral = "h" if g[0] > g[1] else "a"
        bez = x["skutecne"] - (x["strana"] in ("t", vyhral))
        jinak = bez > x["linka"] if x["smer"] == "nad" else bez < x["linka"]
        if abs(g[0] - g[1]) != 1 or jinak == x["vyslo"]:
            x["kurz_vyslo"] = x["vyslo"]
        elif (k := f"{x['den']}|{x['h']}|{x['a']}") in prodl:
            x["kurz_vyslo"] = jinak if prodl[k] else x["vyslo"]
        else:
            x["overit"] = "padl gól v prodloužení?"
    return preds


def moje(x):
    """Naše šance na to, co kurz opravdu platí."""
    return x["p"] if x.get("kurz_prodl", True) else x.get("p_zakl", x["p"])


def vyhodnot_u20(preds, vysledky):
    """vysledky = [{"den", "h", "a", "g": [h, a], "sog": [h, a]}]; góly bez nájezdů (sn = 1/2 kdo vyhrál nájezdy)."""
    idx = {(v["den"], v["h"], v["a"]): v for v in vysledky if v.get("g")}
    for x in preds:
        v = idx.get((x["den"], x.get("h"), x.get("a")))
        if x.get("div") != "U20" or not v or "vyslo" in x:
            continue
        if x["stat"] == "vysledek":
            g = v["g"]
            kdo = "1" if g[0] > g[1] else "2" if g[1] > g[0] else str(v.get("sn", ""))
            if kdo:
                x["skutecne"], x["vyslo"] = f"{g[0]}:{g[1]}", kdo == x["smer"]
        elif v.get(x["stat"]):
            s = v[x["stat"]]
            oznac(x, {"h": s[0], "a": s[1], "t": s[0] + s[1]}[x["strana"]])
            if x["stat"] == "g":
                x["skore"] = s
    return preds


# ---------- kurzy ----------

def _rozdeleni(x):
    if x["div"] == "U20":
        from .u20_model import R
        return R
    return M.nacti_params()["r"]


def pripoj_kurzy(preds, data):
    """Přidá kurz ke stejnému zápasu, trhu, straně a lince; p_kurz = šance z kurzu bez marže.
    Linku, kterou sázkovka má a my ne, dopočítá ze stejného zapsaného čekání ("navic", nepočítá se do kalibrace)."""
    idx, vzor = {}, {}
    for x in preds:
        k = (f"{x['domaci']}|{x['hoste']}", x["stat"], str(x["strana"]).lower())
        idx[k + (float(x["linka"]), x["smer"])] = x
        if "cekame" in x:
            vzor[k] = x
    n = 0
    for o in data.get("kurzy", []):
        k, l = (o["zapas"], o["trh"], str(o["strana"]).lower()), float(o["linka"])
        for muj, dr, smer in (("nad", "pod", "1" if o["trh"] == "vysledek" else "nad"), ("pod", "nad", "2" if o["trh"] == "vysledek" else "pod")):
            if not o.get(muj):
                continue
            x = idx.get(k + (l, smer))
            if not x and k in vzor:
                v = vzor[k]
                r, zak = _rozdeleni(v), None
                hosti = [vzor.get((o["zapas"], "g", t)) for t in "ha"]
                if k[1] == "g" and all(hosti):
                    q, zak = goly_nad(v["div"], hosti[0]["cekame"], hosti[1]["cekame"], k[2], l, r)
                else:
                    q = M.nb_nad(v["cekame"], l, r.get(v["stat"] + ("_t" if v["strana"] == "t" else "")))
                p = q if smer == "nad" else 1 - q
                if pasmo(p) and "vyslo" not in v:
                    x = {a: b for a, b in v.items() if a not in ("kurz", "p_kurz", "p_zakl", "kurz_prodl", "sazkovka")}
                    x.update(linka=l, smer=smer, p=round(p, 3), pasmo=pasmo(p), navic=True)
                    if zak is not None:
                        x["p_zakl"] = round(zak if smer == "nad" else 1 - zak, 3)
                    preds.append(x)
                    idx[k + (l, smer)] = x
            if not x:
                continue
            x["kurz"], x["sazkovka"] = o[muj], data.get("sazkovka", "Betano")
            x["kurz_prodl"] = bool(o.get("prodl", x["stat"] != "g"))
            n += 1
            if o.get(dr):
                x["p_kurz"] = round((1 / o[muj]) / (1 / o[muj] + 1 / o[dr]), 3)
    return n


def betano_goly(texty, domaci, hoste):
    """Texty trhů ze stránky zápasu na Betanu („Česko U20 Počet gólů Více než Méně než 1.5 1.20 4.05 …“) → kurzy.
    Bere jen trhy bez „(zákl. hrací doba)“, tedy i s prodloužením, a vítěze. Jména týmů = jak je píše Betano."""
    import re
    out = []
    for t in texty:
        m = re.fullmatch(rf"Vítěz {re.escape(domaci)} ([\d.]+) {re.escape(hoste)} ([\d.]+)", t.strip())
        if m:
            out.append({"trh": "vysledek", "strana": "t", "linka": 0, "nad": float(m[1]), "pod": float(m[2])})
        m = re.match(r"(.*?) ?Počet gólů Více než Méně než ((?:[\d.]+ ?)+)", t.strip())
        strana = {"": "t", domaci: "h", hoste: "a"}.get(m[1]) if m else None
        if strana:
            c_ = [float(x) for x in m[2].split()]
            out += [{"trh": "g", "strana": strana, "linka": c_[i], "nad": c_[i + 1], "pod": c_[i + 2], "prodl": True} for i in range(0, len(c_) - 2, 3)]
    return list({(x["trh"], x["strana"], x["linka"]): x for x in out}.values())


# ---------- výpis ----------

def kurz_120(preds, min_kurz=1.20, min_p=0.80):
    """Pravidlo uživatele z 30. 12.: naše šance ≥ 80 % a skutečný kurz ≥ 1,20 (tady i vítěz zápasu)."""
    return sorted((x for x in preds if (x.get("kurz") or 0) >= min_kurz and moje(x) >= min_p), key=lambda x: 1 / x["kurz"] - moje(x))


def c(x):
    return f"{x:g}".replace(".", ",")


def popis(x):
    if x["stat"] == "vysledek":
        return f"{x['domaci'] if x['smer'] == '1' else x['hoste']} vyhraje (i po prodloužení)"
    kdo = {"h": x["domaci"], "a": x["hoste"], "t": "zápas"}.get(x["strana"], x["strana"])
    return f"{kdo}: {'víc' if x['smer'] == 'nad' else 'méně'} než {c(x['linka'])} {SLOVO[x['stat']]}"


def popis_kurz(x):
    return popis(x) + (" v základní době" if x["stat"] == "g" and not x.get("kurz_prodl") else "")


def stav_kurz(x):
    if "kurz_vyslo" in x:
        return f" {'✅' if x['kurz_vyslo'] else '❌'} ({x['skutecne']})"
    return f" ❔ ({x['overit']})" if x.get("overit") else f" ➖ ({x['nejde']})" if x.get("nejde") else ""


def stav(x):
    if "vyslo" in x:
        return f" {'✅' if x['vyslo'] else '❌'} ({x['skutecne']})"
    return f" ➖ ({x['nejde']})" if x.get("nejde") else ""


def podle_zapasu(preds):
    z = {}
    for x in preds:
        z.setdefault(klic(x), []).append(x)
    return sorted(z.values(), key=lambda v: v[0].get("start", ""))


def cas(x):
    return datetime.fromisoformat(x["start"]).astimezone(PRAHA).strftime("%-d. %-m. %H:%M") if x.get("start") else ""


def cekane(v):
    """Čekaná čísla zápasu: {stat: {h, a}}."""
    out = {}
    for x in v:
        if x["strana"] in ("h", "a") and "cekame" in x:
            out.setdefault(x["stat"], {})[x["strana"]] = x["cekame"]
    return out


def hlavni(v):
    """Na trh a stranu 1 linka nejblíž 80 %; u hráčů jen „nad“ od 60 %."""
    best = {}
    for x in v:
        if x.get("navic") or x["stat"].startswith("h_") and (x["smer"] != "nad" or x["p"] < 0.6):
            continue
        k = (x["stat"], x["strana"])
        if k not in best or abs(x["p"] - 0.8) < abs(best[k]["p"] - 0.8):
            best[k] = x
    return sorted(best.values(), key=lambda x: (x["stat"].startswith("h_"), -x["p"]))


def tabulka(s):
    out = ["| pásmo | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
    out += [f"| {k} | {n} | {e:.0%} | {w:.0%} |" for k, (n, e, w) in s["pasma"].items()]
    out += ["", "| trh | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
    return out + [f"| {NAZEV.get(k, k)} | {n} | {e:.0%} | {w:.0%} |" for k, (n, e, w) in s["trhy"].items()]


def md(preds):
    out = ["# Hokej – předpovědi (bez tiketů, jen test přesnosti) – Žádná záruka", ""]
    for v in podle_zapasu(preds):
        x0, ck = v[0], cekane(v)
        out += [f"## {x0['domaci']} – {x0['hoste']} ({x0['div']}, {cas(x0)})", ""]
        out.append("Čekáme: " + " · ".join(f"{NAZEV[s]} {c(round(w['h'], 1))} : {c(round(w['a'], 1))}" for s, w in ck.items() if len(w) == 2))
        out += [""] + [f"- {popis(x)} – {x['p']:.0%}{stav(x)}" for x in hlavni(v)] + [""]
    k = kurz_120(preds)
    if k:
        out += ["## Kurz 1,20+ a naše šance 80 %+", "", "Potřeba = kolik % kurz potřebuje, aby se neprodělalo.", ""]
        out += [f"- {x['domaci']} – {x['hoste']}: {popis_kurz(x)} – my {moje(x):.0%}, kurz {x['kurz']:.2f}, potřeba {1 / x['kurz']:.0%}{stav_kurz(x)}" for x in k]
        out.append("")
    s = souhrn(preds)
    if s["pasma"]:
        out += ["## Jak to vyšlo", ""] + tabulka(s)
    return "\n".join(out) + "\n"


def nacti_dny(slozka):
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(slozka, "20??-??-??.json")))}


def bilance_md(dny):
    vse = [x for v in dny.values() for x in v]
    out = ["# Hokej – jak vycházejí předpovědi (Žádná záruka)", ""]
    for div, nazev in (("NHL", "NHL"), ("U20", "MS do 20 let")):
        v = [x for x in vse if x["div"] == div]
        s = souhrn(v)
        if s["pasma"]:
            n = sum("vyslo" in x for x in v)
            out += [f"## {nazev}: {n} vyhodnocených předpovědí", ""] + tabulka(s) + [""]
        k = [x for x in kurz_120(v) if "kurz_vyslo" in x]
        if k:
            zisk = sum((x["kurz"] - 1) * 100 if x["kurz_vyslo"] else -100 for x in k)
            out += [f"Kurz 1,20+ a naše 80 %+: vyšlo {sum(x['kurz_vyslo'] for x in k)}/{len(k)}, na papíře po 100 Kč {zisk:+.0f} Kč (nesázeno).", ""]
    return "\n".join(out) + "\n"


def _web_den(den, preds, live):
    """(html, splněno, celkem) hokejových jistot jednoho dne."""
    from .jistoty_web import stav as stav_zive
    casti, ok, n = [], 0, 0
    for v in podle_zapasu(preds):
        k = kurz_120(v)
        if not k:
            continue
        x0, e = v[0], html.escape
        lv = (live or {}).get(f"{x0['domaci']}|{x0['hoste']}") or {}
        skr = lv.get("g")
        hl = f"{lv.get('min', '')} · {skr[0]}:{skr[1]}" if skr else cas(x0)
        casti.append(f'<div class="m"><div class="mh">{e(x0["domaci"])} – {e(x0["hoste"])}<span>{e(hl)}</span></div><ul class="top">')
        for x in k:
            n += 1
            if x.get("overit") or x.get("nejde"):
                z, t = "➖", x.get("overit") or x["nejde"]
            else:
                y = {a: b for a, b in x.items() if a != "vyslo"}
                if "kurz_vyslo" in x:
                    y["vyslo"] = x["kurz_vyslo"]
                z, t = stav_zive(y, lv) if "vyslo" in y or x["stat"] != "vysledek" else ("⏳" if lv else "🕒", "")
                t = t if lv and t or "vyslo" in y else "čeká na výsledek"
            ok += z == "✅"
            casti.append(f'<li><b>{z}</b> {e(popis_kurz(x))} <i>my {moje(x) * 100:.0f} %</i> <em class="k">{e(x.get("sazkovka", "Betano"))} '
                         f'{c(x["kurz"])} · potřeba {100 / x["kurz"]:.0f} %</em> <span>{e(t)}</span></li>')
        casti.append("</ul></div>")
    return "".join(casti), ok, n


def web_jistoty(dny, live=None):
    """Hokejová část stránky Jistoty živě (uživatel 2. 1.: „nechci rozbory, chci jistoty jako u fotbalu“):
    jen tipy s naší šancí ≥ 80 % a skutečným kurzem ≥ 1,20. Poslední den a pod ním předchozí (NHL hraje přes noc,
    takže výsledky přijdou až s dalším během)."""
    out = ['<h1>🏒 Hokej</h1><div class="sum">NHL a MS do 20 let, stejné pravidlo jako u fotbalu. '
           'MS do 20 let je méně přesné. Data NHL: MoneyPuck.com. Žádná záruka.</div>']
    for i, den in enumerate(sorted(dny, reverse=True)[:2]):
        h, ok, n = _web_den(den, dny[den], live if i == 0 else {})
        if n or i == 0:
            out.append(f'<div class="sum"><b>{int(den[8:])}. {int(den[5:7])}.</b> · {ok} ✅ z {n}</div>{h}')
    if len(out) == 1 or "<li>" not in "".join(out):
        out.append("<p>Teď žádný hokejový tip s kurzem 1,20+ a naší šancí 80 %+.</p>")
    return "".join(out)


PRESMEROVANI = ('<!doctype html><html lang="cs"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=jistoty.html">'
                '<title>Hokej</title></head><body><a href="jistoty.html">Jistoty živě</a></body></html>')


def uloz(slozka, den, preds):
    os.makedirs(slozka, exist_ok=True)
    json.dump(preds, open(os.path.join(slozka, f"{den}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(slozka, f"{den}.md"), "w", encoding="utf-8").write(md(preds))


def pridej(stare, nove, ted=None):
    """Zápas, který ještě nezačal, se přepočítá z čerstvých dat; jak začne, jeho předpověď se už nezmění."""
    ted = ted or datetime.now(timezone.utc)
    nove = [x for x in nove if datetime.fromisoformat(x["start"]) > ted]
    znovu = {klic(x) for x in nove} - {klic(x) for x in stare if datetime.fromisoformat(x["start"]) <= ted}
    return [x for x in stare if klic(x) not in znovu] + [x for x in nove if klic(x) in znovu]


def s_kurzy(slozka, d, preds):
    """Kurzy dne z <složka>/kurzy-<den>.json (čtou se ručně na Betanu před zápasy)."""
    f = os.path.join(slozka, f"kurzy-{d}.json")
    if os.path.exists(f):
        print("kurz má", pripoj_kurzy(preds, json.load(open(f, encoding="utf-8"))), "linek")
    return preds


def nacti_brankare(slozka, d, mod):
    """{tým: pid} z <složka>/brankari-<den>.json {"FLA": "Jméno Příjmení"} (potvrzení brankáři, doplňuje se ručně)."""
    f = os.path.join(slozka, f"brankari-{d}.json")
    br = {}
    for t, jm in (json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}).items():
        pid = mod.br.jmena.get(M.jmeno(jm))
        if pid:
            br[t] = pid
            print(f"brankář {t} {jm}: góly soupeře × {mod.br.pomer(pid, t):.3f}")
        else:
            print(f"  ! brankáře neznám: {t} {jm}")
    return br


def main(argv):
    if len(argv) >= 3 and argv[0] == "den":
        d, slozka = argv[1], argv[2]
        f = os.path.join(slozka, f"{d}.json")
        stare = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
        zap = parse_zapasy(argv[3]) if len(argv) > 3 else []
        zap = zap or sorted({(x["h"], x["a"], x["start"]) for x in stare if x["div"] == "NHL"}) or zapasy_oddspapi(d)   # seznam dne stojí dotaz jen jednou
        load, sezony = nacti_sezony()
        from .backtest_nhl import load_brankari
        mod = M.natrenuj(sezony, load, brankari=load_brankari)
        br = nacti_brankare(slozka, d, mod)
        print("poslední zápas v datech:", max(mod.hral.values()))
        nove = []
        for h, a, start in zap:
            if h not in mod.hral or a not in mod.hral:
                print(f"  ! tým není v datech: {h} {a} (znám {sorted(mod.hral)})")
                continue
            nove += predpovedi(mod, h, a, start, br)
        preds = pridej(stare, [x for x in nove if x["den"] == d])
        if preds:
            uloz(slozka, d, s_kurzy(slozka, d, preds))
        print(f"{len(preds)} předpovědí, zápasy: {', '.join(' – '.join(klic(v[0])) for v in podle_zapasu(preds))}")
    elif len(argv) >= 2 and argv[0] == "vse":
        dny = nacti_dny(argv[1])
        ceka = {d for d, v in dny.items() if any(x["div"] == "NHL" and "vyslo" not in x and not x.get("nejde") for x in v)}
        zap = {}
        if ceka:
            load, sezony = nacti_sezony()
            zap = {(M.den(m["date"]).isoformat(), m["h"], m["a"]): m for m in M.zapasy_z_hracu(load(sezony[-1])[0])}
        f = os.path.join(argv[1], "u20_vysledky.json")
        u20 = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
        f = os.path.join(argv[1], "prodlouzeni.json")
        prodl = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
        prodl.update({f"{x['den']}|{x['h']}|{x['a']}": bool(x["ot"]) for x in u20 if "ot" in x})
        for d, v in dny.items():
            oznac_kurzy(vyhodnot_u20(vyhodnot_nhl(v, zap), u20), prodl)
            uloz(argv[1], d, v)
            print(d, f"vyhodnoceno {sum('vyslo' in x for x in v)}/{len(v)}")
        open(os.path.join(argv[1], "bilance.md"), "w", encoding="utf-8").write(bilance_md(dny))
    elif len(argv) >= 3 and argv[0] == "kurzy":
        f = os.path.join(argv[1], f"{argv[2]}.json")
        preds = s_kurzy(argv[1], argv[2], json.load(open(f, encoding="utf-8")))
        uloz(argv[1], argv[2], preds)
        print(json.dumps([[*klic(x), popis_kurz(x), moje(x), x["kurz"]] for x in kurz_120(preds)], ensure_ascii=False, indent=1))
    elif len(argv) >= 3 and argv[0] == "web":
        open(argv[2], "w", encoding="utf-8").write(PRESMEROVANI)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
