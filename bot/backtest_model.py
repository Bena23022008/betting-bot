"""Naučí bot/model.py a změří, jak přesné jsou předpovědi (rohy, karty, střely, fauly, góly, výsledek).

Rozdělení daná předem (24. 12. 2026), aby se model nechválil na zápasech, ze kterých se učil:
  1516–1819   rozjezd (jen se plní síla týmů)
  1920–2324   výběr nastavení filtru
  2223–2425   výběr podoby modelu (další ligy, forma, stromy), vždy učený jen na dřívějších sezónách
  1920–2425   učení vah, stromů a rozptylu
  2425        dorovnání procent dnešního výpočtu (stejně, jak si je opravuje web)
  2526, 2627  TEST: tyto sezóny nerozhodují o ničem, jen se na nich měří
Proti čemu: „dnes“ = výpočet z bot/trhy.py na stejných zápasech i s jeho opravou procent (trhy.calibrate), „liga“ = průměr ligy, „kurzy“ = šance z průměrného
kurzu trhu bez marže (1X2 a góly 2,5; jen k porovnání, model kurzy nikdy nevidí).
Míra: RPS = průměrná kvadratická chyba šancí přes všechny hranice (nad 0,5; nad 1,5; …). Menší = lepší.
LAŤKA PŘEDEM: statistika přejde na nový model, jen když je RPS na testu nižší než „dnes“ u týmů i celkem
a celý 95% interval rozdílu (bootstrap po hracích dnech) je pod nulou.
Učí se na 17 ligách, měří se na devíti předpovídaných. Potřebuje numpy, na učení i lightgbm (ostrý provoz nic z toho).
Sestavy: do 2025/26 transfermarkt-datasets (stáhne asi 200 MB do cache/tm), letošek větev data.
Použití: python -m bot.backtest_model [learn] [ladit]  → site/backtest_model.md, .json
  learn = znovu naučí váhy a stromy a uloží stav týmů a hráčů (soubory bot/model_*)
  ladit = předtím znovu hledá i nastavení filtru (pomalé, 24. 12. 2026 na víc datech nepomohlo)
"""
import gzip
import json
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from .fduk import LEAGUES
from . import hraci
from .model import (DIVS, FEATURES, KF, MAX_K, NAMES, PARAMS_PATH, PLAYER_TREES_PATH, START, STATE_PATH, STATS, TREES_PATH, Engine, Ratings,
                    load_params, nb_pmf, results, vector)
from .model_data import add_referees, by_day, load, referees_now, referees_old

TUNE = ("1920", "2021", "2122", "2223", "2324")
LEARN = TUNE + ("2425",)
GRID = {"p0": (0.003, 0.006, 0.01, 0.02, 0.05, 0.1), "q": (0.0, 0.0002, 0.0005, 0.001, 0.002), "qs": (0.0, 0.001, 0.003, 0.01, 0.03), "rho": (0.6, 0.7, 0.8, 0.9, 1.0),
        "ph": (0.0, 0.0005, 0.002, 0.006), "r": (3.0, 8.0, 20.0, 60.0), "base": (0.0005, 0.001, 0.002, 0.005, 0.01, 0.02)}
RIDGE = 20.0


# ---------- krok 1: nastavení filtru ----------
def kf_loss(games, stat, kf, seasons_=TUNE):
    m, tot, n = Ratings(stat, kf), 0.0, 0
    r = 1e4 if stat == "g" else 20.0
    for day in by_day(games):
        for g in day:
            y = g["y"].get(stat)
            if y is not None and g["season"] in seasons_:
                for yy, mu in zip(y, m.predict(g)):
                    tot -= yy * math.log(mu / (r + mu)) + r * math.log(r / (r + mu))
                    n += 1
        for g in day:
            m.update(g)
    return tot / n


def tune(args):
    """Postupné hledání po jednom parametru, dokud se chyba zmenšuje."""
    games, stat = args
    best = dict(KF)
    loss = kf_loss(games, stat, best)
    for _ in range(3):
        start = loss
        for k, vals in GRID.items():
            for v in vals:
                if v != best[k]:
                    x = kf_loss(games, stat, {**best, k: v})
                    if x < loss:
                        loss, best = x, {**best, k: v}
        if start - loss < 1e-6:
            break
    return stat, best, loss


# ---------- krok 2: spojení statistik ----------
def save(path, data, **kw):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, **kw)


