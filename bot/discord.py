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
        from .table_image import render_wide
        from .render import h2h_columns
        h2h = m.get("h2h") or []
        png = render_wide(f"{m['home']} vs {m['away']}", f"Datum: {d:%d.%m.%Y %H:%M} · {m['competition']} · posledních 15 zápasů",
                          m["home"], m["away"], m.get("table") or [], h2h, h2h_columns(h2h) if h2h else None)
        return png
    except Exception as e:  # bez Pillow -> textová tabulka
        print(f"  ! obrázek tabulky: {e}")
        return None


def _analysis_png(m):
    try:
        from .table_image import render_analysis
        items = []
        for line in m.get("analysis", []):
            topic, _, text = line.partition(":")
            if not text:
                topic, text = "Rozbor", line
            hl = "tip" if "Tip" in topic else None
            if topic.startswith("H2H"):
                topic, text = "H2H", line.split(":", 1)[1]
            topic = {"Střelci a střely hráčů": "Střelci", "SnB hráčů proti obraně soupeře": "SnB hráčů"}.get(topic.strip(), topic.strip())
            text = text.strip()
            items.append((topic, text[:1].upper() + text[1:], hl))
        tip_rows = [x for x in items if x[2] == "tip"]
        items = [x for x in items if x[2] != "tip"]
        for kind, block, tip, why in m.get("reasons", []):
            items.append((f"{'Safe' if kind == 'safe' else 'Value'} · {block}", f"{tip}: {why}", kind))
        items += tip_rows
        bb = m.get("builder")
        if bb:
            items.append(("Bet builder", f"{' + '.join(bb['legs'])} {bb['stars']}", "bb"))
        return render_analysis("ROZBOR ZÁPASU", items)
    except Exception as e:
        print(f"  ! obrázek rozboru: {e}")
        return None


def match_messages(m):
    """Obrázek tabulky + obrázek rozboru. Vrací seznam (text, [png, …] nebo None)."""
    head = f"**{m['match']}** ({m['competition']}, {_hm(m['kickoff'])})"
    body = "\n".join(m.get("analysis", []))
    bb = m.get("builder")
    if bb:
        body += f"\n🧩 Bet builder: {' + '.join(bb['legs'])} {bb['stars']}"
    png = _png(m) if m.get("table") else None
    if png:
        an = _analysis_png(m)
        if an:
            from .table_image import join_pngs
            return [(head, [join_pngs([png, an])])]
        return [(f"{head}\n{body}"[:LIMIT], [png])]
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
            ] + [
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"files[{i}]\"; filename=\"{name}.png\"\r\n"
                f"Content-Type: image/png\r\n\r\n".encode() + img + b"\r\n"
                for i, (img, name) in enumerate(zip(png, ["tabulka", "rozbor", "obrazek3"]))
            ] + [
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
