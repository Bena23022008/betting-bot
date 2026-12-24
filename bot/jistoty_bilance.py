"""Skutečná bilance tiketů jistot (od 26. 12. 2026) podle kurzů Betana v data/<den>/tikety.json.

Pro zprávu 7. 1.: úspěšnost celých tiketů vedle zisku při 100 Kč. Spuštění:
python -m bot.jistoty_bilance <kořen s data/> [od YYYY-MM-DD]
"""
import os
import sys

from bot import tickets

OD = "2026-12-26"


def collect(root, od=OD):
    rows = []
    base = os.path.join(root, "data")
    for day in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        if day < od:
            continue
        data = tickets.load(os.path.join(base, day, "tikety.json"))
        if not data:
            continue
        legs = data.get("legs") or {}
        for t in data.get("tickets") or []:
            res = tickets.ticket_result(t, legs)
            if res not in ("win", "loss"):
                continue
            stake = float(t.get("stake") or 100)
            ret = tickets.ticket_return(t, legs) or 0.0
            rows.append({"day": day, "odds": round(tickets.ticket_odds(t, legs), 2), "result": res,
                         "stake": stake, "profit": round(ret - stake, 2)})
    return rows


def summary(rows):
    n = len(rows)
    won = sum(r["result"] == "win" for r in rows)
    staked = sum(r["stake"] for r in rows)
    profit = sum(r["profit"] for r in rows)
    return {"n": n, "won": won, "rate": round(won / n, 3) if n else None,
            "profit": round(profit, 2), "roi": round(profit / staked, 3) if staked else None}


if __name__ == "__main__":
    s = summary(collect(sys.argv[1] if len(sys.argv) > 1 else ".", sys.argv[2] if len(sys.argv) > 2 else OD))
    print(f"Tikety jistot: {s['won']}/{s['n']} · zisk {s['profit']:+.0f} Kč · ROI {s['roi']}")