def save_state(games, kf, last):
    """Síla týmů a přísnost rozhodčích po sezóně last pro ostrý provoz (bot/cisla.py)."""
    e = Engine(kf)
    for day in by_day([g for g in games if g["season"] <= last]):
        for g in day:
            e.update(g)
    save(STATE_PATH, e.dump(last), separators=(",", ":"))


def matrix(games, kf):
    """Vstupy každého zápasu PŘED výkopem: X[zápas, strana, vstup]."""
    e, X = Engine(kf), []
    for day in by_day(games):
        for g in day:
            fh, fa, _ = e.features(g)
            X.append((fh, fa))
        for g in day:
            e.update(g)
    return np.array(X)


# ---------- hráči ----------
def player_inputs(games):
    """Vstupy sestav všech zápasů: ({klíč zápasu: vstupy}, stav pro ostrý provoz). Do 2025/26 z transfermarkt, letošek z PitchAPI."""
    from .hraci_uceni import projdi
    out, stav = projdi(games)
    now = [g for g in games if g["season"] == games[-1]["season"]]
    data = hraci.stahni()
    h, days, _ = hraci.letos(now, data, stav)
    teams, ids = hraci.teams_by_days(now, data["zapasy"], data["tymy"]), hraci.match_players(data, stav["hraci"])
    xi = {(teams[a], day): [ids.get(r[0], r[0]) for r in rows if r[5]] for day, th, ta, rh, ra in data["zapasy"] for a, rows in ((th, rh), (ta, ra)) if a in teams}
    for day in sorted(set(days) | {g["day"] for g in now}):
        for g in now:
            if g["day"] == day and g["div"] in LEAGUES:
                pair = tuple(xi.get(((g["div"], g[s]), day)) for s in "ha")
                f = h.features(g, pair) if all(pair) else None
                if f:
                    out[(g["div"], day, g["h"], g["a"])] = f
        for team, rows, div in days.get(day, []):
            h.update(day, team, rows, div)
    return out, stav


def with_players(games, X, inputs, scale):
    """Připojí vstupy sestav; kde chybí (druhé ligy), jsou nuly. known = zápasy, kde sestavy známe."""
    zero = ([0.0] * (2 * len(scale)),) * 2
    f = [inputs.get((g["div"], g["day"], g["h"], g["a"])) for g in games]
    return np.concatenate([X, np.array([vector(x, scale) if x else zero for x in f])], 2), np.array([x is not None for x in f])


def compare(games, X, XP, known, params):
    """Model se sestavou proti modelu bez ní na testu: {(stat, kdo): (n, rozdíl %, od, do)}"""
    test, out, both = np.array([g["season"] > LEARN[-1] for g in games]) & known, {}, {}
    for s in STATS:
        y = ys(games, s)
        ix = np.nonzero(test & ~np.isnan(y[:, 0]))[0]
        gm, P = [games[i] for i in ix], params["hraci"]
        a, b, days = mus(gm, XP[ix], P, s), mus(gm, X[ix], params, s), np.array([g["day"] for g in gm])
        for who, fn in (("tym", lambda m, v: [(m[0], v[0]), (m[1], v[1])]), ("celkem", lambda m, v: [(m.sum(), v.sum())])):
            r = [params["r"][s][who == "celkem"], P["r"][s][who == "celkem"]]
            base = np.array([np.mean([rps(nb_table(m, r[0]), v) for m, v in fn(b[k], y[i])]) for k, i in enumerate(ix)])
            new = np.array([np.mean([rps(nb_table(m, r[1]), v) for m, v in fn(a[k], y[i])]) for k, i in enumerate(ix)])
            d = 100 * (new - base) / base.mean()
            out[(s, who)] = (len(d), float(d.mean()), *boot(d, days))
            for i, x in zip(ix, d):
                both.setdefault((who, i), []).append(x)
    for who in ("tym", "celkem"):
        k = [(i, np.mean(v)) for (w, i), v in both.items() if w == who and len(v) == len(STATS)]
        out[("vše", who)] = (len(k), float(np.mean([v for _, v in k])), *boot(np.array([v for _, v in k]), np.array([games[i]["day"] for i, _ in k])))
    return out


