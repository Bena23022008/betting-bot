"""Hlídání pohybu kurzů u dnešních tiketů (OddsPapi, free 250 dotazů/měsíc → jeden běh denně, ~4 dotazy).

Porovná aktuální kurz s kurzem, za který byla noha v tiketu (tikety.json "odds").
 - kurz stoupl o ≥ 15 %: varování – trh tipu přestal věřit (zranění, sestava, rotace), zkontrolovat zprávy,
 - kurz stoupl o ≥ 25 % a noha má náhradu ("alt"): navrhne výměnu,
 - kurz klesl o ≥ 12 %: jen informace – trh tipu věří ještě víc (noha zůstává, kurz tiketu je nižší).
OddsPapi má u fotbalu jen týmové trhy (rohy celkem, karty celkem, góly) a gól hráče, ne střely hráčů.

Použití: python -m bot.oddswatch <složka s data/> <den>
"""
import os
import sys

from . import odds
from .notify import post_text
from .tickets import add_log, label, load, save

DROP_INFO, RISE_WARN, RISE_SWAP = 0.12, 0.15, 0.25
MARKET = {"total_corners": "totals-corners", "total_cards": "totals-bookings", "total_goals": "totals"}
LEAGUE_AF = {"premier league": 39, "serie a": 135, "laliga": 140, "la liga": 140, "bundesliga": 78, "ligue 1": 61,
             "eredivisie": 88, "liga portugal": 94, "pro league": 144, "jupiler": 144, "super lig": 203, "süper lig": 203,
             "chance liga": 345, "champions league": 2, "europa league": 3, "conference league": 848}


def _af(league):
    l = (league or "").lower()
    return next((v for k, v in LEAGUE_AF.items() if k in l), None)


def watch(root, day, send=True):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        print(f"{day}: žádné tikety.json")
        return []
    key = os.environ.get("ODDSPAPI_KEY", "")
    if not key:
        print("Chybí ODDSPAPI_KEY")
        return []
    legs = {k: v for k, v in data["legs"].items() if v.get("market") in MARKET and v.get("odds") and not v.get("removed")}
    matches, idx_of = [], {}
    for lid, leg in legs.items():
        if leg["match"] not in idx_of:
            idx_of[leg["match"]] = len(matches)
            matches.append({"league": _af(leg.get("league")), "home": leg.get("home"), "away": leg.get("away"),
                            "date": leg.get("kickoff") or day})
    if not matches:
        print("Žádné nohy s trhem, který OddsPapi má (rohy celkem, karty celkem, góly).")
        return []
    res = odds.fetch(key, matches, day, all_books=os.environ.get("ODDS_ALL_BOOKS", "1") == "1")
    notes = []
    for lid, leg in legs.items():
        r = res.get(idx_of[leg["match"]])
        if not r:
            continue
        if leg.get("book") and leg["book"].lower() not in r["book"].lower():
            print(f"  {leg['match']}: kurzy jen od {r['book']}, ne od {leg['book']} – nesrovnávám")
            continue
        now = odds.price_for(r["prices"], MARKET[leg["market"]], float(leg["line"]), leg.get("side"))
        if not now:
            continue
        was = float(leg["odds"])
        for ob, op in (r.get("other_books") or {}).items():
            o2 = odds.price_for(op, MARKET[leg["market"]], float(leg["line"]), leg.get("side"))
            if o2:
                leg.setdefault("compare", {})[ob] = o2
                if o2 >= now * 1.04:
                    notes.append(f"💡 {label(leg)} ({leg['match']}): {ob} má {o2} vs Betano {now} – lepší kurz jinde (pozor, Fortuna PL je polská verze).")
        ch = now / was - 1
        leg.setdefault("odds_history", []).append({"odds": now, "src": r["book"]})
        print(f"  {label(leg)} ({leg['match']}): {was} → {now} ({100 * ch:+.0f} %)")
        if ch >= RISE_SWAP and leg.get("alt"):
            a = leg["alt"][0]
            notes.append(f"⚠️ {label(leg)} · {was} → **{now}** ({100 * ch:+.0f} %) – {leg['match']}. "
                         f"Trh tipu silně přestal věřit, zvaž náhradu: {label(a)} · {a.get('odds')}")
        elif ch >= RISE_WARN:
            notes.append(f"⚠️ {label(leg)} · {was} → **{now}** ({100 * ch:+.0f} %) – {leg['match']}. Trh přestal věřit, zkontroluj zprávy (zranění, sestava).")
        elif ch <= -DROP_INFO:
            notes.append(f"📉 {label(leg)} · {was} → {now} ({100 * ch:+.0f} %) – {leg['match']}. Trh tomu věří ještě víc, noha zůstává.")
    if notes:
        add_log(data, notes)
    save(path, data)
    if notes:
        text = "\n".join(["📊 **Pohyb kurzů u dnešních tiketů**", *notes, "Žádná záruka."])
        print(text)
        if send:
            post_text(text)
    else:
        print("Kurzy: bez výrazné změny.")
    return notes


if __name__ == "__main__":
    watch(sys.argv[1], sys.argv[2], send=os.environ.get("ODDS_SEND", "1") == "1")
