"""Procenta ke každé sázce zápasu (uživatel 21. 12.: „udělej analýzu na každou věc, co jde vsadit“).

Z ligových zápasů aktuální sezóny (football-data.co.uk) spočítá pro domácí doma + hosty venku
střely na branku, rohy, žluté, fauly a góly (tým / soupeř / celkem) a výsledky. Šance bere z modelu
bot/model.py (od 24. 12.); když model není k dispozici, šance = půl
modelu (negativně binomické, r = 8, ⌀ útoku a obrany soupeře) a půl skutečných zásahů.
U každého trhu a strany vybere 2 hranice (šance ~85 % a ~70 %). Výsledek jde do tips.json
jako match["trhy"] → web rozbor.html (tabulka „Všechny trhy“).

Použití: python -m bot.trhy site/tips.json
"""
import json
import math
import sys
from datetime import datetime, timezone

from .model import over

NAMES = {"sot": "střel na branku", "c": "rohů", "y": "žlutých", "f": "faulů", "g": "gólů"}
RES_PEN = 0.06
CALIB_PATH = "cache/calib_trhy.json"  # z backtest_trhy (větev data/backtest), kopíruje tips.yml
CALIB_MIN_N = 300
_CALIB = None

# Hranice, které Betano u zápasu opravdu nabízí (přečteno ručně 21. 12. na Trabzonspor – Kocaelispor,
# záložka „Vše“): (trh, kdo) → (strany, nejnižší, nejvyšší hranice). Fauly Betano nenabízí.
# 21. 12. večer: po „ZOBRAZIT VŠE“ je žebříček delší – karty celkem 1,5–9,5, SnB týmu 1,5–7,5 (Betis, Porto, Benfica).
# Karty u Betana = všechny karty (i červené), u nás žluté → hranice bereme stejně, šance je mírně nadsazená.
BETANO = {("c", "t"): (("nad", "pod"), 6.5, 12.5), ("c", "h"): (("nad",), 1.5, 6.5), ("c", "a"): (("nad",), 1.5, 6.5),
          ("y", "t"): (("nad", "pod"), 1.5, 9.5),
          ("sot", "h"): (("nad", "pod"), 1.5, 7.5), ("sot", "a"): (("nad", "pod"), 1.5, 7.5), ("sot", "t"): (("nad", "pod"), 5.5, 11.5),
          ("g", "t"): (("nad", "pod"), 0.5, 4.5), ("g", "h"): (("nad", "pod"), 0.5, 2.5), ("g", "a"): (("nad", "pod"), 0.5, 2.5)}


def on_betano(key):
    """Je sázka (klíč z compute) mezi trhy, které Betano nabízí? Výsledky a BTTS ano vždy."""
    if not key:
        return False
    if key[0] == "res":
        return True
    b = BETANO.get((key[0], key[1]))
    return bool(b) and key[2] in b[0] and b[1] <= key[3] <= b[2]


def _calib():
    global _CALIB
    if _CALIB is None:
        try:
            with open(CALIB_PATH, encoding="utf-8") as f:
                _CALIB = json.load(f)
        except (OSError, ValueError):
            _CALIB = {}
    return _CALIB


def calibrate(p, q, side=None):
    """Posun odhadu podle zpětného testu (koš → skutečnost − čekáno), jen koše s ≥ 300 sázkami, max ±6 b.
    22. 12.: nad a pod se chovají jinak (žluté pod 87 → 84 %) → nejdřív tabulka „<trh>_<strana>“, jinak celý trh."""
    c = _calib()
    table = (c.get(f"{q}_{side}") if side else None) or c.get(q) or {}
    lo = max((float(k) for k in table if float(k) <= p), default=None)
    if lo is None:
        return p
    b = table[f"{lo:.2f}"]
    if b.get("n", 0) < CALIB_MIN_N:
        return p
    return min(0.97, max(0.0, p + max(-0.06, min(0.06, b["real"] - b["p"]))))
