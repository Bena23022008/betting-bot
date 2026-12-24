"""Zpětný test tenisu: každý rok se počítá jen z předchozích let (žádné koukání dopředu).

Strategie se vybírá na letech 2021–2024 a ověřuje na 2025+, která do výběru nevstoupila.
python -m bot.backtest_tenis -> site/backtest_tenis.md, site/calib_tenis.json
"""
import json
import math
import os
from collections import defaultdict
from datetime import date

from . import tenis as T
from .tenis_data import load

FIRST, TRAIN_FROM = 2015, 2017      # 2015–16 jen rozjezd Elo
TEST_FROM, HOLDOUT = 2021, 2025
MAX_LEG = 0.95                      # jistější sázky mívají kurz kolem 1,01–1,03, tiketu nepomůžou
FAMILIES = {"výhra favorita": lambda k: k == "win", "favorit aspoň 1 set": lambda k: k == "fav_set",
            "výhra + sety": lambda k: k in ("win", "fav_set", "dog_set", "fav_2sety", "dog_2sety") or k.startswith("sety"),
            "gemy": lambda k: "gemy" in k or k.startswith(("fav_-", "dog_-")), "cokoliv": lambda k: True}


def build(matches):
    R, out = T.Ratings(), []
    for m in matches:
        if m["sets"] and R.games(m["w"], m["l"]) >= T.MIN_ELO_MATCHES:
            out.append({"m": m, "y": m["date"].year, "g": T.group(m["tour"], m["bo"]),
                        "x": R.features(m["w"], m["l"], m["surface"], m["date"], m["w_pts"], m["l_pts"])})
        R.update(m)
    return out, R


def orient(r, w):
    """Z pohledu favorita modelu: (šance, vyhrál?, sety)."""
    p = T.dot(w, r["x"])
    won = p >= .5
    return max(p, 1 - p), won, r["m"]["sets"] if won else [(b, a) for a, b in r["m"]["sets"]]


def train(rows):
    ok = [r for r in rows if r["m"]["done"]]
    cal = {"win": {}, "markets": {}}
    for g in sorted({r["g"] for r in ok}):
        s = [r for r in ok if r["g"] == g]
        if len(s) < 300:
            continue
        w = cal["win"][g] = T.fit([(r["x"], 1, 1) for r in s])[0]
        items = []
        for r in s:
            p, _, sets = orient(r, w)
            items.append((p, r["m"]["surface"], T.outcomes(sets, r["m"]["bo"])))
        cal["markets"][g] = {k: T.fit(c)[0] for k, c in T.cells(items).items()}
    return cal


def walk(rows, last):
    """Ke každému zápasu od TEST_FROM přidá odhad a sázky [(trh, over, šance, vyšlo)] z modelu z minulých let."""
    out = []
    for y in range(TEST_FROM, last + 1):
        cal = train([r for r in rows if TRAIN_FROM <= r["y"] < y])
        for r in rows:
            if r["y"] != y or r["g"] not in cal["win"]:
                continue
            m = r["m"]
            p, won, sets = orient(r, cal["win"][r["g"]])
            legs = []
            if m["done"]:
                real = {"win": won, **T.outcomes(sets, m["bo"])}
                legs = [(k, over, q, real[k] == over) for k, over, q in T.markets(cal, p, m["tour"], m["bo"], m["surface"]) if k in real]
            out.append({**r, "p": p, "won": won, "legs": legs})
    return out


def pct(x):
    return f"{100 * x:.1f}".replace(".", ",") + " %"


def best_legs(tested, family):
    """Den -> nejjistější sázka z každého zápasu, seřazené."""
    days = defaultdict(list)
    for r in tested:
        c = [t for t in r["legs"] if FAMILIES[family](t[0]) and .75 <= t[2] <= MAX_LEG]
        if c:
            m = r["m"]
            best = max(c, key=lambda t: t[2])
            days[(m["date"], m["round"])].append((best[2], best[3], m["w"], m["l"]))
    for d in days.values():
        d.sort(key=lambda t: -t[0])
    return days


def tickets(days, n, holdout):
    """Jeden tiket denně z n nejjistějších sázek (každý hráč jen jednou)."""
    out = []
    for (day, _), legs in days.items():
        if (day.year >= HOLDOUT) != holdout:
            continue
        pick, seen = [], set()
        for t in legs:
            if len(pick) < n and not seen & {t[2], t[3]}:
                pick.append(t)
                seen |= {t[2], t[3]}
        if len(pick) == n:
            out.append((math.prod(t[0] for t in pick), all(t[1] for t in pick)))
    return out


