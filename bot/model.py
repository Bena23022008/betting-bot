"""Model na analýzu zápasů: kolik gólů, střel, rohů, faulů a žlutých čeká každý tým. Kurzy nepoužívá.

1) Síla týmů: každý tým má pro každou statistiku „kolik jich dělá“ a „kolik jich dovolí soupeři“.
   Po každém zápase se obojí posune podle toho, o kolik se skutečnost lišila od předpovědi
   (rozšířený Kalmanův filtr na logaritmu průměru). Čím víc toho o týmu víme, tím menší posun.
   Mezi sezónami se síla přenáší, nováček začíná na síle dřívějších nováčků.
2) Spojení: čekané číslo každé statistiky se zpřesní i podle ostatních (rohy podle střel, karty podle
   faulů a převahy…). Váhy jsou v model_params.json, učí je bot/backtest_model.py na starých sezónách.
3) Rozdělení: negativně binomické, takže z čekaného čísla jde spočítat šance na každou hranici.
Jen standardní knihovna.
"""
import json
import math
import os
import unicodedata

STATS = ("g", "s", "sot", "off", "c", "f", "y")
NAMES = {"g": "góly", "s": "střely", "sot": "střely na branku", "off": "střely mimo branku (i zblokované)",
         "c": "rohy", "f": "fauly", "y": "žluté"}
COLS = {"g": ("FTHG", "FTAG"), "s": ("HS", "AS"), "sot": ("HST", "AST"), "c": ("HC", "AC"),
        "f": ("HF", "AF"), "y": ("HY", "AY")}
PARAMS_PATH = os.path.join(os.path.dirname(__file__), "model_params.json")
# p0 = nejistota nového týmu, q = kolik se síla mění každý zápas, qs = nejistota navíc po létě,
# rho = kolik ze síly zůstane do další sezóny, ph = nejistota domácí výhody týmu, r = rozptyl, base = rychlost průměru ligy
KF = {"p0": 0.05, "q": 0.0005, "qs": 0.01, "rho": 0.8, "ph": 0.002, "r": 20.0, "base": 0.01}
START = {"g": (1.5, 1.2), "s": (13.5, 11.0), "sot": (4.7, 3.9), "off": (8.8, 7.1), "c": (5.4, 4.5),
         "f": (12.0, 12.4), "y": (1.9, 2.2)}
MAX_K = 60
REF_PATH = os.path.join(os.path.dirname(__file__), "model_rozhodci.json")


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def game(row, div, season, dt):
    """Řádek football-data.co.uk → zápas pro model (y = {stat: (domácí, hosté)})."""
    y = {}
    for k, (h, a) in COLS.items():
        v = (num(row.get(h)), num(row.get(a)))
        if None not in v:
            y[k] = v
    if "s" in y and "sot" in y:
        off = (y["s"][0] - y["sot"][0], y["s"][1] - y["sot"][1])
        if min(off) >= 0:
            y["off"] = off
    return {"div": div, "season": season, "dt": dt, "h": row["HomeTeam"], "a": row["AwayTeam"],
            "ref": (row.get("Referee") or "").strip(), "y": y}


class Team:
    __slots__ = ("season", "att", "dfn", "home", "pa", "pd", "ph", "n", "new")


