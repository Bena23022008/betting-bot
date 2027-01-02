"""Model čísel pro NHL (uživatel 2. 1. 2027: „rozjet hokej podobným stylem jak fotbal“ = předpovědi, ne tikety).

Týmy: síla v útoku a obraně pro góly, střely na bránu a tresty. Novější zápasy váží víc, málo zápasů se stahuje
k průměru ligy, z minulé sezóny zůstává jen část. Čekané číslo = liga × útok × obrana soupeře × doma/venku × b2b.
Hráči: střely, kanadské body, góly, asistence; málo zápasů se stahuje k tomu, co dělá hráč na stejném postu se
stejným časem na ledě. Čekané číslo = hráč × (soupeř, doma/venku, b2b)^β. Rozdělení negativní binomické.

Data MoneyPuck.com (nekomerční použití s uvedením zdroje). Počítá se i s prodloužením, bez nájezdů.
Nastavení se vybírá v bot/backtest_nhl_model.py jen na starších sezónách, aktuální sezóna je test.
"""
import functools
import json
import math
import os
import unicodedata
from collections import defaultdict
from datetime import date

PARAMS_FILE = os.path.join(os.path.dirname(__file__), "nhl_params.json")
TYM = ("g", "sog", "pen")
HRAC = {"sog": "sog", "bod": "g", "gol": "g", "as": "g"}   # statistika hráče → která síla soupeře na ni působí
DEF_TYM = {"decay": 0.985, "k": 15.0, "carry": 0.5, "xg": 0.0, "home": 1.02, "b2b": 1.0}
DEF_HRAC = {"decay": 0.99, "k": 15.0, "carry": 0.6, "beta": 0.5, "xg": 0.0}


def nacti_params():
    try:
        return json.load(open(PARAMS_FILE, encoding="utf-8"))
    except OSError:
        return {"tym": {s: dict(DEF_TYM) for s in TYM}, "hrac": {s: dict(DEF_HRAC) for s in HRAC}, "r": {}}


def den(s):
    s = str(s).replace("-", "")
    return date(int(s[:4]), int(s[4:6]), int(s[6:8]))


def zapasy_z_hracu(players, brankari=None):
    """brankari = {gid: {tým: (pid, jméno, xG, góly)}} z backtest_nhl.load_brankari (nepovinné).
    {pid: [řádky]} z backtest_nhl.load → [zápas {date, gid, h, a, t: {tým: čísla}, hraci: [řádky]}] podle data."""
    z = {}
    for gs in players.values():
        for g in gs:
            m = z.setdefault(g["gid"], {"date": g["date"], "gid": g["gid"], "t": {}, "hraci": []})
            t = m["t"].setdefault(g["team"], {"g": 0, "sog": 0, "pen": 0, "xg": 0.0})
            for k in t:
                t[k] += g[k]
            m["h" if g["home"] else "a"] = g["team"]
            m["hraci"].append(g)
    for gid, b in (brankari or {}).items():
        if gid in z:
            z[gid]["br"] = b
    return sorted((m for m in z.values() if "h" in m and "a" in m), key=lambda m: (m["date"], m["gid"]))


