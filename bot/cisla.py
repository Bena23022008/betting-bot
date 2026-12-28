"""Čísla k zápasům z bot/model.py: kolik rohů, karet, střel, faulů a gólů čekáme pro každý tým. Bez kurzů.

Použití:
  python -m bot.cisla                        všechny zápasy z fixtures.csv (vychází v úterý a v pátek)
  python -m bot.cisla E0 Everton Sunderland  jeden zápas (jména jako ve football-data.co.uk)
  python -m bot.cisla SP1 Barcelona Betis Jesus Gil Manzano   … i s rozhodčím (zpřesní karty a fauly)
Výstup: site/cisla.json (pro agenty a web) a site/cisla.md. Tvar jednoho zápasu:
  {"div","den","domaci","hoste","rozhodci","cekame": {stat: {"h","a","t"}}, "vysledek": {"1","x","2","btts"},
   "sestavy": "oficiální" | "oficiální jen u jednoho týmu" (druhý nemá dost známých hráčů) | "obvyklé" | "neznámé", u oficiálních i "pred_sestavou": čísla bez dnešních sestav,
   "sance_nad": {stat: {"h"|"a"|"t": {"2.5": 0.71, …}}}}      stat: g, s, sot, off, c, f, y
"""
import json
import os
import sys
from datetime import date

from . import fduk, hraci
from .model import NAMES, STATS, Engine, Uroven, load_params, load_state, over, predict
from .model_data import add_referees, by_day, load, referees_now, referees_old, seasons


class Cisla:
    def __init__(self, games=None, params=None, today=None):
        self.params = params or load_params()
        self.codes = seasons(today)
        # síla týmů po poslední celé sezóně je hotová v model_stav.json, stahují se jen sezóny po ní
        self.engine = Engine(self.params["kf"], stav=load_state() if games is None else None)
        self.refs = {}  # rozhodčí nadcházejících zápasů: (div, domácí, hosté) → jméno
        if games is None:
            games = load([c for c in self.codes if c > self.engine.until])
            self._referees([g for g in games if g["season"] == self.codes[-1]])
        self.known = {(g["div"], t) for g in games if g["season"] == self.codes[-1] for t in (g["h"], g["a"])}
        self.uroven = Uroven()
        for day in by_day(games):
            letos = [g for g in day if g["season"] == self.codes[-1] and g["div"] in fduk.LEAGUES]
            preds = [predict(self.engine, g, self.params) for g in letos]
            for g in day:
                self.engine.update(g)
            for g, p in zip(letos, preds):
                self.uroven.update(g, p)
        self.hraci, self.sestavy = None, {}
        if self.engine.until:
            self._players([g for g in games if g["season"] == self.codes[-1]])

    def _players(self, current):
        """Hráči a sestavy z větve data; bez nich model počítá dál s vahami bez hráčů."""
        try:
            stav = hraci.nacti_stav()
            if stav["zacatek"][2:4] != self.codes[-1][:2]:
                raise ValueError("hodnoty hráčů jsou z minulé sezóny, je potřeba backtest_model learn")
            h, days, self.sestavy = hraci.letos(current, hraci.stahni(), stav)
            for day in sorted(days):
                for team, rows, div in days[day]:
                    h.update(day, team, rows, div)
            self.hraci = h
        except Exception as e:
            print(f"  ! sestavy: {e!r}")

    def _referees(self, current):
        """Rozhodčí: odehrané zápasy z football-data.org, nadcházející odtud a z fixtures.csv (hlavně Premier League)."""
        try:
            rows = referees_now()
            names = {(k[0], v): k[1] for k, v in add_referees(current, rows).items()}
            today = date.today().isoformat()
            for div, day, h, a, gh, _, ref in rows:
                if gh is None and ref and day >= today and (div, h) in names and (div, a) in names:
                    self.refs[(div, names[(div, h)], names[(div, a)])] = ref
            for r in fixtures():
                if (r.get("Referee") or "").strip():
                    self.refs[(r["Div"], r["HomeTeam"], r["AwayTeam"])] = r["Referee"].strip()
        except Exception as e:  # bez rozhodčích model počítá dál, jen karty a fauly míň přesně
            print(f"  ! rozhodčí: {e!r}")

    def zapas(self, div, home, away, ref=None, day=None, lineups=True):
        """Předpověď zápasu, nebo None, když tým v aktuální sezóně ligy neznáme. pred["sestavy"] říká, s jakými sestavami počítá."""
        if (div, home) not in self.known or (div, away) not in self.known:
            return None
        ref = ref if ref is not None else self.refs.get((div, home, away), "")
        g = {"div": div, "season": self.codes[-1], "h": home, "a": away, "ref": ref, "y": {}, "day": day or date.today().isoformat()}
        xi = self.sestavy.get((div, home, away)) if lineups else None
        players = self.hraci.features(g, xi) if self.hraci else None
        known = sum(bool(self.hraci.xi(x, g["day"])) for x in xi[:2]) if players and xi else 0
        label = ("obvyklé", "oficiální jen u jednoho týmu", "oficiální")[known] if players else "neznámé"
        return {**predict(self.engine, g, self.params, players, self.uroven), "sestavy": label}