def compare_report(c):
    cz = lambda x: f"{x:+.2f}".replace(".", ",")
    L = ["", "## Co přidají sestavy (test od léta 2025, chyba proti modelu bez hráčů)", "",
         "| Statistika | Zápasů | Tým | Celkem |", "|---|---|---|---|"]
    for s in ("vše",) + STATS:
        t = [f"{cz(c[(s, w)][1])} % ({cz(c[(s, w)][2])} až {cz(c[(s, w)][3])})" for w in ("tym", "celkem")]
        L.append(f"| {NAMES.get(s, '**Vše dohromady**')} | {c[(s, 'tym')][0]} | {t[0]} | {t[1]} |")
    return "\n".join(L) + "\n"


# ---------- krok 3: stromy ----------
def with_league(games, X):
    """Vstupy stromů = vstupy regrese + číslo ligy."""
    div = np.array([DIVS.index(g["div"]) for g in games], dtype=float)
    return np.concatenate([X, np.repeat(div[:, None, None], 2, 1)], 2)


def export(node):
    """Strom z LightGBM → [vstup, hranice, vlevo, vpravo, listy] pro model.tree_sum."""
    out = [[], [], [], [], []]

    def walk(n):
        if "split_index" not in n:
            out[4].append(float(f"{n['leaf_value']:.5g}"))
            return ~(len(out[4]) - 1)
        k = len(out[0])
        for col, v in zip(out[:4], (n["split_feature"], float(f"{n['threshold']:.7g}"), 0, 0)):
            col.append(v)
        out[2][k] = walk(n["left_child"])
        out[3][k] = walk(n["right_child"])
        return k
    walk(node)
    return out


def fit_trees(A, y, mu):
    """Stromy opravují čekaná čísla z regrese. Nastavení vybráno na sezónách 2223–2425 (učení vždy jen na dřívějších)."""
    import lightgbm as lgb
    par = {"objective": "poisson", "learning_rate": 0.03, "num_leaves": 8, "min_data_in_leaf": 500, "feature_fraction": 0.5, "bagging_fraction": 0.7,
           "bagging_freq": 1, "lambda_l2": 50, "verbose": -1, "num_threads": 1, "seed": 1, "deterministic": True}
    m = lgb.train(par, lgb.Dataset(A, y, init_score=np.log(mu)), 300)
    return [export(t["tree_structure"]) for t in m.dump_model()["tree_info"]]


def trees_sum(trees, A):
    """model.tree_sum pro celou tabulku najednou."""
    tot, rows = np.zeros(len(A)), np.arange(len(A))
    for feat, thr, left, right, leaf in trees:
        f, t, lo, hi = np.array(feat), np.array(thr), np.array(left), np.array(right)
        n = np.zeros(len(A), dtype=int) if feat else np.full(len(A), -1)
        while (n >= 0).any():
            i = rows[n >= 0]
            k = n[i]
            n[i] = np.where(A[i, f[k]] <= t[k], lo[k], hi[k])
        tot += np.array(leaf)[~n]
    return tot


def ys(games, stat):
    return np.array([g["y"].get(stat, (np.nan, np.nan)) for g in games], dtype=float)


def base_off(stat):
    return np.log(np.array(START[stat]))


def fit_glm(X, y, off, r):
    """Regrese s negativně binomickým rozptylem, stažená ke kroku 1 (váha 1 u vlastní statistiky)."""
    prior = X["prior"]
    A = X["X"]
    w = prior.copy()
    pen = np.full(A.shape[1], RIDGE)
    pen[:2] = 1.0
    for _ in range(12):
        mu = np.exp(np.clip(A @ w + off, -4, 5))
        W = mu / (1 + mu / r)
        grad = A.T @ ((y - mu) / (1 + mu / r)) - pen * (w - prior)
        step = np.linalg.solve((A * W[:, None]).T @ A + np.diag(pen), grad)
        w += step
        if np.abs(step).max() < 1e-7:
            break
    return w


def nb_loglik(y, mu, r):
    y = y.astype(int)
    lg = np.array([math.lgamma(k + r) - math.lgamma(r) - math.lgamma(k + 1) for k in range(y.max() + 1)])
    return (lg[y] + r * np.log(r / (r + mu)) + y * np.log(mu / (r + mu))).sum()


def fit_r(y, mu):
    grid = [1.5 * 1.18 ** i for i in range(45)]
    return round(max(grid, key=lambda r: nb_loglik(y, mu, r)), 2)