class Tymy:
    """Síly týmů pro jednu statistiku."""

    def __init__(self, stat, p):
        self.stat, self.p = stat, p
        self.liga, self.liga_xg = {"g": 3.1, "sog": 28.0, "pen": 3.5}[stat], 2.9
        self.s = defaultdict(lambda: [0.0, 0.0, 0.0])   # (tým, "o"/"d") → [součet poměrů, váha]
        self.posl = {}

    def sila(self, t, co):
        n, w, _ = self.s[(t, co)]
        return (n + self.p["k"]) / (w + self.p["k"])

    def podminky(self, t, doma, d):
        b2b = t in self.posl and (d - self.posl[t]).days == 1
        return (self.p["home"] if doma else 1 / self.p["home"]) * (self.p["b2b"] if b2b else 1.0)

    def unava(self, o, d):
        """Soupeř hraje druhý den po sobě."""
        return self.p.get("b2b_o", 1.0) if o in self.posl and (d - self.posl[o]).days == 1 else 1.0

    def soupere(self, t, o, doma, d):
        """Vliv soupeře a podmínek (pro hráče)."""
        return self.sila(o, "d") * self.podminky(t, doma, d) * self.unava(o, d)

    def cekam(self, t, o, doma, d):
        return self.liga * self.sila(t, "o") * self.soupere(t, o, doma, d)

    def nova_sezona(self):
        for v in self.s.values():
            v[0] *= self.p["carry"]
            v[1] *= self.p["carry"]
        self.posl = {}

    def uc(self, m, d):
        dec, a, lv = self.p["decay"], self.p["xg"], self.p.get("liga_v", 0.002)
        nove = []
        for t, o, doma in ((m["h"], m["a"], True), (m["a"], m["h"], False)):
            x = m["t"][t][self.stat]
            y = x / self.liga
            if a:
                y = (1 - a) * y + a * m["t"][t]["xg"] / self.liga_xg
            pod = self.podminky(t, doma, d) * self.unava(o, d)
            nove.append((t, "o", y / (self.sila(o, "d") * pod)))
            nove.append((o, "d", y / (self.sila(t, "o") * pod)))
            self.liga += lv * (x - self.liga)
            self.liga_xg += lv * (m["t"][t]["xg"] - self.liga_xg)
        for t, co, y in nove:
            v = self.s[(t, co)]
            v[0], v[1] = v[0] * dec + y, v[1] * dec + 1
        self.posl[m["h"]] = self.posl[m["a"]] = d


def jmeno(s):
    """Jméno bez diakritiky a velikosti písmen, pro spárování brankářů."""
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return "".join(c for c in s if c.isalpha())


class Brankari:
    """O kolik víc/míň gólů brankář pouští, než čekají střely (xG), proti tomu, kdo za tým obvykle chytá."""

    def __init__(self, p):
        self.p = p
        self.s, self.tym, self.jmena = {}, {}, {}

    def forma(self, pid):
        g, xg = self.s.get(pid, (0.0, 0.0))
        return (g + self.p["k"]) / (xg + self.p["k"])

    def pomer(self, pid, tym):
        """Násobek gólů soupeře, když chytá pid; bez jména 1."""
        return (self.forma(pid) / self.tym.get(tym, 1.0)) ** self.p["beta"] if pid else 1.0

    def uc(self, br):
        for tym, (pid, jm, xg, g) in br.items():
            f, t, q = self.forma(pid), self.tym.get(tym, 1.0), self.s.get(pid, (0.0, 0.0))
            self.tym[tym] = t + 0.05 * (f - t)
            self.s[pid] = (q[0] * self.p["decay"] + g, q[1] * self.p["decay"] + xg)
            self.jmena[jmeno(jm)] = pid


def _x(stat, g):
    return {"sog": g["sog"], "bod": g["pts"], "gol": g["g"], "as": g["pts"] - g["g"]}[stat]


class Hraci:
    """Hráčské průměry pro jednu statistiku; okoli = Tymy, jejichž obrana na hráče působí."""

    def __init__(self, stat, p):
        self.stat, self.p = stat, p
        self.s = {}
        self.post = {"D": [1.0, 20.0], "F": [1.0, 15.0]}   # post → [součet, minuty] (kolik dělá hráč za minutu)

    @staticmethod
    def _post(g):
        return "D" if g["pos"] == "D" else "F"

    def prumer(self, pid, pos, toi):
        n, w = self.s.get(pid, (0.0, 0.0))
        c = self.post[pos]
        k = self.p["k"]
        return (n + k * c[0] / c[1] * toi) / (w + k)

    def cekam(self, pid, pos, toi, vliv):
        return self.prumer(pid, pos, toi) * vliv ** self.p["beta"]

    def nova_sezona(self):
        c = self.p["carry"]
        self.s = {k: (n * c, w * c) for k, (n, w) in self.s.items()}

    def uc(self, g, vliv, xg_pomer=1.0):
        pos = self._post(g)
        x = _x(self.stat, g)
        c = self.post[pos]
        c[0], c[1] = c[0] * 0.9999 + x, c[1] * 0.9999 + g["toi"]
        if self.p["xg"]:
            x = (1 - self.p["xg"]) * x + self.p["xg"] * g["xg"] * xg_pomer
        n, w = self.s.get(g["pid"], (0.0, 0.0))
        dec = self.p["decay"]
        self.s[g["pid"]] = (n * dec + x / vliv ** self.p["beta"], w * dec + 1)


