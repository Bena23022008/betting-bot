"""Stránka „Jistoty živě“ (uživatel 30. 12.: „můžeš to hlídat live, abych to viděl… dej to na náš web“).

Jistoty dne (pásmo 95–99 %, bot.predikce.jistoty) a u každé aktuální číslo ze zápasu:
- živě z data/<den>/jistoty_live.json {"Domácí|Hosté": {"min", "g": [h, a], "c": [h, a], "y": [h, a], "s": [h, a], "sot": [h, a]}}
  (stav ze zápasu, chybějící statistika = „?“),
- po zápase z vyhodnocení (pole „vyslo“ / „skutecne“ v data/predikce/<den>.json).
Stav: ✅ splněno, ❌ nevyšlo, ⏳ běží (víc než: ještě chybí N; méně než: zbývá rezerva N).
  python -m bot.jistoty_web <data_root> <site> <den>
"""
import html
import json
import os
import sys

from .nav import nav_html, match_link
from .predikce import jistoty, popis

KONEC = ("konec", "ft", "ukončeno")


def hodnota(x, live):
    """Aktuální číslo pro předpověď z živého stavu zápasu (nebo None)."""
    st = (live or {}).get(x["stat"])
    if not isinstance(st, (list, tuple)) or len(st) != 2 or None in st:
        return None
    return {"h": st[0], "a": st[1], "t": st[0] + st[1]}[x["strana"]]


def stav(x, live):
    """(znak, text) pro jednu jistotu."""
    if "vyslo" in x and x["vyslo"] is not None:
        return ("✅" if x["vyslo"] else "❌"), f"konec: {x.get('skutecne')}"
    v = hodnota(x, live)
    if v is None:
        return ("⏳" if live else "🕒"), ("číslo zatím nemám" if live else "ještě se nehraje")
    konec = str((live or {}).get("min", "")).lower() in KONEC
    if x["smer"] == "nad":
        if v > x["linka"]:
            return "✅", f"{v:g} – splněno"
        return ("❌", f"konec: {v:g}") if konec else ("⏳", f"teď {v:g}, chybí {x['linka'] + 0.5 - v:g}")
    if v > x["linka"]:
        return "❌", f"{v:g} – přes linku"
    return ("✅", f"konec: {v:g}") if konec else ("⏳", f"teď {v:g}, rezerva {x['linka'] - 0.5 - v:g}")


def kurz_html(x):
    """Kurz Betana vedle předpovědi (jen skutečný přečtený kurz, žádný odhad)."""
    if x.get("kurz"):
        q = f" = {round(x['p_kurz'] * 100)} %" if x.get("p_kurz") is not None else ""
        return f'<em class="k">Betano {str(x["kurz"]).replace(".", ",")}{q}</em>'
    return '<em class="k0">kurz –</em>'


MIN_KURZ, MIN_P = 1.20, 0.80  # uživatel 30. 12. „hledej jistoty, kde je kurz 1,2+“ (pravidlo 24. 12.: naše ≥ 80 % a kurz od 1,20)


def kurz_vyber(preds):
    """Linky s naší šancí ≥ 80 % a skutečným kurzem ≥ 1,20, seřazené podle náskoku (naše % − potřebná %)."""
    q = [x for x in preds if x.get("kurz") and x["kurz"] >= MIN_KURZ and x["p"] >= MIN_P and x["stat"] != "vysledek"]
    return sorted(q, key=lambda x: -(x["p"] - 1 / x["kurz"]))


