"""Zpětný test NHL modelu na hráče (střely na bránu, gól, kanadský bod) – walk-forward, bez pohledu do budoucnosti.

Pro každý zápas hráče (po aspoň 10 předchozích zápasech) spočítá šanci několika způsoby a porovná se skutečností:
- kalibrace (předpověď vs. skutečná četnost po pásmech),
- Brier skóre / log-loss jednotlivých metod,
- co pomáhá: forma, soupeř, čas na ledě, domácí prostředí, druhý zápas za dvě noci.
Data: MoneyPuck.com (game-by-game skaters, sezóny SEASONS). Použití: python -m bot.backtest_nhl
"""
import csv
import io
import math
import os
import time
import urllib.request
import zipfile
from collections import defaultdict
from datetime import date

CACHE = os.environ.get("BOT_CACHE_DIR", "cache")
SEASONS = [int(s) for s in os.environ.get("NHL_BT_SEASONS", "2025,2026").split(",")]


def load(season):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"moneypuck_skaters_{season}.zip")
    if not os.path.exists(path) or (season >= 2026 and time.time() - os.path.getmtime(path) > 20 * 3600):
        url = f"https://peter-tanner.com/moneypuck/downloads/seasonPlayersSummary/skaters/{season}.zip"
        req = urllib.request.Request(url, headers={"User-Agent": "betting-bot (personal, non-commercial; data MoneyPuck.com)"})
        with urllib.request.urlopen(req, timeout=180) as r, open(path, "wb") as f:
            f.write(r.read())
    zf = zipfile.ZipFile(path)
    rows = defaultdict(dict)   # (pid, gid) -> situation -> row
    with zf.open(zf.namelist()[0]) as fh:
        for row in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8")):
            if row.get("situation") in ("all", "5on4"):
                rows[(row["playerId"], row["gameId"])][row["situation"]] = row
    players = defaultdict(list)
    team_games = defaultdict(lambda: defaultdict(lambda: [0, 0]))   # team -> gid -> [sog for, date]
    for (pid, gid), s in rows.items():
        a = s.get("all")
        if not a:
            continue
        f = lambda k, r=a: float(r.get(k) or 0)
        pp = s.get("5on4")
        g = {"pid": pid, "name": a["name"], "pos": a["position"], "team": a["playerTeam"], "opp": a["opposingTeam"],
             "home": a.get("home_or_away") == "HOME", "gid": gid, "date": a["gameDate"],
             "toi": f("icetime") / 60, "pptoi": float(pp.get("icetime") or 0) / 60 if pp else 0.0,
             "sog": int(f("I_F_shotsOnGoal")), "att": int(f("I_F_shotAttempts")), "g": int(f("I_F_goals")),
             "pts": int(f("I_F_goals") + f("I_F_primaryAssists") + f("I_F_secondaryAssists")),
             "pen": int(f("penalties")), "xg": f("I_F_xGoals")}
        players[pid].append(g)
        t = team_games[a["playerTeam"]][gid]
        t[0] += g["sog"]
        t[1] = a["gameDate"]
    for v in players.values():
        v.sort(key=lambda x: x["date"])
    # soupeřovy povolené střely: pro tým X v zápase gid = střely soupeře
    allowed = defaultdict(list)    # team -> [(date, sog_allowed)]
    by_gid = defaultdict(dict)
    for team, gs in team_games.items():
        for gid, (sog, d) in gs.items():
            by_gid[gid][team] = (sog, d)
    for gid, tm in by_gid.items():
        if len(tm) == 2:
            (t1, (s1, d)), (t2, (s2, _)) = tm.items()
            allowed[t1].append((d, s2))
            allowed[t2].append((d, s1))
    for v in allowed.values():
        v.sort()
    return players, allowed


def load_brankari(season):
    """{gid: {tým: (pid, jméno, xg, góly)}} – brankář s nejvíc minutami; None, když soubor není."""
    path = os.path.join(CACHE, f"moneypuck_goalies_{season}.zip")
    try:
        if not os.path.exists(path) or (season >= 2026 and time.time() - os.path.getmtime(path) > 20 * 3600):
            req = urllib.request.Request(f"https://peter-tanner.com/moneypuck/downloads/seasonPlayersSummary/goalies/{season}.zip", headers={"User-Agent": "betting-bot (personal, non-commercial; data MoneyPuck.com)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                open(path, "wb").write(r.read())
        zf, out, best = zipfile.ZipFile(path), defaultdict(dict), {}
        with zf.open(zf.namelist()[0]) as fh:
            for r in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8")):
                if r.get("situation") != "all":
                    continue
                k, ice = (r["gameId"], r["playerTeam"]), float(r["icetime"] or 0)
                if ice > best.get(k, 0):
                    best[k] = ice
                    out[k[0]][k[1]] = (r["playerId"], r["name"], float(r["xGoals"] or 0), float(r["goals"] or 0))
        return dict(out)
    except Exception as e:
        print(f"brankáři {season}: {type(e).__name__} {e}", flush=True)
        return None


def pois_ge(lam, k):
    return 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k))


