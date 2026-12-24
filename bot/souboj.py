"""Souboj tří cest (uživatel 24. 12. 2026): 1) datový model, 2) jeden fotbalový agent, 3) tým agentů podle trhu.

Zpětný test: agenti dostanou podklady ke starým zápasům BEZ jmen týmů, ligy a data, jen se statistikami známými
před výkopem. Výsledek tak nemůžou znát ani dohledat. Zprávy v něm nejsou, ty se zkouší jen dopředu (ai/odhady).
Zápasy jsou jen ze sezón 2025/26 a 2026/27, na kterých se model neučil. Všichni předpovídají stejné zápasy.

  python -m bot.souboj davka 1 60       podklady dávky č. 1 (60 zápasů) → /tmp/souboj/1.md
  python -m bot.souboj zapis 1 agent x.json [y.json…]   uloží odhady cesty (agent | tym) do ai/souboj/1.json
  python -m bot.souboj vyhodnot         srovnání všech dávek → site/souboj.md (potřebuje numpy)
Dopředu, se jmény a zprávami (zapsat a sloučit před výkopem):
  python -m bot.souboj zive 2026-12-26 E0     podklady ke skutečným zápasům → /tmp/souboj/2026-12-26.md
  python -m bot.souboj zapis 2026-12-26 agent x.json   (stejné jako u dávek)
  python -m bot.souboj vyhodnot zive          jen odhady zapsané před zápasem → site/souboj_zive.md
Odhad = {"Z01": {"g": [domácí, hosté], "s": …, "sot": …, "c": …, "f": …, "y": …}}; mimo branku = s − sot.
"""
import glob
import json
import os
import random
import sys

from .fduk import LEAGUES
from .model import NAMES, STATS, Engine, load_params, predict, ref_key
from .model_data import add_referees, by_day, load, referees_now, referees_old

DIR = os.path.join("ai", "souboj")
LIVE = os.path.join("ai", "souboj_zive")
TMP = "/tmp/souboj"
TEST = ("2526", "2627")
ASK = ("g", "s", "sot", "c", "f", "y")
TYM = {"goly_strely": ("g", "s", "sot"), "rohy": ("c",), "karty_fauly": ("f", "y")}
MIN_GAMES = 8
WAYS = {"model": "1. datový model", "agent": "2. jeden agent", "tym": "3. tým agentů", "stary": "starý výpočet (průměry)"}


def games_with_refs():
    games = load()
    cur = games[-1]["season"]
    add_referees([g for g in games if g["season"] < cur], referees_old())
    add_referees([g for g in games if g["season"] == cur], referees_now())
    return games


def key(g):
    return f"{g['div']}|{g['day']}|{g['h']}|{g['a']}"


def vyber(games, davka, n):
    """Dávky se nepřekrývají: pevně zamíchané pořadí zápasů, ze kterého se bere po n. Letošek přibývá, proto jen do 20. 12."""
    seen, ok = {}, []
    for g in games:
        kh, ka = (g["season"], g["div"], g["h"]), (g["season"], g["div"], g["a"])
        if g["div"] in LEAGUES and g["season"] in TEST and g["day"] <= "2026-12-20" and min(seen.get(kh, 0), seen.get(ka, 0)) >= MIN_GAMES and all(s in g["y"] for s in STATS):
            ok.append(key(g))
        for k in (kh, ka):
            seen[k] = seen.get(k, 0) + 1
    random.Random(20261224).shuffle(ok)
    return ok[(davka - 1) * n:davka * n]


def _avg(rows, i, s):
    v = [r[s][i] for r in rows if s in r]
    return f"{sum(v) / len(v):.1f}" if v else "–"


def podklad(zid, g, hist, liga, refs):
    """Text k jednomu zápasu, bez jmen a dat. hist: tým → [(sezóna, doma, {stat: (své, soupeř)})] jen z dřívějška."""
    head = "| | " + " | ".join(ASK) + " |\n|" + "---|" * (len(ASK) + 1)
    L = [f"### {zid}", f"Průměr ligy: domácí {', '.join(f'{s} {_avg(liga, 0, s)}' for s in ASK)}; hosté {', '.join(f'{s} {_avg(liga, 1, s)}' for s in ASK)}"]
    for who, t, home in (("DOMÁCÍ", g["h"], True), ("HOSTÉ", g["a"], False)):
        h = hist.get((g["div"], t), [])
        now = [x for se, _, x in h if se == g["season"]]
        side = [x for se, d, x in h if se == g["season"] and d == home]
        last = [x for se, _, x in h if int(se[:2]) == int(g["season"][:2]) - 1]
        L += ["", f"{who} ({len(now)} zápasů v sezóně); číslo = své/soupeře", head]
        for name, rows in (("sezóna", now), ("jen doma" if home else "jen venku", side), ("minulá sezóna", last), ("posl. 5", now[-5:])):
            if rows:
                L.append(f"| {name} | " + " | ".join(f"{_avg(rows, 0, s)}/{_avg(rows, 1, s)}" for s in ASK) + " |")
    r = refs.get((g["div"], ref_key(g["ref"])), []) if g["ref"] else []
    L += ["", f"Rozhodčí: {len(r)} zápasů, průměr {sum(x[0] for x in r) / len(r):.1f} žluté a {sum(x[1] for x in r) / len(r):.1f} faulu na zápas (oba týmy)"
          if len(r) >= 5 else "Rozhodčí: neznámý", ""]
    return "\n".join(L)


