"""Bilance tiketů na web + samoučení z vlastních výsledků.

Použití: python -m bot.bilance_web <složka s data/> <výstupní složka webu>
 - projde všechny data/*/tikety.json,
 - napíše <web>/bilance.html (graf zisku, úspěšnost podle typu sázky, ligy a druhu tiketu),
 - napíše data/bilance.json (souhrn) a data/calib_legs.json (opravy šancí pro bot.selfcalib).
"""
from .nav import nav_html
import glob
import html
import json
import os
import sys
from collections import defaultdict

from .tickets import category, label, load, ticket_odds, ticket_result, ticket_return
from . import clv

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


P_BUCKETS = ((0.0, 0.80, "pod 80 %"), (0.80, 0.85, "80–85 %"), (0.85, 0.90, "85–90 %"), (0.90, 1.01, "90 % a víc"))


def p_buckets(days):
    """Přesnost podle čekané šance: vychází noha s 90 % opravdu častěji než s 80 %? (kalibrace odhadu)"""
    out = {name: {"n": 0, "hits": 0, "psum": 0.0} for _, _, name in P_BUCKETS}
    for d in days:
        for leg in d["legs"].values():
            if leg.get("result") not in ("win", "loss") or not leg.get("p"):
                continue
            p = float(leg["p"])
            name = next(n for lo, hi, n in P_BUCKETS if lo <= p < hi)
            b = out[name]
            b["n"] += 1
            b["hits"] += leg["result"] == "win"
            b["psum"] += p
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
            res = "cashout" if t.get("cashout") is not None else ticket_result(t, legs)
            o = ticket_odds(t, legs)
            stake = float(t.get("stake") or 100)
            r = ticket_return(t, legs)
            tickets.append({"day": d["day"], "name": t.get("name"), "odds": o, "result": res, "stake": stake,
                            "placed": t.get("placed")})
            if res is None or t.get("placed") is False:
                continue
            settled = True
            ret = r
            total_stake += stake
            total_ret += ret
            day_profit += ret - stake
            y = by_name[t.get("name") or "?"]
            y[0] += 1
            y[1] += ret > stake
            y[2] += ret - stake
        if settled:
            curve.append((d["day"], round((curve[-1][1] if curve else 0) + day_profit, 2)))
    placed = [t for t in tickets if t["result"] in ("win", "loss", "cashout") and t.get("placed") is not False]
    avg_odds = round(sum(t["odds"] for t in placed) / len(placed), 2) if placed else None
    return {"avg_odds": avg_odds, "n_tickets": len(placed), "wins": sum(t["result"] in ("win", "cashout") for t in placed),
            "stake": round(total_stake, 2), "return": round(total_ret, 2), "profit": round(total_ret - total_stake, 2),
            "roi": round((total_ret - total_stake) / total_stake, 3) if total_stake else None,
            "curve": curve, "by_league": {k: {"n": v[0], "hits": v[1]} for k, v in by_league.items()},
            "by_ticket": {k: {"n": v[0], "wins": v[1], "profit": round(v[2], 2)} for k, v in by_name.items()},
            "tickets": tickets}


def _svg(curve, w=620, h=300, pad=52):
    if not curve:
        return "<p class=muted>Zatím žádné vyhodnocené tikety.</p>"
    curve = [("start", 0)] + list(curve)
    ys = [c[1] for c in curve]
    lo, hi = min(ys + [0]), max(ys + [0])
    if hi == lo:
        hi, lo = hi + 100, lo - 100
    span = hi - lo
    hi, lo = hi + span * 0.08, lo - span * 0.08
    n = max(1, len(curve) - 1)
    X = lambda i: pad + (w - pad - 16) * (i / n)
    Y = lambda v: 16 + (h - pad - 16) * (hi - v) / (hi - lo)
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, (_, v) in enumerate(curve))
    base = Y(lo)
    area = f"M{X(0):.1f},{base:.1f} L" + " L".join(f"{X(i):.1f},{Y(v):.1f}" for i, (_, v) in enumerate(curve)) + f" L{X(n):.1f},{base:.1f} Z"
    grid = ""
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        grid += (f'<line x1="{pad}" x2="{w - 16}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#1f2a37"/>'
                 f'<text x="{pad - 8}" y="{Y(v) + 4:.1f}" font-size="11" text-anchor="end" fill="#7d8a99">{v:,.0f}</text>'.replace(",", " "))
    dots = "".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" fill="#3b9bff" stroke="#0b1016" stroke-width="2">'
                   f'<title>{html.escape(d)}: {v:+.0f} Kč</title></circle>' for i, (d, v) in enumerate(curve) if d != "start")
    labels = "".join(f'<text x="{X(i):.1f}" y="{h - pad + 20}" font-size="11" text-anchor="middle" fill="#7d8a99">{d[8:10]}.{d[5:7]}.</text>'
                     for i, (d, _) in enumerate(curve) if d != "start")
    return (f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Graf zisku">'
            '<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b9bff" stop-opacity=".45"/>'
            '<stop offset="1" stop-color="#3b9bff" stop-opacity="0"/></linearGradient></defs>'
            f'{grid}<line x1="{pad}" x2="{w - 16}" y1="{Y(0):.1f}" y2="{Y(0):.1f}" stroke="#3a4656" stroke-dasharray="4 4"/>'
            f'<path d="{area}" fill="url(#ga)"/><polyline points="{pts}" fill="none" stroke="#3b9bff" stroke-width="3" stroke-linejoin="round"/>'
            f'{dots}{labels}'
            f'<text x="14" y="{(h - pad) / 2:.0f}" font-size="11" fill="#7d8a99" transform="rotate(-90 14 {(h - pad) / 2:.0f})" text-anchor="middle">Kč</text>'
            f'<text x="{(w + pad) / 2:.0f}" y="{h - 6}" font-size="11" fill="#7d8a99" text-anchor="middle">Období</text></svg>')


