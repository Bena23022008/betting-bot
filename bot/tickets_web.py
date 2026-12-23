"""Webová stránka „Dnešní tikety“ (site/tikety.html) z data/<den>/tikety.json.

Ukazuje tikety dne (a návrh na zítřek, pokud už je), u každé nohy kurz, zápas, odkaz na sázkovku a stav:
✅ vyšlo / ❌ nevyšlo / ↩️ vráceno / ⏳ čeká (živě s průběžnou hodnotou), výměny podle sestav a pohyb kurzů.
Stránka každých 10 s zkontroluje, jestli je novější verze, a obnoví se; data obnovuje workflow tikety.yml (živě každých 15 min).

Použití: python -m bot.tickets_web <složka s data/> <výstupní složka webu> [den]
"""
import html
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from .live_js import JS as LIVE_JS
from .nav import match_link, nav_html
from .tickets import label, load, ticket_odds, ticket_result, ticket_return

PRAHA = ZoneInfo("Europe/Prague")

ICON = {"win": "✅", "loss": "❌", "void": "↩️"}


def _ko(leg):
    try:
        k = datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
        return k.astimezone(PRAHA).strftime("%H:%M")
    except ValueError:
        return ""


def _bar(leg):
    """Čárka postupu jako u Betana: kolik už padlo vůči hranici (např. rohy 3 z 4,5)."""
    val = leg.get("actual") if leg.get("actual") is not None else leg.get("live")
    try:
        line = float(leg.get("line") or 0.5)
    except (TypeError, ValueError):
        return ""
    over = (leg.get("side") or "over") == "over"
    target = int(line) + 1  # kolik je potřeba (over) / kolik už je moc (under)
    v = float(val) if isinstance(val, (int, float)) else 0.0
    pct = max(0, min(100, 100 * v / target))
    # více než: zelená roste k cíli; méně než: červená roste k hranici (čím víc, tím hůř)
    if over:
        cls = "ok"
    else:
        cls = "ok" if leg.get("result") == "win" else "bad"
    shown = "–" if val is None else (f"{v:g}")
    if leg.get("result") == "win" or (over and val is not None and v >= target and leg.get("result") != "loss"):
        # splněno: čára zmizí, místo ní fajfka
        return f"<small class='bartxt donetag'>✅ splněno ({shown} / {str(line).replace('.', ',')}{'' if over else ' méně'})</small>"
    txt = f"{shown} / {str(line).replace('.', ',')}" + ("" if over else " (méně)")
    return (f"<div class='bar {cls}' data-line='{line}' data-side='{'over' if over else 'under'}'>"
            f"<i style='width:{pct:.0f}%'></i>{''.join(f'<s style=left:{100 * k / target:.1f}%></s>' for k in range(1, target))}"
            f"</div><small class='bartxt'>{txt}</small>")


def _state(m):
    """Stav zápasu k noze: „🔴 63' 1:0 · rohy 4:2 · karty 1:3“ / „⚪ konec 2:1 …“."""
    if not m:
        return ""
    live = m.get("minute") != "konec"
    txt = f"{'🔴' if live else '⚪'} {m.get('minute')} {m.get('score')}"
    if m.get("corners"):
        txt += f" · rohy {m['corners'][0]}:{m['corners'][1]}"
    if m.get("cards"):
        txt += f" · karty {m['cards'][0]}:{m['cards'][1]}"
    if live and m.get("at"):
        try:
            txt += f" (stav z {datetime.fromisoformat(m['at']).astimezone(PRAHA):%H:%M})"
        except ValueError:
            pass
    return f" <small class='state{' on' if live else ''}'>{html.escape(txt)}</small>"