def _projdi(games, want):
    """Pro zápasy want {klíč: označení} vrátí ({označení: model, starý výpočet, skutečnost}, {označení: podklad}) jen z dřívějších dat."""
    params = load_params()
    e = Engine(params["kf"])
    hist, ligy, refs, out, txt = {}, {}, {}, {}, {}
    for day in by_day(games):
        for g in day:
            if key(g) in want:
                p = predict(e, g, params)
                z = want[key(g)]
                out[z] = {"klic": key(g), "skutecnost": {s: g["y"][s] for s in STATS} if g["y"] else None,
                          "model": {s: [round(p[s]["h"], 3), round(p[s]["a"], 3)] for s in STATS}, "stary": _stary(hist, g)}
                txt[z] = podklad(z, g, hist, ligy.get(g["div"], [])[-380:], refs)
        for g in day:
            if not g["y"]:
                continue
            e.update(g)
            hist.setdefault((g["div"], g["h"]), []).append((g["season"], True, g["y"]))
            hist.setdefault((g["div"], g["a"]), []).append((g["season"], False, {s: (v[1], v[0]) for s, v in g["y"].items()}))
            ligy.setdefault(g["div"], []).append(g["y"])
            if g["ref"] and "y" in g["y"] and "f" in g["y"] and g["season"] >= "1819":  # podklady stejné ve všech dávkách
                refs.setdefault((g["div"], ref_key(g["ref"])), []).append((sum(g["y"]["y"]), sum(g["y"]["f"])))
    return out, txt