KEYS = {"sot": "sot", "c": "corners", "y": "yellow", "f": "fouls"}


def _nb_over(mu, line, r=8):
    p = r / (r + mu)
    n = int(line + 0.5)
    return 1 - sum(math.comb(i + r - 1, i) * p ** r * (1 - p) ** i for i in range(n))


def _view(hist, team, home):
    out = []
    for m in hist:
        if team not in (m["home"], m["away"]):
            continue
        ish = m["home"] == team
        if home is not None and ish != home:
            continue
        me, op = (m["home_id"], m["away_id"]) if ish else (m["away_id"], m["home_id"])
        row = {"g": (m["home_score"], m["away_score"]) if ish else (m["away_score"], m["home_score"])}
        ok = row["g"][0] is not None
        for k, key in KEYS.items():
            a, b = m["stats"][me].get(key), m["stats"][op].get(key)
            if a is None or b is None:
                ok = False
            row[k] = (a, b)
        if ok:
            out.append(row)
    return out


def outcome(key, g):
    """Vyšla sázka? g = řádek ve tvaru _view (z pohledu domácích): {"sot": (h, a), ...}."""
    if key[0] == "res":
        hg, ag = g["g"]
        return {"1": hg > ag, "2": ag > hg, "1x": hg >= ag, "x2": ag >= hg,
                "btts_no": min(hg, ag) == 0, "btts_yes": min(hg, ag) > 0}[key[1]]
    q, who, side, ln = key
    v = {"h": g[q][0], "a": g[q][1], "t": g[q][0] + g[q][1]}[who]
    return v > ln if side == "nad" else v < ln