def _leg_html(lid, leg, state=None):
    e = html.escape
    st = leg.get("result")
    if leg.get("removed"):
        icon, extra = "🚫", " <small class=bad>vyřazeno – nehraje v základu</small>"
    elif st:
        icon = ICON.get(st, "⏳")
        extra = f" <small>(skutečnost {leg['actual']})</small>" if leg.get("actual") is not None else ""
    else:
        icon = "⏳"
        extra = ""
        if leg.get("live") is not None:
            lm = leg.get("live_min")
            when = "" if lm in (None, "") else (" (konec)" if lm == "konec" else f" ({lm}. min)")
            extra = f" <small class=live>živě {leg['live']}{when}</small>"
    if not st and not leg.get("removed"):
        # uživatel 20. 12.: sázet až po sestavách → u každé nohy je vidět, jestli už je sestava ověřená
        extra += (f" <small class=ok>✅ ověřeno po sestavě {e(str(leg['overeno']))}</small>" if leg.get("overeno")
                  else " <small class=muted>⏳ čeká na sestavu</small>")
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
    return (f"<li data-lid='{e(lid)}' class='{st or ('removed' if leg.get('removed') else 'open')}'><span class=ic>{icon}</span> <b>{name}</b> · "
            f"{e(str(leg.get('odds') or ''))} · <span class=muted>{match_link(leg.get('match'))} {_ko(leg)}</span>{_state(state)}{extra} <small class=livetag></small>"
            f"<div class=prog>{_bar(leg)}</div></li>")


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
        src = "Betano" if t.get("odds") else "odhad"
        maybe = "" if res or t.get("cashout") is not None else f" · možná výhra {stake * o:.0f} Kč"
        r = ticket_return(t, legs)
        win = f" · vybráno {r:.0f} Kč" if t.get("cashout") is not None else (f" · výhra {r:.0f} Kč" if res == "win" else "")
        emoji = {"Jistotka": "🟢", "Střední": "🟡", "Odvážnější": "🟠", "Větší": "🔴", "Riskantní": "🔴"}.get(t.get("name"), "🎫")
        bk = t.get("booking") or ""
        link = (f" · <a href='{e(bk)}' target=_blank rel=noopener>otevřít v Betanu</a>"
                if bk.startswith("https://www.betano.cz/bookingcode/") else "")
        lm = d.get("live_matches") or {}
        rows = "".join(_leg_html(l, legs[l], lm.get(legs[l].get("match"))) for l in t.get("legs") or [] if l in legs)
        rows += "".join(_leg_html(l, legs[l]) for l in t.get("removed_legs") or [] if l in legs)
        done = sum(1 for l in t.get("legs") or [] if (legs.get(l) or {}).get("result") in ("win", "void"))
        ver = sum(1 for l in t.get("legs") or [] if (legs.get(l) or {}).get("overeno") or (legs.get(l) or {}).get("result"))
        nl = len(t.get("legs") or [])
        ps = [(legs.get(l) or {}).get("p") for l in t.get("legs") or []]
        chance = ""
        if ps and all(isinstance(x, (int, float)) for x in ps):
            j = 1.0
            for x in ps:
                j *= x
            # 23. 12. (pravidlo kurz 5+): u každého tiketu poctivě šance, že vyjde celý
            chance = f" · šance celého tiketu ~{j * 100:.0f} %"
        if not res and not t.get("placed"):
            badge += (" <span class='badge win'>✅ vše ověřeno po sestavách – můžeš vsadit</span>" if nl and ver == nl
                      else f" <span class='badge open'>⏳ sestavy {ver}/{nl} – zatím nesázet</span>")
        out.append(f"<section class=t data-tid='{e(str(t.get('id')))}'><header>{emoji} <b>{e(t.get('name') or t.get('id'))}</b> · kurz {str(o).replace(".", ",")} <small class=muted>({src})</small> · {stake} Kč{chance}{placed}{maybe}{win}{link} {badge}"
                   f"<small class='muted donecnt'> · {done}/{len(t.get('legs') or [])} noh hotovo</small></header><div class=cashhint></div><ul>{rows}</ul></section>")
    return "".join(out)


def _live_table(d):
    """Tabulka „Právě se hraje“: každá sázka jen jednou, jen běžící zápasy, seskupené po zápasech."""
    e = html.escape
    lm = d.get("live_matches") or {}
    legs = d.get("legs") or {}
    on = {}
    for t in d.get("tickets") or []:
        emoji = {"Jistotka": "🟢", "Střední": "🟡", "Odvážnější": "🟠", "Větší": "🔴", "Riskantní": "🔴"}.get(t.get("name"), "🎫")
        for l in t.get("legs") or []:
            on.setdefault(l, []).append(emoji)
    groups = {}
    for lid, leg in legs.items():
        m = lm.get(leg.get("match"))
        if not m or m.get("minute") == "konec" or leg.get("removed") or lid not in on:
            continue
        groups.setdefault(leg.get("match"), []).append((lid, leg))
    if not groups:
        return ""
    rows = []
    for match in sorted(groups, key=lambda k: (str(groups[k][0][1].get("kickoff")), k)):
        m = lm[match]
        stav = f"{m.get('minute')} {m.get('score')}"
        if m.get("corners"):
            stav += f" · rohy {m['corners'][0]}:{m['corners'][1]}"
        if m.get("cards"):
            stav += f" · karty {m['cards'][0]}:{m['cards'][1]}"
        rows.append(f"<tr class=mrow><td colspan=4><b>{match_link(match)}</b> <span class=mstate>🔴 {e(stav)}</span></td></tr>")
        for lid, leg in groups[match]:
            bar = _bar(leg)
            icon = ICON.get(leg.get("result"), "✅" if "splněno" in bar else "⏳")
            rows.append(f"<tr data-lid='{e(lid)}'><td>{icon}</td><td><b>{e(label(leg))}</b></td>"
                        f"<td class=now><div class=prog>{bar}</div></td><td style='white-space:nowrap'>{''.join(on[lid])}</td></tr>")
    return ("<h2>🔴 Právě se hraje</h2><section class=t style='overflow-x:auto'><table class=livetab><thead><tr><th></th><th>Sázka</th>"
            "<th>Teď</th><th>Tikety</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table></section>")


