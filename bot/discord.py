"""Pošle Top tipy do Discordu přes webhook (URL v proměnné DISCORD_WEBHOOK_URL)."""
import json
import os
import sys
import urllib.request
from datetime import datetime


def build_messages(payload, site_url=None):
    top = payload.get("top", [])
    gen = datetime.fromisoformat(payload["generated"])
    head = f"**⚽ Top tipy na {payload.get('day_label') or f'{gen:%d.%m.%Y}'}**"
    if payload.get("warning"):
        head += f"\n⚠️ {payload['warning']}"
    if not top:
        return [head + "\nDnes žádný zápas nesplnil pravidla."]
    lines = [head]
    for i, t in enumerate(top, 1):
        k = datetime.fromisoformat(t["kickoff"])
        lines.append(f"**{i}. {t['tip']}** · {t['match']} ({t['competition']}, {k:%d.%m. %H:%M})\n   ↳ {t['why']}")
    if site_url:
        lines.append(f"\nCelý rozbor: {site_url}")
    lines.append("_Jen tipy, žádná záruka. Sázej s rozumem._")
    # Discord má limit 2000 znaků na zprávu
    msgs, cur = [], ""
    for line in lines:
        if len(cur) + len(line) + 1 > 1900:
            msgs.append(cur)
            cur = ""
        cur += line + "\n"
    msgs.append(cur)
    return msgs


def send(payload):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("DISCORD_WEBHOOK_URL není nastavená, Discord přeskakuji.")
        return
    for msg in build_messages(payload, os.environ.get("SITE_URL")):
        body = json.dumps({"content": msg, "username": "Betting asistent"}).encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json",
                                                              "User-Agent": "betting-bot/1.0"})
        urllib.request.urlopen(req, timeout=30).read()
    print("Odesláno do Discordu.")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "site/tips.json"
    with open(path, encoding="utf-8") as f:
        send(json.load(f))
