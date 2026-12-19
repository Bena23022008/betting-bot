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
    if m.get("players"):
        try:
            from .table_image import render_players
            d = datetime.fromisoformat(m["kickoff"])
            pl = m["players"]
            from .names import full_name
            return render_players(f"{full_name(m['home'])} vs {full_name(m['away'])}", f"Datum: {d:%d.%m.%Y %H:%M} · {m['competition']} · hráči v základu",
                                  full_name(m["home"]), full_name(m["away"]), pl.get("home", []), pl.get("away", []))
        except Exception as e:
            print(f"  ! obrázek hráčů: {e}")
            return None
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
            hl = "tip" if "tip" in topic.lower() else None
            if topic.startswith("H2H"):
                topic, text = "H2H", line.split(":", 1)[1]
            topic = {"Střelci a střely hráčů": "Střelci", "SnB hráčů proti obraně soupeře": "SnB hráčů"}.get(topic.strip(), topic.strip())
            text = text.strip()
            items.append((topic, text[:1].upper() + text[1:], hl))
        tip_rows = [x for x in items if x[2] == "tip"]
        items = [x for x in items if x[2] != "tip"]
        ai = m.get("ai") or {}
        if ai.get("missing"):
            items.append(("AI rozbor", "Pro tento zápas AI rozbor nedodala, tipy jsou jen ze statistik.", "ai"))
        if ai.get("summary"):
            items.append(("AI · shrnutí", ai["summary"], "ai"))
        if ai.get("form"):
            items.append(("AI · forma", ai["form"], "ai"))
        if ai.get("news"):
            items.append(("AI · zprávy", "\n".join("• " + n for n in ai["news"]), "ai"))
        for d in ai.get("dropped") or []:
            items.append((f"AI vyřadila · {d['block']}", f"{d['tip']}: {d['reason']}", "drop"))
        for x in m.get("reasons", []):
            src = f"{x['book']} {x['odds']}" if x.get("real") else f"~{x['odds']} odhad"
            items.append((f"{'Safe' if x['kind'] == 'safe' else 'Value'} · {x['block']}", f"{x['tip']} ({src}): {x['why']}", x["kind"]))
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
    png = _png(m) if (m.get("table") or m.get("players")) else None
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


def block_messages(payload, block, site_url=None):
    """Jen tipy z jednoho bloku (např. Střelci) – doplnění k už odeslaným zápasům, bez opakování tabulek."""
    day = payload.get("day_label") or ""
    lines = [f"# ⚽ {block} na {day} (doplnění)"]
    n = 0
    for m in payload.get("matches", []):
        xs = [x for x in m.get("reasons") or [] if x.get("block") == block]
        dropped = [d for d in (m.get("ai") or {}).get("dropped", []) if d.get("block") == block]
        if not xs and not dropped:
            continue
        blk = [f"## {m['match']} ({m['competition']}, {_hm(m['kickoff'])})"]
        for x in xs:
            n += 1
            lab = "🟢 SAFE" if x["kind"] == "safe" else "🟠 VALUE"
            blk.append(f"**{lab}: {x['tip']}** · ~{x['odds']} odhad\n   ↳ {x['why']}")
        for d in dropped:
            blk.append(f"❌ AI vyřadila: {d['tip']} – {d['reason']}")
        lines.append("\n".join(blk))  # celý zápas v jedné zprávě
    if n == 0:
        lines.append("Dnes žádný tip z tohoto bloku neprošel kontrolami.")
    if site_url:
        lines.append(f"\nStatistiky hráčů jsou na webu: {site_url}")
    lines.append("_Kurzy na hráče jsou odhad ze statistik, žádná záruka. Sestavy zkontroluj hodinu před výkopem._")
    out, cur = [], ""
    for line in lines:
        while len(line) > LIMIT:
            out.append(cur) if cur else None
            cur = ""
            out.append(line[:LIMIT])
            line = line[LIMIT:]
        if len(cur) + len(line) + 1 > LIMIT:
            out.append(cur)
            cur = ""
        cur += line + "\n"
    out.append(cur)
    return [(x, None) for x in out if x.strip()]


def _split(text):
    out, cur = [], ""
    for line in text.splitlines():
        if len(cur) + len(line) + 1 > LIMIT:
            out.append(cur)
            cur = ""
        cur += line + "\n"
    if cur.strip():
        out.append(cur)
    return out


