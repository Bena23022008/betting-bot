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
    out = [f"{'':<15}{h:>10}  {a:>10}"]
    for r in rows:
        if r[1] is None:  # nadpis bloku
            out.append(f"── {r[0]} " + "─" * max(0, 40 - len(r[0])))
        elif r[2] is None:  # safe / value tip
            out.append(f"{r[0]:<15}{r[1]}")
        else:
            out.append(f"{r[0][:15]:<15}{r[1]:>10}  {r[2]:>10}")
    return "```\n" + "\n".join(out) + "\n```"


def _png(m):
    try:
        from .table_image import render_png
        d = datetime.fromisoformat(m["kickoff"])
        h2h_img = None
        if m.get("h2h"):
            from .table_image import render_h2h
            from .render import h2h_columns
            h2h_img = render_h2h(m["h2h"], h2h_columns(m["h2h"]), 680)
        png = render_png(f"{m['home']} vs {m['away']}", f"Datum: {d:%d.%m.%Y %H:%M} · {m['competition']} · posl. 15 zápasů",
                         m["home"], m["away"], m.get("table") or [], h2h_img.width if h2h_img else 0)
        if h2h_img:
            from .table_image import stack_png
            png = stack_png(png, h2h_img)
        return png
    except Exception as e:  # bez Pillow -> textová tabulka
        print(f"  ! obrázek tabulky: {e}")
        return None


def match_messages(m):
    """Obrázek tabulky (styl Excelu) + rozbor. Vrací seznam (text, png nebo None)."""
    head = f"**{m['match']}** ({m['competition']}, {_hm(m['kickoff'])})"
    body = "\n".join(m.get("analysis", []))
    bb = m.get("builder")
    if bb:
        body += f"\n🧩 Bet builder: {' + '.join(bb['legs'])} {bb['stars']}"
    png = _png(m) if m.get("table") else None
    if png:
        return [(f"{head}\n{body}"[:LIMIT], png)]
    one = f"{head}\n{_table(m)}\n{body}"
    if len(one) <= LIMIT:
        return [(one, None)]
    return [(f"{head}\n{_table(m)}"[:LIMIT], None), (body[:LIMIT], None)]


def build_messages(payload, site_url=None):
    one = int(os.environ.get("DISCORD_MAX_MATCHES") or 0)
    if one:  # ladění vzhledu: jen prvních N zápasů, bez souhrnu
        ms = sorted(payload.get("matches", []), key=lambda m: -len(m.get("tips", [])))[:one]
        return [x for m in ms for x in match_messages(m)]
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
    out = [(x, None) for x in out]
    matches = payload.get("matches", [])
    if matches:
        out.append((f"## 📊 Rozbor zápasů ({len(matches)})", None))
        for m in matches:
            out += match_messages(m)
    out.append(("_Tipy podle statistik, žádná záruka. Sestavy a rozhodčí zkontroluj hodinu před výkopem._", None))
    return out


def send(payload):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("DISCORD_WEBHOOK_URL není nastavená, Discord přeskakuji.")
        return
    for msg, png in build_messages(payload, os.environ.get("SITE_URL")):
        payload_json = {"content": msg, "username": "Betting asistent"}
        if png:
            boundary = "----bettingbot7MA4YWxkTrZu0gW"
            parts = [
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
                f"Content-Type: application/json\r\n\r\n".encode() + json.dumps(payload_json).encode() + b"\r\n",
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"files[0]\"; filename=\"tabulka.png\"\r\n"
                f"Content-Type: image/png\r\n\r\n".encode() + png + b"\r\n",
                f"--{boundary}--\r\n".encode(),
            ]
            data, ctype = b"".join(parts), f"multipart/form-data; boundary={boundary}"
        else:
            data, ctype = json.dumps(payload_json).encode(), "application/json"
        req = urllib.request.Request(url, data=data, headers={"Content-Type": ctype, "User-Agent": "betting-bot/1.0"})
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
