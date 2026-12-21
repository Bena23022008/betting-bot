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
        for r in rows:
            k = r.get("key")
            if not k:
                continue
            p = r["p"]
            b = next(j for j, (lo, hi) in enumerate(BUCKETS) if lo <= p < hi)
            hit = trhy.outcome(k, g)
            for q in (k[0], "vše"):
                s = stats.setdefault((q, b), [0, 0, 0.0])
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
