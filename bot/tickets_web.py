"""Webová stránka „Dnešní tikety“ (site/tikety.html) z data/<den>/tikety.json.

Ukazuje tikety dne (a návrh na zítřek, pokud už je), u každé nohy kurz, zápas, odkaz na sázkovku a stav:
✅ vyšlo / ❌ nevyšlo / ↩️ vráceno / ⏳ čeká (živě s průběžnou hodnotou), výměny podle sestav a pohyb kurzů.
Stránka se sama obnovuje každých 5 minut; data obnovuje workflow tikety.yml (živě každých 15 min).

Použití: python -m bot.tickets_web <složka s data/> <výstupní složka webu> [den]
"""
import html
import os
import sys
from datetime import date, datetime, timedelta, timezone

from .tickets import label, load, ticket_odds, ticket_result, ticket_return

ICON = {"win": "✅", "loss": "❌", "void": "↩️"}


def _ko(leg):
    try:
        k = datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
        return (k + timedelta(hours=1)).strftime("%H:%M")  # Praha (zima)
    except ValueError:
        return ""


def _leg_html(lid, leg):
    e = html.escape
    st = leg.get("result")
    if leg.get("removed"):
        icon, extra = "🚫", " <small class=bad>vyřazeno – nehraje v základu</small>"
    elif st:
        icon = ICON.get(st, "⏳")
        extra = f" <small>(skutečnost {leg['actual']})</small>" if leg.get("actual") is not None else ""
    else:
        icon = "⏳"
        extra = f" <small class=live>živě {leg['live']}</small>" if leg.get("live") is not None else ""
    if leg.get("benched") and not st:
        extra += " <small class=bad>⚠️ není v základu</small>"
    if leg.get("replaced"):
        extra += f" <small class=warn>🔁 místo {e(str(leg['replaced'].get('player')))}</small>"
    hist = leg.get("odds_history") or []
    if hist:
        extra += f" <small class=muted>kurz teď {hist[-1]['odds']}</small>"
    for b, o in (leg.get("compare") or {}).items():
        extra += f" <small class=muted>{e(b)} {o}</small>"
    name = e(label(leg))
    if leg.get("url"):
        name = f'<a href="{e(leg["url"])}" target="_blank" rel="noopener">{name}</a>'
    return (f"<li class='{st or ('removed' if leg.get('removed') else 'open')}'><span class=ic>{icon}</span> <b>{name}</b> · "
            f"{e(str(leg.get('odds') or ''))} · <span class=muted>{e(leg.get('match') or '')} {_ko(leg)}</span>{extra}</li>")


def _day_html(d, title):
    e = html.escape
    legs = d["legs"]
    out = [f"<h2>{e(title)}</h2>"]
    for t in d.get("tickets") or []:
        res = ticket_result(t, legs)
        badge = "<span class='badge win'>VYBRÁNO</span>" if t.get("cashout") is not None else {"win": "<span class='badge win'>VYŠLO</span>", "loss": "<span class='badge loss'>NEVYŠLO</span>"}.get(res, "<span class='badge open'>ČEKÁ</span>")
        stake = t.get("stake") or 100
        o = ticket_odds(t, legs)
        placed = " · vsazeno" if t.get("placed") else ""
        r = ticket_return(t, legs)
        win = f" · vybráno {r:.0f} Kč" if t.get("cashout") is not None else (f" · výhra {r:.0f} Kč" if res == "win" else "")
        emoji = {"Jistotka": "🟢", "Střední": "🟡", "Větší": "🔴"}.get(t.get("name"), "🎫")
        rows = "".join(_leg_html(l, legs[l]) for l in t.get("legs") or [] if l in legs)
        rows += "".join(_leg_html(l, legs[l]) for l in t.get("removed_legs") or [] if l in legs)
        done = sum(1 for l in t.get("legs") or [] if (legs.get(l) or {}).get("result") in ("win", "void"))
        out.append(f"<section class=t><header>{emoji} <b>{e(t.get('name') or t.get('id'))}</b> · kurz ≈ {o} · {stake} Kč{placed}{win} {badge}"
                   f"<small class=muted> · {done}/{len(t.get('legs') or [])} noh hotovo</small></header><ul>{rows}</ul></section>")
    return "".join(out)


