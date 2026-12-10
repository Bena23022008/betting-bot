"""Statická HTML stránka: Top tipy, bet buildery a rozbor každého zápasu s tabulkou."""
from datetime import datetime
from html import escape

from . import config as C

DAYS = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]


def _when(iso):
    d = datetime.fromisoformat(iso)
    return f"{DAYS[d.weekday()]} {d:%d.%m. %H:%M}"


def _tip_line(t):
    hits = f" · trefa {t['hits']}" if t.get("hits") else ""
    return f"<b>{escape(t['tip'])}</b> {t['stars']}<br><small>{escape(t['why'])}{hits}</small>"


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

    cards = []
    for m in payload["matches"]:
        table = "".join(
            f'<tr class="sec"><td colspan="4">{escape(r[0])}</td></tr>' if r[1] is None else
            ("<tr class='exp'>" if "čekám" in r[0] else "<tr>") + f"<td>{escape(r[0])}</td><td>{escape(r[1])}</td><td>{escape(r[2])}</td><td class='sum'>{escape(r[3])}</td></tr>"
            for r in m.get("table", []))
        analysis = "".join(f"<p>{escape(x)}</p>" for x in m.get("analysis", []))
        tips = "".join(f"<li>{_tip_line(t)}</li>" for t in m["tips"]) or "<li class='muted'>bez tipu</li>"
        bb = m.get("builder")
        bb_html = (f"<p class='bb'>🧩 Bet builder: {' + '.join(escape(x) for x in bb['legs'])} {bb['stars']}</p>"
                   if bb else "")
        chips = "".join(f'<span class="chip">{escape(t["tip"])} {t["stars"]}</span>' for t in m["tips"][:3])
        cards.append(f"""
<details class="match"{' open' if m['tips'] else ''}>
<summary><b>{escape(m['match'])}</b> <span class="muted">{escape(m['competition'])} · {_when(m['kickoff'])}</span> {chips}</summary>
<div class="grid">
<div><table class="stats"><thead><tr><th>Posl. {C.TEAM_LAST_N} zápasů</th><th>{escape(m['home'])}</th><th>{escape(m['away'])}</th><th>Σ</th></tr></thead>
<tbody>{table}</tbody></table></div>
<div class="an">{analysis}{bb_html}<ul>{tips}</ul></div>
</div></details>""")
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
table{{border-collapse:collapse;width:100%;font-size:14px;background:#fff;color:#000;font-family:Calibri,Segoe UI,Arial,sans-serif}}
th,td{{padding:5px 9px;border:1px solid #bfbfbf;text-align:left;vertical-align:top}}
th{{background:#1f4e79;color:#fff;font-weight:700}}
tbody tr:nth-child(even) td{{background:#f2f2f2}}
.match{{background:#131920;border:1px solid #222a33;border-radius:10px;margin:10px 0;padding:10px 14px}}
.match summary{{cursor:pointer;line-height:1.9}}
.chip{{display:inline-block;background:#1d2a36;border-radius:12px;padding:0 8px;margin-left:6px;font-size:13px}}
.grid{{display:grid;grid-template-columns:minmax(280px,420px) 1fr;gap:18px;margin-top:10px}}
@media(max-width:800px){{.grid{{grid-template-columns:1fr}}}}
.stats td:nth-child(n+2),.stats th:nth-child(n+2){{text-align:right;white-space:nowrap}}
.an p{{margin:.35em 0;font-size:14px;line-height:1.45}} .an ul{{padding-left:18px;font-size:14px}}
.stats .sec td{{background:#bdd7ee !important;color:#1f4e79;font-weight:700;font-size:12px;letter-spacing:.04em;text-align:left}}
.stats .sum{{background:#fff2cc !important;font-weight:700}}
.stats .exp td{{color:#006100;font-weight:700}}
table a{{color:#0563c1}} table .muted,table small{{color:#595959}}
.bb{{color:#ffd479}} .warn{{background:#2a2212;border-radius:8px;padding:10px 12px;color:#ffd479}}
</style></head><body><main>
<h1>⚽ Betting asistent</h1>
<p class="muted">Tipy na {escape(payload.get("day_label", ""))} · aktualizováno {gen:%d.%m.%Y %H:%M} · {escape(", ".join(payload["competitions"]))}</p>
{warn}
<h2>🏆 Top tipy ⭐⭐⭐</h2>
<div class="wrap"><table><thead><tr><th>#</th><th>Tip a proč</th><th>Zápas</th><th>Čas</th></tr></thead>
<tbody>{top_rows}</tbody></table></div>
<h2>🧩 Bet buildery</h2>
<div class="wrap"><table><thead><tr><th>Zápas</th><th>Bet builder</th><th>Jistota</th></tr></thead>
<tbody>{bb_rows}</tbody></table></div>
<h2>📊 Rozbor zápasů</h2>
{matches_html}
<h2>Jak to počítám</h2>
<p class="muted" style="font-size:13px">Statistiky z posledních {C.TEAM_LAST_N} zápasů každého týmu. Všechno se srovnává se soupeřem:
čekané rohy, střely, góly i fauly = průměr toho, co tým sám dělá, a toho, co soupeř povoluje (domácí doma, hosté venku).
Střely hráčů se upraví podle toho, kolik střel na branku pouští obrana soupeře. „Trefa X z Y“ = kolikrát by tip vyšel
v posledních zápasech obou týmů. ⭐⭐⭐ nejsilnější, ⭐ slabší. Sestavy a rozhodčí zkontroluj hodinu před výkopem.
Jsou to tipy podle statistik, žádná záruka.</p>
</main></body></html>"""
