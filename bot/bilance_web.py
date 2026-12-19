"""Bilance tiketů na web + samoučení z vlastních výsledků.

Použití: python -m bot.bilance_web <složka s data/> <výstupní složka webu>
 - projde všechny data/*/tikety.json,
 - napíše <web>/bilance.html (graf zisku, úspěšnost podle typu sázky, ligy a druhu tiketu),
 - napíše data/bilance.json (souhrn) a data/calib_legs.json (opravy šancí pro bot.selfcalib).
"""
import glob
import html
import json
import os
import sys
from collections import defaultdict

from .tickets import category, label, load, ticket_odds, ticket_result

K = 10            # síla „předchozí víry“: s málo nohama se šance mění jen málo
MIN_FLAG = 8      # od kolika noh se kategorie může označit „vyhýbat se“
FACTOR_RANGE = (0.80, 1.15)


def collect(root):
    days = []
    for path in sorted(glob.glob(os.path.join(root, "data", "*", "tikety.json"))):
        d = load(path)
        if d and d.get("legs"):
            d.setdefault("day", os.path.basename(os.path.dirname(path)))
            days.append(d)
    return days


def calib_table(days):
    """Pro každou kategorii: kolik noh, kolik vyšlo, průměrná šance, kterou jsme čekali, a oprava (faktor)."""
    acc = defaultdict(lambda: {"n": 0, "hits": 0, "psum": 0.0, "pn": 0})
    for d in days:
        for leg in d["legs"].values():
            if leg.get("result") not in ("win", "loss"):
                continue
            a = acc[category(leg)]
            a["n"] += 1
            a["hits"] += leg["result"] == "win"
            if leg.get("p"):
                a["psum"] += float(leg["p"])
                a["pn"] += 1
    out = {}
    for cat, a in acc.items():
        mean_p = a["psum"] / a["pn"] if a["pn"] else 0.8
        rate = a["hits"] / a["n"]
        shrunk = (a["hits"] + K * mean_p) / (a["n"] + K)
        f = max(FACTOR_RANGE[0], min(FACTOR_RANGE[1], shrunk / mean_p))
        flag = "vyhýbat se" if a["n"] >= MIN_FLAG and rate < 0.6 else ("výborné" if a["n"] >= MIN_FLAG and rate >= 0.85 else "")
        out[cat] = {"n": a["n"], "hits": a["hits"], "rate": round(rate, 3), "mean_p": round(mean_p, 3),
                    "factor": round(f, 3), "flag": flag}
    return out


def summary(days):
    by_league, by_name, curve = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0, 0.0]), []
    total_stake = total_ret = 0.0
    tickets = []
    for d in days:
        legs = d["legs"]
        for leg in legs.values():
            if leg.get("result") in ("win", "loss"):
                x = by_league[leg.get("league") or "?"]
                x[0] += 1
                x[1] += leg["result"] == "win"
        day_profit, settled = 0.0, False
        for t in d.get("tickets") or []:
            res = ticket_result(t, legs)
            o = ticket_odds(t, legs)
            stake = float(t.get("stake") or 100)
            tickets.append({"day": d["day"], "name": t.get("name"), "odds": o, "result": res, "stake": stake,
                            "placed": t.get("placed")})
            if res is None or t.get("placed") is False:
                continue
            settled = True
            ret = stake * o if res == "win" else 0.0
            total_stake += stake
            total_ret += ret
            day_profit += ret - stake
            y = by_name[t.get("name") or "?"]
            y[0] += 1
            y[1] += res == "win"
            y[2] += ret - stake
        if settled:
            curve.append((d["day"], round((curve[-1][1] if curve else 0) + day_profit, 2)))
    return {"stake": round(total_stake, 2), "return": round(total_ret, 2), "profit": round(total_ret - total_stake, 2),
            "roi": round((total_ret - total_stake) / total_stake, 3) if total_stake else None,
            "curve": curve, "by_league": {k: {"n": v[0], "hits": v[1]} for k, v in by_league.items()},
            "by_ticket": {k: {"n": v[0], "wins": v[1], "profit": round(v[2], 2)} for k, v in by_name.items()},
            "tickets": tickets}


