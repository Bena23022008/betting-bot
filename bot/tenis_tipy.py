"""Denní tenisové tikety NANEČISTO (bez peněz) se skutečnými kurzy Betana a jejich vyhodnocení.

python -m bot.tenis_tipy <složka s daty>     # složka = data/tenis z větve data
- <den>.json: všechny sázky s odhadem 80 %+ a kurzem + zkušební tikety podle strategií,
- kurzy-<den>.txt: kurzy opsané ze stránek Betana, když dojde limit OddsPapi (formát viz parse_betano),
- vysledky.json: ručně doplněné výsledky [{"w": vítěz, "l": poražený, "score": "6-4 6-3", "date": "2027-01-02"}],
- bilance.md: úspěšnost a zisk strategií i jednotlivých trhů.
Dotazy OddsPapi: 2 denně (seznam turnajů + kurzy), počítají se do společného měsíčního limitu.
"""
import itertools
import json
import math
import os
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import tenis as T
from .backtest_tenis import build
from .tenis_data import load, norm, parse_score

TENNIS = 12
W_MARKET = 0.9        # vzorek 168 zápasů z roku 2025: čím víc váhy kurzům, tím přesnější
W_LEG = 0.5           # sety a gemy: půl náš odhad, půl kurz bez marže
MIN_P, MAX_EDGE = 0.80, 1.15
QUOTA_STOP = 215      # nechat zbytek měsíčního limitu fotbalu
STAKE = 100
PRAGUE = ZoneInfo("Europe/Prague")
STRATEGIES = {"jistota80": "1–5 sázek, šance tiketu 82 %+, co nejlepší kurz", "nejjistejsi5": "5 nejjistějších sázek dne (kurz aspoň 1,03)",
              "favorite2": "výhra 2 největších favoritů (kurz aspoň 1,10)", "vyhoda": "1 sázka, kde je kurz vyšší, než odpovídá šanci"}


# ---------- párování ----------

def flip(name):
    """'Sinner, Jannik' -> 'jannik sinner'"""
    a, _, b = (name or "").partition(",")
    return norm(f"{b} {a}")


def find_player(name, known):
    """Jméno od sázkovky -> jméno v historii (přesně, jinak stejné příjmení + začátek jména; nejednoznačné = None)."""
    n = flip(name) if "," in name else norm(name)
    if n in known:
        return n
    t = n.split()
    if len(t) < 2:
        return None
    hits = [k for k in known if k.split()[-1] == t[-1] and k[0] == t[0][0]]
    exact = [k for k in hits if k.split()[0] == t[0]] or [k for k in known if set(k.split()) == set(t)]
    hits = exact or hits
    return hits[0] if len(hits) == 1 else None


def surface_of(tournament, day, matches):
    """Povrch podle stejného turnaje v posledních 13 měsících, jinak podle měsíce."""
    words = {w for w in norm(tournament).split() if len(w) > 3} - {"singles", "women", "australia", "united", "open", "international", "france", "italy", "spain"}
    for m in reversed(matches):
        if (day - m["date"]).days > 400:
            break
        if words & set(norm(m["tournament"]).split()):
            return m["surface"]
    return "Clay" if day.month in (4, 5) else "Grass" if day.month == 6 or (day.month == 7 and day.day < 15) else "Hard"


# ---------- kurzy ----------

def wanted(t):
    """Jen dvouhry ATP a WTA (+ United Cup), které mají nějaké zápasy před sebou."""
    n = (t.get("tournamentName") or "").lower()
    live = (t.get("upcomingFixtures") or 0) + (t.get("futureFixtures") or 0)
    return bool(live and t.get("categoryName") in ("ATP", "WTA", "United Cup") and "double" not in n and "qualif" not in n)