def fit_rho(gm, mus):
    best = None
    for rho in np.arange(-0.12, 0.121, 0.02):
        ll = 0.0
        for g, (mh, ma) in zip(gm, mus):
            y = g["y"]["g"]
            t = {(0, 0): 1 - mh * ma * rho, (0, 1): 1 + mh * rho, (1, 0): 1 + ma * rho, (1, 1): 1 - rho}.get(y, 1.0)
            ll += math.log(max(1e-6, t))
        if best is None or ll > best[0]:
            best = (ll, round(float(rho), 2))
    return best[1]


def learn_stat(args):
    """Váhy, stromy a rozptyl jedné statistiky. Vrací i čekaná čísla učených zápasů (na opravu nízkých výsledků)."""
    s, A, T, y = args
    A, T, yy, off = A.reshape(-1, A.shape[2]), T.reshape(-1, T.shape[2]), y.reshape(-1), np.tile(base_off(s), len(y))
    prior = np.zeros(A.shape[1])
    prior[FEATURES.index(f"{s}_pro")] = 1.0
    r = 20.0
    for _ in range(2):
        w = fit_glm({"X": A, "prior": prior}, yy, off, r)
        mu = np.exp(A @ w + off)
        r = fit_r(yy, mu)
    w = np.round(w, 5)
    mu = np.exp(A @ w + off)
    trees = fit_trees(T, yy, mu)
    m2 = (mu * np.exp(trees_sum(trees, T))).reshape(-1, 2)
    # rozptyl týmů z regrese: stromy učeným zápasům sedí o chlup líp než novým
    return s, [float(x) for x in w], trees, [r, fit_r(y.sum(1), m2.sum(1))], m2


def learn(games, X, kf, seasons_=LEARN):
    mask = np.array([g["season"] in seasons_ for g in games])
    p = {"kf": kf, "w": {}, "r": {}, "features": FEATURES, "learn": list(seasons_), "learn_games": int(mask.sum()), "stromy": {}}
    T, jobs, oks = with_league(games, X), [], {}
    for s in STATS:
        y = ys(games, s)
        ok = oks[s] = mask & ~np.isnan(y[:, 0])
        jobs.append((s, X[ok], T[ok], y[ok]))
    with ProcessPoolExecutor() as ex:
        for s, w, trees, r, m2 in ex.map(learn_stat, jobs):
            p["w"][s], p["stromy"][s], p["r"][s] = w, trees, r
            if s == "g":
                p["rho"] = fit_rho([g for g, o in zip(games, oks[s]) if o], m2)
    return p


def mus(games, X, params, stat):
    A = with_league(games, X)
    return np.exp(X @ np.array(params["w"][stat]) + base_off(stat) + trees_sum(params["stromy"][stat], A.reshape(-1, A.shape[2])).reshape(-1, 2))


# ---------- dnešní výpočet a průměr ligy ----------
def nb_table(mu, r):
    """P(X > k) pro k = 0..MAX_K-1"""
    return 1 - np.cumsum(nb_pmf(mu, r))


def today_table(sets):
    """bot/trhy.py: půl negativně binomické r = 8, půl skutečné zásahy; sets = 4 seznamy hodnot (vše/doma, vše/venku)."""
    lam = sum(sum(s) / len(s) for s in sets) / 4
    v = np.concatenate(sets)
    emp = 1 - np.cumsum(np.bincount(v.astype(int), minlength=MAX_K)[:MAX_K]) / len(v)
    return lam, 0.5 * nb_table(lam, 8) + 0.5 * emp


