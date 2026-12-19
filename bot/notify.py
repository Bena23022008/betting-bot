"""Krátká textová zpráva do Discordu (webhook DISCORD_WEBHOOK_URL), rozdělená po 1900 znacích."""
import json
import os
import time
import urllib.error
import urllib.request


def post_text(text):
    from .config import DISCORD_ENABLED
    if not DISCORD_ENABLED and os.environ.get("DISCORD_FORCE") != "1":
        print("Discord je vypnutý (config.DISCORD_ENABLED), zpráva jen do logu a na web:\n" + text)
        return False
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("DISCORD_WEBHOOK_URL není nastavená, zpráva jen do logu:\n" + text)
        return False
    chunks, cur = [], ""
    for line in text.splitlines(keepends=True):
        if len(cur) + len(line) > 1900:
            chunks.append(cur)
            cur = ""
        cur += line
    if cur.strip():
        chunks.append(cur)
    for c in chunks:
        req = urllib.request.Request(url, data=json.dumps({"content": c, "username": "Betting asistent"}).encode(),
                                     headers={"Content-Type": "application/json", "User-Agent": "betting-bot/1.0"})
        for _ in range(3):
            try:
                urllib.request.urlopen(req, timeout=30).read()
                break
            except urllib.error.HTTPError as e:
                if e.code != 429:
                    raise
                time.sleep(3)
        time.sleep(1.1)
    print("Odesláno do Discordu.")
    return True
