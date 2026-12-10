"""Pošle do Discordu: Top tipy, bet buildery a rozbor každého zápasu s tabulkou (webhook DISCORD_WEBHOOK_URL)."""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

LIMIT = 1900


def _hm(iso):
    return f"{datetime.fromisoformat(iso):%H:%M}"


def _table(m):
    rows = m.get("table") or []
    if not rows:
        return ""
    h, a = m["home"][:10], m["away"][:10]
    out = [f"{'':<15}{h:>10}  {a:>10} {'Σ':>5}"]
    for r in rows:
        if r[1] is None:  # nadpis bloku
            out.append(f"── {r[0]} " + "─" * max(0, 40 - len(r[0])))
        else:
            out.append(f"{r[0]:<15}{r[1]:>10}  {r[2]:>10} {r[3]:>5}")
    return "```\n" + "\n".join(out) + "\n```"


def match_messages(m):
    """Zpráva s tabulkou a hned za ní rozbor (každá zvlášť kvůli limitu Discordu)."""
    head = f"**{m['match']}** ({m['competition']}, {_hm(m['kickoff'])})"
    body = "\n".join(m.get("analysis", []))
    bb = m.get("builder")
    if bb:
        body += f"\n🧩 Bet builder: {' + '.join(bb['legs'])} {bb['stars']}"
    one = f"{head}\n{_table(m)}\n{body}"
    if len(one) <= LIMIT:
        return [one]
    return [f"{head}\n{_table(m)}"[:LIMIT], body[:LIMIT]]


def build_messages(payload, site_url=None):
    day = payload.get("day_label") or f"{datetime.fromisoformat(payload['generated']):%d.%m.%Y}"
    out = []
    head = f"# ⚽ Tipy na {day}"
    if payload.get("warning"):
        head += f"\n⚠️ {payload['warning']}"
    top = payload.get("top", [])
    lines = [head, "## 🏆 Top tipy ⭐⭐⭐"]
    if not top:
        lines.append("Dnes žádný tip se třemi hvězdičkami.")
    for i, t in enumerate(top, 1):
        hits = f" (trefa {t['hits']})" if t.get("hits") else ""
        lines.append(f"**{i}. {t['tip']}** · {t['match']} {_hm(t['kickoff'])}\n   ↳ {t['why']}{hits}")
    if payload.get("builders"):
        lines.append("## 🧩 Bet buildery")
        for b in payload["builders"]:
            lines.append(f"**{b['match']}** {_hm(b['kickoff'])}: {' + '.join(b['legs'])} {b['stars']}")
    if site_url:
        lines.append(f"\nCelý rozbor s tabulkami: {site_url}")
    cur = ""
    for line in lines:
        if len(cur) + len(line) + 1 > LIMIT:
            out.append(cur)
            cur = ""
        cur += line + "\n"
    out.append(cur)
    matches = payload.get("matches", [])
    if matches:
        out.append(f"## 📊 Rozbor zápasů ({len(matches)})")
        for m in matches:
            out += match_messages(m)
    out.append("_Tipy podle statistik, žádná záruka. Sestavy a rozhodčí zkontroluj hodinu před výkopem._")
    return out


def send(payload):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("DISCORD_WEBHOOK_URL není nastavená, Discord přeskakuji.")
        return
    for msg in build_messages(payload, os.environ.get("SITE_URL")):
        body = json.dumps({"content": msg, "username": "Betting asistent"}).encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json",
                                                              "User-Agent": "betting-bot/1.0"})
        for attempt in range(3):
            try:
                urllib.request.urlopen(req, timeout=30).read()
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:  # limit Discordu, chvíli počkat
                    time.sleep(3)
                    continue
                raise
        time.sleep(1.1)
    print("Odesláno do Discordu.")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "site/tips.json"
    with open(path, encoding="utf-8") as f:
        send(json.load(f))
