"""Zpětný test předpovědí (bot/predikce.py) na sezóně, kterou model neviděl při učení.

Každý zápas: čísla jen z dat před daným dnem (cisla.zpetne, bez sestav) → linky v pásmech 55–95 %
→ vyhodnocení ze skutečných čísel → kalibrace po pásmech a trzích.
  python -m bot.backtest_predikce [sezóna=2627]   → site/backtest_predikce.md + .json
"""
import json
import os
import sys

from . import cisla, fduk, predikce


def trh_goly(preds, rows):
    """Naše % vs. šance z kurzu (průměr sázkovek před zápasem, bez marže) u „víc než 2,5 gólu“: Brierovo skóre (menší = lepší)."""
    n = bm = bt = 0
    for (div, _day, h, a), p in preds.items():
        r = rows.get((div, h, a))
        try:
            o, u = float(r["Avg>2.5"]), float(r["Avg<2.5"])
            y = float(r["FTHG"]) + float(r["FTAG"]) > 2.5
        except (TypeError, ValueError, KeyError):
            continue
        q = (1 / o) / (1 / o + 1 / u)
        m = cisla.zaznam(p)["sance_nad"]["g"]["t"].get("2.5")
        if m is None:
            continue
        n += 1
        bm += (m - y) ** 2
        bt += (q - y) ** 2
    return {"n": n, "model": round(bm / n, 4) if n else None, "kurzy": round(bt / n, 4) if n else None}


def run(sezona="2627", with_rows=False):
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
    return (out, preds, rows) if with_rows else out


def main(argv):
    sezona = argv[0] if argv else "2627"
    res = run(sezona, with_rows=True)
    preds, raw, rows = res if isinstance(res, tuple) else (res, {}, {})
    s = predikce.souhrn(preds)
    tg = trh_goly(raw, rows)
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
    if tg["n"]:
        L += ["", "## Naše % vs. kurzy (víc než 2,5 gólu)", "",
              f"{tg['n']} zápasů, Brierovo skóre (menší = lepší): model {tg['model']}, kurzy {tg['kurzy']}."]
    os.makedirs("site", exist_ok=True)
    open("site/backtest_predikce.md", "w").write("\n".join(L) + "\n")
    json.dump({"sezona": sezona, "souhrn": s, "pasmo_75_85": sub, "goly_vs_kurzy": tg}, open("site/backtest_predikce.json", "w"), ensure_ascii=False, indent=1)
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1:])