def baselines(games, test):
    """„dnes“ a „liga“ pro testované zápasy: {i: {stat: {strana: (čekané, tabulka)}}}"""
    hist, league, out = {}, {}, {}
    i = 0
    for day in by_day(games):
        for g in day:
            if test[i]:
                H, A = hist.get((g["season"], g["div"], g["h"]), []), hist.get((g["season"], g["div"], g["a"]), [])
                Hh, Aa = [x for x in H if x[0]], [x for x in A if not x[0]]
                if min(len(Hh), len(Aa)) >= 3:
                    res = {"1": np.mean([x[1]["g"][0] > x[1]["g"][1] for x in H + Hh] + [x[1]["g"][0] < x[1]["g"][1] for x in A + Aa]),
                           "2": np.mean([x[1]["g"][0] < x[1]["g"][1] for x in H + Hh] + [x[1]["g"][0] > x[1]["g"][1] for x in A + Aa])}
                    o = {"res": res}
                    for s in STATS:
                        if s not in g["y"] or any(s not in x[1] for x in H + A):
                            continue
                        f = lambda rows, fn: np.array([fn(x[1][s]) for x in rows])
                        own, opp, tot = (lambda v: v[0]), (lambda v: v[1]), (lambda v: v[0] + v[1])
                        lg = league[(g["div"], s)][-400:]
                        lh, la = np.mean([v[0] for v in lg]), np.mean([v[1] for v in lg])
                        o[s] = {"h": today_table([f(H, own), f(Hh, own), f(A, opp), f(Aa, opp)]),
                                "a": today_table([f(H, opp), f(Hh, opp), f(A, own), f(Aa, own)]),
                                "t": today_table([f(H, tot), f(Hh, tot), f(A, tot), f(Aa, tot)]), "liga": (lh, la)}
                    out[i] = o
            i += 1
        for g in day:
            for s, v in g["y"].items():
                league.setdefault((g["div"], s), []).append(v)
            hist.setdefault((g["season"], g["div"], g["h"]), []).append((True, g["y"]))
            hist.setdefault((g["season"], g["div"], g["a"]), []).append((False, {k: (v[1], v[0]) for k, v in g["y"].items()}))
    return out


BUCKETS = (0.5, 0.6, 0.7, 0.8, 0.85, 0.9)


def learn_today(games):
    """Oprava procent jako trhy.calibrate: koš → skutečnost − čekáno, zvlášť nad/pod, max ±6 b., aspoň 300 sázek."""
    acc = {}
    for i, o in baselines(games, [g["season"] == LEARN[-1] and g["div"] in LEAGUES for g in games]).items():
        for s in STATS:
            if s not in o:
                continue
            y = games[i]["y"][s]
            for side, yy in (("h", y[0]), ("a", y[1]), ("t", sum(y))):
                p = o[s][side][1]
                hit = yy > np.arange(MAX_K)
                for name, pp, hh in (("nad", p, hit), ("pod", 1 - p, ~hit)):
                    b = np.searchsorted(BUCKETS, pp, "right") - 1
                    for k in np.nonzero((pp >= 0.5) & (pp < 0.97))[0]:
                        e = acc.setdefault((s, name, int(b[k])), [0, 0.0])
                        e[0] += 1
                        e[1] += hh[k] - pp[k]
    return {k: max(-0.06, min(0.06, d / n)) for k, (n, d) in acc.items() if n >= 300}


def fix_today(table, s, fix):
    """Opravená tabulka P(X > k); extrémy nad 97 % se nechávají být."""
    out = table.copy()
    for k, p in enumerate(table):
        q, name = (p, "nad") if p >= 0.5 else (1 - p, "pod")
        if q < 0.97:
            q = min(0.99, q + fix.get((s, name, int(np.searchsorted(BUCKETS, q, "right")) - 1), 0.0))
            out[k] = q if name == "nad" else 1 - q
    return out


# ---------- měření ----------
def rps(table, y):
    return float(((table - (y > np.arange(MAX_K))) ** 2).sum())


