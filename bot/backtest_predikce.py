"""Zpětný test předpovědí (bot/predikce.py) na sezóně, kterou model neviděl při učení.

Každý zápas: čísla jen z dat před daným dnem (cisla.zpetne, bez sestav) → linky v pásmech 55–95 %
→ vyhodnocení ze skutečných čísel → kalibrace po pásmech a trzích.
  python -m bot.backtest_predikce [sezóna=2627]   → site/backtest_predikce.md + .json
"""
import json
import os
import sys

from . import cisla, fduk, predikce


def run(sezona="2627"):
    preds = cisla.zpetne((sezona,))
    rows = {}
    for div in fduk.LEAGUES:
        try:
            for r in fduk._csv(f"{fduk.BASE}/mmz4281/{sezona}/{div}.csv"):
                rows[(div, r["HomeTeam"], r["AwayTeam"])] = r
        except Exception as e:
            print(f"  ! {div}: {e}")
    out = []
    for (div, day, h, a), p in preds.items():
        rec = cisla.zaznam(p, div=div, den=day, domaci=h, hoste=a)
        out += predikce.vyhodnot(predikce.vyber(rec), rows)
    return out


def main(argv):
    sezona = argv[0] if argv else "2627"
    preds = run(sezona)
    s = predikce.souhrn(preds)
    zapasy = len({(x["div"], x["domaci"], x["hoste"]) for x in preds})
    L = [f"# Zpětný test předpovědí – sezóna {sezona} (model ji při učení neviděl)", "",
         f"{zapasy} zápasů, {sum('vyslo' in x for x in preds)} vyhodnocených předpovědí.", "",
         "| pásmo | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
    L += [f"| {k} | {n} | {e:.1%} | {w:.1%} |" for k, (n, e, w) in s["pasma"].items()]
    L += ["", "| trh | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
    L += [f"| {predikce.NAZEV.get(k, k)} | {n} | {e:.1%} | {w:.1%} |" for k, (n, e, w) in s["trhy"].items()]
    # trh × pásmo 75–85 % (hlavní pásmo pro uživatele)
    sub = predikce.souhrn([x for x in preds if x["pasmo"] == "75–85 %"])
    L += ["", "## Pásmo 75–85 % podle trhu", "", "| trh | počet | čekali jsme | vyšlo |", "|---|---|---|---|"]
    L += [f"| {predikce.NAZEV.get(k, k)} | {n} | {e:.1%} | {w:.1%} |" for k, (n, e, w) in sub["trhy"].items()]
    os.makedirs("site", exist_ok=True)
    open("site/backtest_predikce.md", "w").write("\n".join(L) + "\n")
    json.dump({"sezona": sezona, "souhrn": s, "pasmo_75_85": sub}, open("site/backtest_predikce.json", "w"), ensure_ascii=False, indent=1)
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1:])