def render(root, day):
    d = load(os.path.join(root, "data", day, "tikety.json"))
    nxt = (date.fromisoformat(day) + timedelta(days=1)).isoformat()
    d2 = load(os.path.join(root, "data", nxt, "tikety.json"))
    now = datetime.now(timezone.utc) + timedelta(hours=1)
    body = []
    if d:
        if d.get("log"):
            items = "".join(f"<li><span class=muted>{html.escape(x['t'])}</span> {html.escape(x['text']).replace('**', '')}</li>"
                            for x in reversed(d["log"][-30:]))
            body.append(f"<h2>📣 Zprávy</h2><section class=t><ul>{items}</ul></section>")
        body.append(_day_html(d, f"Dnes {day[8:10]}. {day[5:7]}."))
    else:
        body.append("<p class=muted>Na dnešek zatím žádné tikety.</p>")
    if d2:
        body.append(_day_html(d2, f"Návrh na zítřek {nxt[8:10]}. {nxt[5:7]}."))
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="120"><title>Dnešní tikety</title><style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#06090d;color:#e8edf3}}
main{{max-width:900px;margin:auto;padding:28px 20px}} a{{color:#3b9bff}} .muted,small{{color:#7d8a99}}
.hero{{text-align:center;margin:30px 0 20px}} .hero h1{{font-size:50px;letter-spacing:2px;margin:0;font-weight:900;text-transform:uppercase}} .hero p{{margin:8px 0 0}}
@media(max-width:600px){{.hero h1{{font-size:34px}}}}
nav{{display:flex;gap:18px;font-size:14px}} nav a{{color:#9fb0c3;text-decoration:none}} section.t{{background:#0e141b;border:1px solid #1a2430;border-radius:18px;margin:14px 0;padding:14px 18px}}
section.t header{{font-size:17px;line-height:1.7}} ul{{list-style:none;padding:0;margin:6px 0}} li{{padding:7px 0;border-top:1px solid #1a2430;line-height:1.5}}
li.win b{{color:#7ee2a8}} li.loss b{{color:#ff8a8f;text-decoration:line-through}} li.removed{{opacity:.55}} .ic{{display:inline-block;width:1.4em}}
.badge{{border-radius:8px;padding:1px 8px;font-size:12px;font-weight:700;margin-left:6px}} .badge.win{{background:#0e5132;color:#7ee2a8}}
.badge.loss{{background:#5a1d22;color:#ff8a8f}} .badge.open{{background:#2a3340;color:#c9d4df}} .live{{color:#ffd479}} .warn{{color:#ffd479}} .bad{{color:#ff8a8f}}
</style></head><body><main>
<nav><a href="./">⚽ Tipy</a><a href="tikety.html">🎫 Dnešní tikety</a><a href="bilance.html">📒 Bilance</a></nav>
<div class="hero"><h1>Dnešní tikety</h1><p class=muted>Aktualizováno {now:%d. %m. %H:%M} · stránka se sama obnovuje · během zápasů se stav nohou mění zhruba každých 5 minut. Žádná záruka.</p></div>
{''.join(body)}
<p class=muted>✅ vyšlo · ❌ nevyšlo · ⏳ čeká (žlutě průběžný stav) · 🔁 výměna podle oficiální sestavy · 🚫 vyřazeno. Rohy se doplňují večer.</p>
</main></body></html>"""


def main(root, web, day=None):
    day = day or (datetime.now(timezone.utc) + timedelta(hours=1)).date().isoformat()
    os.makedirs(web, exist_ok=True)
    with open(os.path.join(web, "tikety.html"), "w", encoding="utf-8") as f:
        f.write(render(root, day))
    print(f"Stránka tikety.html pro {day} hotová.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
