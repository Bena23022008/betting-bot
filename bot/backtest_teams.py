"""Zpětný test týmových trhů: rohy a žluté karty (football-data.co.uk, 9 lig, 2 sezóny).

Walk-forward: každý zápas po aspoň 6 předchozích zápasech obou týmů v sezóně. Šance se počítá jen z dřívějších zápasů
a porovná se skutečností. Vyhodnotí metody (Poisson / negativně binomické), kalibraci a situace
(favorit podle kurzu, vyrovnaný zápas, přísný rozhodčí v Premier League).
Použití: python -m bot.backtest_teams  → site/backtest_tymy.md
"""
import math
import os
from collections import defaultdict
from datetime import date

from . import fduk

MIN_GAMES = 6
# (název, co, hranice) – co: total_c, home_c, away_c, fav_c, dog_c, total_y, home_y, away_y; over = počet ≥ hranice
MARKETS = [
    ("Rohy celkem 8+ (nad 7,5)", "total_c", 8, "over"), ("Rohy celkem 9+ (nad 8,5)", "total_c", 9, "over"),
    ("Rohy celkem 10+ (nad 9,5)", "total_c", 10, "over"), ("Rohy celkem 11+ (nad 10,5)", "total_c", 11, "over"),
    ("Rohy celkem pod 10,5", "total_c", 11, "under"), ("Rohy celkem pod 11,5", "total_c", 12, "under"),
    ("Favorit 4+ rohy", "fav_c", 4, "over"), ("Favorit 5+ rohů", "fav_c", 5, "over"), ("Favorit 6+ rohů", "fav_c", 6, "over"),
    ("Outsider 3+ rohy", "dog_c", 3, "over"), ("Outsider pod 4,5 rohu", "dog_c", 5, "under"),
    ("Žluté celkem 3+ (nad 2,5)", "total_y", 3, "over"), ("Žluté celkem 4+ (nad 3,5)", "total_y", 4, "over"),
    ("Žluté celkem 5+ (nad 4,5)", "total_y", 5, "over"), ("Žluté celkem pod 4,5", "total_y", 5, "under"),
    ("Žluté celkem pod 5,5", "total_y", 6, "under"),
    ("Outsider 2+ žluté", "dog_y", 2, "over"), ("Favorit 2+ žluté", "fav_y", 2, "over"),
]


def avg(x):
    return sum(x) / len(x) if x else 0.0


def pois_cdf(lam, k):
    """P(X ≤ k)"""
    return sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k + 1))


def nb_cdf(mu, r, k):
    p = r / (r + mu)
    s, term = 0.0, p ** r
    for i in range(k + 1):
        if i:
            term *= (i - 1 + r) / i * (1 - p)
        s += term
    return s


def prob(dist, lam, k, side):
    """side over: P(X ≥ k), under: P(X < k)"""
    lam = max(0.05, lam)
    below = dist(lam, k - 1)
    return 1 - below if side == "over" else below


def _seasons(today):
    y = today.year if today.month >= 7 else today.year - 1
    return [f"{(y - 1) % 100:02d}{y % 100:02d}", f"{y % 100:02d}{(y + 1) % 100:02d}"]


def load(today=None):
    today = today or date.today()
    games = []
    for code in _seasons(today):
        for div in fduk.LEAGUES:
            try:
                rows = fduk._csv(f"{fduk.BASE}/mmz4281/{code}/{div}.csv")
            except Exception as e:
                print(f"  ! {code} {div}: {e}")
                continue
            for r in rows:
                dt = fduk._dt(r)
                v = [fduk._f(r.get(c)) for c in ("HC", "AC", "HY", "AY")]
                if not dt or any(x is None for x in v):
                    continue
                oh, oa = fduk._f(r.get("B365H") or r.get("PSH")), fduk._f(r.get("B365A") or r.get("PSA"))
                games.append({"key": f"{code}:{div}", "dt": dt, "h": r["HomeTeam"], "a": r["AwayTeam"],
                              "hc": v[0], "ac": v[1], "hy": v[2], "ay": v[3],
                              "ph": (1 / oh) if oh else None, "pa": (1 / oa) if oa else None,
                              "ref": (r.get("Referee") or "").strip()})
            print(f"  {code} {div}: {len(rows)} zápasů")
    games.sort(key=lambda g: g["dt"])
    return games


