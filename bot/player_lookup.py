"""Sezónní čísla vybraných hráčů z cache PitchAPI (průměr na zápas v základní sestavě).
Použití: BOT_PLAYERS="Foden,Cherki" python -m bot.player_lookup"""
import os
import unicodedata

from . import pitch


def _n(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def main():
    wanted = [_n(x.strip()) for x in os.environ.get("BOT_PLAYERS", "").split(",") if x.strip()]
    db = pitch.load()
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


if __name__ == "__main__":
    main()