def fetch(key):
    from .odds import Odds, _pick_books
    api = Odds(key)
    if api.quota["used"] >= QUOTA_STOP:
        print(f"  limit OddsPapi skoro vyčerpaný ({api.quota['used']}), dnes bez kurzů")
        return []
    tours = {t["tournamentId"]: t for t in api.cached("tournaments_tennis", 0.8, "tournaments", sportId=TENNIS) if wanted(t)}
    print("  turnaje: " + (", ".join(t["tournamentName"] for t in tours.values()) or "žádné"))
    if not tours:
        return []
    parts = api.cached("participants_tennis", 7, "participants", sportId=TENNIS)
    meta = {m["marketId"]: m for m in api.cached("markets", 30, "markets") if m.get("sportId") == TENNIS}
    slug = _pick_books(api.cached("bookmakers", 30, "bookmakers"))[0][0]
    out, ids = [], list(tours)
    for i in range(0, len(ids), 5):
        try:
            data = api.get("odds-by-tournaments", tournamentIds=",".join(map(str, ids[i:i + 5])), bookmaker=slug)
        except RuntimeError as e:
            print(f"  ! {e}")
            continue
        for fx in data if isinstance(data, list) else data.get("data", []):
            a, b = (parts.get(str(fx.get(f"participant{k}Id")), "") for k in (1, 2))
            if not a or not b or "/" in a + b:
                continue  # neznámý hráč nebo čtyřhra
            t = tours.get(fx.get("tournamentId"), {})
            out.append({"id": fx["fixtureId"], "start": fx["startTime"], "p1": a, "p2": b, "tournament": t.get("tournamentName", ""),
                        "category": t.get("categoryName", ""), "prices": prices(fx, slug, meta)})
    print(f"  {slug}: {len(out)} zápasů, dotazů tento měsíc {api.quota['used']}")
    return out


def prices(fx, slug, meta):
    """{(typ, perioda, čára, výsledek): kurz}"""
    out = {}
    bo = (fx.get("bookmakerOdds") or {}).get(slug) or {}
    if bo.get("suspended"):
        return out
    for mid, mk in (bo.get("markets") or {}).items():
        m = meta.get(int(mid))
        if not m:
            continue
        names = {str(o["outcomeId"]): (o.get("outcomeName") or "").lower() for o in m.get("outcomes") or []}
        for oid, oc in (mk.get("outcomes") or {}).items():
            pl = (oc.get("players") or {}).get("0") or {}
            if pl.get("price") and pl.get("active", True) and str(oid) in names:
                out[(m["marketType"], m["period"], float(m.get("handicap") or 0), names[str(oid)])] = float(pl["price"])
    return out


