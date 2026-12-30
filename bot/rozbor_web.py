"""Webová stránka „Rozbory zápasů“ (site/rozbor.html).

Uživatel 21. 12.: analýzy ke každému zápasu na webu; klik na zápas (v tiketech i tipech) vede na jeho rozbor.
Ke každému zápasu: závěr, kandidáti sázek s šancí, tabulka statistik, H2H a výtažky z analýz (zprávy, X, weby),
shody a rozpory. Čísla bere z data/<den>/tips.json, rešerši z data/<den>/rozbor.json:

{"aktualizace": "12:20",
 "zapasy": {"<zápas jako v tips.json>": {
    "zaver": "1–2 věty",
    "builder": {"legs": ["Výhra Benfica · 1,11", ...], "kurz": "2,05", "stav": "poslán 19:30"},
    "zpravy": ["Muçi nehraje (viróza) – klub", ...],
    "analyzy": [{"zdroj": "X @plutostats", "text": "...", "url": "https://..."}],
    "shody": ["..."], "rozpory": ["..."]}}}

Použití: python -m bot.rozbor_web <složka s data/> <výstupní složka webu> [den]
"""
import html
import json
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from .kontrola import is_top5
from .nav import match_slug, nav_html

PRAHA = ZoneInfo("Europe/Prague")
DAYS = ["po", "út", "st", "čt", "pá", "so", "ne"]


def _load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _when(iso):
    try:
        d = datetime.fromisoformat(str(iso))
        return f"{DAYS[d.weekday()]} {d:%d.%m. %H:%M}"
    except ValueError:
        return str(iso or "")


def _find(rozbor, match):
    """Rešerše k zápasu: přesný název, jinak podle kotvy (různé zápisy jmen)."""
    zap = (rozbor or {}).get("zapasy") or {}
    if match in zap:
        return zap[match]
    s = match_slug(match)
    for k, v in zap.items():
        if match_slug(k) == s:
            return v
    stop = {"fc", "sl", "cf", "ac", "sc", "club", "cd", "ud", "afc", "real", "de", "the"}
    want = set(s.split("-")) - stop
    for k, v in zap.items():
        got = set(match_slug(k).split("-")) - stop
        if got and want and (got <= want or want <= got):
            return v
    return {}


def _list(title, items, cls=""):
    e = html.escape
    if not items:
        return ""
    return f"<h3>{title}</h3><ul class='{cls}'>" + "".join(f"<li>{e(str(x))}</li>" for x in items) + "</ul>"


def _analyzy(items):
    e = html.escape
    if not items:
        return ""
    rows = []
    for a in items:
        src = e(str(a.get("zdroj") or ""))
        url = str(a.get("url") or "")
        if url.startswith("https://"):
            src = f"<a href='{e(url)}' target=_blank rel=noopener>{src}</a>"
        rows.append(f"<li><b>{src}</b> – {e(str(a.get('text') or ''))}</li>")
    return "<h3>🧠 Výtažky z analýz</h3><ul>" + "".join(rows) + "</ul>"


def _trhy(items):
    """Uživatel 21. 12.: procenta ke každé sázce, co jde vsadit (data/<den>/rozbor.json „trhy“)."""
    e = html.escape
    if not items:
        return ""
    rows = []
    for t in sorted(items, key=lambda t: -(t.get("p") or 0)):
        p = t.get("p")
        pct = f"{p * 100:.0f} %" if isinstance(p, (int, float)) else "–"
        cls = "ok" if isinstance(p, (int, float)) and p >= 0.8 else ("muted" if isinstance(p, (int, float)) and p < 0.6 else "")
        rows.append(f"<tr><td><b>{e(str(t.get('sazka') or ''))}</b></td><td class='{cls}'>{pct}</td><td>{'✓' if t.get('betano') else '–'}</td><td><small>{e(str(t.get('detail') or ''))}</small></td></tr>")
    return ("<h3>📈 Všechny trhy – procenta</h3><table class=tab><thead><tr><th>Sázka</th><th>Šance</th><th>Betano</th><th>Z čeho</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table>")


