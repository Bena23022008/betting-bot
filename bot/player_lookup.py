"""Sezónní čísla vybraných hráčů z cache PitchAPI (průměr na zápas v základní sestavě).
Použití: BOT_PLAYERS="Foden,Cherki" python -m bot.player_lookup

Navíc (od 19. 12. 2026):
 - rozdělení podle síly obrany soupeře (silná / střední / slabá podle střel na bránu, které soupeř
   v průměru dovolí – třetiny všech týmů v cache),
 - rotace a únava: jak často hráč nastoupil v základu, když měl tým od minulého zápasu ≤ 3 dny, a jinak.
"""
import os
import unicodedata
from datetime import date

from . import pitch


def _n(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def defence_buckets(db):
    """{klíč týmu: "silná"/"střední"/"slabá"} podle průměru střel na bránu, které tým dovolí (min. 5 zápasů)."""
    avgs = {k: sum(c[2] for c in t["conc"]) / len(t["conc"]) for k, t in db.items() if len(t["conc"]) >= 5}
    if len(avgs) < 6:
        return {}, avgs
    vals = sorted(avgs.values())
    lo, hi = vals[len(vals) // 3], vals[2 * len(vals) // 3]
    return {k: ("silná" if v <= lo else "slabá" if v >= hi else "střední") for k, v in avgs.items()}, avgs


def _d(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def rest_split(team, d):
    """Start v základu po krátkém odpočinku (≤ 3 dny od minulého zápasu týmu) vs. normálně."""
    dates = sorted({_d(c[0]) for c in team["conc"] if _d(c[0])})
    played = {_d(g[0]): g[3] for g in d["games"] if _d(g[0])}
    short, normal = [0, 0], [0, 0]
    for prev, cur in zip(dates, dates[1:]):
        bucket = short if (cur - prev).days <= 3 else normal
        bucket[1] += 1
        g = played.get(cur)
        if g and g["start"]:
            bucket[0] += 1
    return short, normal


def main():
    wanted = [_n(x.strip()) for x in os.environ.get("BOT_PLAYERS", "").split(",") if x.strip()]
    db = pitch.load()
    buckets, _ = defence_buckets(db)
    for t in db.values():
        for d in t["players"].values():
            name = _n(d["name"])
            if not any(w in name for w in wanted):
                continue
            starts = [g[3] for g in d["games"] if g[3]["start"] and g[3]["min"] >= 45]
            if not starts:
                continue
            n = len(starts)
            avg = lambda k: sum((g.get(k) or 0) for g in starts) / n
            hit = lambda k, x: sum(1 for g in starts if (g.get(k) or 0) >= x)
            print(f"{d['name']} ({t['name']}): starty {n} | střely {avg('shots'):.1f} (1+ {hit('shots',1)}/{n}, 2+ {hit('shots',2)}/{n}, 3+ {hit('shots',3)}/{n})"
                  f" | na bránu {avg('sot'):.1f} (1+ {hit('sot',1)}/{n}) | fauly {avg('fouls'):.1f} (1+ {hit('fouls',1)}/{n})"
                  f" | góly {sum(g['goals'] for g in starts)} | posl. 5 střely {[g['shots'] for g in starts[:5]]}")
            if buckets:
                parts = []
                for b in ("silná", "střední", "slabá"):
                    sub = [g for g in starts if buckets.get(g["opp"]) == b]
                    if sub:
                        k = len(sub)
                        parts.append(f"{b} obrana ({k}): na bránu 1+ {sum(1 for g in sub if g['sot'] >= 1)}/{k}, "
                                     f"střely 2+ {sum(1 for g in sub if g['shots'] >= 2)}/{k}")
                print("    podle soupeře: " + " | ".join(parts))
            short, normal = rest_split(t, d)
            if short[1]:
                print(f"    rotace: v základu po ≤3 dnech odpočinku {short[0]}/{short[1]}, jinak {normal[0]}/{normal[1]}")


if __name__ == "__main__":
    main()