def build_messages(payload, site_url=None):
    text_file = os.environ.get("DISCORD_TEXT_FILE")
    if text_file and os.path.exists(text_file):   # ručně vybrané tipy (rešerše): jen text, nic dalšího
        with open(text_file, encoding="utf-8") as f:
            return [(x, None) for x in _split(f.read())]
    only = os.environ.get("DISCORD_ONLY_BLOCK")
    if only:
        return block_messages(payload, only, site_url)
    one = int(os.environ.get("DISCORD_MAX_MATCHES") or 0)
    if one:  # ladění vzhledu: jen prvních N zápasů, bez souhrnu
        ms = sorted(payload.get("matches", []),
                    key=lambda m: (not (m.get("ai") or {}).get("summary"), -len(m.get("tips", []))))[:one]
        return [x for m in ms for x in match_messages(m)]
    day = payload.get("day_label") or f"{datetime.fromisoformat(payload['generated']):%d.%m.%Y}"
    out = []
    head = f"# ⚽ Tipy na {day}"
    if payload.get("warning"):
        head += f"\n⚠️ {payload['warning']}"
    rep = payload.get("ai_report")
    if rep:
        head += (f"\n🤖 AI rozebrala {rep['analysed']} zápasů (zprávy, absence, forma) a vyřadila {rep['dropped']} tipů. "
                 f"Všechno prošlo kontrolou." if rep["analysed"] else "\n⚠️ AI rozbor dnes chybí, tipy jsou jen ze statistik.")
    top = payload.get("top", [])
    lines = [head, "## 🏆 Nejjistější safe tipy"]
    if not top:
        lines.append("Žádný tip neprošel kontrolami.")
    for i, t in enumerate(top, 1):
        lines.append(f"**{i}. {t['tip']}** · {t['match']} {_hm(t['kickoff'])}\n   ↳ {t['why']}")
    pk = payload.get("picks") or {}
    def _leg(x):
        src = f"Betano {x['odds']}" if x["real"] else f"~{x['odds']} odhad"
        return f"{x['tip']} ({src}, vyšlo {x['hits']}, forma {x.get('form') or '–'})"
    if pk.get("builder"):
        b = pk["builder"]
        lines.append(f"## 🥇 Bet builder dne: {b['match']} {_hm(b['kickoff'])} · kurz ~{b['odds_txt']} · šance ~{b['prob']:.0%}")
        lines += [f"{i}. {_leg(x)}" for i, x in enumerate(b["legs"], 1)]
    for tk in pk.get("tickets") or []:
        lines.append(f"## 🎟️ {tk['name']} · kurz ~{tk['odds_txt']} · šance ~{tk['prob']:.0%}")
        lines += [f"{i}. **{x['match']}** {_hm(x['kickoff'])}: {_leg(x)}" for i, x in enumerate(tk["legs"], 1)]
    if pk:
        lines.append("_Šance je odhad ze statistik (nohy se berou jako nezávislé); kurz bet builderu u sázkovky bývá nižší než součin. U karet Betano počítá i červené._")
    if payload.get("builders") and os.environ.get("DISCORD_TABLES", "0") == "1":
        lines.append("## 🧩 Bet buildery")
        for b in payload["builders"]:
            lines.append(f"**{b['match']}** {_hm(b['kickoff'])}: {' + '.join(b['legs'])} {b['stars']}")
    if site_url:
        lines.append(f"\nStatistiky hráčů jsou na webu: {site_url}")
    cur = ""
    for line in lines:
        if len(cur) + len(line) + 1 > LIMIT:
            out.append(cur)
            cur = ""
        cur += line + "\n"
    out.append(cur)
    out = [(x, None) for x in out]
    matches = payload.get("matches", [])
    if matches and os.environ.get("DISCORD_TABLES", "0") == "1":   # tabulky jen na webu, do Discordu ne
        out.append((f"## 📊 Rozbor zápasů ({len(matches)})", None))
        for m in matches:
            out += match_messages(m)
    out.append(("_Tipy podle statistik, žádná záruka. Sestavy a rozhodčí zkontroluj hodinu před výkopem._", None))
    return out


def send(payload):
    from .config import DISCORD_ENABLED
    if not DISCORD_ENABLED and os.environ.get("DISCORD_FORCE") != "1":
        print("Discord je vypnutý (config.DISCORD_ENABLED), posílám jen na web.")
        return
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