class Ratings:
    """Síla týmů v jedné statistice. predict() nikdy nevidí výsledek, update() se volá až po zápase."""

    def __init__(self, stat, kf=None):
        self.stat, self.k = stat, {**KF, **(kf or {})}
        self.teams, self.base = {}, {}
        self.newcomers = [0.0, 0.0, 0]  # součet att, dfn a počet dřívějších nováčků na konci jejich sezóny

    def _base(self, div):
        if div not in self.base:
            self.base[div] = [math.log(x) for x in START[self.stat]] + [0]
        return self.base[div]

    def _team(self, div, name, season):
        """Stav týmu pro danou sezónu (nová sezóna = přenos síly, chybějící minulá sezóna = nováček)."""
        t, k = self.teams.get((div, name)), self.k
        if t and t.season == season:
            return t
        if t and t.new and t.n >= 10:
            self.newcomers[0] += t.att
            self.newcomers[1] += t.dfn
            self.newcomers[2] += 1
            t.new = False
        n = Team()
        n.season, n.n = season, 0
        if t and int(season[:2]) - int(t.season[:2]) == 1:
            n.att, n.dfn, n.home, n.new = t.att * k["rho"], t.dfn * k["rho"], t.home * k["rho"], False
            n.pa, n.pd = min(k["p0"], t.pa + k["qs"]), min(k["p0"], t.pd + k["qs"])
            n.ph = min(k["ph"], t.ph + k["ph"] / 5)
        else:
            c = self.newcomers[2]
            w = c / (c + 5.0)
            first = self._base(div)[2] < 60  # úplně první sezóna ligy: nikdo není nováček
            n.att = 0.0 if first or not c else w * self.newcomers[0] / c
            n.dfn = 0.0 if first or not c else w * self.newcomers[1] / c
            n.home, n.pa, n.pd, n.ph, n.new = 0.0, k["p0"], k["p0"], k["ph"], not first
        self.teams[(div, name)] = n
        return n

    def _state(self, g):
        b = self._base(g["div"])
        return b, self._team(g["div"], g["h"], g["season"]), self._team(g["div"], g["a"], g["season"])

    def predict(self, g):
        b, h, a = self._state(g)
        return (math.exp(b[0] + h.att + a.dfn + h.home), math.exp(b[1] + a.att + h.dfn - h.home))

    def games(self, g):
        _, h, a = self._state(g)
        return h.n, a.n

    def update(self, g):
        y = g["y"].get(self.stat)
        if y is None:
            return
        mu, k = self.predict(g), self.k
        b, h, a = self._state(g)
        for i, (at, df, s) in enumerate(((h, a, 1.0), (a, h, -1.0))):
            e = (y[i] - mu[i]) / mu[i]
            var = 1.0 / mu[i] + 1.0 / k["r"] + at.pa + df.pd + h.ph
            e = max(-3 * math.sqrt(var), min(3 * math.sqrt(var), e))
            at.att += at.pa / var * e
            df.dfn += df.pd / var * e
            h.home += s * h.ph / var * e
            at.pa += k["q"] - at.pa ** 2 / var
            df.pd += k["q"] - df.pd ** 2 / var
            h.ph -= h.ph ** 2 / var
            b[i] += max(k["base"], 0.5 / (b[2] + 5)) * e
        b[2] += 1
        h.n += 1
        a.n += 1


REF = {"y": (30.0, 0.97), "f": (60.0, 0.97)}  # stažení k průměru, zapomínání za zápas


REF_ALIAS = {"d bengoetxea": "r burgos", "i escuderos": "i mera"}  # španělští rozhodčí s vynechaným příjmením


def ref_key(name):
    """„Michael Oliver“ i „M Oliver“ → „m oliver“ (zdroje píšou jména různě)."""
    t = "".join(c for c in unicodedata.normalize("NFKD", name or "") if not unicodedata.combining(c)).lower().replace(".", " ").split()
    k = f"{t[0][0]} {t[-1]}" if t else ""
    return REF_ALIAS.get(k, k)


class Referees:
    """Jak přísný je rozhodčí proti předpovědi (když ho známe), stažené k průměru."""

    def __init__(self, stat, prior, decay):
        self.stat, self.prior, self.decay, self.d = stat, prior, decay, {}

    def get(self, g):
        a, b = self.d.get((g["div"], ref_key(g["ref"])), (0.0, 0.0)) if g["ref"] else (0.0, 0.0)
        return math.log((a + self.prior) / (b + self.prior))

    def update(self, g, mu):
        y = g["y"].get(self.stat)
        if y is None or not g["ref"]:
            return
        k = (g["div"], ref_key(g["ref"]))
        a, b = self.d.get(k, (0.0, 0.0))
        self.d[k] = (a * self.decay + sum(y), b * self.decay + sum(mu))


FEATURES = ["1", "doma"] + [f"{s}_pro" for s in STATS] + [f"{s}_proti" for s in STATS] + ["rozhodci_y", "rozhodci_f", "zacatek"]