def zpetne(sezony, games=None, params=None):
    """Předpovědi už odehraných zápasů, každá jen z dat PŘED daným dnem (pro zpětné testy), bez sestav.

    Vrací {(div, "YYYY-MM-DD", domácí, hosté): pred}, pred je stejný jako z Cisla.zapas() a jde rovnou do trhy.compute.
    POZOR: váhy se učily na sezónách v params["learn"] (do 2425). Poctivý test je jen na novějších: ("2526", "2627")."""
    params = params or load_params()
    if games is None:
        games = load()
        cur = games[-1]["season"]
        add_referees([g for g in games if g["season"] < cur], referees_old())
        add_referees([g for g in games if g["season"] == cur], referees_now())
    e, out, uroven = Engine(params["kf"]), {}, Uroven()
    for day in by_day(games):
        for g in day:
            if g["season"] in sezony and g["div"] in fduk.LEAGUES:
                out[(g["div"], g["day"], g["h"], g["a"])] = predict(e, g, params, uroven=uroven)
        for g in day:
            e.update(g)
            p = out.get((g["div"], g["day"], g["h"], g["a"]))
            if p:
                uroven.update(g, p)
    return out


def fixtures():
    out = []
    for r in fduk._csv(f"{fduk.BASE}/fixtures.csv"):
        r["Div"] = r.get("Div") or r.get("\ufeffDiv") or r.get("ï»¿Div")
        if r["Div"] in fduk.LEAGUES:
            out.append(r)
    return out


def cekame(pred):
    return {s: {k: round(pred[s][k], 2) for k in "hat"} for s in STATS}


def zaznam(pred, **info):
    lines = {s: {k: {f"{i + 0.5}": round(over(pred[s]["pmf"][k], i + 0.5), 3) for i in range(45)
                     if 0.03 <= over(pred[s]["pmf"][k], i + 0.5) <= 0.97} for k in "hat"} for s in STATS}
    return {**info, "sestavy": pred.get("sestavy", "neznámé"), "cekame": cekame(pred), "vysledek": {k: round(v, 3) for k, v in pred["vysledek"].items()}, "sance_nad": lines}


def tabulka(z):
    cz = lambda x, n=1: f"{x:.{n}f}".replace(".", ",")
    v = z["vysledek"]
    L = [f"## {z['domaci']} – {z['hoste']} ({z['den']}{', rozhodčí ' + z['rozhodci'] if z['rozhodci'] else ''})", "",
         f"Výhra {z['domaci']} {v['1'] * 100:.0f} %, remíza {v['x'] * 100:.0f} %, výhra {z['hoste']} {v['2'] * 100:.0f} %, oba dají gól {v['btts'] * 100:.0f} %", "",
         f"Sestavy: {z['sestavy']}", "", f"| Čekáme | {z['domaci']} | {z['hoste']} | Celkem |", "|---|---|---|---|"]
    for s in STATS:
        c = z["cekame"][s]
        L.append(f"| {NAMES[s]} | {cz(c['h'])} | {cz(c['a'])} | {cz(c['t'])} |")
    return "\n".join(L) + "\n"


def main(args):
    c = Cisla()
    if args:
        rows = [{"Div": args[0], "HomeTeam": args[1], "AwayTeam": args[2], "Referee": " ".join(args[3:]), "Date": ""}]
    else:
        rows = fixtures()
    out = []
    for r in rows:
        ref = (r.get("Referee") or "").strip() or c.refs.get((r["Div"], r["HomeTeam"], r["AwayTeam"]), "")
        dt = fduk._dt(r)
        day = dt.date().isoformat() if dt else date.today().isoformat()
        p = c.zapas(r["Div"], r["HomeTeam"], r["AwayTeam"], ref, day)
        if not p:
            print(f"  ! neznámý tým: {r['Div']} {r['HomeTeam']} – {r['AwayTeam']}")
            continue
        z = zaznam(p, div=r["Div"], den=day, domaci=r["HomeTeam"], hoste=r["AwayTeam"], rozhodci=ref)
        if p["sestavy"].startswith("oficiální"):
            z["pred_sestavou"] = cekame(c.zapas(r["Div"], r["HomeTeam"], r["AwayTeam"], ref, day, lineups=False))
        out.append(z)
    os.makedirs("site", exist_ok=True)
    with open("site/cisla.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    md = "# Čísla k zápasům (bez kurzů)\n\n" + "\n".join(tabulka(z) for z in out)
    with open("site/cisla.md", "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


if __name__ == "__main__":
    main(sys.argv[1:])