def _navrh(b):
    """Návrh builderu z trhů (trhy.suggest) se společnou šancí ze skutečných zápasů."""
    if not b or not b.get("legs"):
        return ""
    e = html.escape
    return ("<div class=builder><b>🤖 Návrh builderu z čísel</b> · všechny nohy naráz vyšly v "
            f"{b['joint'] * 100:.0f} % zápasů (n={b.get('n')}, součin {b.get('soucin', 0) * 100:.0f} %)<ul>"
            + "".join(f"<li>{e(str(x))}</li>" for x in b["legs"])
            + "</ul>" + _fer(b.get("joint"))
            + "<span class=muted>Jen čísla – před sázkou ještě sestavy, X a nabídka Betana.</span></div>")


def _fer(j):
    """Férový kurz builderu = 1 / společná šance; tiket musí mít kurz 5+ (uživatel 22. 12.)."""
    if not isinstance(j, (int, float)) or j <= 0:
        return ""
    f = 1 / j
    hint = "sám stačí na 5+" if f >= 5 else "na 5+ spojit s dalším zápasem (max. 3)"
    return f"<p class=muted>Férový kurz ~{f:.2f} · {hint}. Betano dává obvykle o kus méně.</p>"


def _tips_table(m):
    e = html.escape
    tips = m.get("tips") or []
    if not tips:
        return "<p class=muted>Žádná sázka s dost vysokou šancí.</p>"
    rows = []
    for t in sorted(tips, key=lambda t: -(t.get("strength") or 0)):
        p = t.get("strength")
        pct = f"{p * 100:.0f} %" if isinstance(p, (int, float)) else "–"
        cls = "ok" if isinstance(p, (int, float)) and p >= 0.8 else "muted"
        kurz = str(t.get("odds_txt") or "") + ("" if t.get("real") else " (odhad)")
        rows.append(f"<tr><td><b>{e(str(t.get('tip')))}</b></td><td class={cls}>{pct}</td>"
                    f"<td>{e(str(t.get('hits') or ''))}</td><td>{e(str(t.get('form') or ''))}</td><td>{e(kurz)}</td></tr>")
    good = [t["strength"] for t in tips if isinstance(t.get("strength"), (int, float)) and t["strength"] >= 0.8]
    if len(good) >= 3:
        both = 1.0
        for p in good[:5]:
            both *= p
        note = (f"Sázek nad 80 %: {len(good)} → builder ze {min(len(good), 5)} noh vyjde zhruba na {both * 100:.0f} % "
                "(počítáno, jako by spolu nesouvisely).")
    else:
        note = f"Sázek nad 80 %: {len(good)} – na builder (3–5 noh) zatím málo, bez nových zpráv ze sestav nesázet."
    return ("<table class=tab><thead><tr><th>Sázka</th><th>Šance</th><th>Vyšlo</th><th>Forma</th><th>Kurz</th></tr></thead><tbody>"
            + "".join(rows) + f"</tbody></table><p class=muted>Do bet builderu jdou jen sázky se šancí aspoň 80 % (zeleně). {html.escape(note)}</p>")


def _stats_table(m):
    e = html.escape
    rows = []
    for r in m.get("table") or []:
        name, h, a, kind = (list(r) + [None, None, None, None])[:4]
        if kind == "sec":
            rows.append(f"<tr class=sec><td colspan=3>{e(str(name))}</td></tr>")
        elif kind in ("safe", "value"):
            continue  # tipy jsou v tabulce kandidátů
        else:
            rows.append(f"<tr><td>{e(str(name))}</td><td>{e(str(h or ''))}</td><td>{e(str(a or ''))}</td></tr>")
    if not rows:
        return ""
    return (f"<h3>📊 Statistiky</h3><table class=tab><thead><tr><th></th><th>{e(str(m.get('home') or 'Domácí'))}</th>"
            f"<th>{e(str(m.get('away') or 'Hosté'))}</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>")


def _h2h(m):
    e = html.escape
    rows = (m.get("h2h") or [])[:5]
    if not rows:
        return ""
    out = []
    for x in rows:
        out.append(f"<tr><td>{e(str(x.get('date') or ''))}</td><td>{e(str(x.get('home') or ''))} – {e(str(x.get('away') or ''))}</td>"
                   f"<td><b>{e(str(x.get('ft') or ''))}</b></td><td>{e(str(x.get('corners') or '–'))}</td><td>{e(str(x.get('yellow') or '–'))}</td></tr>")
    return ("<h3>🔁 Vzájemné zápasy</h3><table class=tab><thead><tr><th>Datum</th><th>Zápas</th><th>Výsledek</th><th>Rohy</th><th>Žluté</th></tr></thead><tbody>"
            + "".join(out) + "</tbody></table>")


