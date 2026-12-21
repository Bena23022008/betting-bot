"""Zpětný test fotbalových tipů na hráče (gól, 1+/2+ střely na bránu, 3+ střely) na celé sezóně z cache PitchAPI.

Walk-forward: pro každý start hráče (≥ 45 min) po aspoň 8 předchozích startech spočítá šanci několika metodami
(jen z dřívějších zápasů) a porovná se skutečností. Vyhodnotí i naše pravidla pro „safe“ tipy a „jistoty“.
Použití: python -m bot.backtest_props
"""
import math
import os
from collections import defaultdict

from . import pitch
from .backtest_nhl import Acc, fit

MARKETS = [("Gól", "goals", 1, "sot"), ("1+ střela na bránu", "sot", 1, "sot"),
           ("2+ střely na bránu", "sot", 2, "sot"), ("3+ střely", "shots", 3, "shots"),
           ("1+ střela", "shots", 1, "shots"), ("2+ střely", "shots", 2, "shots"),
           ("1+ faul", "fouls", 1, None), ("2+ fauly", "fouls", 2, None), ("Žlutá karta", "yc", 1, None)]


def pois_ge(lam, k):
    return 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k))


def avg(x):
    return sum(x) / len(x) if x else 0.0


def _days(a, b):
    from datetime import date as _d
    try:
        return (_d.fromisoformat(str(b)[:10]) - _d.fromisoformat(str(a)[:10])).days
    except (TypeError, ValueError):
        return None


def run():
    db = pitch.load()
    acc = Acc()
    rules = defaultdict(lambda: [0, 0, 0.0])
    feat = defaultdict(lambda: [0, 0, 0.0])
    conc_all = [c for t in db.values() for c in t.get("conc", [])]
    lg = (avg([c[1] for c in conc_all]) or 12.0, avg([c[2] for c in conc_all]) or 4.2)
    # síla týmu: kolik střel povoluje soupeř obecně / kolik povoluje náš tým (> 1 = náš tým je silnější)
    def shots_ratio(team_k, opp_k, date):
        t_conc = [c[1] for c in (db.get(team_k) or {}).get("conc", []) if c[0] < date][:10]
        o_conc = [c[1] for c in (db.get(opp_k) or {}).get("conc", []) if c[0] < date][:10]
        if len(t_conc) < 4 or len(o_conc) < 4:
            return None
        return avg(o_conc) / max(1.0, avg(t_conc))
    print(f"týmů {len(db)}, liga ⌀ {lg[0]:.1f} střel / {lg[1]:.1f} na bránu povolených")
    n_obs = 0
    for tkey, t in db.items():
        for pid, d in t["players"].items():
            starts = sorted([(g[0], g[3]) for g in d["games"] if g[3]["start"] and g[3]["min"] >= 45], key=lambda x: x[0])
            for i in range(8, len(starts)):
                date, g = starts[i]
                prev = [x[1] for x in starts[:i]]
                if not date:
                    continue
                n_obs += 1
                opp = db.get(g.get("opp")) or {}
                oc = [c for c in opp.get("conc", []) if c[0] < date][:15]
                ratio = shots_ratio(tkey, g.get("opp"), date)
                fac = ({"shots": min(1.3, max(0.75, avg([c[1] for c in oc]) / lg[0])),
                        "sot": min(1.35, max(0.7, avg([c[2] for c in oc]) / lg[1]))} if len(oc) >= 4 else {"shots": 1.0, "sot": 1.0})
                mins = avg([x["min"] for x in prev[-5:]])
                rest = _days(starts[i - 1][0], date)
                early3 = any(x["min"] < 60 for x in prev[-3:])
                full70 = sum(1 for x in prev if x["min"] >= 75) / len(prev) >= 0.7
                for mk, key, k, fk in MARKETS:
                    vals = [x[key] for x in prev]
                    hit = int(g[key] >= k)
                    n, ok = len(vals), sum(1 for v in vals if v >= k)
                    last5 = [v >= k for v in vals[-5:]]
                    ok5 = sum(last5)
                    last2_fail = not last5[-1] and not last5[-2]
                    lam = avg(vals)
                    if fk is None:  # fauly / karty: jen Poisson a hit rate
                        for m, p in {"Poisson sezóna": pois_ge(lam, k), "hit rate sezóna": (ok + 0.5) / (n + 1),
                                     "hit rate posl. 10": (sum(1 for v in vals[-10:] if v >= k) + 0.5) / 11}.items():
                            acc.append((mk, m, min(0.99, max(0.01, p)), hit))
                        pf = pois_ge(lam, k)
                        for name, cond in (("Poisson ≥ 75 %", pf >= 0.75), ("Poisson 60–75 %", 0.60 <= pf < 0.75),
                                           ("hit rate sezóna ≥ 80 % a 8+ startů", ok / n >= 0.80)):
                            if cond:
                                r = rules[(mk, name)]
                                r[0] += 1; r[1] += hit; r[2] += pf
                        continue
                    p_pois_f = pois_ge(lam * math.sqrt(fac[fk]), k)
                    cur = min({"Gól": 0.65, "1+ střela na bránu": 0.85, "2+ střely na bránu": 0.75, "3+ střely": 0.80}.get(mk, 0.95),
                              0.45 * (ok + 0.5) / (n + 1) + 0.25 * (ok5 + 0.5) / 6 + 0.30 * p_pois_f)
                    per90 = sum(vals) / max(1, sum(x["min"] for x in prev)) * 90
                    lam10 = avg(vals[-10:])
                    methods = {
                        "dnešní model": cur,
                        "hit rate sezóna": (ok + 0.5) / (n + 1),
                        "hit rate posl. 5": (ok5 + 0.5) / 6,
                        "hit rate posl. 10": (sum(1 for v in vals[-10:] if v >= k) + 0.5) / 11,
                        "Poisson sezóna": pois_ge(lam, k),
                        "Poisson sezóna + soupeř": pois_ge(lam * fac[fk], k),
                        "Poisson 60 % sezóna + 40 % posl. 10, soupeř": pois_ge((0.6 * lam + 0.4 * lam10) * fac[fk], k),
                        "Poisson na 90 min × minuty + soupeř": pois_ge(per90 * min(90, mins) / 90 * fac[fk], k),
                    }
                    for m, p in methods.items():
                        acc.append((mk, m, min(0.99, max(0.01, p)), hit))
                    # naše pravidla
                    safe = n >= 8 and ok5 >= 4 and not last2_fail
                    for name, cond in (("safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %", safe and cur >= 0.75),
                                       ("safe filtr a model 70–75 %", safe and 0.70 <= cur < 0.75),
                                       ("safe filtr a model 62–70 %", safe and 0.62 <= cur < 0.70),
                                       ("model ≥ 75 % bez filtru formy", cur >= 0.75),
                                       ("forma 5/5 a model ≥ 70 %", ok5 == 5 and cur >= 0.70)):
                        if cond:
                            r = rules[(mk, name)]
                            r[0] += 1; r[1] += hit; r[2] += cur
                    for name, cond in (("soupeř pouští hodně (f>1,1)", fac[fk] > 1.1), ("soupeř pouští málo (f<0,9)", fac[fk] < 0.9),
                                       ("hraje celé zápasy (⌀ ≥ 85 min)", mins >= 85), ("bývá střídán (⌀ < 70 min)", mins < 70),
                                       ("forma posl. 5 nad sezónou o 30 %", avg(vals[-5:]) > 1.3 * lam),
                                       ("forma posl. 5 pod sezónou o 30 %", avg(vals[-5:]) < 0.7 * lam),
                                       ("tým je výrazný favorit (poměr střel > 1,4)", ratio is not None and ratio > 1.4),
                                       ("tým je outsider (poměr střel < 0,7)", ratio is not None and ratio < 0.7),
                                       ("vyrovnaný zápas (0,85–1,15)", ratio is not None and 0.85 <= ratio <= 1.15),
                                       ("únava: od minulého startu ≤ 3 dny", rest is not None and rest <= 3),
                                       ("odpočatý: od minulého startu ≥ 6 dní", rest is not None and rest >= 6),
                                       ("v posl. 3 startech střídán před 60. min", early3),
                                       ("safe filtr + 70 % startů 75+ min + nestřídán brzy", safe and full70 and not early3 and cur >= 0.75),
                                       ("safe filtr a 12+ startů a model ≥ 75 %", safe and n >= 12 and cur >= 0.75)):
                        if cond:
                            f_ = feat[(mk, name)]
                            f_[0] += 1; f_[1] += hit; f_[2] += cur
    print(f"pozorování: {n_obs}")
    return acc, rules, feat


