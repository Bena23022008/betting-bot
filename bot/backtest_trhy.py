"""Zpětný test procent z bot/trhy.py (tabulka „Všechny trhy“ na rozbor.html).

Laťka daná předem (21. 12.): procenta jsou použitelná pro builder, když u sázek s odhadem 80 %+
vyjde skutečnost aspoň 78 % (max. −2 b. pod průměrným odhadem v koši) na ≥ 300 sázkách.
Postup: zápasy aktuální sezóny po datu; pro každý zápas jen z PŘEDCHOZÍCH zápasů spočítá trhy
(stejně jako před výkopem) a porovná s výsledkem. Výstup site/backtest_trhy.md + site/calib_trhy.json.
"""
import json
import os
from datetime import datetime, timezone

from . import trhy

GOALS_HI = 3.0  # čekané góly v zápase, od kterých bereme zápas jako „divoký“
BUCKETS = [(0.0, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.85), (0.85, 0.9), (0.9, 1.01)]


def run(hist):
    trhy._CALIB = {}  # měříme surový model, jinak by se kalibrace kalibrovala sama
    hist = sorted(hist, key=lambda m: m["date"])
    stats = {}  # (q, bucket) -> [n, hits, sum_p]
    for i, m in enumerate(hist):
        prior = [x for x in hist[:i] if x["date"][:10] < m["date"][:10]]
        rows = trhy.compute(prior, m["home"], m["away"])
        if not rows:
            continue
        g = trhy._view([m], m["home"], True)
        if not g:
            continue
        g = g[0]
        glam = next((r.get("lam") for r in rows if (r.get("key") or [])[:2] == ["g", "t"] and r.get("lam") is not None), None)
        for r in rows:
            k = r.get("key")
            if not k:
                continue
            p = r["p"]
            b = next(j for j, (lo, hi) in enumerate(BUCKETS) if lo <= p < hi)
            hit = trhy.outcome(k, g)
            qs = (k[0], "vše") + ((f"{k[0]}_{k[2]}",) if k[0] != "res" else ())
            for q in qs:
                s = stats.setdefault((q, b), [0, 0, 0.0])
                s[0] += 1
                s[1] += hit
                s[2] += p
            # 22. 12. Famalicão–Porto 3:4, 10 karet: drží „karty pod“ i v zápasech s čekanými góly ≥ 3?
            if k[0] == "y" and k[2] == "pod" and p >= 0.8 and glam is not None:
                s = stats.setdefault(("ypod", "hi" if glam >= GOALS_HI else "lo"), [0, 0, 0.0])
                s[0] += 1
                s[1] += hit
                s[2] += p
    return stats


def report(stats):
    names = {"vše": "Všechny trhy", "sot": "Střely na branku", "c": "Rohy", "y": "Žluté", "f": "Fauly", "g": "Góly", "res": "Výsledek / oba dají"}
    lines = ["# Zpětný test – procenta „Všechny trhy“ (bot/trhy.py)", "",
             "Laťka předem: koš 80 %+ musí vyjít aspoň 78 % a max. 2 b. pod odhadem, na ≥ 300 sázkách.", ""]
    calib = {}
    for q in ("vše", "sot", "c", "y", "f", "g", "res"):
        lines += [f"## {names[q]}", "", "| Odhad | Sázek | Čekáno | Vyšlo |", "|---|---|---|---|"]
        for b, (lo, hi) in enumerate(BUCKETS):
            s = stats.get((q, b))
            if not s or not s[0]:
                continue
            n, h, sp = s
            lines.append(f"| {lo * 100:.0f}–{min(hi, 1) * 100:.0f} % | {n} | {sp / n * 100:.1f} % | {h / n * 100:.1f} % |")
            calib.setdefault(q, {})[f"{lo:.2f}"] = {"n": n, "p": round(sp / n, 4), "real": round(h / n, 4)}
        lines.append("")
    lines += ["## Žluté pod (80 %+) podle čekaných gólů", "",
              f"Laťka předem: když zápasy s ⌀ gólů ≥ {GOALS_HI:g} vyjdou o 4+ b. pod odhadem na ≥ 200 sázkách → srážka.", "",
              "| Zápasy | Sázek | Čekáno | Vyšlo |", "|---|---|---|---|"]
    for gk, name in (("lo", f"⌀ gólů < {GOALS_HI:g}"), ("hi", f"⌀ gólů ≥ {GOALS_HI:g}")):
        s = stats.get(("ypod", gk))
        if s and s[0]:
            lines.append(f"| {name} | {s[0]} | {s[2] / s[0] * 100:.1f} % | {s[1] / s[0] * 100:.1f} % |")
            calib.setdefault("ypod_goly", {})[gk] = {"n": s[0], "p": round(s[2] / s[0], 4), "real": round(s[1] / s[0], 4)}
    lines.append("")
    for q in sorted({q for q, _ in stats if isinstance(q, str) and "_" in q and q != "ypod"}):
        for b, (lo, hi_) in enumerate(BUCKETS):
            st = stats.get((q, b))
            if st and st[0]:
                calib.setdefault(q, {})[f"{lo:.2f}"] = {"n": st[0], "p": round(st[2] / st[0], 4), "real": round(st[1] / st[0], 4)}
    side_rows = [(q, b) for q in ("y_pod", "y_nad", "c_pod", "c_nad", "sot_pod", "sot_nad", "f_pod", "f_nad", "g_pod", "g_nad")
                 for b in (3, 4, 5) if stats.get((q, b))]
    if side_rows:
        lines += ["## 80 %+ podle strany (nad / pod)", "", "| Trh | Sázek | Čekáno | Vyšlo |", "|---|---|---|---|"]
        for q in dict.fromkeys(q for q, _ in side_rows):
            ss = [stats[(q, b)] for b in (3, 4, 5) if stats.get((q, b))]
            n = sum(x[0] for x in ss)
            lines.append(f"| {q} | {n} | {sum(x[2] for x in ss) / n * 100:.1f} % | {sum(x[1] for x in ss) / n * 100:.1f} % |")
        lines.append("")
    hi = [stats.get(("vše", b)) for b in (3, 4, 5)]
    n = sum(s[0] for s in hi if s)
    if n:
        real = sum(s[1] for s in hi if s) / n
        exp = sum(s[2] for s in hi if s) / n
        ok = n >= 300 and real >= 0.78 and real >= exp - 0.02
        lines += [f"**Koš 80 %+: {n} sázek, čekáno {exp * 100:.1f} %, vyšlo {real * 100:.1f} % → {'PROŠLO' if ok else 'NEPROŠLO'} laťkou.**", ""]
        calib["verdict"] = {"n": n, "expected": round(exp, 4), "real": round(real, 4), "pass": ok}
    return "\n".join(lines), calib


def main():
    from . import fduk
    hist = fduk.history(datetime.now(timezone.utc))
    md, calib = report(run(hist))
    os.makedirs("site", exist_ok=True)
    with open("site/backtest_trhy.md", "w", encoding="utf-8") as f:
        f.write(md)
    with open("site/calib_trhy.json", "w", encoding="utf-8") as f:
        json.dump(calib, f, ensure_ascii=False, indent=1)
    print(md)


if __name__ == "__main__":
    main()