def compute(hist, home, away, pred=None):
    """Seznam {"sazka", "p", "detail"} pro zápas home – away (jména jako ve football-data.co.uk).

    pred = předpověď z bot/model.py (24. 12.: na 3 241 neviděných zápasech přesnější u všech statistik,
    viz bot/backtest_model.py). Šance pak bere z ní a bez dodatečné opravy; bez pred platí starý výpočet z průměrů."""
    Hall, Hh, Aall, Aa = _view(hist, home, None), _view(hist, home, True), _view(hist, away, None), _view(hist, away, False)
    if min(len(Hh), len(Aa)) < 3:
        return []
    avg = lambda xs: sum(xs) / len(xs)
    out = []

    def fam(label, fh, fa, key=None):
        hs = [[fh(x) for x in s] for s in (Hall, Hh)]
        as_ = [[fa(x) for x in s] for s in (Aall, Aa)]
        old = (avg(hs[0]) + avg(hs[1]) + avg(as_[0]) + avg(as_[1])) / 4
        new = pred[key[0]] if pred and key else None
        lam = new[key[1]] if new else old
        for side in ("nad", "pod"):
            cands = []
            for k in range(40):
                ln = k + 0.5
                up = over(new["pmf"][key[1]], ln) if new else _nb_over(lam, ln)
                pm = up if side == "nad" else 1 - up
                em = [(sum(1 for v in s if (v > ln if side == "nad" else v < ln)), len(s)) for s in hs + as_]
                p = pm if new else calibrate(0.5 * pm + 0.5 * sum(a for a, _ in em) / sum(b for _, b in em), (key or ["?"])[0], side)
                if 0.6 <= p <= 0.95:
                    cands.append((ln, p, pm, em))
            picked = {min(cands, key=lambda c: abs(c[1] - t))[0] for t in (0.85, 0.70)} if cands else set()
            for ln, p, pm, em in cands:
                if ln in picked or (p >= 0.75 and on_betano([*(key or []), side, ln])):
                    out.append({"sazka": f"{label} {'více' if side == 'nad' else 'méně'} než {ln:g}".replace(".", ","),
                                "p": round(p, 3), "key": [*(key or []), side, ln], "betano": on_betano([*(key or []), side, ln]),
                                "lam": round(lam, 2),
                                "detail": f"model {pm * 100:.0f} % · {home} vš {em[0][0]}/{em[0][1]}, doma {em[1][0]}/{em[1][1]} · "
                                          f"{away} vš {em[2][0]}/{em[2][1]}, venku {em[3][0]}/{em[3][1]} · čekáme ⌀ {lam:.1f}"})

    for q, n in NAMES.items():
        fam(f"{home} – {n}", lambda x, q=q: x[q][0], lambda x, q=q: x[q][1], [q, "h"])
        fam(f"{away} – {n}", lambda x, q=q: x[q][1], lambda x, q=q: x[q][0], [q, "a"])
        fam(f"Celkem {n}", lambda x, q=q: x[q][0] + x[q][1], lambda x, q=q: x[q][0] + x[q][1], [q, "t"])

    def res(label, fh, fa, key=None):
        em = [(sum(1 for x in s if f(x)), len(s)) for s, f in ((Hall, fh), (Hh, fh), (Aall, fa), (Aa, fa))]
        # zpětný test 21. 12. (backtest_trhy.md): výsledky jen ze zápasů přestřelují o 5–8 b. → −6 b.
        p = max(0.0, sum(a for a, _ in em) / sum(b for _, b in em) - RES_PEN)
        how = "jen ze zápasů, −6 b. dle zpětného testu"
        if pred:
            v = pred["vysledek"]
            p = {"1": v["1"], "2": v["2"], "1x": v["1"] + v["x"], "x2": v["2"] + v["x"],
                 "btts_yes": v["btts"], "btts_no": 1 - v["btts"]}[key]
            how = f"model {p * 100:.0f} %"
        out.append({"sazka": label, "p": round(p, 3), "key": ["res", key], "betano": True,
                    "detail": f"{how}: {home} vš {em[0][0]}/{em[0][1]}, doma {em[1][0]}/{em[1][1]} · "
                              f"{away} vš {em[2][0]}/{em[2][1]}, venku {em[3][0]}/{em[3][1]}"})

    res(f"Výhra {home}", lambda x: x["g"][0] > x["g"][1], lambda x: x["g"][0] < x["g"][1], "1")
    res(f"Výhra {away}", lambda x: x["g"][0] < x["g"][1], lambda x: x["g"][0] > x["g"][1], "2")
    res(f"Neprohra {home}", lambda x: x["g"][0] >= x["g"][1], lambda x: x["g"][0] <= x["g"][1], "1x")
    res(f"Neprohra {away}", lambda x: x["g"][0] <= x["g"][1], lambda x: x["g"][0] >= x["g"][1], "x2")
    res("Oba týmy dají gól – ne", lambda x: min(x["g"]) == 0, lambda x: min(x["g"]) == 0, "btts_no")
    res("Oba týmy dají gól – ano", lambda x: min(x["g"]) > 0, lambda x: min(x["g"]) > 0, "btts_yes")
    return out


def joint(hist, home, away, keys):
    """Šance, že vyjdou VŠECHNY nohy builderu naráz (keys = klíče z compute), z reálných zápasů.

    Nohy jednoho zápasu spolu souvisí (Benfica dominuje → víc rohů i střel), součin šancí to neví.
    Domácí zápasy domácích a venkovní zápasy hostů: u hostů se pohled otočí (soupeř = domácí strana).
    Vrací (společná šance, součin jednotlivých šancí, počet zápasů)."""
    sets = [(_view(hist, home, None), False), (_view(hist, home, True), False),
            (_view(hist, away, None), True), (_view(hist, away, False), True)]
    flip = lambda x: {k: (v[1], v[0]) for k, v in x.items()}
    rates, n = [], 0
    for rows, sw in sets:
        if not rows:
            continue
        rows = [flip(x) if sw else x for x in rows]
        rates.append(sum(1 for x in rows if all(outcome(k, x) for k in keys)) / len(rows))
        n += len(rows)
    if not rates:
        return None, None, 0
    single = 1.0
    for k in keys:
        rs = []
        for rows, sw in sets:
            if rows:
                rows = [flip(x) if sw else x for x in rows]
                rs.append(sum(1 for x in rows if outcome(k, x)) / len(rows))
        single *= sum(rs) / len(rs)
    return sum(rates) / len(rates), single, n