def nb_ge(mu, k, r):
    """negativně binomické P(X>=k), r = disperze (menší = větší rozptyl)."""
    p = r / (r + mu)
    cdf = sum(math.comb(i + int(r) - 1, i) * (p ** r) * ((1 - p) ** i) if float(r).is_integer() else
              math.exp(math.lgamma(i + r) - math.lgamma(r) - math.lgamma(i + 1) + r * math.log(p) + i * math.log(1 - p))
              for i in range(k))
    return 1 - cdf


def avg(x):
    return sum(x) / len(x) if x else 0.0


def d(s):
    return date(int(s[:4]), int(s[4:6]), int(s[6:8]))


class Acc:
    """průběžné součty místo ukládání milionů řádků"""
    def __init__(self):
        self.d = defaultdict(lambda: {"n": 0, "h": 0, "br": 0.0, "ll": 0.0, "hi_n": 0, "hi_h": 0, "hi_p": 0.0,
                                      "bins": defaultdict(lambda: [0, 0, 0.0])})

    def append(self, t):
        mk, m, p, h = t
        a = self.d[(mk, m)]
        a["n"] += 1; a["h"] += h; a["br"] += (p - h) ** 2
        a["ll"] -= h * math.log(max(1e-6, p)) + (1 - h) * math.log(max(1e-6, 1 - p))
        if p >= 0.70:
            a["hi_n"] += 1; a["hi_h"] += h; a["hi_p"] += p
        b = a["bins"][min(9, int(p * 10))]
        b[0] += 1; b[1] += h; b[2] += p


def fit(bins, min_n=30):
    """kalibrační tabulka [(⌀ předpověď, skutečnost)] z pásem, monotónní (slití sousedních porušení)."""
    pts = [[sp / n, h / n, n] for k, (n, h, sp) in sorted(bins.items()) if n >= min_n]
    i = 0
    while i < len(pts) - 1:
        if pts[i + 1][1] < pts[i][1]:
            a, b = pts[i], pts[i + 1]
            n = a[2] + b[2]
            pts[i:i + 2] = [[(a[0] * a[2] + b[0] * b[2]) / n, (a[1] * a[2] + b[1] * b[2]) / n, n]]
            i = max(0, i - 1)
        else:
            i += 1
    return [[round(x, 4), round(y, 4)] for x, y, _ in pts]


def run():
    recs = Acc()
    feat = defaultdict(lambda: [0, 0, 0.0])   # feature bucket -> [n, hits, sum p]
    for season in SEASONS:
        try:
            players, allowed = load(season)
        except Exception as e:
            print(f"! sezóna {season}: {e}")
            continue
        lg = avg([s for v in allowed.values() for _, s in v]) or 28
        print(f"sezóna {season}: {len(players)} hráčů, liga ⌀ {lg:.1f} střel na bránu na tým")
        for pid, gs in players.items():
            for i in range(10, len(gs)):
                g, prev = gs[i], gs[:i]
                last10 = prev[-10:]
                toi10 = avg([x["toi"] for x in last10])
                if toi10 < (15 if g["pos"] == "D" else 12):
                    continue
                s_all, s10, s5 = avg([x["sog"] for x in prev]), avg([x["sog"] for x in last10]), avg([x["sog"] for x in prev[-5:]])
                rate60 = sum(x["sog"] for x in last10) / max(1, sum(x["toi"] for x in last10)) * 60
                rate_season = sum(x["sog"] for x in prev) / max(1, sum(x["toi"] for x in prev)) * 60
                att10 = avg([x["att"] for x in last10])
                opp_prev = [s for dd, s in allowed.get(g["opp"], []) if dd < g["date"]][-15:]
                f_opp = min(1.15, max(0.88, avg(opp_prev) / lg)) if len(opp_prev) >= 5 else 1.0
                b2b = (d(g["date"]) - d(prev[-1]["date"])).days == 1
                blend = 0.5 * s_all + 0.5 * avg([x["sog"] for x in prev[-15:]])   # dnešní model
                rate_mix = (0.6 * rate_season + 0.4 * rate60) * toi10 / 60
                methods = {
                    "dnešní (sezóna+15, soupeř)": blend * f_opp,
                    "jen sezóna": s_all,
                    "posl. 10": s10,
                    "posl. 5": s5,
                    "střely/60 × TOI + soupeř": rate_mix * f_opp,
                    "NOVÝ: sezóna, ½ soupeř, doma/venku, b2b": s_all * (1 + (f_opp - 1) * 0.5) * (1.015 if g["home"] else 0.985) * (0.97 if b2b else 1.0),
                    "+ pokusy o střelu": (0.7 * rate_mix + 0.3 * att10 * (s_all / max(0.1, avg([x["att"] for x in prev])))) * f_opp,
                }
                for k in (2, 3, 4):
                    hit = int(g["sog"] >= k)
                    for m, lam in methods.items():
                        recs.append((f"SOG {k}+", m, pois_ge(lam, k), hit))
                        recs.append((f"SOG {k}+", m + " [NB]", nb_ge(lam, k, 8.0), hit))
                    hr10 = sum(1 for x in last10 if x["sog"] >= k) / 10
                    recs.append((f"SOG {k}+", "hit rate posl. 10", min(0.97, max(0.03, hr10)), hit))
                    p_now = pois_ge(blend * f_opp, k)
                    for name, cond in (("doma", g["home"]), ("venku", not g["home"]), ("druhý zápas za 2 noci", b2b),
                                       ("přesilovka ≥2 min/zápas", avg([x["pptoi"] for x in last10]) >= 2),
                                       ("bez přesilovky", avg([x["pptoi"] for x in last10]) < 0.5),
                                       ("soupeř pouští hodně (f>1,05)", f_opp > 1.05), ("soupeř pouští málo (f<0,95)", f_opp < 0.95),
                                       ("obránce", g["pos"] == "D"), ("útočník", g["pos"] != "D"),
                                       ("forma: posl.5 > sezóna o 30 %", s5 > 1.3 * s_all), ("forma: posl.5 < sezóna o 30 %", s5 < 0.7 * s_all)):
                        if cond:
                            f_ = feat[(f"SOG {k}+", name)]
                            f_[0] += 1; f_[1] += hit; f_[2] += p_now
                # gól a bod
                for mk, key in (("Gól", "g"), ("Bod", "pts")):
                    hit = int(g[key] >= 1)
                    lam_all = avg([x[key] for x in prev]); lam15 = avg([x[key] for x in prev[-15:]])
                    xg = avg([x["xg"] for x in prev])
                    ms = {"dnešní (sezóna+15)": 0.5 * lam_all + 0.5 * lam15, "jen sezóna": lam_all, "posl. 10": avg([x[key] for x in last10])}
                    if mk == "Gól":
                        ms["xG sezóna"] = xg
                        ms["půl góly, půl xG"] = 0.5 * lam_all + 0.5 * xg
                    for m, lam in ms.items():
                        recs.append((mk, m, 1 - math.exp(-lam * (f_opp if mk == "Gól" else 1)), hit))
    return recs, feat


