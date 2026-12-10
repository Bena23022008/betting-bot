"""Statická HTML stránka s tipy (bez závislostí)."""
from datetime import datetime
from html import escape

from . import config as C
from .rules import fmt

DAYS = ["Po", "Út", "St", "Čt", "Pá", "So", "Ne"]


def _when(iso):
    d = datetime.fromisoformat(iso)
    return f"{DAYS[d.weekday()]} {d:%d.%m. %H:%M}"


def _shooters(p):
    return ", ".join(f"{escape(s['name'])} {fmt(s['avg'], 2)}" for s in p.get("shooters", [])) or "–"


def _pct(x):
    return "–" if x is None else f"{x:.0%}"


def _scorers(p):
    return ", ".join(f"{escape(s['name'])} {s['goals']}" for s in p.get("scorers", [])) or "–"


def render_html(payload):
    gen = datetime.fromisoformat(payload["generated"])
    top_rows = "".join(
        f"<tr><td>{i}</td><td><b>{escape(t['tip'])}</b></td><td>{escape(t['match'])}<br>"
        f"<small>{escape(t['competition'])}</small></td><td>{_when(t['kickoff'])}</td>"
        f"<td>{escape(t['why'])}</td></tr>"
        for i, t in enumerate(payload["top"], 1)
    ) or '<tr><td colspan="5">Žádný nadcházející zápas zatím nesplnil pravidla.</td></tr>'

    match_rows = []
    for m in payload["matches"]:
        h, a = m["home_profile"], m["away_profile"]
        tips = ", ".join(escape(t["tip"]) for t in m["tips"]) or '<span class="muted">bez tipu</span>'
        match_rows.append(
            f"<tr><td>{escape(m['match'])}<br><small>{escape(m['competition'])}</small></td>"
            f"<td>{_when(m['kickoff'])}</td><td>{tips}</td>"
            f"<td>{fmt(h['corners_home'])}</td><td>{fmt(a['corners_away'])}</td>"
            f"<td>{fmt(h['yellow'])}</td><td>{fmt(a['yellow'])}</td>"
            f"<td>{fmt(h.get('fouls'))}</td><td>{fmt(a.get('fouls'))}</td>"
            f"<td>{_pct(h.get('ht_draw_rate'))} / {_pct(a.get('ht_draw_rate'))}</td>"
            f"<td>{_scorers(h)}</td><td>{_scorers(a)}</td>"
            f"<td>{_shooters(h)}</td><td>{_shooters(a)}</td>"
            f"<td>{h['n']} / {a['n']}</td></tr>"
        )
    match_html = "".join(match_rows) or '<tr><td colspan="15">Žádné zápasy v nejbližších dnech.</td></tr>'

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
table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{padding:8px 10px;border-bottom:1px solid #222a33;text-align:left;vertical-align:top}}
th{{position:sticky;top:0;background:#151b22;color:#9fb0c0;font-weight:600}}
tr:hover td{{background:#151b22}}
.note{{background:#151b22;border-radius:8px;padding:12px 14px;font-size:13px;color:#9fb0c0}}
</style></head><body><main>
<h1>⚽ Betting asistent</h1>
<p class="muted">Aktualizováno {gen:%d.%m.%Y %H:%M} · tipy na {escape(payload.get("day_label", ""))} · soutěže: {escape(", ".join(payload["competitions"]))}</p>

<h2>Top tipy</h2>
<div class="wrap"><table><thead><tr><th>#</th><th>Tip</th><th>Zápas</th><th>Čas</th><th>Proč</th></tr></thead>
<tbody>{top_rows}</tbody></table></div>

<h2>Rozbor zápasů</h2>
<div class="wrap"><table><thead><tr><th>Zápas</th><th>Čas</th><th>Tipy</th>
<th>Rohy domácí doma</th><th>Rohy hosté venku</th><th>Karty domácí</th><th>Karty hosté</th><th>Fauly domácí</th><th>Fauly hosté</th><th>Remíza v poločase D / H</th>
<th>Střelci domácí</th><th>Střelci hosté</th><th>SnB domácí</th><th>SnB hosté</th><th>Zápasů v datech</th></tr></thead>
<tbody>{match_html}</tbody></table></div>

<h2>Jak to počítám</h2>
<div class="note">
Rohy = průměr rohů týmu (domácí doma, hosté venku). Karty = žluté karty týmu na zápas, posledních {C.CARDS_LAST_N} zápasů.
SnB = střely na branku hráče na zápas (min. {C.SOT_MIN_APPS} zápasů, průměr ≥ {fmt(C.SOT_MIN_AVG)}, aspoň 1 SnB v ≥ {C.SOT_MIN_HIT_RATE:.0%} zápasů).
Fauly nad {fmt(C.FOULS_LINE)} při součtu ≥ {fmt(C.FOULS_OVER_MIN_TOTAL)}, pod při ≤ {fmt(C.FOULS_UNDER_MAX_TOTAL)}.
Poločas: remíza při ≥ {C.HT_DRAW_MIN_RATE:.0%} poločasových remíz u obou týmů; pod 1,5 gólu v 1. poločase při průměru ≤ {fmt(C.HT_UNDER15_MAX_AVG)}.
Střelec gólu: ≥ {fmt(C.SCORER_MIN_RATE, 2)} gólu na zápas (min. {C.SCORER_MIN_APPS} zápasů).
Karty nad {fmt(C.CARDS_LINE)} při součtu ≥ {fmt(C.CARDS_OVER_MIN_TOTAL)}, pod při ≤ {fmt(C.CARDS_UNDER_MAX_TOTAL)}.
Rohy pod {fmt(C.CORNERS_UNDER_LINE)} při součtu ≤ {fmt(C.CORNERS_UNDER_MAX_TOTAL)}, rohy týmu nad {fmt(C.CORNERS_TEAM_OVER_LINE)} při průměru ≥ {fmt(C.CORNERS_TEAM_OVER_MIN)}.
Data: API-Football. Statistiky z posledních {C.TEAM_LAST_N} zápasů týmu ve všech soutěžích.{(" <b>" + escape(payload["warning"]) + "</b>") if payload.get("warning") else ""}
Jsou to jen tipy podle pravidel, žádná záruka výhry.
</div>
</main></body></html>"""
