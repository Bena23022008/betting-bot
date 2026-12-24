"""Tenis (ATP + WTA dvouhry): odhad šancí na zápas, sety a gemy.

1) Elo hráčů (celkové + na daném povrchu), body v žebříčku a forma; váhy se učí z minulých sezón,
2) když je znám kurz, šance se spojí s kurzem bez marže (trh ví o zraněních),
3) z ní šance na sety a gemy (naučené na skutečných zápasech, zvlášť ATP na 3 a na 5 setů a WTA).
Ověřuje bot/backtest_tenis.py, výsledek ukládá do calib_tenis.json.
"""
import math
from collections import defaultdict

START = 1500.0
MIN_ELO_MATCHES = 20
SURFACES = ("Hard", "Clay", "Grass")


def logit(p):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def expit(x):
    return 1 / (1 + math.exp(-max(min(x, 35), -35)))


def novig(a, b):
    """Šance strany a z dvojice kurzů bez marže."""
    return (1 / a) / (1 / a + 1 / b)


# ---------- Elo ----------

class Ratings:
    def __init__(self):
        self.r = defaultdict(lambda: START)
        self.n = defaultdict(int)
        self.pts = {}                   # poslední známé body v žebříčku
        self.last = {}                  # poslední zápas
        self.form = defaultdict(list)   # o kolik hráč hrál nad očekávání (výhra 1/0 minus šance)

    def games(self, a, b):
        return min(self.n[a], self.n[b])

    def features(self, a, b, surface, day, pa=None, pb=None):
        """Rozdíly a minus b: Elo, Elo na povrchu, body v žebříčku, forma (posledních 10), návrat po pauze 60+ dní."""
        pa, pb = pa or self.pts.get(a, 0), pb or self.pts.get(b, 0)
        f = lambda p: sum(self.form[p][-10:]) / 10
        rust = lambda p: 1.0 if p in self.last and (day - self.last[p]).days > 60 else 0.0
        return [(self.r[a] - self.r[b]) / 200, (self.r[(a, surface)] - self.r[(b, surface)]) / 200,
                math.log((pa + 30) / (pb + 30)), f(a) - f(b), rust(a) - rust(b)]

    def update(self, m):
        w, l, s = m["w"], m["l"], m["surface"]
        if not sum(a + b for a, b in m["sets"]):
            return  # nenastoupil
        for i, (kw, kl) in enumerate(((w, l), ((w, s), (l, s)))):
            e = 1 / (1 + 10 ** ((self.r[kl] - self.r[kw]) / 400))
            dw, dl = (250 / (self.n[k] + 5) ** 0.4 * (1 - e) for k in (kw, kl))
            self.r[kw] += dw
            self.r[kl] -= dl
            self.n[kw] += 1
            self.n[kl] += 1
            if i == 0:
                self.form[w].append(1 - e)
                self.form[l].append(e - 1)
        for p, pts in ((w, m["w_pts"]), (l, m["l_pts"])):
            self.last[p] = m["date"]
            if pts:
                self.pts[p] = pts


# ---------- logistická regrese (Newton, bez knihoven) ----------

def _solve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def fit(rows, ridge=2.0, steps=12):
    """rows: [(vektor, počet, počet úspěchů)] -> (váhy, směrodatné chyby)."""
    k = len(rows[0][0])
    w = [0.0] * k
    for step in range(steps + 1):
        g = [-ridge * v if i else 0.0 for i, v in enumerate(w)]
        H = [[(ridge if i and i == j else 1e-6 if i == j else 0.0) for j in range(k)] for i in range(k)]
        for x, n, s in rows:
            p = expit(sum(a * b for a, b in zip(w, x)))
            q = n * p * (1 - p)
            for i in range(k):
                g[i] += (s - n * p) * x[i]
                for j in range(i + 1):
                    H[i][j] += q * x[i] * x[j]
        for i in range(k):
            for j in range(i):
                H[j][i] = H[i][j]
        if step == steps:
            break
        w = [a + b for a, b in zip(w, _solve(H, g))]
    se = [math.sqrt(_solve(H, [1.0 if j == i else 0.0 for j in range(k)])[i]) for i in range(k)]
    return w, se


def dot(w, x):
    return expit(sum(a * b for a, b in zip(w, x)))


# ---------- trhy na sety a gemy ----------

GAME_LINES = {3: [17.5, 18.5, 19.5, 20.5, 21.5, 22.5, 23.5, 24.5, 25.5, 26.5, 27.5, 28.5],
              5: [27.5, 29.5, 31.5, 33.5, 35.5, 37.5, 39.5, 41.5, 43.5, 45.5, 47.5]}
SIDE_LINES = {3: [5.5, 6.5, 7.5, 8.5, 9.5, 10.5, 11.5, 12.5], 5: [8.5, 10.5, 12.5, 14.5, 16.5, 17.5, 18.5]}
HCAP = {3: [1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5], 5: [2.5, 4.5, 6.5, 8.5, 10.5]}