def main():
    today = date.today()
    rows, _ = build(load(FIRST, today))
    tested = walk(rows, today.year)
    done = [r for r in tested if r["m"]["done"]]
    L = ["# Zpětný test tenisu (ATP + WTA)", "",
         f"{TEST_FROM}–{today.year}: {len(done)} dohraných zápasů, skreč {pct(1 - len(done) / len(tested))}. Každý rok učen jen na letech před ním.", "",
         "## Výhra favorita podle odhadu modelu (bez kurzů)", "", "| odhad | zápasů | odhad ø | vyšlo |", "|---|---|---|---|"]
    for lo, hi in ((.5, .6), (.6, .7), (.7, .8), (.8, .85), (.85, .9), (.9, .95), (.95, 1.01)):
        s = [r for r in done if lo <= r["p"] < hi]
        if s:
            L.append(f"| {pct(lo)}+ | {len(s)} | {pct(sum(r['p'] for r in s) / len(s))} | {pct(sum(r['won'] for r in s) / len(s))} |")
    L += ["", "## Favorit 80 %+ po skupinách", "", "| skupina | zápasů | odhad ø | vyšlo |", "|---|---|---|---|"]
    by = defaultdict(list)
    for r in done:
        if r["p"] >= .8:
            m = r["m"]
            for k in (r["g"], m["surface"], f"{m['tour']} {m['level']}", "leden" if m["date"].month == 1 else "ostatní měsíce"):
                by[k].append(r)
    for k, s in sorted(by.items()):
        if len(s) >= 80:
            L.append(f"| {k} | {len(s)} | {pct(sum(r['p'] for r in s) / len(s))} | {pct(sum(r['won'] for r in s) / len(s))} |")
    L += ["", "## Jeden tiket denně z nejjistějších sázek", "",
          f"Výběr na {TEST_FROM}–{HOLDOUT - 1}, ověření na {HOLDOUT}+. „Potřebný kurz“ = od jakého celkového kurzu by tiket v ověření nebyl ztrátový.", "",
          "| sázky | noh | tiketů | vyšlo | ověření: tiketů | odhad | vyšlo | potřebný kurz |", "|---|---|---|---|---|---|---|---|"]
    for fam in FAMILIES:
        days = best_legs(tested, fam)
        for n in (1, 2, 3, 4, 5, 7, 10):
            a, b = tickets(days, n, False), tickets(days, n, True)
            if len(a) >= 100 and len(b) >= 60:
                hb = sum(w for _, w in b) / len(b)
                L.append(f"| {fam} | {n} | {len(a)} | {pct(sum(w for _, w in a) / len(a))} | {len(b)} | {pct(sum(p for p, _ in b) / len(b))} | {pct(hb)} | {1 / max(hb, .01):.2f} |")
    L += ["", "## Jednotlivé sázky s odhadem 80–95 %", "", "Aspoň 200 případů v ověření.", "",
          f"| skupina | sázka | případů {HOLDOUT}+ | odhad ø | vyšlo | rozdíl | {TEST_FROM}–{HOLDOUT - 1} rozdíl |", "|---|---|---|---|---|---|---|"]
    legs = defaultdict(lambda: [[0, 0.0, 0], [0, 0.0, 0]])
    for r in done:
        for k, over, q, ok in r["legs"]:
            if .8 <= q <= MAX_LEG:
                a = legs[(r["g"], k, over)][r["y"] >= HOLDOUT]
                a[0] += 1
                a[1] += q
                a[2] += ok
    trust = {}
    for (g, k, over), (a, b) in sorted(legs.items(), key=lambda t: (t[0][0], t[0][1], not t[0][2])):
        if b[0] >= 200 and a[0] >= 200:
            da, db = (a[2] - a[1]) / a[0], (b[2] - b[1]) / b[0]
            trust[f"{g}|{k}|{int(over)}"] = {"n": a[0] + b[0], "rozdil": round((a[2] + b[2] - a[1] - b[1]) / (a[0] + b[0]), 4)}
            L.append(f"| {g} | {T.label(k, over, 'favorit', 'outsider')} | {b[0]} | {pct(b[1] / b[0])} | {pct(b[2] / b[0])} | {pct(db)} | {pct(da)} |")
    final = train([r for r in rows if r["y"] >= TRAIN_FROM])
    os.makedirs("site", exist_ok=True)
    text = "\n".join(L) + "\n\nData: TennisCourtLog (CC BY-NC-SA 4.0), Jeff Sackmann / Tennis Abstract, tennis-data.co.uk.\n"
    with open("site/backtest_tenis.md", "w", encoding="utf-8") as f:
        f.write(text)
    with open("site/calib_tenis.json", "w", encoding="utf-8") as f:
        json.dump({"do": max(r["m"]["date"] for r in rows).isoformat(), **final, "test": trust}, f, ensure_ascii=False)
    print(text)
    return tested


if __name__ == "__main__":
    main()
