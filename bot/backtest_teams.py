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
    ("Fauly celkem 22+ (nad 21,5)", "total_f", 22, "over"), ("Fauly celkem 24+ (nad 23,5)", "total_f", 24, "over"),
    ("Fauly celkem pod 24,5", "total_f", 25, "under"), ("Outsider 11+ faulů", "dog_f", 11, "over"),
    ("Outsider 13+ faulů", "dog_f", 13, "over"), ("Favorit pod 12,5 faulu", "fav_f", 13, "under"),
    ("Střely celkem 22+ (nad 21,5)", "total_s", 22, "over"), ("Střely celkem 25+ (nad 24,5)", "total_s", 25, "over"),
    ("Favorit 14+ střel", "fav_s", 14, "over"), ("Favorit 16+ střel", "fav_s", 16, "over"),
    ("Outsider pod 10,5 střely", "dog_s", 11, "under"),
    ("Na bránu celkem 8+ (nad 7,5)", "total_t", 8, "over"), ("Favorit 5+ na bránu", "fav_t", 5, "over"),
    ("Favorit 6+ na bránu", "fav_t", 6, "over"), ("Outsider pod 3,5 na bránu", "dog_t", 4, "under"),
]
# statistika -> (sloupec domácí, sloupec hosté)
COLS = {"c": ("HC", "AC"), "y": ("HY", "AY"), "f": ("HF", "AF"), "s": ("HS", "AS"), "t": ("HST", "AST")}
NB_R = {"c": 12, "y": 10, "f": 30, "s": 15, "t": 10}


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
                v = {k: (fduk._f(r.get(h)), fduk._f(r.get(a))) for k, (h, a) in COLS.items()}
                if not dt or v["c"][0] is None or v["y"][0] is None:
                    continue
                oh, oa = fduk._f(r.get("B365H") or r.get("PSH")), fduk._f(r.get("B365A") or r.get("PSA"))
                games.append({"key": f"{code}:{div}", "dt": dt, "h": r["HomeTeam"], "a": r["AwayTeam"],
                              "v": v, "div": div,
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
    hist = defaultdict(lambda: {"home": [], "away": []})  # (sezóna:liga, tým) -> zápasy {"f<k>": získáno, "a<k>": povoleno}
    lg = defaultdict(lambda: defaultdict(list))  # liga -> stat -> hodnoty na tým
    refs = defaultdict(list)
    legs = []  # (den, zápas, trh, p modelu, výsledek, síla favorita) pro simulaci tiketů
    n_obs = 0

    def m_avg(rows, key):
        vals = [x[key] for x in rows if x.get(key) is not None]
        return avg(vals) if len(vals) >= 3 else None

    for g in games:
        kh, ka = (g["key"], g["h"]), (g["key"], g["a"])
        H, A = hist[kh], hist[ka]
        allh, alla = H["home"] + H["away"], A["home"] + A["away"]
        if len(allh) >= MIN_GAMES and len(alla) >= MIN_GAMES and len(lg[g["key"]]["c"]) >= 60:
            n_obs += 1
            hv = H["home"] if len(H["home"]) >= 3 else allh
            av_ = A["away"] if len(A["away"]) >= 3 else alla
            ref = refs.get(g["ref"]) if g["ref"] else None
            ly = avg(lg[g["key"]]["y"])
            ref_f = (min(1.3, max(0.75, avg(ref) / (2 * ly)))) if ref and len(ref) >= 5 and ly else 1.0
            fav_home = (g["ph"] or 0) >= (g["pa"] or 0)
            pf = max(g["ph"] or 0, g["pa"] or 0)
            models = {}
            for k in COLS:
                if g["v"][k][0] is None or g["v"][k][1] is None:
                    continue
                parts = {}
                for mname, (rh, ra) in (("A útok+obrana", (allh, alla)), ("B doma/venku", (hv, av_))):
                    fh, aa, fa, ah = m_avg(rh, "f" + k), m_avg(ra, "a" + k), m_avg(ra, "f" + k), m_avg(rh, "a" + k)
                    if None in (fh, aa, fa, ah):
                        break
                    parts[mname] = ((fh + aa) / 2, (fa + ah) / 2)
                else:
                    lk = avg(lg[g["key"]][k])
                    b_ = parts["B doma/venku"]
                    rf = ref_f if k == "y" else 1.0
                    parts["C doma/venku + liga + rozhodčí"] = ((0.7 * b_[0] + 0.3 * lk) * rf, (0.7 * b_[1] + 0.3 * lk) * rf)
                    models[k] = parts
            situ = [("favorit ≥ 65 % (kurz ≤ ~1,5)", pf >= 0.65), ("vyrovnaný zápas (favorit < 45 %)", 0 < pf < 0.45),
                    (f"liga {fduk.LEAGUES.get(g['div'], g['div'])}", True)]
            for mk, what, k, side in MARKETS:
                kind, st = what.split("_")
                if st not in models:
                    continue
                vh, va = g["v"][st]
                actual = {"total": vh + va, "fav": vh if fav_home else va, "dog": va if fav_home else vh}[kind]
                hit = int(actual >= k) if side == "over" else int(actual < k)
                for mname, (lh, la) in models[st].items():
                    lam = {"total": lh + la, "fav": lh if fav_home else la, "dog": la if fav_home else lh}[kind]
                    acc.add(mk, f"{mname} · Poisson", prob(pois_cdf, lam, k, side), hit)
                    r = NB_R[st]
                    pn = prob(lambda mu, kk: nb_cdf(mu, r, kk), lam, k, side)
                    acc.add(mk, f"{mname} · NB(r={r})", pn, hit)
                    if mname.startswith("A"):
                        legs.append((g["dt"].date().isoformat(), f"{g['key']}:{g['h']}", mk, pn, hit, pf))
                        for sname, cond in situ:
                            if cond:
                                s_ = seg[(mk, sname)]
                                s_[0] += 1; s_[1] += hit; s_[2] += pn
                        if pn >= 0.70:
                            s_ = seg[(mk, "model ≥ 70 %")]
                            s_[0] += 1; s_[1] += hit; s_[2] += pn
        # aktualizace historie až po vyhodnocení
        rec_h = {}; rec_a = {}
        for k, (vh, va) in g["v"].items():
            rec_h["f" + k], rec_h["a" + k], rec_a["f" + k], rec_a["a" + k] = vh, va, va, vh
            if vh is not None and va is not None:
                lg[g["key"]][k] += [vh, va]
        H["home"].append(rec_h)
        A["away"].append(rec_a)
        if g["ref"] and g["v"]["y"][0] is not None:
            refs[g["ref"]].append(g["v"]["y"][0] + g["v"]["y"][1])
    print(f"pozorování: {n_obs}")
    return acc, seg, n_obs, legs


SIM_SETS = {
    "favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5)":
        lambda mk, pf: pf >= 0.65 and mk.startswith("Favorit") and ("rohy" in mk or "rohů" in mk or "střel" in mk or "bránu" in mk),
    "karty/fauly ve vyrovnaném zápase": lambda mk, pf: 0 < pf < 0.45 and ("Žluté celkem 3+" in mk or "Žluté celkem 4+" in mk
                                                                         or "Fauly celkem 22+" in mk),
    "mix obou": lambda mk, pf: (pf >= 0.65 and mk.startswith("Favorit") and ("rohů" in mk or "bránu" in mk or "střel" in mk))
                               or (0 < pf < 0.45 and ("Žluté celkem 3+" in mk or "Žluté celkem 4+" in mk)),
}


def simulate(legs, seg_rate):
    """Každý den: z kandidátů vybere n nejlepších noh z různých zápasů. seg_rate = skutečná úspěšnost typu nohy
    (z celého testu) jako realistická šance; vrací úspěšnost tiketů a férový kurz."""
    by_day = defaultdict(list)
    for d, gid, mk, pn, hit, pf in legs:
        by_day[d].append((gid, mk, pn, hit, pf))
    out = []
    for sname, cond in SIM_SETS.items():
        for n in (2, 3, 4):
            for lo, hi, lab in ((0.55, 0.70, "nohy ~1,45–1,8"), (0.70, 0.90, "nohy ~1,1–1,45")):
                tick, wins, pexp = 0, 0, 0.0
                for d, cands in by_day.items():
                    pool = sorted((c for c in cands if cond(c[1], c[4]) and lo <= seg_rate.get((c[1], c[4] >= 0.65), c[2]) < hi),
                                  key=lambda c: -c[2])
                    used, pick = set(), []
                    for c in pool:
                        if c[0] not in used:
                            used.add(c[0]); pick.append(c)
                        if len(pick) == n:
                            break
                    if len(pick) < n:
                        continue
                    tick += 1
                    wins += all(c[3] for c in pick)
                    pe = 1.0
                    for c in pick:
                        pe *= seg_rate.get((c[1], c[4] >= 0.65), c[2])
                    pexp += pe
                if tick >= 20:
                    out.append(f"- {sname} | {n} nohy, {lab}: tiketů {tick}, vyšlo {wins / tick * 100:.0f} % "
                               f"(čekáno {pexp / tick * 100:.0f} %) → férový kurz tiketu ~{tick / max(1, wins):.1f}")
    return out


def report(acc, seg, n_obs):
    out = ["# Zpětný test – týmové trhy: rohy, žluté, fauly, střely, na bránu (football-data.co.uk, 9 lig, 2 sezóny)", "",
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
    out.append("## Situace (model A, NB) – liga = kde model sedí / nesedí – skutečnost vs. model")
    for (mk, sname), (n, h, sp) in sorted(seg.items()):
        if n >= 60:
            out.append(f"- {mk} | {sname}: n={n}, vyšlo {h / n * 100:.1f} %, model {sp / n * 100:.1f} % → {(h - sp) / n * 100:+.1f} b.")
    return "\n".join(out) + "\n"


def main():
    games = load()
    acc, seg, n, legs = run(games)
    txt = report(acc, seg, n)
    # realistická šance typu nohy = skutečná úspěšnost trhu v situaci (favorit ≥ 65 % ano/ne)
    tot = defaultdict(lambda: [0, 0])
    for d, gid, mk, pn, hit, pf in legs:
        t = tot[(mk, pf >= 0.65)]
        t[0] += 1; t[1] += hit
    rate = {k: h / n_ for k, (n_, h) in tot.items() if n_ >= 50}
    txt += "\n## Simulace tiketů (nohy z různých zápasů téhož dne, šance = skutečná úspěšnost typu nohy)\n"
    txt += "\n".join(simulate(legs, rate)) + "\n"
    os.makedirs("site", exist_ok=True)
    open("site/backtest_tymy.md", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