def parse_betano(text):
    """Kurzy opsané ze stránek Betana (když dojde limit OddsPapi). Na zápas dva řádky:
    #### začátek ISO | hráč 1 | hráč 2 | ATP/WTA | turnaj
    text sekcí zápasu oddělený svislítky: Vítěz|Jméno 1|2.12|Jméno 2|1.72|Gamy|Více než|21.5|1.78|…"""
    out, lines = [], [x.strip() for x in text.splitlines() if x.strip()]
    num = lambda x: float(x) if re.fullmatch(r"[+-]?\d+(\.\d+)?", x) else None
    for head, body in zip(lines, lines[1:]):
        if not head.startswith("####"):
            continue
        start, p1, p2, cat, tour = (x.strip() for x in head[4:].split("|"))
        P, t, sec, side = {}, body.split("|"), "", None
        i = 0
        while i < len(t):
            w, n = t[i], [num(x) for x in t[i:i + 4]] + [None] * 4
            if n[0] is None:
                if w in ("Více než", "Méně než", "Ano", "Ne"):
                    side = {"Více než": "over", "Méně než": "under", "Ano": "yes", "Ne": "no"}[w]
                elif w not in (p1, p2):
                    sec = w
                elif sec == "Vítěz" and n[1]:
                    P[("moneyline", "result", 0.0, "1" if w == p1 else "2")] = n[1]
                i += 1
                continue
            who = "1" if sec.startswith(p1) else "2" if sec.startswith(p2) else ""
            step = 2
            if sec == "Vítěz":
                step = 1
            elif sec == "Vítěz setu":
                step = 3
                if n[0] == 1:
                    P[("moneyline", "p1", 0.0, "1")], P[("moneyline", "p1", 0.0, "2")] = n[1], n[2]
            elif sec.startswith("Handicap"):      # čára hráče 1, kurz, opačná čára, kurz
                step = 4
                if n[3] and n[0] == -n[2]:
                    P[("spreads-games", "result", n[0], "1")], P[("spreads-games", "result", n[0], "2")] = n[1], n[3]
            elif sec.endswith("Vyhraje set") and who:
                step = 1
                P[(f"winaset-team{who}", "result", 0.0, side)] = n[0]
            elif sec == "Gamy" or sec.startswith("Celkový počet setů"):
                P[("totals-games" if sec == "Gamy" else "totals", "result", n[0], side)] = n[1]
            elif sec.endswith("vyhraných gamů") or sec == "Celkový počet tiebreaků":   # čára, více, méně
                step = 3
                typ = f"teamtotals-games-team{who}" if who else "totals-tiebreaks"
                P[(typ, "result", n[0], "over")], P[(typ, "result", n[0], "under")] = n[1], n[2]
            i += step
        out.append({"id": f"betano {start[:10]} {p1} {p2}", "start": start, "p1": p1, "p2": p2, "tournament": tour, "category": cat,
                    "prices": {k: v for k, v in P.items() if v}})
    return out


def translate(k, fav1, bo):
    """Trh sázkovky -> (náš klíč, over), nebo None. fav1 = favorit je hráč 1.
    Handicap platí pro hráče 1, hráč 2 má opačné znaménko."""
    typ, per, h, side = k
    if per == "p1" and typ == "moneyline":
        return "set1_fav", (side == "1") == fav1
    if per != "result":
        return None
    ln = lambda x: f"{x:g}"
    yes = side in ("over", "yes")
    who = {"1": "fav" if fav1 else "dog", "2": "dog" if fav1 else "fav"}
    if typ == "moneyline":
        return "win", (side == "1") == fav1
    if typ == "totals-games":
        return f"gemy_nad_{ln(h)}", yes
    if typ == "totals":
        return f"sety_nad_{ln(h)}", yes
    if typ == "totals-tiebreaks" and h == .5:
        return "tiebreak", yes
    m = re.fullmatch(r"(teamtotals-games|winaset)-team([12])", typ)
    if m:
        return (f"{who[m[2]]}_gemy_nad_{ln(h)}" if m[1] == "teamtotals-games" else f"{who[m[2]]}_set"), yes
    if typ in ("spreads-games", "spreads") and side in who and h:
        x = h if side == "1" else -h
        me, he = who[side], who["2" if side == "1" else "1"]
        if typ == "spreads-games":
            return (f"{me}_-{ln(-x)}", True) if x < 0 else (f"{he}_-{ln(x)}", False)
        if bo == 3 and abs(x) == 1.5:
            return (f"{he}_set", False) if x < 0 else (f"{me}_set", True)
    return None


OPP = {"1": "2", "2": "1", "over": "under", "under": "over", "yes": "no", "no": "yes"}


