"""Zpětný test NHL týmových trhů (uživatel 20. 12.: střely týmu více/méně, vyloučení, NE moneyline).

Data: MoneyPuck.com (skaters game-by-game, stejné ZIPy jako backtest_nhl.py). Týmový zápas = součet hráčů:
střely na bránu (I_F_shotsOnGoal), vyloučení (penalties), góly. Bench minor a tresty brankářů v datech nejsou,
takže vyloučení týmu jsou mírně podhodnocená (čára se srovnává s tím, co data umí).

Model před každým zápasem (jen data PŘED ním, sezóna do toho dne):
  λ = ½·(⌀ tým dává doma/venku) + ½·(⌀ soupeř pouští venku/doma) → negativní binomické rozdělení (r z dat).
Výstup: site/backtest_nhl_tymy.md (kalibrace + které čáry drží ≥ 75 %), site/nhl_tymy.json (aktuální statistiky
všech týmů), site/calib_nhl_tymy.json (předpověď → skutečnost pro tipy).
"""
import json
import math
import os
from collections import defaultdict

from . import backtest_nhl as B

MIN_GAMES = 10
TEAM_SOG_LINES = [24.5, 26.5, 27.5, 28.5, 29.5, 30.5, 32.5, 34.5]
MATCH_SOG_LINES = [53.5, 55.5, 57.5, 59.5, 61.5, 63.5]
TEAM_PEN_LINES = [1.5, 2.5, 3.5, 4.5]
MATCH_PEN_LINES = [4.5, 5.5, 6.5, 7.5]
TEAM_GOAL_LINES = [1.5, 2.5, 3.5]


def team_games(season):
    """{gid: {team: {sog, pen, g, home, date, opp}}} ze skaters ZIPu."""
    players, _ = B.load(season)
    out = defaultdict(dict)
    for games in players.values():
        for g in games:
            t = out[g["gid"]].setdefault(g["team"], {"sog": 0, "pen": 0, "g": 0, "home": g["home"], "date": g["date"],
                                                     "opp": g["opp"], "season": season})
            t["sog"] += g["sog"]
            t["pen"] += g["pen"]
            t["g"] += g["g"]
    return {gid: tm for gid, tm in out.items() if len(tm) == 2}


def nb_cdf_ge(mu, k, r):
    """P(X ≥ k) pro NB s průměrem mu a tvarem r (r → ∞ = Poisson)."""
    if mu <= 0:
        return 0.0 if k > 0 else 1.0
    if r is None or r > 1e5:
        return 1 - sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(k))
    p = r / (r + mu)
    s, term = 0.0, p ** r
    for i in range(k):
        if i > 0:
            term *= (i - 1 + r) / i * (1 - p)
        s += term
    return max(0.0, min(1.0, 1 - s))


def fit_r(pairs):
    """Tvar r negativního binomického rozdělení metodou momentů z (λ, skutečnost)."""
    if len(pairs) < 50:
        return None
    mu = sum(l for l, _ in pairs) / len(pairs)
    var = sum((x - l) ** 2 for l, x in pairs) / len(pairs)
    if var <= mu:
        return None   # bez nadměrného rozptylu → Poisson
    return mu * mu / (var - mu)


def build(seasons):
    """Projde zápasy chronologicky; vrátí seznam záznamů s λ a skutečností pro každý trh."""
    recs = []
    hist = defaultdict(lambda: defaultdict(list))   # (season, team) -> klíč -> hodnoty
    games = []
    for s in seasons:
        for gid, tm in team_games(s).items():
            (a, ta), (b, tb) = tm.items()
            games.append((ta["date"], gid, s, a, ta, b, tb))
    games.sort()
    for date, gid, s, a, ta, b, tb in games:
        row = {"date": date, "season": s, "gid": gid}
        ok = True
        for me, t, opp, to in ((a, ta, b, tb), (b, tb, a, ta)):
            hm, ho = hist[(s, me)], hist[(s, opp)]
            side = "H" if t["home"] else "A"
            oside = "A" if t["home"] else "H"
            if len(hm["sog_for"]) < MIN_GAMES or len(ho["sog_for"]) < MIN_GAMES:
                ok = False
            def m(h, k):
                v = h[k]
                return sum(v) / len(v) if v else None
            # doma/venku, když je aspoň 5 zápasů, jinak celkově
            def split(h, k, sd):
                v = h[f"{k}_{sd}"]
                return sum(v) / len(v) if len(v) >= 5 else m(h, k)
            if ok:
                row[me] = {
                    "home": t["home"],
                    "sog_lam": 0.5 * split(hm, "sog_for", side) + 0.5 * split(ho, "sog_against", oside),
                    "pen_lam": 0.5 * split(hm, "pen_for", side) + 0.5 * split(ho, "pen_drawn", oside),
                    "g_lam": 0.5 * split(hm, "g_for", side) + 0.5 * split(ho, "g_against", oside),
                    "sog": t["sog"], "pen": t["pen"], "g": t["g"]}
        if ok:
            row["teams"] = (a, b)
            recs.append(row)
        for me, t, to in ((a, ta, tb), (b, tb, ta)):
            h = hist[(s, me)]
            side = "H" if t["home"] else "A"
            for k, v in (("sog_for", t["sog"]), ("sog_against", to["sog"]), ("pen_for", t["pen"]),
                         ("pen_drawn", to["pen"]), ("g_for", t["g"]), ("g_against", to["g"])):
                h[k].append(v)
                h[f"{k}_{side}"].append(v)
    return recs, hist, games