def _svg(curve, w=760, h=240, pad=36):
    if not curve:
        return "<p class=muted>Zatím žádné vyhodnocené tikety.</p>"
    curve = [("start", 0)] + list(curve)
    ys = [c[1] for c in curve]
    lo, hi = min(ys), max(ys)
    if hi == lo:
        hi, lo = hi + 1, lo - 1
    n = max(1, len(curve) - 1)
    X = lambda i: pad + (w - 2 * pad) * (i / n if len(curve) > 1 else 0.5)
    Y = lambda v: h - pad - (h - 2 * pad) * (v - lo) / (hi - lo)
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, (_, v) in enumerate(curve))
    last = curve[-1][1]
    col = "#00b37a" if last >= 0 else "#e5484d"
    dots = "".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.5" fill="{col}"><title>{html.escape(d)}: {v:+.0f} Kč</title></circle>'
                   for i, (d, v) in enumerate(curve) if d != "start")
    labels = "".join(f'<text x="{X(i):.1f}" y="{h - 10}" font-size="11" text-anchor="middle" fill="#8b98a5">{d[8:10]}.{d[5:7]}.</text>'
                     for i, (d, _) in enumerate(curve) if d != "start")
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Vývoj zisku">'
            f'<line x1="{pad}" x2="{w - pad}" y1="{Y(0):.1f}" y2="{Y(0):.1f}" stroke="#3a4450" stroke-dasharray="4 4"/>'
            f'<text x="{pad - 6}" y="{Y(0) + 4:.1f}" font-size="11" text-anchor="end" fill="#8b98a5">0</text>'
            f'<text x="{pad - 6}" y="{Y(hi) + 4:.1f}" font-size="11" text-anchor="end" fill="#8b98a5">{hi:+.0f}</text>'
            f'<text x="{pad - 6}" y="{Y(lo) + 4:.1f}" font-size="11" text-anchor="end" fill="#8b98a5">{lo:+.0f}</text>'
            f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>{dots}{labels}</svg>')


def _pct(a, b):
    return f"{100 * a / b:.0f} %" if b else "–"