def _live_all_table(root, day, d):
    """Uživatel 20. 12.: živě i zápasy s tipy, které v tiketu nejsou (data/<den>/live_vse.json z bot.live_all)."""
    e = html.escape
    lv = load(os.path.join(root, "data", day, "live_vse.json")) or {}
    in_tickets = {l.get("match") for l in ((d or {}).get("legs") or {}).values()}
    ms = {k: m for k, m in (lv.get("matches") or {}).items() if k not in in_tickets and m.get("tips")}
    if not ms:
        return ""
    rows = []
    for match in sorted(ms, key=lambda k: (ms[k].get("minute") == "konec", str(ms[k].get("kickoff")), k)):
        m = ms[match]
        live = m.get("minute") != "konec"
        stav = f"{m.get('minute')} {m.get('score')}"
        if m.get("corners"):
            stav += f" · rohy {m['corners'][0]}:{m['corners'][1]}"
        if m.get("cards"):
            stav += f" · karty {m['cards'][0]}:{m['cards'][1]}"
        rows.append(f"<tr class=mrow><td colspan=3><b>{match_link(match)}</b> <span class=mstate>{'🔴' if live else '⚪'} {e(stav)}</span></td></tr>")
        for t in m["tips"]:
            leg = {"live": t.get("value"), "line": t.get("line"), "side": t.get("side"), "result": t.get("result")}
            bar = _bar(leg) if t.get("line") is not None else "<small class=muted>bez živých dat</small>"
            icon = ICON.get(t.get("result"), "✅" if "splněno" in bar else "⏳")
            rows.append(f"<tr><td>{icon}</td><td><b>{e(t['tip'])}</b> <small class=muted>{e(str(t.get('odds') or ''))}</small></td>"
                        f"<td class=now><div class=prog>{bar}</div></td></tr>")
    return ("<h2>📺 Živě – další zápasy s tipy</h2><p class=muted>Zápasy z Tipů, které nejsou v tiketech. Jen pro přehled, nevsazeno.</p>"
            "<section class=t style='overflow-x:auto'><table class=livetab><thead><tr><th></th><th>Tip</th><th>Teď</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table></section>")