def evaluate(recs):
    """Pro každý trh a čáru: tipy (strana s p ≥ 0,70 / 0,75 / 0,80) a skutečný hit rate + kalibrační koše."""
    pairs = defaultdict(list)
    for r in recs:
        a, b = r["teams"]
        for t in (a, b):
            for k in ("sog", "pen", "g"):
                pairs[k].append((r[t][f"{k}_lam"], r[t][k]))
        pairs["sog_m"].append((r[a]["sog_lam"] + r[b]["sog_lam"], r[a]["sog"] + r[b]["sog"]))
        pairs["pen_m"].append((r[a]["pen_lam"] + r[b]["pen_lam"], r[a]["pen"] + r[b]["pen"]))
    shape = {k: fit_r(v) for k, v in pairs.items()}
    markets = [("Střely týmu", "sog", TEAM_SOG_LINES), ("Střely v zápase", "sog_m", MATCH_SOG_LINES),
               ("Vyloučení týmu", "pen", TEAM_PEN_LINES), ("Vyloučení v zápase", "pen_m", MATCH_PEN_LINES),
               ("Góly týmu", "g", TEAM_GOAL_LINES)]
    res = []
    calib = {}
    for name, key, lines in markets:
        bins = defaultdict(lambda: [0, 0.0, 0])   # koš -> [n, suma p, výhry]
        for line in lines:
            k = int(line + 0.5)
            for side in ("over", "under"):
                st = {0.70: [0, 0], 0.75: [0, 0], 0.80: [0, 0]}
                for lam, x in pairs[key]:
                    p_over = nb_cdf_ge(lam, k, shape[key])
                    p = p_over if side == "over" else 1 - p_over
                    win = (x >= k) if side == "over" else (x < k)
                    b = min(9, int(p * 10))
                    bins[b][0] += 1
                    bins[b][1] += p
                    bins[b][2] += win
                    for thr in st:
                        if p >= thr:
                            st[thr][0] += 1
                            st[thr][1] += win
                base = sum(1 for _, x in pairs[key] if ((x >= k) if side == "over" else (x < k))) / max(1, len(pairs[key]))
                res.append({"market": name, "line": line, "side": side, "base": base,
                            **{f"n{int(t*100)}": v[0] for t, v in st.items()},
                            **{f"hit{int(t*100)}": (v[1] / v[0] if v[0] else None) for t, v in st.items()}})
        calib[name] = [[round(s / n, 4), round(w / n, 4)] for b, (n, s, w) in sorted(bins.items()) if n >= 30]
    return res, calib, shape, pairs


def facts(recs, games, pairs, shape):
    """Obecná zjištění v číslech (domácí výhoda, rozptyl, b2b…)."""
    out = []
    hs = [r[r["teams"][0]] if r[r["teams"][0]]["home"] else r[r["teams"][1]] for r in recs]
    aw = [r[r["teams"][1]] if r[r["teams"][0]]["home"] else r[r["teams"][0]] for r in recs]
    def avg(v):
        return sum(v) / len(v) if v else 0
    out.append(f"Zápasů v testu: {len(recs)} (týmové zápasy {2*len(recs)}), sezóny {sorted({r['season'] for r in recs})}.")
    out.append(f"Domácí ⌀ {avg([h['sog'] for h in hs]):.1f} střel na bránu, hosté ⌀ {avg([a['sog'] for a in aw]):.1f}.")
    out.append(f"Domácí ⌀ {avg([h['pen'] for h in hs]):.2f} vyloučení, hosté ⌀ {avg([a['pen'] for a in aw]):.2f}.")
    out.append(f"Domácí ⌀ {avg([h['g'] for h in hs]):.2f} gólu, hosté ⌀ {avg([a['g'] for a in aw]):.2f}.")
    for k, lbl in (("sog", "střely týmu"), ("pen", "vyloučení týmu"), ("g", "góly týmu"), ("sog_m", "střely v zápase"),
                   ("pen_m", "vyloučení v zápase")):
        v = pairs[k]
        mae = avg([abs(l - x) for l, x in v])
        out.append(f"{lbl}: ⌀ skutečnost {avg([x for _, x in v]):.2f}, ⌀ odhad {avg([l for l, _ in v]):.2f}, "
                   f"průměrná chyba {mae:.2f}, rozptyl NB r={'Poisson' if shape[k] is None else round(shape[k], 1)}.")
    # b2b: tým hrál i předchozí den
    last = {}
    b2b, rest = [], []
    for date, gid, s, a, ta, b, tb in games:
        for me, t in ((a, ta), (b, tb)):
            prev = last.get((s, me))
            if prev and int(date) - int(prev) == 1:
                b2b.append(t["sog"])
            elif prev:
                rest.append(t["sog"])
            last[(s, me)] = date
    if b2b:
        out.append(f"Druhý zápas za 2 dny (b2b): ⌀ {avg(b2b):.1f} střel vs. ⌀ {avg(rest):.1f} s odpočinkem (n={len(b2b)}).")
    return out