def render(days, summ, cal, budget_txt=""):
    e = html.escape
    rows_cat = "".join(
        f"<tr><td>{e(c)}</td><td>{v['hits']}/{v['n']}</td><td>{_pct(v['hits'], v['n'])}</td><td>{100 * v['mean_p']:.0f} %</td>"
        f"<td>{v['factor']:.2f}</td><td>{e(v['flag'])}</td></tr>"
        for c, v in sorted(cal.items(), key=lambda kv: (-kv[1]["n"], kv[0])))
    rows_lg = "".join(f"<tr><td>{e(k)}</td><td>{v['hits']}/{v['n']}</td><td>{_pct(v['hits'], v['n'])}</td></tr>"
                      for k, v in sorted(summ["by_league"].items(), key=lambda kv: -kv[1]["n"]))
    rows_t = "".join(f"<tr><td>{e(k)}</td><td>{v['wins']}/{v['n']}</td><td>{v['profit']:+.0f} Kč</td></tr>"
                     for k, v in summ["by_ticket"].items())
    days_html = []
    for d in reversed(days):
        legs = d["legs"]
        items = []
        for t in d.get("tickets") or []:
            res = ticket_result(t, legs)
            mark = {"win": "✅", "loss": "❌"}.get(res, "⏳")
            lines = "".join(
                f"<li>{ {'win': '✅', 'loss': '❌', 'void': '↩️'}.get((legs.get(l) or {}).get('result'), '⏳') } "
                f"{e(label(legs.get(l) or {}))} · {e(str((legs.get(l) or {}).get('odds') or ''))} · <span class=muted>{e((legs.get(l) or {}).get('match') or '')}</span>"
                + (f" <small>(skutečnost {legs[l]['actual']})</small>" if (legs.get(l) or {}).get("actual") is not None else "") + "</li>"
                for l in t.get("legs") or [])
            items.append(f"<details><summary>{mark} <b>{e(t.get('name') or t.get('id'))}</b> · kurz {ticket_odds(t, legs)}"
                         + (" · nevsazeno" if t.get("placed") is False else "") + f"</summary><ul>{lines}</ul></details>")
        days_html.append(f"<h3>{d['day'][8:10]}. {d['day'][5:7]}. {d['day'][:4]}</h3>" + "".join(items))
    roi = f"{100 * summ['roi']:+.0f} %" if summ["roi"] is not None else "–"
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bilance tiketů</title><style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#0f1419;color:#e6e6e6}}
main{{max-width:900px;margin:auto;padding:20px}} a{{color:#9d7bff}} .muted,small{{color:#8b98a5}}
.kpi{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}} .kpi div{{background:#151c24;border-radius:10px;padding:12px}}
.kpi b{{display:block;font-size:22px}} table{{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0 20px}}
th,td{{padding:7px 10px;border-bottom:1px solid #222a33;text-align:left}} th{{color:#8b98a5;font-weight:600;font-size:12px;text-transform:uppercase}}
details{{background:#131920;border:1px solid #222a33;border-radius:8px;margin:6px 0;padding:8px 12px}} ul{{margin:6px 0;padding-left:18px;line-height:1.6}}
@media(max-width:600px){{.kpi{{grid-template-columns:1fr 1fr}}}}
</style></head><body><main>
<p><a href="./">← Tipy</a></p><h1>📒 Bilance tiketů</h1>
<div class="kpi"><div><small>Zisk</small><b>{summ['profit']:+.0f} Kč</b></div><div><small>Vsazeno</small><b>{summ['stake']:.0f} Kč</b></div>
<div><small>ROI</small><b>{roi}</b></div><div><small>Tikety</small><b>{sum(1 for t in summ['tickets'] if t['result'] == 'win')}/{sum(1 for t in summ['tickets'] if t['result'])}</b></div></div>
<p>{e(budget_txt)}</p>
<h2>Vývoj zisku</h2>{_svg(summ['curve'])}
<h2>Podle druhu tiketu</h2><table><tr><th>Tiket</th><th>Vyšlo</th><th>Zisk</th></tr>{rows_t}</table>
<h2>Podle typu sázky</h2><p class=muted>„Oprava“ = jak bot sám upraví šanci u dalších tipů tohoto typu (1,00 = beze změny).</p>
<table><tr><th>Typ</th><th>Vyšlo</th><th>Úspěšnost</th><th>Čekali jsme</th><th>Oprava</th><th></th></tr>{rows_cat}</table>
<h2>Podle ligy</h2><table><tr><th>Liga</th><th>Vyšlo</th><th>Úspěšnost</th></tr>{rows_lg}</table>
<h2>Tikety po dnech</h2>{''.join(days_html)}
<p class=muted>Zisk počítá vklad {int(summ['tickets'][0]['stake']) if summ['tickets'] else 100} Kč na tiket a součin kurzů (Betano u builderu kurz trochu snižuje). Žádná záruka.</p>
</main></body></html>"""


def main(root, web):
    days = collect(root)
    cal = calib_table(days)
    summ = summary(days)
    os.makedirs(web, exist_ok=True)
    with open(os.path.join(web, "bilance.html"), "w", encoding="utf-8") as f:
        from datetime import date
        from .weekly import budget_line, budget_status
        f.write(render(days, summ, cal, budget_line(budget_status(root, days, date.today()))))
    with open(os.path.join(root, "data", "bilance.json"), "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in summ.items() if k != "tickets"} | {"tickets": summ["tickets"][-60:]}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(root, "data", "calib_legs.json"), "w", encoding="utf-8") as f:
        json.dump(cal, f, ensure_ascii=False, indent=1)
    print(f"Bilance: {len(days)} dní, zisk {summ['profit']:+.0f} Kč, ROI {summ['roi']}")
    for c, v in sorted(cal.items(), key=lambda kv: -kv[1]["n"]):
        print(f"  {c}: {v['hits']}/{v['n']} (čekali {100 * v['mean_p']:.0f} %) oprava {v['factor']} {v['flag']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