class Acc:
    def __init__(self):
        self.d = defaultdict(lambda: {"n": 0, "h": 0, "br": 0.0, "bins": defaultdict(lambda: [0, 0, 0.0])})

    def add(self, mk, meth, p, hit):
        a = self.d[(mk, meth)]
        a["n"] += 1; a["h"] += hit; a["br"] += (p - hit) ** 2
        b = a["bins"][min(9, int(p * 10))]
        b[0] += 1; b[1] += hit; b[2] += p


def run(games):
    acc = Acc()
    seg = defaultdict(lambda: [0, 0, 0.0])
    hist = defaultdict(lambda: {"home": [], "away": []})  # (sezóna:liga, tým) -> zápasy {"for_c","ag_c","for_y","ag_y"}
    lg = defaultdict(list)  # liga -> (rohy celkem, žluté celkem)
    refs = defaultdict(list)
    n_obs = 0
    for g in games:
        kh, ka = (g["key"], g["h"]), (g["key"], g["a"])
        H, A = hist[kh], hist[ka]
        allh, alla = H["home"] + H["away"], A["home"] + A["away"]
        if len(allh) >= MIN_GAMES and len(alla) >= MIN_GAMES and len(lg[g["key"]]) >= 30:
            n_obs += 1
            L = lg[g["key"]]
            lc, ly = avg([x[0] for x in L]) / 2, avg([x[1] for x in L]) / 2  # na tým
            hv, av_ = H["home"] if len(H["home"]) >= 3 else allh, A["away"] if len(A["away"]) >= 3 else alla
            # metoda A: průměr útok + obrana (celá sezóna)
            mA = {"hc": (avg([x["for_c"] for x in allh]) + avg([x["ag_c"] for x in alla])) / 2,
                  "ac": (avg([x["for_c"] for x in alla]) + avg([x["ag_c"] for x in allh])) / 2,
                  "hy": (avg([x["for_y"] for x in allh]) + avg([x["ag_y"] for x in alla])) / 2,
                  "ay": (avg([x["for_y"] for x in alla]) + avg([x["ag_y"] for x in allh])) / 2}
            # metoda B: doma/venku zvlášť
            mB = {"hc": (avg([x["for_c"] for x in hv]) + avg([x["ag_c"] for x in av_])) / 2,
                  "ac": (avg([x["for_c"] for x in av_]) + avg([x["ag_c"] for x in hv])) / 2,
                  "hy": (avg([x["for_y"] for x in hv]) + avg([x["ag_y"] for x in av_])) / 2,
                  "ay": (avg([x["for_y"] for x in av_]) + avg([x["ag_y"] for x in hv])) / 2}
            # metoda C: B stažená k průměru ligy (30 %), u žlutých + rozhodčí (PL), kde je známý
            ref = refs.get(g["ref"]) if g["ref"] else None
            ref_f = (min(1.3, max(0.75, avg(ref) / (2 * ly)))) if ref and len(ref) >= 5 and ly else 1.0
            mC = {"hc": 0.7 * mB["hc"] + 0.3 * lc, "ac": 0.7 * mB["ac"] + 0.3 * lc,
                  "hy": (0.7 * mB["hy"] + 0.3 * ly) * ref_f, "ay": (0.7 * mB["ay"] + 0.3 * ly) * ref_f}
            fav_home = (g["ph"] or 0) >= (g["pa"] or 0)
            pf = max(g["ph"] or 0, g["pa"] or 0)
            actual = {"total_c": g["hc"] + g["ac"], "total_y": g["hy"] + g["ay"],
                      "fav_c": g["hc"] if fav_home else g["ac"], "dog_c": g["ac"] if fav_home else g["hc"],
                      "fav_y": g["hy"] if fav_home else g["ay"], "dog_y": g["ay"] if fav_home else g["hy"]}
            situ = [("favorit ≥ 65 % (kurz ≤ ~1,5)", pf >= 0.65), ("vyrovnaný zápas (favorit < 45 %)", 0 < pf < 0.45),
                    ("přísný rozhodčí (PL, ⌀ žlutých ≥ 4,5)", bool(ref and len(ref) >= 5 and avg(ref) >= 4.5)),
                    ("mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3)", bool(ref and len(ref) >= 5 and avg(ref) <= 3.3))]
            for mk, what, k, side in MARKETS:
                hit_v = actual[what]
                hit = int(hit_v >= k) if side == "over" else int(hit_v < k)
                for mname, m in (("A útok+obrana", mA), ("B doma/venku", mB), ("C doma/venku + liga + rozhodčí", mC)):
                    lam = {"total_c": m["hc"] + m["ac"], "total_y": m["hy"] + m["ay"],
                           "fav_c": m["hc"] if fav_home else m["ac"], "dog_c": m["ac"] if fav_home else m["hc"],
                           "fav_y": m["hy"] if fav_home else m["ay"], "dog_y": m["ay"] if fav_home else m["hy"]}[what]
                    acc.add(mk, f"{mname} · Poisson", prob(pois_cdf, lam, k, side), hit)
                    r = 12 if what.endswith("_c") else 10
                    pn = prob(lambda mu, kk: nb_cdf(mu, r, kk), lam, k, side)
                    acc.add(mk, f"{mname} · NB(r={r})", pn, hit)
                    if mname.startswith("C"):
                        for sname, cond in situ:
                            if cond:
                                s = seg[(mk, sname)]
                                s[0] += 1; s[1] += hit; s[2] += pn
                        if pn >= 0.70:
                            s = seg[(mk, "model C ≥ 70 %")]
                            s[0] += 1; s[1] += hit; s[2] += pn
        # aktualizace historie až po vyhodnocení
        H["home"].append({"for_c": g["hc"], "ag_c": g["ac"], "for_y": g["hy"], "ag_y": g["ay"]})
        A["away"].append({"for_c": g["ac"], "ag_c": g["hc"], "for_y": g["ay"], "ag_y": g["hy"]})
        lg[g["key"]].append((g["hc"] + g["ac"], g["hy"] + g["ay"]))
        if g["ref"]:
            refs[g["ref"]].append(g["hy"] + g["ay"])
    print(f"pozorování: {n_obs}")
    return acc, seg, n_obs