def nb_nad(mu, line, r):
    """P(X > line), line = ,5; r None/velké = Poisson."""
    k = int(line + 0.5)
    if mu <= 0:
        return 0.0
    if not r or r > 1e4 or (r < 0 and -r < 1.5 * mu):   # záporné r = užší rozdělení než Poisson (binomické)
        c, t = 0.0, math.exp(-mu)
        for i in range(k):
            c += t
            t *= mu / (i + 1)
        return max(0.0, 1 - c)
    q, t, c = mu / (r + mu), (r / (r + mu)) ** r, 0.0
    for i in range(k):
        c += t
        t *= (i + r) / (i + 1) * q
    return max(0.0, 1 - c)


def tvar_r(pary):
    """r z dvojic (čekání, skutečnost): Var = μ + μ²/r."""
    num = sum(m * m for m, _ in pary)
    exc = sum((x - m) ** 2 - m for m, x in pary)
    return round(num / exc, 2) if exc > 0 else None


NG = 14


def skore(mh, ma, remizy=0.0, prodl=0.0, prazdna=0.0):
    """(matice po 60 minutách, matice i s prodloužením) pro přesné skóre; mh, ma = čekané góly i s prodloužením.
    remizy = o kolik víc remíz než Poisson, prodl = šance na gól v prodloužení (jinak nájezdy, ty se nepočítají),
    prazdna = část výher o gól, kde vedoucí přidá gól do prázdné branky."""
    ch, ca = mh, ma
    for _ in range(3):
        ph, pa = [math.exp(-ch)], [math.exp(-ca)]
        for i in range(1, NG):
            ph.append(ph[-1] * ch / i)
            pa.append(pa[-1] * ca / i)
        z = [[x * y * (1 + remizy if i == j else 1) for j, y in enumerate(pa)] for i, x in enumerate(ph)]
        c = sum(map(sum, z))
        z = [[x / c for x in r] for r in z]
        for i in range(NG - 3, -1, -1):
            for a, b, c_, e in ((i + 1, i, i + 2, i), (i, i + 1, i, i + 2)):
                q = z[a][b] * prazdna
                z[a][b] -= q
                z[c_][e] += q
        k = [r[:] for r in z]
        for i in range(NG - 1):
            q = z[i][i] * prodl
            k[i][i] -= q
            k[i + 1][i] += q / 2
            k[i][i + 1] += q / 2
        eh = sum(i * sum(r) for i, r in enumerate(k))
        ea = sum(j * x for r in k for j, x in enumerate(r))
        if abs(eh - mh) + abs(ea - ma) < 0.004:
            break
        ch, ca = max(0.05, ch + mh - eh), max(0.05, ca + ma - ea)
    return z, k


def goly_nad(mh, ma, strana, linka, sk):
    """(šance na víc než linka i s prodloužením, po 60 minutách) z matic přesného skóre; sk = parametry skore()."""
    co = {"h": lambda i, j: i, "a": lambda i, j: j, "t": lambda i, j: i + j}[strana]
    return tuple(sum(p for i, r in enumerate(m) for j, p in enumerate(r) if co(i, j) > linka) for m in (k60k(mh, ma, tuple(sk))))


@functools.lru_cache(maxsize=256)
def k60k(mh, ma, sk):
    z, k = skore(mh, ma, *sk)
    return k, z