def team_table(hist, season):
    rows = []
    for (s, team), h in hist.items():
        if s != season or not h["sog_for"]:
            continue
        n = len(h["sog_for"])
        def m(k):
            return round(sum(h[k]) / len(h[k]), 2) if h[k] else None
        rows.append({"team": team, "games": n, "sog_for": m("sog_for"), "sog_against": m("sog_against"),
                     "sog_for_home": m("sog_for_H"), "sog_for_away": m("sog_for_A"),
                     "pen_for": m("pen_for"), "pen_drawn": m("pen_drawn"), "g_for": m("g_for"), "g_against": m("g_against"),
                     "sog_for_last10": round(sum(h["sog_for"][-10:]) / min(10, n), 2)})
    return sorted(rows, key=lambda r: -r["sog_for"])


def report(res, facts_txt, table):
    out = ["# NHL týmové trhy – zpětný test (data MoneyPuck.com)", "", "## Zjištění v číslech", ""]
    out += [f"- {f}" for f in facts_txt]
    out += ["", "## Které čáry drží (tipy s odhadem ≥ 75 %)", "",
            "| Trh | Čára | Strana | Základ | Tipů ≥75 % | Vyšlo | Tipů ≥80 % | Vyšlo |", "|---|---|---|---|---|---|---|---|"]
    for r in res:
        if r["n75"] >= 20:
            f = lambda v: "–" if v is None else f"{v:.0%}"
            out.append(f"| {r['market']} | {r['line']:g} | {'více' if r['side']=='over' else 'méně'} | {r['base']:.0%} | "
                       f"{r['n75']} | {f(r['hit75'])} | {r['n80']} | {f(r['hit80'])} |")
    good = [r for r in res if r["n75"] >= 50 and (r["hit75"] or 0) >= 0.75]
    out += ["", "## Použitelné (≥ 50 tipů a skutečně ≥ 75 %)", ""]
    out += [f"- {r['market']} {'více' if r['side']=='over' else 'méně'} než {r['line']:g}: {r['n75']} tipů, vyšlo {r['hit75']:.0%}"
            for r in good] or ["- nic"]
    out += ["", "## Týmy – aktuální sezóna (⌀ na zápas)", "",
            "| Tým | Z | Střely dává | pouští | doma | venku | posl. 10 | Vylouč. | Vynucená | Góly dá | dostane |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in table:
        out.append(f"| {t['team']} | {t['games']} | {t['sog_for']} | {t['sog_against']} | {t['sog_for_home']} | "
                   f"{t['sog_for_away']} | {t['sog_for_last10']} | {t['pen_for']} | {t['pen_drawn']} | {t['g_for']} | {t['g_against']} |")
    out += ["", "_Data: MoneyPuck.com. Vyloučení = součet trestů hráčů (bez bench minor a brankářů)._"]
    return "\n".join(out) + "\n"


def main():
    recs, hist, games = build(B.SEASONS)
    res, calib, shape, pairs = evaluate(recs)
    txt = report(res, facts(recs, games, pairs, shape), team_table(hist, max(B.SEASONS)))
    os.makedirs("site", exist_ok=True)
    open("site/backtest_nhl_tymy.md", "w", encoding="utf-8").write(txt)
    json.dump({"shape": shape, "calib": calib, "lines": res}, open("site/calib_nhl_tymy.json", "w"), indent=1)
    json.dump(team_table(hist, max(B.SEASONS)), open("site/nhl_tymy.json", "w"), indent=1, ensure_ascii=False)
    print(txt)


if __name__ == "__main__":
    main()