def render(root, day):
    d = load(os.path.join(root, "data", day, "tikety.json"))
    nxt = (date.fromisoformat(day) + timedelta(days=1)).isoformat()
    d2 = load(os.path.join(root, "data", nxt, "tikety.json"))
    now = datetime.now(PRAHA)
    body = []
    if d:
        body.append(_live_table(d))
    body.append(_live_all_table(root, day, d))
    if d:
        if d.get("log"):
            items = "".join(f"<li><span class=muted>{html.escape(str(x.get('t', '')))}</span> {html.escape(str(x.get('text') or x.get('msg') or '')).replace('**', '')}</li>" if isinstance(x, dict) else f"<li>{html.escape(str(x))}</li>"
                            for x in reversed(d["log"][-30:]))
            body.append(f"<h2>📣 Zprávy</h2><section class=t><ul>{items}</ul></section>")
        body.append(_day_html(d, f"Dnes {day[8:10]}. {day[5:7]}."))
    else:
        body.append("<p class=muted>Na dnešek zatím žádné tikety.</p>")
    if d2:
        body.append(_day_html(d2, f"Návrh na zítřek {nxt[8:10]}. {nxt[5:7]}."))
    proxy = os.environ.get("LIVE_PROXY_URL", "").strip()
    live = ""
    if proxy and d and d.get("match_ids"):
        legs = {lid: {k: l.get(k) for k in ("match", "market", "player", "team", "line", "side", "result")}
                for lid, l in d["legs"].items() if not l.get("removed")}
        tickets = [{"id": str(t.get("id")), "name": t.get("name"), "legs": t.get("legs") or []} for t in d.get("tickets") or []]
        matches = {}
        for l in d["legs"].values():
            mi = (d.get("match_ids") or {}).get(l["match"])
            if mi:
                matches[l["match"]] = {"id": mi["id"], "kickoff": l.get("kickoff")}
        cfg = json.dumps({"proxy": proxy, "legs": legs, "matches": matches, "tickets": tickets}, ensure_ascii=False).replace("</", "<\\/")
        live = f"<script>window.LIVE_CFG={cfg};</script><script>{LIVE_JS}</script>"
    refresh = ""  # obnovu řeší nav.REFRESH_JS (kontrola každých 10 s)
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{refresh}<title>Dnešní tikety</title><style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#06090d;color:#e8edf3}}
main{{max-width:900px;margin:auto;padding:28px 20px}} a{{color:#3b9bff}} .muted,small{{color:#7d8a99}}
.hero{{text-align:center;margin:30px 0 20px}} .hero h1{{font-size:50px;letter-spacing:2px;margin:0;font-weight:900;text-transform:uppercase}} .hero p{{margin:8px 0 0}}
@media(max-width:600px){{.hero h1{{font-size:34px}}}}
nav{{display:flex;gap:18px;font-size:14px}} nav a{{color:#9fb0c3;text-decoration:none}} section.t{{background:#0e141b;border:1px solid #1a2430;border-radius:18px;margin:14px 0;padding:14px 18px}}
section.t header{{font-size:17px;line-height:1.7}} ul{{list-style:none;padding:0;margin:6px 0}} li{{padding:7px 0;border-top:1px solid #1a2430;line-height:1.5}}
li.win b{{color:#7ee2a8}} small.state{{color:#9fb0c3;margin-left:6px}} small.state.on{{color:#ff8a8f;font-weight:700}} small.ok{{color:#7ee2a8}} li.loss b{{color:#ff8a8f;text-decoration:line-through}} li.removed{{opacity:.55}} .ic{{display:inline-block;width:1.4em}}
.prog{{display:flex;align-items:center;gap:10px;margin-top:6px}} .bar{{position:relative;flex:1;max-width:340px;height:8px;background:#1a2430;border-radius:99px;overflow:hidden}}
.bar i{{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:#3b9bff;transition:width .6s}} .bar s{{position:absolute;top:0;bottom:0;width:2px;background:#06090d}}
.bar.ok i{{background:#22c55e}} .bar.warn i{{background:#f5a524}} .bar.bad i{{background:#ff5d6c}} .bartxt{{min-width:90px;color:#c9d4df;font-weight:700}} .donetag{{color:#22c55e}}
.livetab{{width:100%;border-collapse:collapse}} .livetab th,.livetab td{{text-align:left;padding:7px 8px;border-bottom:1px solid #1a2430;vertical-align:middle}} .livetab th{{color:#8aa0b4;font-weight:600;font-size:13px}} .livetab .now{{min-width:160px}} .livetab .prog{{margin:0}} .livetab .mrow td{{background:#111a24;padding-top:10px;border-bottom:1px solid #22303f}} .mstate{{color:#ff8a95;font-weight:700;margin-left:8px}}
.cashhint:empty{{display:none}} .cashhint{{background:#2a2212;color:#ffd479;border-radius:10px;padding:8px 12px;margin:6px 0;font-weight:600}}
.badge{{border-radius:8px;padding:1px 8px;font-size:12px;font-weight:700;margin-left:6px}} .badge.win{{background:#0e5132;color:#7ee2a8}}
.badge.loss{{background:#5a1d22;color:#ff8a8f}} .badge.open{{background:#2a3340;color:#c9d4df}} .live{{color:#ffd479}} .warn{{color:#ffd479}} .bad{{color:#ff8a8f}}
</style></head><body>{nav_html("tikety")}<main>
<div class="hero"><h1>Dnešní tikety</h1><p class=muted>Aktualizováno {now:%d. %m. %H:%M} <span id=age data-t='{now.isoformat()}'></span> · stránka se sama obnovuje · během zápasů se stav nohou mění zhruba každé 3 minuty. Žádná záruka.</p><p id=livestatus class=live></p></div>
<script>(function(){{var a=document.getElementById('age');function u(){{var m=Math.round((Date.now()-Date.parse(a.dataset.t))/60000);a.textContent=m<1?'(právě teď)':'(před '+m+' min)';a.style.color=m>20?'#ff8a8f':''}}u();setInterval(u,30000)}})();</script>
{''.join(body)}
<p class=muted>✅ vyšlo · ❌ nevyšlo · ⏳ čeká (žlutě průběžný stav) · 🔁 výměna podle oficiální sestavy · 🚫 vyřazeno. Rohy se doplňují večer.</p>
</main>{live}</body></html>"""


def main(root, web, day=None):
    day = day or datetime.now(PRAHA).date().isoformat()
    os.makedirs(web, exist_ok=True)
    with open(os.path.join(web, "tikety.html"), "w", encoding="utf-8") as f:
        f.write(render(root, day))
    print(f"Stránka tikety.html pro {day} hotová.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