def report(acc, rules, feat):
    out = ["# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)", ""]
    for mk in [m[0] for m in MARKETS]:
        rows = []
        for (mk2, m), a in acc.d.items():
            if mk2 == mk and a["n"]:
                hi = (f"{a['hi_n']} tipů ≥70 %: vyšlo {a['hi_h'] / a['hi_n'] * 100:.0f} % (čekáno {a['hi_p'] / a['hi_n'] * 100:.0f} %)"
                      if a["hi_n"] else "žádné ≥70 %")
                rows.append((a["br"] / a["n"], m, f"- {m}: Brier {a['br'] / a['n']:.4f}, n={a['n']}, četnost {a['h'] / a['n'] * 100:.0f} %; {hi}"))
        if not rows:
            continue
        rows.sort()
        out.append(f"## {mk}")
        out += [r for _, _, r in rows]
        out.append(f"Nejlepší: **{rows[0][1]}**.")
        for meth in ("dnešní model", rows[0][1], "Poisson sezóna + soupeř"):
            out.append(f"Kalibrace – {meth}:")
            for k, (n, h, sp) in sorted(acc.d[(mk, meth)]["bins"].items()):
                if n >= 30:
                    out.append(f"  {k * 10}–{k * 10 + 10} %: n={n}, předpověď {sp / n * 100:.1f} %, vyšlo {h / n * 100:.1f} %")
        out.append("")
    out.append("## Naše pravidla v praxi")
    for (mk, name), (n, h, sp) in sorted(rules.items()):
        if n >= 30:
            out.append(f"- {mk} | {name}: n={n}, vyšlo {h / n * 100:.1f} % (model čekal {sp / n * 100:.1f} %)")
    out.append("\n## Co pomáhá (skutečnost minus dnešní model)")
    for (mk, name), (n, h, sp) in sorted(feat.items()):
        if n >= 200:
            out.append(f"- {mk} | {name}: n={n}, vyšlo {h / n * 100:.1f} %, model {sp / n * 100:.1f} % → {(h - sp) / n * 100:+.1f} b.")
    return "\n".join(out) + "\n"


NAMES = {"1+ střela na bránu": "1+ střela na branku", "2+ střely na bránu": "2+ střely na branku"}


def main():
    import json
    acc, rules, feat = run()
    txt = report(acc, rules, feat)
    cal = {NAMES.get(mk, mk): fit(acc.d[(mk, "Poisson sezóna + soupeř")]["bins"]) for mk, *_ in MARKETS
           if (mk, "Poisson sezóna + soupeř") in acc.d}
    os.makedirs("site", exist_ok=True)
    json.dump(cal, open("site/calib_fotbal.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.makedirs("site", exist_ok=True)
    open("site/backtest_fotbal.md", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