def render_kurz(preds, live):
    q = kurz_vyber(preds)
    if not q:
        return '<div class="m"><div class="mh">💰 Kurz 1,20+ a naše šance 80 %+</div><p class="mx">Dnes žádná taková linka (nebo kurzy ještě nemáme).</p></div>'
    out = ['<div class="m"><div class="mh">💰 Kurz 1,20+ a naše šance 80 %+</div>'
           '<div class="mx">„potřeba“ = kolik % kurz potřebuje, aby se dlouhodobě neprodělalo (1/kurz). Naše čísla kurz nemění.</div><ul>']
    for x in q:
        z, t = stav(x, live.get(f"{x['domaci']}|{x['hoste']}") or {})
        potreba = round(100 / x["kurz"])
        nask = round(x["p"] * 100) - potreba
        out.append(f'<li><b>{z}</b> {html.escape(x["domaci"])}–{html.escape(x["hoste"])}: {html.escape(popis(x))} '
                   f'<i>my {round(x["p"] * 100)} %</i> <em class="k">Betano {str(x["kurz"]).replace(".", ",")} · potřeba {potreba} % · '
                   f'{"+" if nask >= 0 else ""}{nask}</em> <span>{html.escape(t)}</span></li>')
    out.append("</ul></div>")
    return "".join(out)


def s_kurzem(preds, jist=()):
    """Ostatní předpovědi se skutečným kurzem a naší šancí 80–94 % (uživatel 31. 12.: „přidej to do jistot teď“)."""
    uz = {id(x) for x in jist}
    q = [x for x in preds if x.get("kurz") and 0.80 <= x["p"] < 0.95 and id(x) not in uz and x.get("stat") != "vysledek"]
    return sorted(q, key=lambda x: (x["domaci"], -x["p"]))


def render(den, preds, live, hokej=""):
    j = jistoty(preds)
    k120 = kurz_vyber(preds)
    zap, top = {}, {}
    for x in preds:
        if x.get("stat") != "vysledek":
            zap.setdefault((x["domaci"], x["hoste"]), [])
    for x in k120:
        top.setdefault((x["domaci"], x["hoste"]), []).append(x)
    jz, sk = {}, {}
    for x in j:
        jz.setdefault((x["domaci"], x["hoste"]), []).append(x)
    vtop = {id(x) for x in k120}
    for x in s_kurzem(preds, j):
        if id(x) not in vtop:
            sk.setdefault((x["domaci"], x["hoste"]), []).append(x)
    rows, ok, bad = [], 0, 0

    def li(x, lv):
        z, t = stav(x, lv)
        return z, f'<li><b>{z}</b> {html.escape(popis(x))} <i>{round(x["p"] * 100)} %</i> {kurz_html(x)} <span>{html.escape(t)}</span></li>'

    for (h, a) in zap:
        lv = live.get(f"{h}|{a}") or {}
        skr = lv.get("g")
        hl = f"{html.escape(str(lv.get('min', '')))}" + (f" · {skr[0]}:{skr[1]}" if skr else "")
        extra = " · ".join(f"{n} {lv[k][0]}:{lv[k][1]}" for k, n in (("c", "rohy"), ("y", "žluté"), ("s", "střely"))
                           if isinstance(lv.get(k), list))
        rows.append(f'<div class="m"><div class="mh">{match_link(f"{h} – {a}")}<span>{hl}</span></div>'
                    f'<div class="mx">{html.escape(extra)}</div><div class="t120">💰 Kurz 1,20+ a naše šance 80 %+</div><ul class="top">')
        for x in top.get((h, a), []):
            potreba = round(100 / x["kurz"])
            z, t = stav(x, lv)
            rows.append(f'<li><b>{z}</b> {html.escape(popis(x))} <i>my {round(x["p"] * 100)} %</i> '
                        f'<em class="k">Betano {x["kurz"]:.2f} · potřeba {potreba} %</em> <span>{html.escape(t)}</span></li>'.replace(f'{x["kurz"]:.2f}', f'{x["kurz"]:.2f}'.replace(".", ",")))
        if not top.get((h, a)):
            rows.append('<li class="sub">Tady žádný tip s kurzem 1,20+ a naší šancí 80 %+ není.</li>')
        rows.append("</ul>")
        rows.append("</div>")
    cas = max((v.get("cas", "") for v in live.values() if isinstance(v, dict)), default="")
    return f"""<!doctype html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Jistoty živě {den}</title><style>
body{{margin:0;background:#06090d;color:#e6edf3;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:14px}} h1{{font-size:22px}} .sum{{color:#9fb0c3;margin-bottom:12px}}
.m{{background:#0d141c;border:1px solid #1a2430;border-radius:12px;padding:10px 14px;margin:10px 0}}
.mh{{display:flex;justify-content:space-between;font-weight:700}} .mh span{{color:#3b9bff}} .mx{{color:#9fb0c3;font-size:13px}}
ul{{list-style:none;padding:0;margin:6px 0}} li{{padding:4px 0;border-top:1px solid #131c26}} li i{{color:#9fb0c3;font-style:normal}}
li span{{float:right;color:#c9d4df;font-size:13px}} .k{{color:#f5b041;font-style:normal;font-size:13px}} .k0{{color:#5d6b7a;font-style:normal;font-size:13px}} .mlink{{color:#e6edf3;text-decoration:none}} .sub{{color:#9fb0c3;font-size:13px}} .t120{{color:#f5b041;font-weight:700;margin-top:8px}} ul.top li{{font-size:16px}} details{{margin-top:6px}} summary{{color:#9fb0c3;cursor:pointer;font-size:14px}}
</style></head><body>{nav_html("jistoty")}<main><h1>🎯 Jistoty živě – {den}</h1>
<div class="sum">Hlavní = tipy s kurzem Betana 1,20+ a naší šancí 80 %+ ({sum(1 for x in k120 if stav(x, live.get(f"{x['domaci']}|{x['hoste']}") or {})[0] == "✅")} ✅ z {len(k120)}). „Potřeba“ = kolik % kurz potřebuje, aby se neprodělalo. Jen tyhle tipy (uživatel 31. 12.: „přidávej jenom 1,2 kurz jistoty“); všechny ostatní předpovědi jsou v Rozborech. Stav ze zápasu{(' k ' + html.escape(cas)) if cas else ''}; stránka se sama obnoví. Žádná záruka.</div>
{''.join(rows) or '<p>Dnes žádné jistoty.</p>'}{hokej}</main></body></html>"""


