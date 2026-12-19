"""Statická HTML stránka: Top tipy, bet buildery a rozbor každého zápasu s tabulkou."""
from datetime import datetime
from html import escape

from . import config as C

DAYS = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]


def _when(iso):
    d = datetime.fromisoformat(iso)
    return f"{DAYS[d.weekday()]} {d:%d.%m. %H:%M}"


def _tip_line(t):
    return f"<b>{escape(t['tip'])}</b> {escape(t['stars'])}<br><small>{escape(t['why'])}</small>"


H2H_COLS = [("ht", "Poločas"), ("corners", "Rohy"), ("yellow", "Žluté karty"), ("sot", "Střely na branku"), ("fouls", "Fauly")]


def h2h_columns(rows):
    return [(k, lab) for k, lab in H2H_COLS if any(r.get(k) for r in rows)]


def _h2h_table(m):
    rows = m.get("h2h") or []
    if not rows:
        return ""
    cols = h2h_columns(rows)
    head = "".join(f"<th>{lab}</th>" for _, lab in cols)
    body = ""
    for r in rows:
        d = datetime.fromisoformat(r["date"])
        body += (f"<tr><td class='muted'>{d:%d.%m.%Y}</td><td>{escape(r['home'])} – {escape(r['away'])}</td>"
                 f"<td><span class='pill'>{escape(r['ft'])}</span></td>" + "".join(f"<td>{escape(r.get(k) or '')}</td>" for k, _ in cols) + "</tr>")
    return (f'<table class="stats h2h"><thead><tr><th>Datum</th><th>Head to head · posledních {len(rows)}</th><th>Výsledek</th>{head}</tr></thead>'
            f"<tbody>{body}</tbody></table>")


def _n(t):
    try:
        return float(str(t).replace(" %", "").rstrip("%").replace(",", "."))
    except ValueError:
        return None


def _stat_row(r):
    if r[3] == "sec":
        return f'<tr class="sec"><td colspan="3">{escape(r[0])}</td></tr>'
    if r[3] in ("safe", "value"):
        return (f'<tr class="tip"><td><span class="badge {r[3]}">{escape(r[0])}</span></td>'
                f'<td colspan="2"><b>{escape(r[1])}</b></td></tr>')
    a, b = _n(r[1]), _n(r[2])
    mx = max(a or 0, b or 0) or 1
    cells = ""
    for t, v, side in ((r[1], a, "h"), (r[2], b, "a")):
        best = " best" if v is not None and v == mx and a != b else ""
        bar = f'<span class="bar {side}"><i style="width:{max(3, 100 * v / mx):.0f}%"></i></span>' if v is not None else ""
        cells += f'<td class="val{best}">{escape(t)}{bar}</td>'
    return f"<tr><td>{escape(r[0])}</td>{cells}</tr>"


