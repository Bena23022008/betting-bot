"""Vyhodnocení minulých NHL tipů (z data/<den>/hokej.json) podle výsledků v datech MoneyPuck.com.

Bot se z výsledků učí jednoduše a průhledně: když nějaký typ sázky (Gól, Bod, Bez bodu, Střely hráče, Vítěz,
Góly, Střely, Tresty) má aspoň MIN_N vyhodnocených tipů a prodělává (ROI pod -15 %), zpřísní se pro něj
požadovaná výhoda (EDGE_PENALTY). Když prodělává hodně (ROI pod -30 % při aspoň 2×MIN_N tipech), typ se vypne.
"""
import glob
import json
import os
from collections import defaultdict
from datetime import datetime, timedelta

MIN_N = 15
EDGE_PENALTY = 0.05


def _game_row(rows, start):
    """řádek týmu (date YYYYMMDD, gid, …) pro zápas, který začal v čase start (UTC)."""
    us_day = (datetime.fromisoformat(start) - timedelta(hours=6)).strftime("%Y%m%d")
    for r in rows:
        if str(r[0]) == us_day:
            return r
    return None


def settle(pick, players, teams):
    """'win' / 'loss' / 'void' / None (ještě nevíme)."""
    s, start = pick.get("settle"), pick.get("start")
    if not s or not start:
        return None
    row = _game_row(teams.get(s["team"], []), start)
    if not row:
        return None if datetime.fromisoformat(start).timestamp() > datetime.now().timestamp() - 3 * 86400 else "void"
    _, gid, gf, ga, sf, sa, pen, pen_o = row
    t = s["t"]
    if t == "p":
        g = next((x for x in players.get(s["pid"], {}).get("games", []) if x[1] == gid), None)
        if not g:
            return "void"   # hráč nenastoupil
        hit = g[s["i"]] > s["line"]
        return "win" if hit == (s["side"] == "over") else "loss"
    if t == "win":
        if gf == ga:
            return "void"   # rozhodly nájezdy, z dat je nepoznáme
        return "win" if gf > ga else "loss"
    if t == "tot":
        hit = gf + ga > s["line"]
        return "win" if hit == (s["side"] == "over") else "loss"
    if t == "sog":
        val = sf + sa if s["who"] is None else (sf if s["who"] == s["team"] else sa)
        return "win" if val > s["line"] else "loss"
    if t == "pen":
        return "win" if pen >= s["n"] and pen_o >= s["n"] else "loss"
    if t == "pen1":   # jeden tým n+ trestů (řádek je z pohledu s["team"])
        return "win" if pen >= s["n"] else "loss"
    if t == "pent":   # celkem n+ trestů v zápase
        return "win" if pen + pen_o >= s["n"] else "loss"
    return None


def evaluate(hist_dir, players, teams):
    """projde hist_dir/<den>/hokej.json, vrátí (řádky, souhrn po typech)."""
    rows = []
    for path in sorted(glob.glob(os.path.join(hist_dir, "*", "hokej.json"))):
        day = os.path.basename(os.path.dirname(path))
        try:
            picks = json.load(open(path, encoding="utf-8")).get("picks", [])
        except Exception:
            continue
        for c in picks:
            res = settle(c, players, teams)
            odds = c.get("odds") or c.get("min_odds")
            stake = c.get("stake", 4)
            profit = stake * (odds - 1) if res == "win" else -stake if res == "loss" else 0.0
            rows.append({"day": day, "kind": c.get("kind"), "tip": c.get("tip"), "match": c.get("match"),
                         "odds": odds, "stake": stake, "result": res, "profit": round(profit, 2)})
    by = defaultdict(lambda: {"n": 0, "win": 0, "staked": 0.0, "profit": 0.0})
    for r in rows:
        if r["result"] in ("win", "loss"):
            b = by[r["kind"]]
            b["n"] += 1
            b["win"] += r["result"] == "win"
            b["staked"] += r["stake"]
            b["profit"] += r["profit"]
    for b in by.values():
        b["roi"] = b["profit"] / b["staked"] if b["staked"] else 0.0
    return rows, dict(by)


def adjustments(by):
    """typ -> extra požadovaná výhoda (None = typ vypnutý)."""
    adj = {}
    for kind, b in by.items():
        if b["n"] >= 2 * MIN_N and b["roi"] < -0.30:
            adj[kind] = None
        elif b["n"] >= MIN_N and b["roi"] < -0.15:
            adj[kind] = EDGE_PENALTY
    return adj


def markdown(rows, by, adj):
    done = [r for r in rows if r["result"] in ("win", "loss")]
    lines = ["# 🏒 NHL: bilance tipů"]
    if not done:
        return lines[0] + "\nZatím žádný vyhodnocený tip.\n"
    n, w = len(done), sum(r["result"] == "win" for r in done)
    st, pr = sum(r["stake"] for r in done), sum(r["profit"] for r in done)
    lines.append((f"Celkem {n} tipů, vyšlo {w} ({w / n * 100:.0f} %), zisk {pr:+.1f} jednotek z {st:.0f} vsazených "
                  f"(ROI {pr / st * 100:+.0f} %).").replace(".", ",").rstrip(",") + ".")
    lines.append("Podle typu: " + "; ".join(f"{k} {b['win']}/{b['n']}, ROI {b['roi'] * 100:+.0f} %"
                                            for k, b in sorted(by.items(), key=lambda kv: -kv[1]["n"])))
    if adj:
        lines.append("Poučení: " + "; ".join(f"{k} vypnuto (dlouhodobě prodělává)" if v is None
                                             else f"{k} jen s výhodou o {v * 100:.0f} b. vyšší" for k, v in adj.items()))
    last = sorted({r["day"] for r in rows})[-1:]
    for d in last:
        lines.append(f"\n**Poslední den {d}:**")
        for r in rows:
            if r["day"] == d:
                mark = {"win": "✅", "loss": "❌", "void": "➖ (nehrál / nájezdy)"}.get(r["result"], "⏳")
                lines.append(f"{mark} {r['tip']} ({r['match']}), kurz {str(r['odds']).replace('.', ',')}")
    lines.append("_Výsledky: MoneyPuck.com. Jednotka = vklad 1/10._")
    return "\n".join(lines) + "\n"