def vyhra(mh, ma, sk=None):
    """Výhra domácích; remíza po prodloužení (nájezdy) napůl."""
    if sk:
        k = k60k(mh, ma, tuple(sk))[0]
        return sum(p for i, r in enumerate(k) for j, p in enumerate(r) if i > j) + 0.5 * sum(k[i][i] for i in range(NG))
    ph = [math.exp(-mh) * mh ** i / math.factorial(i) for i in range(15)]
    pa = [math.exp(-ma) * ma ** i / math.factorial(i) for i in range(15)]
    w = sum(ph[i] * sum(pa[:i]) for i in range(15))
    return w + 0.5 * sum(x * y for x, y in zip(ph, pa))


class Model:
    """Projde sezóny po sobě a drží stav; před učením zápasu umí dát předpověď."""

    def __init__(self, params=None):
        self.p = params or nacti_params()
        self.t = {s: Tymy(s, self.p["tym"][s]) for s in TYM}
        self.h = {s: Hraci(s, self.p["hrac"][s]) for s in HRAC}
        self.br = Brankari(self.p.get("br") or {"k": 240.0, "decay": 0.99, "beta": 0.0})
        self.kdo = {}       # pid → {jméno, tým, pozice, toi, n (zápasů v sezóně), posl (datum)}
        self.hral = {}      # tým → datum posledního zápasu

    def nova_sezona(self):
        for x in list(self.t.values()) + list(self.h.values()):
            x.nova_sezona()
        for k in self.kdo.values():
            k["n"] = 0
        self.hral = {}

    def tymy(self, h, a, d, br=None):
        """br = {tým: pid brankáře, který bude chytat}; když ho nevíme, počítá se s obvyklým."""
        br = br or {}
        c = {s: (m.cekam(h, a, True, d), m.cekam(a, h, False, d)) for s, m in self.t.items()}
        c["g"] = (c["g"][0] * self.br.pomer(br.get(a), a), c["g"][1] * self.br.pomer(br.get(h), h))
        return c

    def vlivy(self, t, o, doma, d, br=None):
        b = self.br.pomer((br or {}).get(o), o)
        return {s: self.t[HRAC[s]].soupere(t, o, doma, d) * (b if HRAC[s] == "g" else 1.0) for s in HRAC}

    def hrac(self, pid, vl):
        k = self.kdo[pid]
        pos = "D" if k["pos"] == "D" else "F"
        return {s: self.h[s].cekam(pid, pos, k["toi"], vl[s]) for s in HRAC}

    def pouzitelny(self, pid):
        k = self.kdo.get(pid)
        return bool(k) and k["n"] >= 8 and k["toi"] >= (16 if k["pos"] == "D" else 12)

    def sestava(self, t):
        """Kdo hrál poslední zápas týmu a má dost zápasů i ledu."""
        return [p for p, k in self.kdo.items() if k["team"] == t and k["posl"] == self.hral.get(t) and self.pouzitelny(p)]

    def uc(self, m):
        d = den(m["date"])
        vl = {t: self.vlivy(t, o, doma, d) for t, o, doma in ((m["h"], m["a"], True), (m["a"], m["h"], False))}
        pom = self.t["g"].liga / self.t["g"].liga_xg
        for g in m["hraci"]:
            for s in HRAC:
                self.h[s].uc(g, vl[g["team"]][s], pom)
            k = self.kdo.setdefault(g["pid"], {"toi": g["toi"], "n": 0})
            k["toi"] += 0.1 * (g["toi"] - k["toi"])
            k.update(name=g["name"], team=g["team"], pos=g["pos"], posl=m["date"], n=k["n"] + 1)
        for t in self.t.values():
            t.uc(m, d)
        self.br.uc(m.get("br") or {})
        self.hral[m["h"]] = self.hral[m["a"]] = m["date"]


def natrenuj(sezony, nacti, params=None, brankari=None):
    m = Model(params)
    for i, s in enumerate(sezony):
        if i:
            m.nova_sezona()
        for z in zapasy_z_hracu(nacti(s)[0], brankari and brankari(s)):
            m.uc(z)
    return m