def _pct(a, b):
    return f"{100 * a / b:.0f} %" if b else "–"


def render(days, summ, cal, budget_txt=""):
    e = html.escape
    rows_cat = "".join(
        f"<tr><td>{e(c)}</td><td>{v['hits']}/{v['n']}</td><td>{_pct(v['hits'], v['n'])}</td><td>{100 * v['mean_p']:.0f} %</td>"
        f"<td>{v['factor']:.2f}</td><td>{e(v['flag'])}</td></tr>"
        for c, v in sorted(cal.items(), key=lambda kv: (-kv[1]["n"], kv[0])))
    rows_pb = "".join(f"<tr><td>{e(k)}</td><td>{v['hits']}/{v['n']}</td><td>{_pct(v['hits'], v['n'])}</td>"
                      f"<td>{100 * v['psum'] / v['n']:.0f} %</td></tr>"
                      for k, v in p_buckets(days).items() if v["n"])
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
            mark = "💰" if t.get("cashout") is not None else {"win": "✅", "loss": "❌"}.get(res, "⏳")
            lines = "".join(
                f"<li>{ {'win': '✅', 'loss': '❌', 'void': '↩️'}.get((legs.get(l) or {}).get('result'), '⏳') } "
                f"{e(label(legs.get(l) or {}))} · {e(str((legs.get(l) or {}).get('odds') or ''))} · <span class=muted>{e((legs.get(l) or {}).get('match') or '')}</span>"
                + (f" <small>(skutečnost {legs[l]['actual']})</small>" if (legs.get(l) or {}).get("actual") is not None else "") + "</li>"
                for l in t.get("legs") or [])
            items.append(f"<details><summary>{mark} <b>{e(t.get('name') or t.get('id'))}</b> · kurz {ticket_odds(t, legs)}"
                         + (" · nevsazeno" if t.get("placed") is False else "")
                         + (f" · vybráno {t['cashout']:.0f} Kč" if t.get("cashout") is not None else "")
                         + (f" · vyplaceno {t['payout']:.0f} Kč" if t.get("payout") is not None else "") + f"</summary><ul>{lines}</ul></details>")
        days_html.append(f"<h3>{d['day'][8:10]}. {d['day'][5:7]}. {d['day'][:4]}</h3>" + "".join(items))
    roi = f"{100 * summ['roi']:+.2f} %".replace(".", ",") if summ["roi"] is not None else "–"
    avg = f"{summ['avg_odds']:.2f}".replace(".", ",") if summ.get("avg_odds") else "–"
    profit = f"{summ['profit']:+,.0f} Kč".replace(",", " ")
    nlegs = sum(1 for d in days for l in d["legs"].values() if l.get("result") in ("win", "loss"))
    hits = sum(1 for d in days for l in d["legs"].values() if l.get("result") == "win")
    ic = lambda p: f'<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="#3b9bff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
    kpis = [
        (ic('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>'), "Vsazených tiketů", str(summ.get("n_tickets") or 0)),
        (ic('<path d="M4 18l5-6 4 3 7-9"/><path d="M15 6h5v5"/>'), "Yield", roi),
        (ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9 9.5c0-1.2 1.3-2 3-2s3 .8 3 2-1.3 1.8-3 2.2-3 1-3 2.3 1.3 2 3 2 3-.8 3-2"/>'), "Průměrný kurz", avg),
        (ic('<path d="M3 7h18v12H3z"/><path d="M3 11h18"/><circle cx="16" cy="15" r="1.5"/>'), "Čistý zisk", profit),
    ]
    tiles = "".join(f'<div class="tile">{i}<span>{e(t)}</span><b class="{"neg" if t in ("Čistý zisk", "Yield") and summ["profit"] < 0 else ""}">{e(v)}</b></div>'
                    for i, t, v in kpis)
    stat_rows = [("Počet tiketů", str(summ.get("n_tickets") or 0)),
                 ("Vyšlo tiketů", f"{summ.get('wins', 0)}/{summ.get('n_tickets') or 0}"),
                 ("Úspěšnost noh", f"{hits}/{nlegs} ({_pct(hits, nlegs)})"),
                 ("Průměrný kurz", avg), ("Vsazeno", f"{summ['stake']:,.0f} Kč".replace(",", " ")),
                 ("Yield", roi), ("Čistý zisk", profit),
                 ("Kurz vs. pozdější kurz (CLV)", clv.text(clv.summary(days)))]
    stab = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in stat_rows)
    return f"""<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bilance tiketů</title><style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#06090d;color:#e8edf3}}
main{{max-width:1080px;margin:auto;padding:28px 20px}} a{{color:#3b9bff}} .muted,small{{color:#7d8a99}}
nav{{display:flex;gap:18px;font-size:14px}} nav a{{color:#9fb0c3;text-decoration:none}}
.hero{{text-align:center;margin:34px 0 26px}} .hero h1{{font-size:54px;letter-spacing:2px;margin:0;font-weight:900;text-transform:uppercase}}
.hero p{{color:#9fb0c3;margin:8px 0 0}}
.tiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:22px}}
.tile{{background:#0e141b;border:1px solid #1a2430;border-radius:16px;padding:20px 18px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}}
.tile span{{color:#9fb0c3;font-size:14px}} .tile b{{font-size:30px;color:#3b9bff;font-weight:800}} .tile b.neg{{color:#ff5d6c}}
.card{{background:#0e141b;border:1px solid #1a2430;border-radius:20px;padding:22px;display:grid;grid-template-columns:1fr 1.5fr;gap:24px;align-items:start}}
.card h2,.chart h2{{margin:0 0 12px;font-size:20px}}
.stab{{margin:0}} .stab tr:nth-child(odd) td{{background:#121a23}} .stab td{{border:0;padding:11px 14px}} .stab td:last-child{{text-align:right;font-weight:700}}
.btn{{display:block;text-align:center;background:#1f7fff;color:#fff;text-decoration:none;font-weight:800;letter-spacing:1px;border-radius:12px;padding:13px;margin-top:16px;text-transform:uppercase;font-size:14px}}
.chart{{background:#0a0f15;border-radius:14px;padding:16px}}
table{{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0 20px}}
th,td{{padding:8px 10px;border-bottom:1px solid #1a2430;text-align:left}} th{{color:#7d8a99;font-weight:600;font-size:12px;text-transform:uppercase}}
section.more{{margin-top:34px}} section.more h2{{font-size:20px;margin-top:28px}}
details{{background:#0e141b;border:1px solid #1a2430;border-radius:10px;margin:6px 0;padding:9px 13px}} ul{{margin:6px 0;padding-left:18px;line-height:1.6}}
@media(max-width:820px){{.tiles{{grid-template-columns:1fr 1fr}}.card{{grid-template-columns:1fr}}.hero h1{{font-size:38px}}}}
</style></head><body>{nav_html("bilance")}<main>
<div class="hero"><h1>Statistiky</h1><p>Všechny naše vsazené tikety, poctivě vyhodnocené. Žádná záruka.</p></div>
<div class="tiles">{tiles}</div>
<div class="card"><div><h2>Celkem</h2><table class="stab">{stab}</table>
<p class=muted>{e(budget_txt)}</p><a class="btn" href="#vse">Kompletní statistiky</a></div>
<div class="chart"><h2>Graf zisku</h2>{_svg(summ['curve'])}</div></div>
<section class="more" id="vse">
<h2>Podle druhu tiketu</h2><table><tr><th>Tiket</th><th>Vyšlo</th><th>Zisk</th></tr>{rows_t}</table>
<h2>Podle typu sázky</h2><p class=muted>„Oprava“ = jak bot sám upraví šanci u dalších tipů tohoto typu (1,00 = beze změny).</p>
<table><tr><th>Typ</th><th>Vyšlo</th><th>Úspěšnost</th><th>Čekali jsme</th><th>Oprava</th><th></th></tr>{rows_cat}</table>
<h2>Podle čekané šance</h2><p class=muted>Sedí odhad? Když nohy s vyšší šancí nevycházejí častěji, model přestřeluje.</p>
<table><tr><th>Čekaná šance</th><th>Vyšlo</th><th>Úspěšnost</th><th>Čekali jsme</th></tr>{rows_pb}</table>
<h2>Podle ligy</h2><table><tr><th>Liga</th><th>Vyšlo</th><th>Úspěšnost</th></tr>{rows_lg}</table>
<h2>Tikety po dnech</h2>{''.join(days_html)}
<p class=muted>Zisk počítá skutečné vklady a skutečně vyplacené/vybrané částky (💰 = předčasně vybráno). Kde výplatu neznáme, počítá se součin kurzů. Žádná záruka.</p>
</section></main></body></html>"""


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
