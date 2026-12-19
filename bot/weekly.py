"""Týdenní report (neděle večer) + hlídání rozpočtu.

Použití: python -m bot.weekly <složka s data/> [den konce týdne YYYY-MM-DD]
 - posledních 7 dní z data/*/tikety.json: tikety ✅/❌, zisk, co fungovalo a co ne (typy sázek),
 - měsíc: vsazeno, zisk a porovnání s rozpočtem (data/rozpocet.json {"mesicni_rozpocet": 3000}),
 - uloží data/tyden/<den>.md a pošle do Discordu (WEEKLY_SEND=1).
"""
import os
import sys
from collections import defaultdict
from datetime import date, timedelta

from .bilance_web import collect
from .notify import post_text
from .tickets import category, load, ticket_odds, ticket_result

DEFAULT_BUDGET = 3000


def money(days):
    stake = ret = 0.0
    for d in days:
        for t in d.get("tickets") or []:
            res = ticket_result(t, d["legs"])
            if res is None or t.get("placed") is False:
                continue
            s = float(t.get("stake") or 100)
            stake += s
            ret += s * ticket_odds(t, d["legs"]) if res == "win" else 0
    return stake, ret - stake


def budget_status(root, days, today):
    cfg = load(os.path.join(root, "data", "rozpocet.json")) or {}
    budget = float(cfg.get("mesicni_rozpocet") or DEFAULT_BUDGET)
    month = [d for d in days if d["day"][:7] == today.isoformat()[:7]]
    stake, profit = money(month)
    level = "ok"
    if profit <= -0.5 * budget:
        level = "stop"
    elif profit <= -0.3 * budget:
        level = "pozor"
    return {"budget": budget, "stake": stake, "profit": profit, "level": level}


def budget_line(b):
    base = f"Měsíc: vsazeno {b['stake']:.0f} Kč, zisk {b['profit']:+.0f} Kč (rozpočet {b['budget']:.0f} Kč)."
    if b["level"] == "stop":
        return "🛑 " + base + " Prohra je přes polovinu měsíčního rozpočtu – doporučuju do konce měsíce pauzu nebo menší vklady."
    if b["level"] == "pozor":
        return "⚠️ " + base + " Prohra je přes 30 % rozpočtu – zvaž menší vklady."
    return "💰 " + base


def report(root, end=None, send=False):
    end = date.fromisoformat(end) if end else date.today()
    start = end - timedelta(days=6)
    all_days = collect(root)
    week = [d for d in all_days if start.isoformat() <= d["day"] <= end.isoformat()]
    lines = [f"📅 **Týdenní report {start:%d. %m.} – {end:%d. %m. %Y}**"]
    if not week:
        lines.append("Tento týden žádné tikety.")
    else:
        by = defaultdict(lambda: [0, 0])
        cats = defaultdict(lambda: [0, 0])
        for d in week:
            for t in d.get("tickets") or []:
                r = ticket_result(t, d["legs"])
                if r:
                    by[t.get("name") or "?"][0] += 1
                    by[t.get("name") or "?"][1] += r == "win"
            for leg in d["legs"].values():
                if leg.get("result") in ("win", "loss"):
                    c = cats[category(leg)]
                    c[0] += 1
                    c[1] += leg["result"] == "win"
        stake, profit = money(week)
        lines.append(f"Zisk za týden: **{profit:+.0f} Kč** (vsazeno {stake:.0f} Kč).")
        lines.append("Tikety: " + ", ".join(f"{k} {v[1]}/{v[0]}" for k, v in by.items()))
        good = sorted([(v[1] / v[0], k, v) for k, v in cats.items() if v[0] >= 2], reverse=True)
        if good:
            lines.append("✅ Fungovalo: " + ", ".join(f"{k} {v[1]}/{v[0]}" for r, k, v in good[:3] if r >= 0.75))
            bad = [f"{k} {v[1]}/{v[0]}" for r, k, v in good[::-1][:3] if r < 0.7]
            if bad:
                lines.append("❌ Nefungovalo (méně sázet): " + ", ".join(bad))
        legs_n = sum(v[0] for v in cats.values())
        legs_w = sum(v[1] for v in cats.values())
        lines.append(f"Nohy celkem {legs_w}/{legs_n}.")
    lines.append(budget_line(budget_status(root, all_days, end)))
    lines.append("Celá bilance: https://bena23022008.github.io/betting-bot/bilance.html · Žádná záruka.")
    text = "\n".join(lines)
    os.makedirs(os.path.join(root, "data", "tyden"), exist_ok=True)
    with open(os.path.join(root, "data", "tyden", f"{end.isoformat()}.md"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    if send:
        post_text(text)
    return text


if __name__ == "__main__":
    report(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None, send=os.environ.get("WEEKLY_SEND", "0") == "1")
