"""Zkouška fotbalového agenta: jeho odhad vedle čísla modelu, zapsaný před výkopem (pravidla v ai/AGENT.md).

  python -m bot.agent novy 2026-12-26 E0      založí ai/odhady/<den>.json s čísly modelu (po python -m bot.cisla)
  python -m bot.agent zkontroluj 2026-12-26   ověří zápis agenta
  python -m bot.agent vyhodnot                kdo byl blíž, přes všechny dny → site/agent.md
"""
import glob
import json
import os
import random
import re
import sys

from .model import NAMES, STATS

DIR = os.path.join("ai", "odhady")
MAX_CHANGE = 0.20
NEED = 200


def _path(day):
    return os.path.join(DIR, f"{day}.json")


def novy(day, divs, src="site/cisla.json"):
    if os.path.exists(_path(day)):
        raise SystemExit(f"{_path(day)} už existuje, nepřepisuji")
    with open(src, encoding="utf-8") as f:
        zs = [z for z in json.load(f) if z["den"] == day and z["div"] in divs]
    out = [{"div": z["div"], "domaci": z["domaci"], "hoste": z["hoste"], "rozhodci": z["rozhodci"],
            "model": {s: [z["cekame"][s]["h"], z["cekame"][s]["a"]] for s in STATS}, "agent": {}, "duvody": [], "zdroje": []} for z in zs]
    os.makedirs(DIR, exist_ok=True)
    with open(_path(day), "w", encoding="utf-8") as f:
        json.dump({"den": day, "zapasy": out}, f, ensure_ascii=False, indent=1)
    print(f"{len(out)} zápasů → {_path(day)}")


def odhad(z):
    """Čísla agenta po doplnění: co nezměnil, má od modelu; mimo branku = střely − na branku."""
    a = {s: list(z["agent"].get(s, z["model"][s])) for s in STATS}
    if "s" in z["agent"] or "sot" in z["agent"]:
        a["off"] = [round(a["s"][i] - a["sot"][i], 2) for i in (0, 1)]
    return a


def chyby(data):
    out = []
    for z in data["zapasy"]:
        name = f"{z['domaci']} – {z['hoste']}"
        if z["agent"] and not (z["duvody"] and z["zdroje"]):
            out.append(f"{name}: změna bez důvodu nebo zdroje")
        for s, v in z["agent"].items():
            if s not in STATS or s == "off" or len(v) != 2:
                out.append(f"{name}: neznámé číslo {s}")
                continue
            for x, m in zip(v, z["model"][s]):
                if abs(x / m - 1) > MAX_CHANGE + 1e-9:
                    out.append(f"{name}: {NAMES[s]} {m} → {x} je změna o víc než 20 %")
    return out


def rozdily(files, results):
    """[(zápas, stat, strana, model, agent, skutečnost)] jen pro změněná čísla. results: {(div, den, d, h): {stat: (h, a)}}"""
    out = []
    for data in files:
        for z in data["zapasy"]:
            y = results.get((z["div"], data["den"], z["domaci"], z["hoste"]))
            if not y:
                continue
            a = odhad(z)
            for s in STATS:
                if s == "off" or s not in y:  # mimo branku je jen rozdíl dvou jiných čísel, nepočítat dvakrát
                    continue
                for i in (0, 1):
                    if abs(a[s][i] - z["model"][s][i]) > 1e-9:
                        out.append((f"{data['den']} {z['domaci']} – {z['hoste']}", s, i, z["model"][s][i], a[s][i], y[s][i]))
    return out


def shrnuti(rows, n_boot=2000):
    """Rozdíl relativní chyby (agent − model); záporný = agent je blíž. Losují se celé zápasy."""
    by = {}
    for z, s, i, m, a, y in rows:
        by.setdefault(z, []).append((abs(a - y) - abs(m - y)) / m)
    if not by:
        return None
    keys, rnd = list(by), random.Random(1)
    mean = lambda ks: sum(sum(by[k]) for k in ks) / sum(len(by[k]) for k in ks)
    bs = sorted(mean([rnd.choice(keys) for _ in keys]) for _ in range(n_boot))
    return {"n": len(rows), "zapasu": len(keys), "agent_bliz": sum(abs(a - y) < abs(m - y) for *_, m, a, y in rows),
            "rozdil": mean(keys), "interval": (bs[int(0.025 * n_boot)], bs[int(0.975 * n_boot)])}


def vyhodnot():
    from .fduk import LEAGUES
    from .model_data import load, seasons
    files = []
    for p in sorted(glob.glob(os.path.join(DIR, "*.json"))):
        with open(p, encoding="utf-8") as f:
            files.append(json.load(f))
    rows = rozdily(files, {(g["div"], g["day"], g["h"], g["a"]): g["y"] for g in load(seasons()[-1:], LEAGUES)})
    r = shrnuti(rows)
    if not r:
        print("Zatím žádný odehraný zápas s odhadem agenta.")
        return
    lo, hi = r["interval"]
    ok = r["n"] >= NEED and hi < 0
    L = ["# Agent proti modelu", "", f"Změněných čísel: {r['n']} ve {r['zapasu']} zápasech. Agent byl blíž u {r['agent_bliz']}.",
         f"Rozdíl chyby (agent − model): {r['rozdil'] * 100:+.1f} %, interval {lo * 100:+.1f} až {hi * 100:+.1f} %. Záporné = agent je přesnější.",
         f"Verdikt: {'agent je prokazatelně přesnější' if ok else f'zatím neprokázáno (potřeba {NEED} čísel a celý interval pod nulou)'}.", "",
         "| Zápas | Číslo | Model | Agent | Skutečnost | Blíž |", "|---|---|---|---|---|---|"]
    for z, s, i, m, a, y in rows:
        L.append(f"| {z} | {NAMES[s]}, {'domácí' if i == 0 else 'hosté'} | {m} | {a} | {y:g} | {'agent' if abs(a - y) < abs(m - y) else 'model'} |")
    md = re.sub(r"(\d)\.(\d)", r"\1,\2", "\n".join(L)) + "\n"
    os.makedirs("site", exist_ok=True)
    with open("site/agent.md", "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


def main(args):
    if args[:1] == ["novy"]:
        novy(args[1], args[2:] or ["E0"])
    elif args[:1] == ["zkontroluj"]:
        with open(_path(args[1]), encoding="utf-8") as f:
            data = json.load(f)
        bad = chyby(data)
        print("\n".join(bad) or f"V pořádku, {len(data['zapasy'])} zápasů, změněných čísel {sum(2 * len(z['agent']) for z in data['zapasy'])}")
        if bad:
            raise SystemExit(1)
    elif args[:1] == ["vyhodnot"]:
        vyhodnot()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