def report(acc, seg, n_obs):
    out = ["# Zpětný test – rohy a žluté karty (football-data.co.uk, 9 lig, 2 sezóny)", "",
           f"Zápasů v testu: {n_obs}. Šance jen z dřívějších zápasů sezóny (≥ {MIN_GAMES} zápasů obou týmů).", ""]
    for mk, *_ in MARKETS:
        rows = sorted(((a["br"] / a["n"], m, a) for (mk2, m), a in acc.d.items() if mk2 == mk and a["n"]))
        if not rows:
            continue
        a0 = rows[0][2]
        out.append(f"## {mk} – v realitě {a0['h'] / a0['n'] * 100:.0f} %")
        for br, m, a in rows[:3]:
            out.append(f"- {m}: Brier {br:.4f}, n={a['n']}")
        out.append(f"Nejlepší: **{rows[0][1]}**. Kalibrace:")
        for k, (n, h, sp) in sorted(a0["bins"].items()):
            if n >= 40:
                out.append(f"  {k * 10}–{k * 10 + 10} %: n={n}, předpověď {sp / n * 100:.1f} %, vyšlo {h / n * 100:.1f} %")
        out.append("")
    out.append("## Situace (model C, NB) – skutečnost vs. model")
    for (mk, sname), (n, h, sp) in sorted(seg.items()):
        if n >= 60:
            out.append(f"- {mk} | {sname}: n={n}, vyšlo {h / n * 100:.1f} %, model {sp / n * 100:.1f} % → {(h - sp) / n * 100:+.1f} b.")
    return "\n".join(out) + "\n"


def main():
    games = load()
    acc, seg, n = run(games)
    txt = report(acc, seg, n)
    os.makedirs("site", exist_ok=True)
    open("site/backtest_tymy.md", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
