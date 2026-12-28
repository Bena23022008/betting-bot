"""Model na analýzu zápasů: kolik gólů, střel, rohů, faulů a žlutých čeká každý tým. Kurzy nepoužívá.

1) Síla týmů: každý tým má pro každou statistiku „kolik jich dělá“ a „kolik jich dovolí soupeři“.
   Po každém zápase se obojí posune podle toho, o kolik se skutečnost lišila od předpovědi
   (rozšířený Kalmanův filtr na logaritmu průměru). Čím víc toho o týmu víme, tím menší posun.
   Mezi sezónami se síla přenáší, i při postupu a sestupu (druhé ligy se počítají taky), úplný nováček začíná na
   síle dřívějších nováčků. Druhý, rychlejší filtr sleduje formu, další dva poločasové góly a červené karty.
2) Spojení: čekané číslo každé statistiky se zpřesní i podle ostatních (rohy podle střel, karty podle
   faulů a převahy…): nejdřív regresí (váhy v model_params.json), pak rozhodovacími stromy (model_stromy.json), které
   najdou i vztahy, co nejsou přímka. Obojí učí bot/backtest_model.py na starých sezónách.
3) Rozdělení: negativně binomické, takže z čekaného čísla jde spočítat šance na každou hranici.
Když známe hráče (bot/hraci.py), použije se druhá sada vah naučená i se silou sestavy.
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
        "f": ("HF", "AF"), "y": ("HY", "AY"), "ht": ("HTHG", "HTAG"), "red": ("HR", "AR")}
EXTRA = ("ht", "red")  # jen pomocné vstupy: góly do poločasu a červené karty
PARAMS_PATH = os.path.join(os.path.dirname(__file__), "model_params.json")
# p0 = nejistota nového týmu, q = kolik se síla mění každý zápas, qs = nejistota navíc po létě,
# rho = kolik ze síly zůstane do další sezóny, ph = nejistota domácí výhody týmu, r = rozptyl, base = rychlost průměru ligy
KF = {"p0": 0.05, "q": 0.0005, "qs": 0.01, "rho": 0.8, "ph": 0.002, "r": 20.0, "base": 0.01}
START = {"g": (1.5, 1.2), "s": (13.5, 11.0), "sot": (4.7, 3.9), "off": (8.8, 7.1), "c": (5.4, 4.5),
         "f": (12.0, 12.4), "y": (1.9, 2.2), "ht": (0.68, 0.53), "red": (0.1, 0.12)}
# ligy, ze kterých se model učí; předpovídá jen devět prvních (fduk.LEAGUES)
DIVS = ("B1", "D1", "D2", "E0", "E1", "E2", "F1", "F2", "G1", "I1", "I2", "N1", "P1", "SC0", "SP1", "SP2", "T1")
COUNTRY = {"E0": "E", "E1": "E", "E2": "E", "D1": "D", "D2": "D", "I1": "I", "I2": "I", "SP1": "SP", "SP2": "SP", "F1": "F", "F2": "F"}
MAX_K = 60
TREES_PATH = os.path.join(os.path.dirname(__file__), "model_stromy.json")
PLAYER_TREES_PATH = os.path.join(os.path.dirname(__file__), "model_stromy_hraci.json")
STATE_PATH = os.path.join(os.path.dirname(__file__), "model_stav.json")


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
    __slots__ = ("season", "att", "dfn", "home", "pa", "pd", "ph", "n", "div", "start")


class Ratings:
    """Síla týmů v jedné statistice. predict() nikdy nevidí výsledek, update() se volá až po zápase."""

    def __init__(self, stat, kf=None):
        self.stat, self.k = stat, {**KF, **(kf or {})}
        self.teams, self.base = {}, {}
        self.moves = {}  # "postup" | "sestup" | "nováček <liga>" → [součet změn att, dfn, počet]

    def _base(self, div):
        if div not in self.base:
            self.base[div] = [math.log(x) for x in START[self.stat]] + [0]
        return self.base[div]

    def _close(self, t):
        """Konec sezóny týmu, který v ní začínal v nové lize: poučení, s jakou silou takové týmy končí."""
        if t.start and t.n >= 10:
            c = self.moves.setdefault(t.start[0], [0.0, 0.0, 0])
            c[0] += t.att - t.start[1]
            c[1] += t.dfn - t.start[2]
            c[2] += 1

    def _move(self, kind):
        c = self.moves.get(kind, (0.0, 0.0, 0))
        return c[0] / (c[2] + 5.0), c[1] / (c[2] + 5.0)

    def _team(self, div, name, season):
        """Stav týmu pro danou sezónu: přenos síly z minulé (i při postupu a sestupu), jinak síla dřívějších nováčků."""
        key = (COUNTRY.get(div, div), name)
        t, k = self.teams.get(key), self.k
        if t and t.season == season and t.div == div:
            return t
        if t:
            self._close(t)
        n = Team()
        n.season, n.div, n.n, n.start = season, div, 0, None
        if t and int(season[:2]) - int(t.season[:2]) == 1:
            n.att, n.dfn, n.home = t.att * k["rho"], t.dfn * k["rho"], t.home * k["rho"]
            n.pa, n.pd = min(k["p0"], t.pa + k["qs"]), min(k["p0"], t.pd + k["qs"])
            n.ph = min(k["ph"], t.ph + k["ph"] / 5)
            if t.div != div:
                kind = "postup" if div[-1] < t.div[-1] else "sestup"
                n.start = (kind, n.att, n.dfn)
                da, dd = self._move(kind)
                n.att, n.dfn = n.att + da, n.dfn + dd
                n.pa = n.pd = max(n.pa, k["p0"] / 2)
        else:
            n.att, n.dfn = 0.0, 0.0
            if self._base(div)[2] >= 60:  # v úplně první sezóně ligy není nikdo nováček
                n.start = ("nováček " + div, 0.0, 0.0)
                n.att, n.dfn = self._move(n.start[0])
            n.home, n.pa, n.pd, n.ph = 0.0, k["p0"], k["p0"], k["ph"]
        self.teams[key] = n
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


FEATURES = (["1", "doma"] + [f"{s}_pro" for s in STATS] + [f"{s}_proti" for s in STATS] + ["rozhodci_y", "rozhodci_f", "zacatek"]
            + [f"{s}_{k}" for k in ("pro", "proti") for s in [f"forma_{x}" for x in STATS] + list(EXTRA)])


def fast(kf):
    """Nastavení druhého, rychlého odhadu síly (forma): stejný filtr, ale týmu dovolí měnit se 8× rychleji."""
    return {**kf, "q": max(kf["q"], 0.0002) * 8, "p0": kf["p0"] * 2}


class Engine:
    """Projde zápasy po datu a drží stav všech statistik: dlouhodobou sílu, formu, poločasy, červené a rozhodčí."""

    def __init__(self, kf=None, ref=None, stav=None):
        kf, ref = kf or {}, {**REF, **(ref or {})}
        self.r = {s: Ratings(s, kf.get(s)) for s in STATS}
        for s in STATS:
            self.r["forma_" + s] = Ratings(s, fast({**KF, **kf.get(s, {})}))
        self.r["ht"] = Ratings("ht", {**KF, **kf.get("g", {}), "p0": 0.01})
        self.r["red"] = Ratings("red", {**KF, **kf.get("y", {}), "p0": 0.02, "q": 0.0001})
        self.ref = {s: Referees(s, *ref[s]) for s in ("y", "f")}
        self.until = ""  # sezóny do téhle včetně už jsou ve stavu
        if stav:
            self._load(stav)

    def _load(self, stav):
        self.until = stav["do_sezony"]
        for name, r in self.r.items():
            d = stav["sila"][name]
            r.base = {div: list(v) for div, v in d["base"].items()}
            r.moves = {k: list(v) for k, v in d["moves"].items()}
            for country, teams in d["teams"].items():
                for team, v in teams.items():
                    n = r.teams[(country, team)] = Team()
                    n.season, n.div, n.n, start, n.att, n.dfn, n.home, n.pa, n.pd, n.ph = v
                    n.start = tuple(start) if start else None
        for s, divs in stav["rozhodci"].items():
            self.ref[s].d = {(div, k): tuple(v) for div, d in divs.items() for k, v in d.items()}

    def dump(self, until):
        """Stav po sezóně until pro ostrý provoz, aby se nemusela pokaždé počítat celá historie."""
        rd = lambda x: float(f"{x:.6g}")
        out = {"do_sezony": until, "sila": {}, "rozhodci": {}}
        for name, r in self.r.items():
            d = out["sila"][name] = {"base": {k: [rd(x) for x in v] for k, v in r.base.items()},
                                     "moves": {k: [rd(x) for x in v] for k, v in r.moves.items()}, "teams": {}}
            for (country, team), n in sorted(r.teams.items()):
                start = [n.start[0], rd(n.start[1]), rd(n.start[2])] if n.start else None
                d["teams"].setdefault(country, {})[team] = [n.season, n.div, n.n, start] + [rd(x) for x in (n.att, n.dfn, n.home, n.pa, n.pd, n.ph)]
        for s, r in self.ref.items():
            for (div, k), (a, b) in sorted(r.d.items()):
                out["rozhodci"].setdefault(s, {}).setdefault(div, {})[k] = [rd(a), rd(b)]
        return out

    def features(self, g):
        """(vstupy pro domácí, vstupy pro hosty, čekaná čísla z kroku 1)"""
        mu = {s: r.predict(g) for s, r in self.r.items()}
        lg = {s: [math.log(x / START[self.r[s].stat][i]) for i, x in enumerate(m)] for s, m in mu.items()}
        ry, rf = self.ref["y"].get(g), self.ref["f"].get(g)
        early = 1.0 / (1 + min(self.r["g"].games(g)))
        slow = [[lg[s][i] for s in STATS] for i in (0, 1)]
        more = [[lg["forma_" + s][i] - lg[s][i] for s in STATS] + [lg[s][i] for s in EXTRA] for i in (0, 1)]
        out = [[1.0, 1.0 - i] + slow[i] + slow[1 - i] + [ry, rf, early] + more[i] + more[1 - i] for i in (0, 1)]
        return out[0], out[1], mu

    def update(self, g):
        if g["season"] <= self.until:
            return
        for s, ref in self.ref.items():
            ref.update(g, self.r[s].predict(g))
        for r in self.r.values():
            r.update(g)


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
        p = json.load(f)
    p["stromy"] = load_trees()
    if "hraci" in p:
        p["hraci"]["stromy"] = load_trees(PLAYER_TREES_PATH)
    return p


def load_state(path=STATE_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_trees(path=TREES_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def vector(pair, scale):
    """Vstupy sestav (domácí, hosté) k připojení za vstupy modelu: své a pak soupeřovy, ve stejném měřítku jako ostatní."""
    z = [[max(-4.0, min(4.0, x / s)) * 0.1 for x, s in zip(row, scale)] for row in pair]
    return z[0] + z[1], z[1] + z[0]


def tree_sum(trees, x):
    """Součet stromů. Strom = [vstup, hranice, vlevo, vpravo, listy]; záporný odkaz ~k = list k; x <= hranice jde vlevo."""
    tot = 0.0
    for feat, thr, left, right, leaf in trees:
        n = 0 if feat else -1
        while n >= 0:
            n = left[n] if x[feat[n]] <= thr[n] else right[n]
        tot += leaf[~n]
    return tot


def combine(fh, fa, stat, params, div):
    """Krok 2: čekaná čísla (domácí, hosté) po spojení všech statistik regresí a stromy."""
    w, trees, league = params["w"][stat], params.get("stromy", {}).get(stat, []), [float(DIVS.index(div))]
    return tuple(START[stat][i] * math.exp(sum(a * b for a, b in zip(w, f)) + tree_sum(trees, f + league)) for i, f in enumerate((fh, fa)))


class Uroven:
    """Posun celé sezóny: o kolik letos padá víc nebo míň gólů, střel… než model čeká (2026/27: střely +5 %, góly +6 %).
    Jeden násobek na statistiku pro všechny ligy, od začátku sezóny, stažený k 1. Poločas 150 zápasů a stažení 300 zápasů
    jsou vybrané na sezónách 2122–2425."""
    POLOCAS, STAZENI = 150, 300

    def __init__(self):
        self.sezona, self.y, self.mu, self.prumer = None, {}, {}, {}

    def __call__(self, season, stat):
        if season != self.sezona or stat not in self.mu:
            return 1.0
        k = self.STAZENI * self.prumer[stat]
        return (self.y[stat] + k) / (self.mu[stat] + k)

    def update(self, g, pred):
        """pred = předpověď zápasu před výkopem BEZ tohohle násobku."""
        if g["season"] != self.sezona:
            self.sezona, self.y, self.mu, self.prumer = g["season"], {}, {}, {}
        z = 0.5 ** (1 / self.POLOCAS)
        for s in STATS:
            y = g["y"].get(s)
            if y is not None:
                self.y[s] = self.y.get(s, 0.0) * z + sum(y)
                self.mu[s] = self.mu.get(s, 0.0) * z + pred[s]["bez_urovne"]
                self.prumer.setdefault(s, sum(START[s]))


def predict(engine, g, params, players=None, uroven=None):
    """Předpověď zápasu: {stat: {"h", "a", "t": čekané číslo, "pmf": {"h", "a", "t"}}} + "vysledek".
    uroven = Uroven nebo None: posun celé sezóny.
    players = vstupy sestav z bot/hraci.py (pak platí váhy naučené s nimi), None = bez hráčů."""
    fh, fa, _ = engine.features(g)
    if players and "hraci" in params:
        params = params["hraci"]
        eh, ea = vector(players, params["scale"])
        fh, fa = fh + eh, fa + ea
    out = {}
    for s in STATS:
        mh, ma = combine(fh, fa, s, params, g["div"])
        r, rt = params["r"][s]
        bez, f = mh + ma, uroven(g["season"], s) if uroven else 1.0
        mh, ma = mh * f, ma * f
        out[s] = {"h": mh, "a": ma, "t": mh + ma, "bez_urovne": bez,
                  "pmf": {"h": nb_pmf(mh, r), "a": nb_pmf(ma, r), "t": nb_pmf(mh + ma, rt)}}
    out["vysledek"] = results(out["g"]["h"], out["g"]["a"], params.get("rho", 0.0))
    return out