def legs_for(fx, calib, R, matches):
    """Všechny sázky zápasu s odhadem MIN_P+ a skutečným kurzem."""
    P, day = fx["prices"], datetime.fromisoformat(fx["start"].replace("Z", "+00:00")).date()
    o1, o2 = P.get(("moneyline", "result", 0.0, "1")), P.get(("moneyline", "result", 0.0, "2"))
    if not o1 or not o2:
        return []
    a, b = find_player(fx["p1"], R.last), find_player(fx["p2"], R.last)
    tour = {"ATP": "ATP", "WTA": "WTA"}.get(fx["category"]) or R.tour.get(a) or R.tour.get(b)
    if not tour:
        return []
    bo = 5 if tour == "ATP" and re.search(r"australian open|roland garros|french open|wimbledon|us open", fx["tournament"].lower()) else 3
    surface = surface_of(fx["tournament"], day, matches)
    pm = T.win_prob(calib, R, a, b, tour, bo, surface, day) if a and b else None
    p1 = T.blend(pm, T.novig(o1, o2), W_MARKET)
    fav1 = p1 >= .5
    q = {(k, over): v for k, over, v in T.markets(calib, max(p1, 1 - p1), tour, bo, surface)}
    show = lambda n: " ".join(reversed([x.strip() for x in n.split(",")])) if "," in n else n
    fav, dog = (show(fx["p1"]), show(fx["p2"])) if fav1 else (show(fx["p2"]), show(fx["p1"]))
    out = {}
    for k, odds in P.items():
        t = translate(k, fav1, bo)
        other = P.get((*k[:2], k[2], OPP.get(k[3], "")))
        if not t or t not in q or not other:
            continue
        p = q[t] if t[0] == "win" else T.blend(q[t], T.novig(odds, other), W_LEG)
        if p * odds > MAX_EDGE:   # podezřelé (špatně spárovaný trh nebo zastaralý kurz)
            continue
        if p >= MIN_P or p * odds >= 1.02:
            leg = {"id": fx["id"], "zapas": f"{fav} – {dog}", "p1": a or norm(show(fx["p1"])), "p2": b or norm(show(fx["p2"])),
                   "fav": (a or norm(show(fx["p1"]))) if fav1 else (b or norm(show(fx["p2"]))), "start": fx["start"], "turnaj": fx["tournament"],
                   "skupina": T.group(tour, bo), "povrch": surface, "bo": bo, "key": t[0], "over": t[1],
                   "sazka": T.label(t[0], t[1], fav, dog), "p": round(p, 4), "kurz": odds}
            if t not in out or out[t]["kurz"] < odds:
                out[t] = leg
    return list(out.values())


# ---------- tikety ----------

def ticket(name, legs):
    return {"strategie": name, "vklad": STAKE, "kurz": round(math.prod(x["kurz"] for x in legs), 3),
            "sance": round(math.prod(x["p"] for x in legs), 4), "nohy": legs}


def best_per_match(legs, score):
    best = {}
    for x in legs:
        if x["id"] not in best or score(x) > score(best[x["id"]]):
            best[x["id"]] = x
    return sorted(best.values(), key=score, reverse=True)


def make_tickets(legs):
    out = []
    safe = [x for x in legs if x["p"] >= .85 and x["kurz"] >= 1.03]
    # i jedna sázka: každá další noha přidává marži sázkovky (změněno 31. 12. před prvním výsledkem)
    pool = best_per_match([x for x in legs if x["p"] >= .82 and x["kurz"] >= 1.03], lambda x: x["p"] * x["kurz"])[:12]
    combos = [c for n in range(1, 6) for c in itertools.combinations(pool, n) if math.prod(x["p"] for x in c) >= .82]
    if combos:
        out.append(ticket("jistota80", list(max(combos, key=lambda c: math.prod(x["p"] * x["kurz"] ** 1.5 for x in c)))))
    top = best_per_match(safe, lambda x: x["p"])[:5]
    if len(top) == 5:
        out.append(ticket("nejjistejsi5", top))
    favs = sorted((x for x in legs if x["key"] == "win" and x["p"] >= .75 and x["kurz"] >= 1.10), key=lambda x: -x["p"])[:2]
    if len(favs) == 2:
        out.append(ticket("favorite2", favs))
    val = [x for x in legs if x["p"] >= .5 and x["p"] * x["kurz"] >= 1.02]
    if val:
        out.append(ticket("vyhoda", [max(val, key=lambda x: x["p"] * x["kurz"])]))
    return out