def _match_html(m, r, sest=None, preds=None):
    e = html.escape
    slug = match_slug(m.get("match"))
    zaver = r.get("zaver")
    b = r.get("builder") or {}
    bhtml = ""
    if b.get("legs"):
        bhtml = ("<div class=builder><b>🧩 Bet builder</b>" + (f" · kurz {e(str(b.get('kurz')))}" if b.get("kurz") else "")
                 + (f" · {e(str(b.get('stav')))}" if b.get("stav") else "") + "<ul>"
                 + "".join(f"<li>{e(str(x))}</li>" for x in b["legs"]) + "</ul></div>")
    elif b.get("stav"):
        bhtml = f"<div class=builder><b>🧩 Bet builder:</b> {e(str(b['stav']))}</div>"
    return f"""<section class=t id="{slug}">
<header><b>{e(str(m.get('match')))}</b> <span class=muted>{e(str(m.get('competition') or ''))} · {_when(m.get('kickoff'))}</span>{"" if not m.get("competition") or is_top5(m.get("competition")) else " <span class=warnl>⚠️ mimo top 5 lig – na tiket ne</span>"}</header>
{f"<p class=zaver>📋 {e(str(zaver))}</p>" if zaver else "<p class=muted>Rešerše (sestavy, X, weby) se doplní před výkopem.</p>"}
{bhtml}
{_cekame(m, sest)}
{_predikce(m, preds)}
<h3>🎯 Kandidáti sázek</h3>{_tips_table(m)}
{_trhy(r.get("trhy") or m.get("trhy"))}
{_navrh(m.get("trhy_builder")) if not m.get("competition") or is_top5(m.get("competition")) else ""}
{_list("📰 Zprávy (sestavy, zranění, nemoci)", r.get("zpravy"))}
{_analyzy(r.get("analyzy"))}
{_list("✅ Shody (potvrzení)", r.get("shody"), "good")}
{_list("⚠️ Rozpory", r.get("rozpory"), "warnl")}
<details><summary>Statistiky a vzájemné zápasy</summary>{_stats_table(m)}{_h2h(m)}</details>
<p><a href="#nahoru">↑ nahoru</a></p>
</section>"""


CEKAME = [("c", "Rohy"), ("y", "Žluté"), ("sot", "Střely na branku"), ("off", "Střely mimo"), ("s", "Střely celkem"),
          ("f", "Fauly"), ("g", "Góly")]


def _sestavy_cisla(root, day):
    """Čísla s oficiální sestavou (data/sestavy/cisla-<den>.json, sestavy.yml od 26. 12.): {(domácí, hosté): záznam}."""
    rows = _load(os.path.join(root, "data", "sestavy", f"cisla-{day}.json")) or []
    return {(str(r.get("domaci", "")).lower(), str(r.get("hoste", "")).lower()): r for r in rows if isinstance(r, dict)}


def _najdi_sestavu(sest, m):
    home, away = (str(m.get("match", "")).split(" – ") + [""])[:2]
    h, a = str(m.get("home") or home).lower(), str(m.get("away") or away).lower()
    for (dh, da), r in (sest or {}).items():
        if dh and da and (dh in h or h in dh) and (da in a or a in da):
            return r
    return None


def _cekame(m, sest=None):
    """Tabulka čekaných čísel z nového modelu, počítaná BEZ kurzů (pravidlo 24. 12.).
    Přednost mají čísla s oficiální sestavou (data/sestavy), jinak match["cisla"] z tips.json."""
    r = _najdi_sestavu(sest, m)
    c = (r or {}).get("cekame") or m.get("cisla") or {}
    rows = []
    for k, n in CEKAME:
        v = c.get(k)
        if isinstance(v, dict) and v.get("h") is not None:
            rows.append(f"<tr><td>{n}</td><td>{v['h']:.1f}</td><td>{v.get('a', 0):.1f}</td><td>{v.get('t', 0):.1f}</td></tr>")
    if not rows:
        return ""
    e = html.escape
    home, away = (str(m.get("match", "")).split(" – ") + [""])[:2]
    pozn = " · s oficiální sestavou" if r and r.get("cekame") else ""
    return (f"<h3>🔢 Čekáme (model, bez kurzů{pozn})</h3><table class=tab><tr><th></th><th>{e(home)}</th><th>{e(away)}</th><th>Celkem</th></tr>"
            + "".join(rows).replace(".", ",") + "</table>")