JOINT_MIN = 0.65  # builder z trhů: přidej nohu jen dokud společná šance (ze skutečných zápasů) neklesne pod 65 %


def suggest(hist, home, away, items, min_p=0.80, max_legs=5):
    """Návrh builderu: nohy ≥ 80 %, z každé rodiny (trh × tým) jen jedna, od nejsilnější.

    Nohu přidá jen když společná šance všech nohou (joint) zůstane ≥ JOINT_MIN.
    Vrací {"legs": [sazka…], "joint", "soucin", "n"} nebo None, když nejsou aspoň 3 nohy."""
    legs, fams = [], set()
    # jen sázky, které Betano nabízí (21. 12.: Kocaelispor „pod 7,5 SnB“ v nabídce nebyla)
    for t in sorted((t for t in items if t.get("p", 0) >= min_p and on_betano(t.get("key"))), key=lambda t: -t["p"]):
        fam = tuple(t["key"][:2])
        if fam in fams:
            continue
        j, _, _ = joint(hist, home, away, [x["key"] for x in legs + [t]])
        if j is None or (len(legs) >= 2 and j < JOINT_MIN):
            continue
        legs.append(t)
        fams.add(fam)
        if len(legs) >= max_legs:
            break
    if len(legs) < 3:
        return None
    j, single, n = joint(hist, home, away, [x["key"] for x in legs])
    return {"legs": [x["sazka"] for x in legs], "joint": round(j, 3), "soucin": round(single, 3), "n": n}


def find_team(name, hist):
    """Jméno z tipů (např. „SL Benfica“) → jméno ve football-data.co.uk („Benfica“)."""
    from .names import full_name, match_team
    raw = sorted({m["home"] for m in hist} | {m["away"] for m in hist})
    by_full = {full_name(r): r for r in raw}
    hit = match_team(name, list(by_full))
    return by_full.get(hit) if hit else None


def enrich(payload, hist, cisla=None):
    """cisla = bot.cisla.Cisla; čekaná čísla zápasu jdou do match["cisla"] ({stat: {"h", "a", "t"}})."""
    from .cisla import cekame
    ids = {m["home"]: m["home_id"].split(":")[0] for m in hist}
    n = 0
    for m in payload.get("matches") or []:
        h, a = find_team(m.get("home") or "", hist), find_team(m.get("away") or "", hist)
        if h and a and h != a:
            pred = cisla.zapas(ids.get(h), h, a) if cisla and ids.get(h) == ids.get(a) else None
            m["trhy"] = compute(hist, h, a, pred)
            if pred:
                m["cisla"] = {**cekame(pred), "vysledek": {k: round(v, 3) for k, v in pred["vysledek"].items()}}
            m["trhy_builder"] = suggest(hist, h, a, m["trhy"])
            n += bool(m["trhy"])
    return n


def main(path):
    from . import fduk
    with open(path, encoding="utf-8") as f:
        payload = json.load(f)
    hist = fduk.history(datetime.now(timezone.utc))
    cisla = None
    try:
        from .cisla import Cisla
        cisla = Cisla()
        cisla.load_referees()
    except Exception as e:  # bez modelu radši starý výpočet než žádná čísla
        print(f"  ! model čísel nejde, počítám postaru: {e!r}")
    n = enrich(payload, hist, cisla)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print(f"Trhy s procenty: {n} zápasů")


if __name__ == "__main__":
    main(sys.argv[1])