def zive(day, divs):
    """Podklady ke skutečným nadcházejícím zápasům, se jmény. Odhady patří do ai/souboj_zive/<den>.json."""
    from . import fduk
    from .cisla import fixtures
    games = games_with_refs()
    new = []
    for r in fixtures():
        dt = fduk._dt(r)
        if r["Div"] in divs and dt and dt.date().isoformat() == day:
            new.append({"div": r["Div"], "season": games[-1]["season"], "dt": dt, "day": day, "h": r["HomeTeam"], "a": r["AwayTeam"],
                        "ref": (r.get("Referee") or "").strip(), "y": {}})
    want = {key(g): f"{g['h']} – {g['a']}" for g in new}
    path = os.path.join(LIVE, f"{day}.json")
    if not want or os.path.exists(path):
        raise SystemExit(f"žádné zápasy, nebo {path} už existuje")
    out, txt = _projdi([g for g in games if g["day"] < day] + new, want)
    os.makedirs(LIVE, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    with open(f"{TMP}/{day}.md", "w", encoding="utf-8") as f:
        f.write("\n".join(txt.values()))
    print(f"{len(out)} zápasů → {TMP}/{day}.md, odhady patří do {path}")


def davka(k, n):
    games = games_with_refs()
    want = {x: f"Z{i + 1:02d}" for i, x in enumerate(vyber(games, k, n))}
    if not want:
        raise SystemExit("zápasy došly")
    out, txt = _projdi(games, want)
    os.makedirs(DIR, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    path = os.path.join(DIR, f"{k}.json")
    if os.path.exists(path):
        raise SystemExit(f"{path} už existuje, nepřepisuji")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({z: out[z] for z in sorted(out)}, f, ensure_ascii=False)
    with open(f"{TMP}/{k}.md", "w", encoding="utf-8") as f:
        f.write("\n".join(txt[z] for z in sorted(txt)))
    print(f"dávka {k}: {len(out)} zápasů → {TMP}/{k}.md, model a skutečnost → {path}")


def _stary(hist, g):
    """Průměry jako dřív v bot/trhy.py: tým a soupeř, celá sezóna a doma/venku."""
    H = [(d, x) for se, d, x in hist[(g["div"], g["h"])] if se == g["season"]]
    A = [(d, x) for se, d, x in hist[(g["div"], g["a"])] if se == g["season"]]
    Hh, Aa = [r for r in H if r[0]] or H, [r for r in A if not r[0]] or A
    m = lambda rows, s, i: sum(x[s][i] for _, x in rows if s in x) / max(1, sum(s in x for _, x in rows))
    return {s: [round((m(H, s, 0) + m(Hh, s, 0) + m(A, s, 1) + m(Aa, s, 1)) / 4, 3),
                round((m(H, s, 1) + m(Hh, s, 1) + m(A, s, 0) + m(Aa, s, 0)) / 4, 3)] for s in STATS}


def zapis(k, cesta, files):
    if cesta not in ("agent", "tym"):
        raise SystemExit("cesta je agent nebo tym")
    path = os.path.join(LIVE if "-" in str(k) else DIR, f"{k}.json")
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    got = {}
    for p in files:
        with open(p, encoding="utf-8") as f:
            for z, d in json.load(f).items():
                got.setdefault(z, {}).update(d)
    bad = [f"{z}: chybí {s}" for z in data for s in ASK if len(got.get(z, {}).get(s, [])) != 2]
    bad += [f"{z} {s}: {v}" for z in data for s in ASK for v in got.get(z, {}).get(s, []) if not 0 < float(v) < 60]
    if bad:
        raise SystemExit("\n".join(bad[:20]))
    for z in data:
        o = {s: [float(v) for v in got[z][s]] for s in ASK}
        o["off"] = [round(max(0.5, o["s"][i] - o["sot"][i]), 3) for i in (0, 1)]
        data[z][cesta] = o
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print(f"dávka {k}, {cesta}: zapsáno {len(data)} zápasů")


def srovnani(rows, params):
    """rows: [{"skutecnost", "model", "agent", "tym", "stary"}]. Chyba šancí (RPS) týmů proti modelu v %, 95% interval po zápasech."""
    import numpy as np
    from .backtest_model import nb_table, rps
    rng = np.random.default_rng(1)
    err = {w: np.array([[np.mean([rps(nb_table(r[w][s][i], params["r"][s][0]), r["skutecnost"][s][i]) for i in (0, 1)]) for s in STATS]
                        for r in rows]) for w in WAYS}
    base = err["model"].mean(0)
    k = rng.integers(0, len(rows), (2000, len(rows)))
    out = {}
    for w in WAYS:
        d = (err[w] - err["model"]) / base
        cell = lambda v: (100 * v.mean(), *(100 * np.percentile(v[k].mean(1), (2.5, 97.5))))
        out[w] = {"celkem": cell(d.mean(1)), **{s: cell(d[:, j]) for j, s in enumerate(STATS)}}
    return out


def report(rows, res, live=False):
    cz = lambda x: f"{x:+.1f}".replace(".", ",")
    L = ["# Souboj tří cest – " + ("odhady zapsané před zápasem" if live else "zpětný test"), "",
         f"{len(rows)} zápasů. Agenti měli statistiky i zprávy, odhad zapsali před výkopem." if live else
         f"{len(rows)} starých zápasů, které model neviděl. Agenti dostali stejné statistiky bez jmen týmů a data, beze zpráv.",
         "Číslo = o kolik % větší chybu šancí má cesta než datový model (plus = horší než model), v závorce 95% interval.", "",
         "| Co | " + " | ".join(n for w, n in WAYS.items() if w != "model") + " |", "|---|---|---|---|"]
    for s in ("celkem", *STATS):
        c = [f"{cz(res[w][s][0])} % ({cz(res[w][s][1])} až {cz(res[w][s][2])})" for w in WAYS if w != "model"]
        L.append(f"| {'**Vše dohromady**' if s == 'celkem' else NAMES[s]} | " + " | ".join(c) + " |")
    return "\n".join(L) + "\n"


def vyhodnot(live=False):
    rows = []
    done = {key(g): g["y"] for g in load(["2627"], LEAGUES) if all(s in g["y"] for s in STATS)} if live else {}
    for p in sorted(glob.glob(os.path.join(LIVE if live else DIR, "*.json"))):
        with open(p, encoding="utf-8") as f:
            for r in json.load(f).values():
                if live:
                    r["skutecnost"] = done.get(r["klic"])
                if "agent" in r and "tym" in r and r["skutecnost"]:
                    rows.append(r)
    if not rows:
        raise SystemExit("zatím žádná úplná dávka")
    md = report(rows, srovnani(rows, load_params()), live)
    os.makedirs("site", exist_ok=True)
    with open("site/souboj_zive.md" if live else "site/souboj.md", "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["davka"]:
        davka(int(a[1]), int(a[2]) if len(a) > 2 else 60)
    elif a[:1] == ["zapis"]:
        zapis(a[1], a[2], a[3:])
    elif a[:1] == ["vyhodnot"]:
        vyhodnot("zive" in a[1:])
    elif a[:1] == ["zive"]:
        zive(a[1], a[2:] or ["E0"])
    else:
        raise SystemExit(__doc__)