def boot(diff, days, n=2000, seed=1):
    """95% interval průměrného rozdílu, losují se celé hrací dny."""
    u, inv = np.unique(days, return_inverse=True)
    s, c = np.bincount(inv, diff), np.bincount(inv).astype(float)
    k = np.random.default_rng(seed).integers(0, len(u), (n, len(u)))
    m = s[k].sum(1) / c[k].sum(1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def evaluate(games, X, params):
    test = np.array([g["season"] > LEARN[-1] and g["div"] in LEAGUES for g in games])
    base, fix = baselines(games, test), learn_today(games)
    out, calib = {}, {"model": [], "dnes": []}
    for s in STATS:
        mu = mus(games, X, params, s)
        r, rt = params["r"][s]
        for who in ("tym", "celkem"):
            rec = {"dnes": [], "liga": [], "model": []}
            err = {"dnes": [], "liga": [], "model": []}
            days = []
            for i, o in base.items():
                if s not in o:
                    continue
                y, m, lg = games[i]["y"][s], mu[i], o[s]["liga"]
                parts = ((y[0], m[0], lg[0], "h"), (y[1], m[1], lg[1], "a")) if who == "tym" else ((sum(y), m.sum(), sum(lg), "t"),)
                for yy, mm, ll, side in parts:
                    lam, tab = o[s][side]
                    tab = fix_today(tab, s, fix)
                    rr = r if who == "tym" else rt
                    new = nb_table(mm, rr)
                    for name, tb, c in (("dnes", tab, lam), ("liga", nb_table(ll, rr), ll), ("model", new, mm)):
                        rec[name].append(rps(tb, yy))
                        err[name].append(abs(c - yy))
                    days.append(games[i]["day"])
                    hit = yy > np.arange(MAX_K)
                    for name, tb in (("dnes", tab), ("model", new)):
                        both = np.concatenate([tb, 1 - tb])
                        h2 = np.concatenate([hit, ~hit])
                        sel = (both >= 0.6) & (both < 0.97)
                        calib[name].append((s, both[sel], h2[sel]))
            a = {k: np.array(v) for k, v in rec.items()}
            d = a["model"] - a["dnes"]
            lo, hi = boot(d, np.array(days))
            out[f"{s}_{who}"] = {"n": len(d), **{f"rps_{k}": round(float(v.mean()), 4) for k, v in a.items()},
                                 **{f"mae_{k}": round(float(np.mean(v)), 3) for k, v in err.items()},
                                 "rozdil": [round(lo, 4), round(hi, 4)], "lepsi": hi < 0}
    return out, calib, market(games, X, params, base)


def market(games, X, params, base):
    """Výsledek a góly 2,5 proti kurzům trhu (log loss)."""
    mu, rt = mus(games, X, params, "g"), params["r"]["g"][1]
    R = {"1X2": [], "góly 2,5": []}
    days = {"1X2": [], "góly 2,5": []}
    ll = lambda p: -math.log(max(1e-3, p))
    for i, o in base.items():
        g, (mh, ma) = games[i], mu[i]
        yh, ya = g["y"]["g"]
        res = results(mh, ma, params["rho"])
        k = 0 if yh > ya else 1 if yh == ya else 2
        if g["p1x2"]:
            now = [o["res"]["1"], max(0.02, 1 - o["res"]["1"] - o["res"]["2"]), o["res"]["2"]]
            R["1X2"].append((ll([res["1"], res["x"], res["2"]][k]), ll(now[k] / sum(now)), ll(g["p1x2"][k])))
            days["1X2"].append(g["day"])
        if g["pou"]:
            ov = yh + ya > 2.5
            ps = (float(nb_table(mh + ma, rt)[2]), float(o["g"]["t"][1][2]), g["pou"])
            R["góly 2,5"].append(tuple(ll(p if ov else 1 - p) for p in ps))
            days["góly 2,5"].append(g["day"])
    out = {}
    for k, v in R.items():
        v, d = np.array(v), np.array(days[k])
        out[k] = {"n": len(v), "model": round(v[:, 0].mean(), 4), "dnes": round(v[:, 1].mean(), 4), "kurzy": round(v[:, 2].mean(), 4),
                  "proti_dnes": [round(x, 4) for x in boot(v[:, 0] - v[:, 1], d)],
                  "proti_kurzum": [round(x, 4) for x in boot(v[:, 0] - v[:, 2], d)]}
    return out


def calib_table(calib):
    out = {}
    for name, rows in calib.items():
        for s in STATS:
            p, h = (np.concatenate([r[k] for r in rows if r[0] == s]) for k in (1, 2))
            for lo, hi in ((0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 0.97)):
                m = (p >= lo) & (p < hi)
                if m.sum():
                    out.setdefault(s, {}).setdefault(f"{lo * 100:.0f}–{hi * 100:.0f} %", {})[name] = (int(m.sum()), round(float(p[m].mean()) * 100, 1), round(float(h[m].mean()) * 100, 1))
    return out


def report(ev, cal, mk, params, n_test):
    cz = lambda x: f"{x}".replace(".", ",")
    L = ["# Jak přesný je model na analýzu zápasů", "",
         f"Učení: {params['learn_games']} zápasů ze 17 lig (sezóny 2019/20 až 2024/25). Test: {n_test} zápasů od léta 2025, které model neviděl.",
         "RPS = chyba šancí přes všechny hranice, ⌀ odchylka = o kolik se čekané číslo liší od skutečného. Menší je lepší.", "",
         "| Statistika | RPS dnes | RPS nový | Zlepšení | 95% interval rozdílu | ⌀ odchylka dnes | nový | průměr ligy | Verdikt |", "|---|---|---|---|---|---|---|---|---|"]
    for s in STATS:
        for w in ("tym", "celkem"):
            e = ev[f"{s}_{w}"]
            L.append(f"| {NAMES[s]}, {'tým' if w == 'tym' else 'celkem'} | {cz(e['rps_dnes'])} | {cz(e['rps_model'])} | "
                     f"{cz(round((1 - e['rps_model'] / e['rps_dnes']) * 100, 1))} % | {cz(e['rozdil'][0])} až {cz(e['rozdil'][1])} | "
                     f"{cz(e['mae_dnes'])} | {cz(e['mae_model'])} | {cz(e['mae_liga'])} | {'lepší' if e['lepsi'] else 'neprokázáno'} |")
    L += ["", "## Proti kurzům (log loss, menší je lepší)", "", "| Co | Zápasů | Nový | Dnes | Kurzy trhu | Nový − dnes | Nový − kurzy |", "|---|---|---|---|---|---|---|"]
    for k, v in mk.items():
        L.append(f"| {k} | {v['n']} | {cz(v['model'])} | {cz(v['dnes'])} | {cz(v['kurzy'])} | {cz(v['proti_dnes'][0])} až {cz(v['proti_dnes'][1])} | {cz(v['proti_kurzum'][0])} až {cz(v['proti_kurzum'][1])} |")
    L += ["", "## Sedí procenta? (čekáno → vyšlo)", "", "| Statistika | Koš | Nový | Dnes |", "|---|---|---|---|"]
    for s in STATS:
        for b, d in cal[s].items():
            t = lambda x: f"{cz(x[1])} → {cz(x[2])}" if x else "–"
            L.append(f"| {NAMES[s]} | {b} | {t(d.get('model'))} | {t(d.get('dnes'))} |")
    return "\n".join(L) + "\n"


def main(do_learn, do_tune=False):
    games = load()
    cur = games[-1]["season"]
    add_referees([g for g in games if g["season"] < cur], referees_old())
    add_referees([g for g in games if g["season"] == cur], referees_now())
    print(f"{len(games)} zápasů, s rozhodčím {sum(1 for g in games if g['ref'])}")
    params = load_params()
    kf = params["kf"]
    if do_tune:
        old = [g for g in games if g["season"] <= TUNE[-1]]
        with ProcessPoolExecutor() as ex:
            for s, best, loss in ex.map(tune, [(old, s) for s in STATS]):
                print(f"  {s}: {best} {loss:.5f}")
                kf[s] = best
    X = matrix(games, kf)
    inputs, stav = player_inputs(games)
    if do_learn:
        params = learn(games, X, kf)
        rows = [x for k, f in inputs.items() if k[1] < "2025-07-01" for x in f]
        scale = [round(float(x), 5) for x in np.sqrt(np.mean(np.square(rows), 0))]
        XP, known = with_players(games, X, inputs, scale)
        params["hraci"] = {**{k: v for k, v in learn(games, XP, kf).items() if k in ("w", "r", "rho", "stromy")}, "scale": scale}
        save_state(games, kf, max(g["season"] for g in games if g["season"] < cur))
        save(TREES_PATH, params["stromy"], separators=(",", ":"))
        save(PLAYER_TREES_PATH, params["hraci"]["stromy"], separators=(",", ":"))
        bare = {k: v for k, v in params.items() if k != "stromy"}
        save(PARAMS_PATH, {**bare, "hraci": {k: v for k, v in params["hraci"].items() if k != "stromy"}}, indent=1)
        with gzip.GzipFile(hraci.PATH, "wb", mtime=0) as f:
            f.write(json.dumps(stav, ensure_ascii=False, separators=(",", ":")).encode())
    ev, cal, mk = evaluate(games, X, params)
    XP, known = with_players(games, X, inputs, params["hraci"]["scale"])
    md = report(ev, calib_table(cal), mk, params, max(e["n"] for k, e in ev.items() if k.endswith("celkem")))
    md += compare_report(compare(games, X, XP, known, params))
    os.makedirs("site", exist_ok=True)
    with open("site/backtest_model.md", "w", encoding="utf-8") as f:
        f.write(md)
    with open("site/backtest_model.json", "w", encoding="utf-8") as f:
        json.dump({"test": ev, "kurzy": mk}, f, ensure_ascii=False, indent=1)
    print(md)


if __name__ == "__main__":
    main("learn" in sys.argv[1:], "ladit" in sys.argv[1:])