# ---------- vyhodnocení ----------

def settle_leg(leg, results):
    """'ano' / 'ne' / 'vraceno' / None (výsledek ještě nemáme)."""
    day = date.fromisoformat(leg["start"][:10])
    for w, l, d, score in results.get(frozenset((leg["p1"], leg["p2"])), []):
        if abs((d - day).days) > 2:
            continue
        sets, clean = parse_score(score)
        if not clean or not sets:
            return "vraceno"
        if w != leg["fav"]:
            sets = [(b, a) for a, b in sets]
        real = {"win": w == leg["fav"], **T.outcomes(sets, leg["bo"])}
        return "ano" if real[leg["key"]] == leg["over"] else "ne"
    return None


def settle(day, results):
    for leg in itertools.chain(day["sazky"], *(t["nohy"] for t in day["tikety"])):
        leg["vysledek"] = settle_leg(leg, results) or leg.get("vysledek")
    for t in day["tikety"]:
        r = [x.get("vysledek") for x in t["nohy"]]
        if "ne" in r:
            t.update(vysledek="ne", vyplata=0)
        elif None in r:
            t.update(vysledek=None)
        else:
            t.update(vysledek="ano" if "ano" in r else "vraceno",
                     vyplata=round(t["vklad"] * math.prod(x["kurz"] for x in t["nohy"] if x["vysledek"] == "ano"), 1))


def results_index(matches, manual, known):
    out = defaultdict(list)
    for m in matches[-6000:]:
        score = " ".join(f"{a}-{b}" for a, b in m["sets"]) + ("" if m["done"] else " RET")
        out[frozenset((m["w"], m["l"]))].append((m["w"], m["l"], m["date"], score))
    for m in manual:
        w, l = (find_player(m[k], known) or norm(m[k]) for k in ("w", "l"))
        out[frozenset((w, l))].insert(0, (w, l, date.fromisoformat(m["date"]), m["score"]))
    return out


def pct(x):
    return f"{100 * x:.1f}".replace(".", ",") + " %"