def render_html(payload):
    gen = datetime.fromisoformat(payload["generated"])
    top_rows = "".join(
        f"<tr><td>{i}</td><td>{_tip_line(t)}</td><td>{escape(t['match'])}<br><small>{escape(t['competition'])}</small></td>"
        f"<td>{_when(t['kickoff'])}</td></tr>"
        for i, t in enumerate(payload["top"], 1)
    ) or '<tr><td colspan="4">Žádný tip se třemi hvězdičkami.</td></tr>'

    bb_rows = "".join(
        f"<tr><td>{escape(b['match'])}<br><small>{_when(b['kickoff'])}</small></td>"
        f"<td>{' + '.join(escape(x) for x in b['legs'])}</td><td>{b['stars']}</td></tr>"
        for b in payload.get("builders", [])
    ) or '<tr><td colspan="3">Žádný bet builder.</td></tr>'

    pk = payload.get("picks") or {}

    def _leg(x):
        src = f"Betano {x['odds']}" if x["real"] else f"~{x['odds']} odhad"
        return f"{escape(x['tip'])} <small>({src}, vyšlo {x['hits']}, forma {x.get('form') or '–'})</small>"
    picks_html = ""
    if pk.get("builder"):
        b = pk["builder"]
        picks_html += (f"<h3>🥇 Bet builder dne: {escape(b['match'])} {_when(b['kickoff'])} · kurz ~{b['odds_txt']} · šance ~{b['prob']:.0%}</h3><ol>"
                       + "".join(f"<li>{_leg(x)}</li>" for x in b["legs"]) + "</ol>")
    for tk in pk.get("tickets") or []:
        picks_html += (f"<h3>🎟️ {escape(tk['name'])} · kurz ~{tk['odds_txt']} · šance ~{tk['prob']:.0%}</h3><ol>"
                       + "".join(f"<li><b>{escape(x['match'])}</b> {_when(x['kickoff'])}: {_leg(x)}</li>" for x in tk["legs"]) + "</ol>")
    if picks_html:
        picks_html = ("<h2>🎯 Doporučení dne</h2><div class='wrap' style='padding:4px 16px'>" + picks_html +
                      "<p class='muted' style='font-size:13px'>Šance je odhad ze statistik (nohy se berou jako nezávislé). "
                      "U karet Betano počítá i červené.</p></div>")

    cards = []
    for m in payload["matches"]:
        rows = m.get("table", [])
        secs = [i for i, r in enumerate(rows) if r[3] == "sec"] + [len(rows)]
        cut = secs[(len(secs)) // 2] if len(secs) > 2 else len(rows)
        thead = (f"<thead><tr><th></th><th><b class='dot h'></b>Domácí<br>{escape(m['home'])}</th>"
                 f"<th><b class='dot a'></b>Hosté<br>{escape(m['away'])}</th></tr></thead>")
        halves = "".join(f'<table class="stats">{thead}<tbody>{"".join(_stat_row(r) for r in part)}</tbody></table>'
                         for part in (rows[:cut], rows[cut:]) if part)
        if m.get("players"):
            def _pt(team, rs):
                head = "<tr><th>Hráč</th><th>Záp.</th><th>G</th><th>A</th><th>SnB ⌀</th><th>Stř. ⌀</th><th>Mimo ⌀</th><th>ŽK</th><th>Faul ⌀</th><th>SnB posl. 5</th></tr>"
                f1 = lambda v: "–" if v is None else f"{v:.1f}".replace(".", ",")
                body = "".join(
                    f"<tr><td>{escape(r['name'])}{'' if r.get('lineup') else ' *'}</td><td>{r['n']}</td><td>{r['goals']}</td><td>{r['assists']}</td>"
                    f"<td>{f1(r['sot'])}</td><td>{f1(r['shots'])}</td><td>{f1(r['off'])}</td><td>{r['yc']}</td><td>{f1(r.get('fouls'))}</td>"
                    f"<td>{' '.join(str(v) for v in r.get('last5_sot') or [])}</td></tr>" for r in rs)
                return f'<table class="stats"><thead><tr><th colspan="10">{escape(team)}</th></tr>{head}</thead><tbody>{body}</tbody></table>'
            halves = _pt(m["home"], m["players"].get("home", [])) + _pt(m["away"], m["players"].get("away", []))
        h2h_html = _h2h_table(m)
        ai = m.get("ai") or {}
        ai_html = ""
        if ai.get("missing"):
            ai_html = "<div class='ai'><b>🤖 AI rozbor</b>: pro tento zápas chybí, tipy jsou jen ze statistik.</div>"
        elif ai:
            parts = [f"<p><b>Shrnutí:</b> {escape(ai['summary'])}</p>" if ai.get("summary") else "",
                     f"<p><b>Forma:</b> {escape(ai['form'])}</p>" if ai.get("form") else "",
                     ("<ul>" + "".join(f"<li>{escape(n)}</li>" for n in ai.get("news", [])) + "</ul>") if ai.get("news") else "",
                     "".join(f"<p class='drop'><b>AI vyřadila {escape(d['tip'])}</b>: {escape(d['reason'])}</p>" for d in ai.get("dropped", [])),
                     ("<p class='muted'>Zdroje: " + ", ".join(f"<a href='{escape(u)}' rel='nofollow noopener'>{i + 1}</a>" for i, u in enumerate(ai.get("sources", []))) + "</p>") if ai.get("sources") else ""]
            ai_html = "<div class='ai'><h3>🤖 AI rozbor</h3>" + "".join(parts) + "</div>"
        reasons_html = ("<h3>Odůvodnění tipů</h3><ul class='why'>" + "".join(
            f"<li><span class='badge {k}'>{'Safe' if k == 'safe' else 'Value'}</span> <b>{escape(b)}: {escape(t)}</b> – {escape(w)}</li>"
            for k, b, t, w in ((x["kind"], x["block"], x["tip"], x["why"]) for x in m.get("reasons", []))) + "</ul>") if m.get("reasons") else ""
        analysis = "".join(f"<p>{escape(x)}</p>" for x in m.get("analysis", []))
        tips = "".join(f"<li>{_tip_line(t)}</li>" for t in m["tips"]) or "<li class='muted'>bez tipu</li>"
        bb = m.get("builder")
        bb_html = (f"<p class='bb'>🧩 Bet builder: {' + '.join(escape(x) for x in bb['legs'])} {bb['stars']}</p>"
                   if bb else "")
        chips = "".join(f'<span class="chip">{escape(t["tip"])} {t["stars"]}</span>' for t in m["tips"][:3])
        cards.append(f"""
<details class="match"{' open' if m['tips'] else ''}>
<summary><b>{escape(m['match'])}</b> <span class="muted">{escape(m['competition'])} · {_when(m['kickoff'])}</span> {chips}</summary>
<p class="mhead"><b>{escape(m['home'])} vs {escape(m['away'])}</b> · Datum: {_when(m['kickoff'])}</p>
<div class="halves">{halves}</div>
{ai_html}
{reasons_html}
{h2h_html}
<div class="an">{analysis}{bb_html}<ul>{tips}</ul></div>
</details>""")
    matches_html = "".join(cards) or "<p>Na tento den žádné zápasy sledovaných soutěží.</p>"
    warn = f'<p class="warn">⚠️ {escape(payload["warning"])}</p>' if payload.get("warning") else ""

    return f"""<!DOCTYPE html>
<html lang="cs"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Betting asistent – tipy</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#0f1419;color:#e6e6e6}}
main{{max-width:1200px;margin:auto;padding:20px}}
h1{{margin:.2em 0}} h2{{margin-top:1.6em;border-bottom:1px solid #2a323c;padding-bottom:.3em}}
.muted,small{{color:#8b98a5}}
.wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:14px;background:#fff;color:#1d0a30;border-radius:8px;overflow:hidden}}
th,td{{padding:8px 12px;border-bottom:1px solid #e6e2ec;text-align:left;vertical-align:middle}}
th{{background:#3a1c5c;color:#fff;font-weight:700;font-size:11px;text-transform:uppercase;letter-spacing:.06em}}
.match{{background:#131920;border:1px solid #222a33;border-radius:10px;margin:10px 0;padding:10px 14px}}
.match summary{{cursor:pointer;line-height:1.9}}
.chip{{display:inline-block;background:#1d2a36;border-radius:12px;padding:0 8px;margin-left:6px;font-size:13px}}
.halves{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:8px;align-items:start}} .halves table{{font-size:16px}} .ai{{background:#e1eefc;color:#1d0a30;border-left:5px solid #1e6ed2;border-radius:8px;padding:10px 14px;margin:14px 0}} .ai a{{color:#1e6ed2}} .drop{{color:#b00020}}
.why{{list-style:none;padding:0;font-size:15px;line-height:1.5}} .why li{{margin:6px 0}}
.mhead{{font-size:18px;margin:12px 0 0}} .an{{margin-top:14px}}
@media(max-width:900px){{.halves{{grid-template-columns:1fr}}}}
.grid{{display:grid;grid-template-columns:minmax(300px,540px) 1fr;gap:18px;margin-top:10px}}
@media(max-width:800px){{.halves{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:8px;align-items:start}} .halves table{{font-size:16px}} .ai{{background:#e1eefc;color:#1d0a30;border-left:5px solid #1e6ed2;border-radius:8px;padding:10px 14px;margin:14px 0}} .ai a{{color:#1e6ed2}} .drop{{color:#b00020}}
.why{{list-style:none;padding:0;font-size:15px;line-height:1.5}} .why li{{margin:6px 0}}
.mhead{{font-size:18px;margin:12px 0 0}} .an{{margin-top:14px}}
@media(max-width:900px){{.halves{{grid-template-columns:1fr}}}}
.grid{{grid-template-columns:1fr}}}}
.an p{{margin:.35em 0;font-size:14px;line-height:1.45}} .an ul{{padding-left:18px;font-size:14px}}
table a{{color:#7a3ff2}}
.stats .sec td{{background:#f5f2f9;color:#766a85;font-weight:700;font-size:11px;text-transform:uppercase;letter-spacing:.06em;padding:6px 12px}}
.stats .exp td{{background:#ede4fc;font-weight:700}}
.stats td.val{{min-width:90px}} .stats td.best{{font-weight:700}}
.bar{{display:block;height:4px;background:#eeebf2;border-radius:2px;margin-top:4px}} .bar i{{display:block;height:4px;border-radius:2px}}
.bar.h i{{background:#7a3ff2}} .bar.a i{{background:#00b3a4}}
.dot{{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}} .dot.h{{background:#7a3ff2}} .dot.a{{background:#00b3a4}}
.pill{{display:inline-block;background:#ffecb3;border-radius:10px;padding:1px 9px;font-weight:700}}
.badge{{display:inline-block;color:#fff;border-radius:9px;padding:1px 9px;font-size:11px;font-weight:700;text-transform:uppercase}} .badge.safe{{background:#00965a}} .badge.value{{background:#e87800}}
.stats .sec td{{color:#1d0a30;border-left:4px solid #3a1c5c}}
.h2h{{margin-top:14px;font-size:13px}} .h2h th,.h2h td{{white-space:nowrap}} .h2h td{{text-align:center}} .h2h td:nth-child(2){{text-align:left}} table .muted,table small{{color:#595959}}
.bb{{color:#ffd479}} .warn{{background:#2a2212;border-radius:8px;padding:10px 12px;color:#ffd479}}
</style></head><body><main>
<h1>⚽ Betting asistent</h1>
<p><a href="tikety.html" style="color:#9d7bff">🎫 Dnešní tikety (živě)</a> · <a href="bilance.html" style="color:#9d7bff">📒 Bilance tiketů</a></p>
<p class="muted">Tipy na {escape(payload.get("day_label", ""))} · aktualizováno {gen:%d.%m.%Y %H:%M} · {escape(", ".join(payload["competitions"]))}</p>
{warn}
<h2>🏆 Nejjistější safe tipy</h2>
<div class="wrap"><table><thead><tr><th>#</th><th>Tip a proč</th><th>Zápas</th><th>Čas</th></tr></thead>
<tbody>{top_rows}</tbody></table></div>
{picks_html}
<h2>🧩 Bet buildery</h2>
<div class="wrap"><table><thead><tr><th>Zápas</th><th>Bet builder</th><th>Jistota</th></tr></thead>
<tbody>{bb_rows}</tbody></table></div>
<h2>📊 Rozbor zápasů</h2>
{matches_html}
<h2>Jak to počítám</h2>
<p class="muted" style="font-size:13px">Statistiky z posledních {C.TEAM_LAST_N} zápasů každého týmu. Všechno se srovnává se soupeřem:
čekané rohy, střely, góly i fauly = průměr toho, co tým sám dělá, a toho, co soupeř povoluje (domácí doma, hosté venku).
Safe tip = odhad kurzu 1,30–1,60, ve směru očekávání a musí držet i ve formě (posledních 5 zápasů obou týmů aspoň 70 %,
nesmí selhat v obou posledních 2 zápasech týmu). Value tip = odhad kurzu 1,80–3,00 ve směru očekávání.
Kurz = 1 / úspěšnost v zápasech domácích doma a hostů venku, skutečný kurz u sázkovky se může lišit. Sestavy a rozhodčí zkontroluj hodinu před výkopem.
Střelci: góly hráče za sezónu (football-data.org) přepočtené podle formy týmu v posledních 5 zápasech a obrany soupeře;
střely hráčů na branku za celou sezónu z PitchAPI (zablokované střely se nepočítají), tip 1+/2+ střely jen když
drží i v posledních 5 zápasech hráče; formu hráče a sestavu ověřuje AI. Jsou to tipy podle statistik, žádná záruka.</p>
</main></body></html>"""