def outcomes(sets, bo):
    """Co vyšlo; sets = [(gemy favorita, gemy outsidera)]. Klíč trhu -> True/False. Opačná strana = doplněk."""
    f, d = sum(a for a, _ in sets), sum(b for _, b in sets)
    fs, ds = sum(a > b for a, b in sets), sum(b > a for a, b in sets)
    o = {"fav_set": fs >= 1, "dog_set": ds >= 1, "set1_fav": sets[0][0] > sets[0][1],
         "tiebreak": any({a, b} == {6, 7} for a, b in sets)}
    if bo == 3:
        o["sety_nad_2.5"] = fs + ds > 2.5
    if bo == 5:
        o.update({"fav_2sety": fs >= 2, "dog_2sety": ds >= 2, "sety_nad_3.5": fs + ds > 3.5, "sety_nad_4.5": fs + ds > 4.5})
    for ln in GAME_LINES[bo]:
        o[f"gemy_nad_{ln}"] = f + d > ln
    for ln in SIDE_LINES[bo]:
        o[f"dog_gemy_nad_{ln}"] = d > ln
        o[f"fav_gemy_nad_{ln}"] = f > ln
    for ln in HCAP[bo]:
        o[f"fav_-{ln}"] = f - d > ln          # doplněk = outsider +ln
        o[f"dog_-{ln}"] = d - f > ln          # doplněk = favorit +ln
    return o


def market_x(p, surface):
    x = logit(p)
    return [1.0, x, x * x, 1.0 if surface == "Clay" else 0.0, 1.0 if surface == "Grass" else 0.0]


def group(tour, bo):
    return f"{tour}{bo}"


def cells(items):
    """Zápasy se skoro stejnou šancí a povrchem sečte: [(p, povrch, výsledky)] -> trh -> řádky pro fit."""
    agg = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for p, surface, out in items:
        c = (round(logit(p) * 12) / 12, surface)
        for k, v in out.items():
            a = agg[k][c]
            a[0] += 1
            a[1] += v
    return {k: [(market_x(expit(x), s), n, y) for (x, s), (n, y) in v.items()] for k, v in agg.items()}


def label(key, over, fav, dog):
    """Čitelný název sázky. over=False = opačná strana."""
    n = lambda s: s.replace(".", ",")
    fixed = {"win": (f"Vítěz zápasu: {fav}", f"Vítěz zápasu: {dog}"),
             "fav_set": (f"{fav} vyhraje aspoň 1 set", f"{dog} vyhraje bez ztráty setu"),
             "dog_set": (f"{dog} vyhraje aspoň 1 set", f"{fav} vyhraje bez ztráty setu"),
             "set1_fav": (f"1. set vyhraje {fav}", f"1. set vyhraje {dog}"),
             "tiebreak": ("V zápase bude tiebreak", "V zápase nebude tiebreak"),
             "fav_2sety": (f"{fav} vyhraje aspoň 2 sety", f"{fav} vyhraje méně než 2 sety"),
             "dog_2sety": (f"{dog} vyhraje aspoň 2 sety", f"{dog} vyhraje méně než 2 sety")}
    if key in fixed:
        return fixed[key][0 if over else 1]
    ln = key.rsplit("_", 1)[1]
    side = "Více" if over else "Méně"
    if key.startswith("gemy_nad"):
        return f"{side} než {n(ln)} gemů v zápase"
    if key.startswith("sety_nad"):
        return f"{side} než {n(ln)} setu v zápase"
    who, other = (fav, dog) if key.startswith("fav") else (dog, fav)
    if "_gemy_nad_" in key:
        return f"{who}: {side.lower()} než {n(ln)} gemů"
    return f"{who} {n(ln)} gemu" if over else f"{other} +{n(ln[1:])} gemu"


def win_prob(calib, R, a, b, tour, bo, surface, day):
    """Šance modelu, že a porazí b. None = o někom víme málo."""
    w = calib["win"].get(group(tour, bo))
    if not w or R.games(a, b) < MIN_ELO_MATCHES:
        return None
    return dot(w, R.features(a, b, surface, day))


def blend(p_model, p_market, w_market):
    """Spojí model s kurzy bez marže (v logitech)."""
    if p_model is None:
        return p_market
    return expit(w_market * logit(p_market) + (1 - w_market) * logit(p_model))


def markets(calib, p, tour, bo, surface):
    """Všechny sázky zápasu z pohledu favorita se šancí p: [(klíč, over, šance)]."""
    out = [("win", True, p), ("win", False, 1 - p)]
    for key, w in calib["markets"].get(group(tour, bo), {}).items():
        q = dot(w, market_x(p, surface))
        out += [(key, True, q), (key, False, 1 - q)]
    return out