def posledni_den(root, den):
    """Dnešní den, nebo poslední starší den s předpověďmi (po půlnoci ještě včerejšek)."""
    d = os.path.join(root, "data", "predikce")
    dny = sorted(f[:-5] for f in (os.listdir(d) if os.path.isdir(d) else [])
                 if f.endswith(".json") and len(f) == 15 and f[:-5] <= den)
    return dny[-1] if dny else None


def hokej_cast(root):
    """Hokejové jistoty z data/hokej; když chybí nebo jsou rozbité, fotbal se ukáže normálně."""
    d = os.path.join(root, "data", "hokej")
    if not os.path.isdir(d):
        return ""
    try:
        from .nhl_predikce import nacti_dny, web_jistoty
        dny = nacti_dny(d)
        lf = os.path.join(root, "data", max(dny), "hokej_live.json") if dny else ""
        return web_jistoty(dny, json.load(open(lf, encoding="utf-8")) if os.path.exists(lf) else {})
    except Exception as e:
        print(f"hokejové jistoty se nepodařily: {e}")
        return ""


def main(root, web, den):
    den = posledni_den(root, den)
    os.makedirs(web, exist_ok=True)
    if den is None:  # stránka musí existovat vždy, jinak web hlásí 404
        open(os.path.join(web, "jistoty.html"), "w", encoding="utf-8").write(render("–", [], {}, hokej_cast(root)))
        print("jistoty.html: žádné předpovědi, prázdná stránka")
        return
    pf = os.path.join(root, "data", "predikce", f"{den}.json")
    preds = json.load(open(pf))
    lf = os.path.join(root, "data", den, "jistoty_live.json")
    live = json.load(open(lf)) if os.path.exists(lf) else {}
    os.makedirs(web, exist_ok=True)
    open(os.path.join(web, "jistoty.html"), "w", encoding="utf-8").write(render(den, preds, live, hokej_cast(root)))
    print(f"jistoty.html: {len(jistoty(preds))} jistot, živě {len(live)} zápasů")


if __name__ == "__main__":
    main(*sys.argv[1:4])