def report(days):
    L = ["# Tenis nanečisto (bez peněz)", "", "Zkušební tikety po 100 Kč, skutečné kurzy Betana v době výběru.", "",
         "| strategie | tiketů | vyšlo | čeká | odhad šance | vyšlo % | kurz ø | zisk |", "|---|---|---|---|---|---|---|---|"]
    for s, what in STRATEGIES.items():
        ts = [t for d in days for t in d["tikety"] if t["strategie"] == s]
        done = [t for t in ts if t.get("vysledek") in ("ano", "ne")]
        if ts:
            n, ok = len(done), sum(t["vysledek"] == "ano" for t in done)
            prof = sum(t["vyplata"] - t["vklad"] for t in done)
            L.append(f"| {s}: {what} | {n} | {ok} | {len(ts) - len(done)} | " + (f"{pct(sum(t['sance'] for t in done) / n)} | {pct(ok / n)} | "
                     f"{sum(t['kurz'] for t in done) / n:.2f} | {prof:+.0f} Kč ({pct(prof / (STAKE * n))}) |" if n else "| | | |"))
    L += ["", "## Všechny sázky s odhadem 80 %+ podle trhu", "", "| trh | sázek | odhad ø | vyšlo | kurz ø | zisk |", "|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for d in days:
        for x in d["sazky"]:
            if x.get("vysledek") in ("ano", "ne") and x["p"] >= MIN_P:
                kind = re.sub(r"[\d.]+$", "", x["key"])
                for k in ((kind, x["over"]), ("CELKEM", True)):
                    by[k].append(x)
    for (k, over), v in sorted(by.items(), key=lambda t: -len(t[1])):
        n = len(v)
        name = k if k == "CELKEM" else re.sub(r"\s*[+-]?0,5", " X", T.label(k + "0.5" if k[-1] in "_-" else k, over, "favorit", "outsider"))
        L.append(f"| {name} | {n} | {pct(sum(x['p'] for x in v) / n)} | {pct(sum(x['vysledek'] == 'ano' for x in v) / n)} | "
                 f"{sum(x['kurz'] for x in v) / n:.2f} | {pct(sum(x['kurz'] * (x['vysledek'] == 'ano') for x in v) / n - 1)} |")
    wait = sorted({f"{x['start'][:10]} {x['zapas']}" for d in days for t in d["tikety"] for x in t["nohy"] if not x.get("vysledek")})
    L += ["", "Chybí výsledek: " + ("; ".join(wait) or "nic"), "", "Sázky v jednom zápase spolu souvisejí, proto je skutečná jistota čísel menší, než napovídá jejich počet.",
          "Data: TennisCourtLog (CC BY-NC-SA 4.0), Jeff Sackmann / Tennis Abstract, tennis-data.co.uk."]
    return "\n".join(L) + "\n"


def main():
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    now = datetime.now(timezone.utc)
    matches = load(2015, now.date())
    _, R = build(matches)
    R.tour = {p: m["tour"] for m in matches for p in (m["w"], m["l"])}
    with open("site/calib_tenis.json", encoding="utf-8") as f:
        calib = json.load(f)

    def read(name, default):
        p = os.path.join(folder, name)
        if not os.path.exists(p):
            return default
        with open(p, encoding="utf-8") as f:
            return json.load(f)

    days = {n[:10]: read(n, None) for n in sorted(os.listdir(folder)) if re.fullmatch(r"\d{4}-\d\d-\d\d\.json", n)}
    today = now.astimezone(PRAGUE).date().isoformat()
    key = os.environ.get("ODDSPAPI_KEY", "").strip()
    manual = os.path.join(folder, f"kurzy-{today}.txt")
    if today not in days and (key or os.path.exists(manual)):   # jeden výběr denně, zpětně se nemění
        old = {(frozenset((x["p1"], x["p2"])), x["start"][:10]) for d in days.values() for x in d["sazky"]}
        lo, hi = (now + timedelta(minutes=30)).isoformat(), (now + timedelta(hours=float(os.environ.get("TENIS_HODIN") or 26))).isoformat()
        if os.path.exists(manual):
            with open(manual, encoding="utf-8") as f:
                offer = parse_betano(f.read())
        else:
            try:
                offer = fetch(key)
            except RuntimeError as e:   # došel limit: tikety nebudou, vyhodnocení ano
                print(f"  ! bez kurzů: {e}")
                offer = []
        fx = [f for f in offer if lo <= f["start"].replace("Z", "+00:00") <= hi]
        legs = [x for f in fx for x in legs_for(f, calib, R, matches) if (frozenset((x["p1"], x["p2"])), x["start"][:10]) not in old]
        print(f"  {len(fx)} zápasů v příštích 26 h, {len(legs)} sázek")
        if legs:
            days[today] = {"den": today, "vytvoreno": now.isoformat(timespec="minutes"), "zapasu": len(fx), "sazky": legs, "tikety": make_tickets(legs)}
    results = results_index(matches, read("vysledky.json", []), R.last)
    for d, data in days.items():
        settle(data, results)
        with open(os.path.join(folder, f"{d}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
    text = report(list(days.values()))
    with open(os.path.join(folder, "bilance.md"), "w", encoding="utf-8") as f:
        f.write(text)
    for t in days.get(today, {}).get("tikety", []):
        print(f"\n[{t['strategie']}] kurz {t['kurz']:.2f}, šance {pct(t['sance'])}")
        for x in t["nohy"]:
            print(f"  {x['start'][5:16]} {x['zapas']} | {x['sazka']} | {x['kurz']:.2f} | {pct(x['p'])}")
    print("\n" + text)


if __name__ == "__main__":
    main()