class Engine:
    """Projde zápasy po datu a drží stav všech statistik."""

    def __init__(self, kf=None, ref=None, ref_state=None):
        kf, ref = kf or {}, {**REF, **(ref or {})}
        self.r = {s: Ratings(s, kf.get(s)) for s in STATS}
        self.ref = {s: Referees(s, *ref[s]) for s in ("y", "f")}
        # hotová přísnost rozhodčích ze starých sezón (load_ref_state), aby se nemusela stahovat jejich databáze
        self.ref_until = ref_state["do_sezony"] if ref_state else ""
        for s, divs in (ref_state or {}).get("stav", {}).items():
            self.ref[s].d = {(div, k): tuple(v) for div, d in divs.items() for k, v in d.items()}

    def features(self, g):
        """(vstupy pro domácí, vstupy pro hosty, čekaná čísla z kroku 1)"""
        mu = {s: self.r[s].predict(g) for s in STATS}
        lg = {s: [math.log(x) - math.log(START[s][i]) for i, x in enumerate(mu[s])] for s in STATS}
        ry, rf = self.ref["y"].get(g), self.ref["f"].get(g)
        early = 1.0 / (1 + min(self.r["g"].games(g)))
        out = [[1.0, 1.0 - i] + [lg[s][i] for s in STATS] + [lg[s][1 - i] for s in STATS] + [ry, rf, early] for i in (0, 1)]
        return out[0], out[1], mu

    def update(self, g):
        if g["season"] > self.ref_until:
            for s, ref in self.ref.items():
                ref.update(g, self.r[s].predict(g))
        for s in STATS:
            self.r[s].update(g)


def nb_pmf(mu, r, n=MAX_K):
    """Negativně binomické rozdělení P(X = 0..n-1); velké r = Poisson."""
    p = r / (r + mu)
    x = math.exp(r * math.log(p))
    out = [x]
    for i in range(1, n):
        x *= (i - 1 + r) / i * (1 - p)
        out.append(x)
    return out


def over(pmf, line):
    """Šance na víc než line (2,5 → 3 a víc)."""
    return max(0.0, 1.0 - sum(pmf[:int(line + 0.5)]))


def results(mh, ma, rho=0.0, n=12):
    """Výhra domácích / remíza / výhra hostů / oba dají gól z čekaných gólů (Poisson + oprava nízkých výsledků)."""
    ph = [math.exp(-mh) * mh ** i / math.factorial(i) for i in range(n)]
    pa = [math.exp(-ma) * ma ** i / math.factorial(i) for i in range(n)]
    tau = {(0, 0): 1 - mh * ma * rho, (0, 1): 1 + mh * rho, (1, 0): 1 + ma * rho, (1, 1): 1 - rho}
    out = {"1": 0.0, "x": 0.0, "2": 0.0, "btts": 0.0}
    tot = 0.0
    for i in range(n):
        for j in range(n):
            p = ph[i] * pa[j] * max(0.0, tau.get((i, j), 1.0))
            tot += p
            out["1" if i > j else "x" if i == j else "2"] += p
            if i and j:
                out["btts"] += p
    return {k: v / tot for k, v in out.items()}


def load_params(path=PARAMS_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_ref_state(path=REF_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def combine(fh, fa, stat, params):
    """Krok 2: čekaná čísla (domácí, hosté) po spojení všech statistik."""
    w = params["w"][stat]
    return tuple(START[stat][i] * math.exp(sum(a * b for a, b in zip(w, f))) for i, f in enumerate((fh, fa)))


def predict(engine, g, params):
    """Předpověď zápasu: {stat: {"h", "a", "t": čekané číslo, "pmf": {"h", "a", "t"}}} + "vysledek"."""
    fh, fa, _ = engine.features(g)
    out = {}
    for s in STATS:
        mh, ma = combine(fh, fa, s, params)
        r, rt = params["r"][s]
        out[s] = {"h": mh, "a": ma, "t": mh + ma,
                  "pmf": {"h": nb_pmf(mh, r), "a": nb_pmf(ma, r), "t": nb_pmf(mh + ma, rt)}}
    out["vysledek"] = results(out["g"]["h"], out["g"]["a"], params.get("rho", 0.0))
    return out