def report(recs, feat):
    out = ["# Zpětný test NHL (MoneyPuck.com, sezóny " + ", ".join(map(str, SEASONS)) + ")", ""]
    by = recs.d
    for mk in sorted({k[0] for k in by}):
        out.append(f"## {mk}")
        rows = []
        for (mk2, m), a in by.items():
            if mk2 != mk or not a["n"]:
                continue
            n = a["n"]
            hi_txt = (f"{a['hi_n']} tipů ≥70 %: vyšlo {a['hi_h'] / a['hi_n'] * 100:.0f} % (čekáno {a['hi_p'] / a['hi_n'] * 100:.0f} %)"
                      if a["hi_n"] else "žádné ≥70 %")
            rows.append((a["br"] / n, m, f"- {m}: Brier {a['br'] / n:.4f}, log-loss {a['ll'] / n:.4f}, n={n}, "
                                            f"četnost {a['h'] / n * 100:.0f} %; {hi_txt}"))
        rows.sort()
        out += [r for _, _, r in rows]
        best = rows[0][1]
        out.append(f"Nejlepší metoda: **{best}**")
        for extra in ("NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]", "jen sezóna", "xG sezóna"):
            if (mk, extra) in by and extra != best:
                out.append(f"Kalibrace – {extra}:")
                for k, (n, h, sp) in sorted(by[(mk, extra)]["bins"].items()):
                    if n >= 50:
                        out.append(f"  {k * 10}–{k * 10 + 10} %: n={n}, předpověď {sp / n * 100:.1f} %, vyšlo {h / n * 100:.1f} %")
        out.append("Kalibrace (předpověď → skutečnost):")
        for k, (n, h, sp) in sorted(by[(mk, best)]["bins"].items()):
            if n >= 50:
                out.append(f"  {k * 10}–{k * 10 + 10} %: n={n}, předpověď {sp / n * 100:.1f} %, vyšlo {h / n * 100:.1f} %")
        out.append("")
    out.append("## Co pomáhá (dnešní model; skutečnost minus předpověď)")
    for (mk, name), (n, hits, sp) in sorted(feat.items()):
        if n >= 200:
            out.append(f"- {mk} | {name}: n={n}, vyšlo {hits / n * 100:.1f} %, model čekal {sp / n * 100:.1f} % → rozdíl {(hits - sp) / n * 100:+.1f} b.")
    return "\n".join(out) + "\n"


def main():
    recs, feat = run()
    txt = report(recs, feat)
    os.makedirs("site", exist_ok=True)
    open("site/backtest_nhl.md", "w", encoding="utf-8").write(txt)
    import json
    nb = "NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]"
    cal = {"Bod": fit(recs.d[("Bod", "jen sezóna")]["bins"]), "Gól": fit(recs.d[("Gól", "xG sezóna")]["bins"])}
    for k in (2, 3, 4):
        cal[f"SOG {k}+"] = fit(recs.d[(f"SOG {k}+", nb)]["bins"])
    json.dump(cal, open("site/calib_nhl.json", "w"), indent=1)
    print(txt)


if __name__ == "__main__":
    main()