def _predikce_dne(root, day):
    """Předpovědi dne (data/predikce/<den>.json, predikce.yml) seskupené {(domácí, hosté): [předpovědi]}."""
    out = {}
    for x in _load(os.path.join(root, "data", "predikce", f"{day}.json")) or []:
        if isinstance(x, dict):
            out.setdefault((str(x.get("domaci", "")).lower(), str(x.get("hoste", "")).lower()), []).append(x)
    return out


def kurz_bunka(x):
    """Skutečný kurz Betana k lince (uživatel 31. 12.: „přidej všude ty kurzy“); bez kurzu „–“, nikdy odhad."""
    k = x.get("kurz")
    if not k:
        return "–"
    t = f"{k:.2f}".replace(".", ",")
    if x.get("p_kurz") is not None:
        t += f" ({x['p_kurz'] * 100:.0f} %)"
    return t


def _predikce(m, preds):
    """Předpovědi bez tiketů (uživatel 24. 12. 23:36): na každý trh linka nejblíž 80 %, po zápase ✅/❌."""
    from .predikce import hlavni, jistoty, popis, skut
    home, away = (str(m.get("match", "")).split(" – ") + [""])[:2]
    h, a = str(m.get("home") or home).lower(), str(m.get("away") or away).lower()
    xs = next((v for (dh, da), v in (preds or {}).items() if dh and da and (dh in h or h in dh) and (da in a or a in da)), None)
    if not xs:
        return ""
    e = html.escape
    hlava = "<tr><th>linka</th><th>naše %</th><th>kurz Betano</th></tr>"
    rows = []
    for x in sorted(hlavni(xs), key=lambda x: -x["p"]):
        stav = "" if "vyslo" not in x else (" ✅" if x["vyslo"] else " ❌") + f" ({skut(x)})"
        rows.append(f"<tr><td>{e(popis(x))}</td><td>{x['p'] * 100:.0f} %{stav}</td><td>{kurz_bunka(x)}</td></tr>")
    jr = []
    for x in jistoty(xs):
        stav = "" if "vyslo" not in x else (" ✅" if x["vyslo"] else " ❌") + f" ({skut(x)})"
        jr.append(f"<tr><td>{e(popis(x))}</td><td>{x['p'] * 100:.0f} %{stav}</td><td>{kurz_bunka(x)}</td></tr>")
    jis = (f"<h3>🔒 Jistoty (95 %+)</h3><table class=tab>" + hlava + "".join(jr)
           + "</table><span class=muted>Zpětný test 2026/27: čekali 96 %, vyšlo 95,6 % (35 290).</span>") if jr else ""
    hot = [x for x in xs if "vyslo" in x]
    sou = f" · vyšlo {sum(x['vyslo'] for x in hot)}/{len(hot)} (čekali jsme {sum(x['p'] for x in hot) / len(hot) * 100:.0f} %)" if hot else ""
    return jis + (f"<h3>📊 Předpovědi (bez tiketů){sou}</h3><table class=tab>" + hlava + "".join(rows)
            + "</table><span class=muted>Zpětný test 2026/27: z předpovědí za 80 % vyšlo 79,5 %. Žádná záruka.</span>")


def _jistoty(ms):
    """Tiket jistot z čísel: 3 nejsilnější nohy dne (≥ 85 %, jen Betano), každá z jiného zápasu top 5 lig.
    Backtest nového modelu 24. 12. (trénink 2025/26, test 2026/27): 3 nohy test 37/40 = 92 %."""
    e = html.escape
    legs = []
    for m in ms:
        if m.get("competition") and not is_top5(m.get("competition")):
            continue
        for t in m.get("trhy") or []:
            if t.get("p", 0) >= 0.85 and t.get("betano", True):
                legs.append((t["p"], str(m.get("match")), str(m.get("kickoff", ""))[11:16], t.get("sazka")))
    seen, pick = set(), []
    for p, zap, ko, sz in sorted(legs, key=lambda x: -x[0]):
        if zap in seen:
            continue
        seen.add(zap)
        pick.append((p, zap, ko, sz))
        if len(pick) == 3:
            break
    if len(pick) < 2:
        return ""
    ch = 1.0
    for p, *_ in pick:
        ch *= p
    rows = "".join(f"<li>{e(ko)} {e(zap)}: <b>{e(str(sz))}</b> · {p * 100:.0f} %</li>" for p, zap, ko, sz in pick)
    return (f"<div class=builder><b>🤖 Tiket jistot z čísel</b> · {len(pick)} nohy, každá z jiného zápasu · šance celého ~{ch * 100:.0f} %"
            f"<ul>{rows}</ul><span class=muted>Backtest nového modelu: 3 nohy 85 %+ vyšly 37 ze 40 dní. Jen test, nesází se. Před výkopem ještě sestavy, X a kurzy Betana.</span></div>")


def render(root, day):
    e = html.escape
    tips = _load(os.path.join(root, "data", day, "final.json")) or _load(os.path.join(root, "data", day, "tips.json")) or {}
    rozbor = _load(os.path.join(root, "data", day, "rozbor.json")) or {}
    sest = _sestavy_cisla(root, day)
    preds = _predikce_dne(root, day)
    ms = sorted(tips.get("matches") or [], key=lambda m: str(m.get("kickoff")))
    now = datetime.now(PRAHA)
    if ms:
        links = "".join(f"<a class=chipm href='#{match_slug(m.get('match'))}'>{e(str(m.get('kickoff', ''))[11:16])} {e(str(m.get('match')))}</a>"
                        for m in ms)
        body = f"<div class=chips id=nahoru>{links}</div>" + "".join(_match_html(m, _find(rozbor, m.get("match")), sest, preds) for m in ms)
    else:
        body = "<p class=muted id=nahoru>Na dnešek zatím žádné rozbory.</p>"
    upd = rozbor.get("aktualizace")
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rozbory zápasů</title><style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#06090d;color:#e8edf3}}
main{{max-width:900px;margin:auto;padding:28px 20px}} a{{color:#3b9bff}} .muted,small{{color:#7d8a99}}
.hero{{text-align:center;margin:30px 0 20px}} .hero h1{{font-size:44px;letter-spacing:2px;margin:0;font-weight:900;text-transform:uppercase}}
@media(max-width:600px){{.hero h1{{font-size:30px}}}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:10px 0 20px}} .chipm{{background:#0e141b;border:1px solid #1f2b38;border-radius:999px;padding:7px 14px;text-decoration:none;color:#c9d4df;font-weight:600}}
.chipm:hover{{border-color:#3b9bff}} section.t{{background:#0e141b;border:1px solid #1a2430;border-radius:18px;margin:16px 0;padding:14px 18px;scroll-margin-top:70px}}
section.t:target{{border-color:#3b9bff}} section.t header{{font-size:19px;line-height:1.6}} h3{{font-size:15px;color:#9fb0c3;margin:16px 0 6px}}
ul{{padding-left:18px;margin:4px 0}} li{{padding:3px 0;line-height:1.5}} ul.good li::marker{{color:#22c55e}} ul.warnl li::marker{{color:#f5a524}}
.zaver{{background:#111a24;border-radius:12px;padding:10px 14px;font-weight:600}} .builder{{background:#0f2a1c;border:1px solid #1f5c3a;border-radius:12px;padding:10px 14px;margin:10px 0}}
.tab{{width:100%;border-collapse:collapse;font-size:14px}} .tab th,.tab td{{text-align:left;padding:6px 8px;border-bottom:1px solid #1a2430}} .tab th{{color:#8aa0b4;font-weight:600}}
.tab tr.sec td{{color:#3b9bff;font-weight:800;padding-top:12px}} td.ok{{color:#7ee2a8;font-weight:700}} details summary{{cursor:pointer;color:#9fb0c3;margin-top:12px}}
</style></head><body>{nav_html("rozbor")}<main>
<div class="hero"><h1>Rozbory zápasů</h1><p class=muted>{day[8:10]}. {day[5:7]}. · stránka {now:%H:%M}{f" · rešerše {e(str(upd))}" if upd else ""} · Bet builder se posílá 15 min před výkopem po sestavách. Žádná záruka.</p></div>
{body}
</main></body></html>"""


def main(root, web, day=None):
    day = day or datetime.now(PRAHA).date().isoformat()
    os.makedirs(web, exist_ok=True)
    with open(os.path.join(web, "rozbor.html"), "w", encoding="utf-8") as f:
        f.write(render(root, day))
    print(f"Stránka rozbor.html pro {day} hotová.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
