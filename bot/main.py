"""Spuštění: python -m bot.main  -> vytvoří site/index.html a site/tips.json"""
import json
import os
import unicodedata
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import apifootball as AF
from . import config as C
from .render import render_html
from .analysis import write_analysis
from . import sheet
from .rules import baselines, bet_builder, evaluate, team_profile

OUT = os.environ.get("BOT_OUT_DIR", "site")


_AF_API = None


def get_h2h(m, today):
    from . import h2h
    try:
        hid, aid = str(m["home_id"]), str(m["away_id"])
        if ":" in hid and ":" in aid:
            div, hn = hid.split(":", 1)
            an = aid.split(":", 1)[1]
            rows = h2h.from_fduk(div, hn, an, today)
            from .names import full_name
            names = ({m["home"], full_name(hn), hn}, {m["away"], full_name(an), an})
            return rows, h2h.summary(rows, m["home"], (full_name(hn), hn)), names
        if _AF_API is not None and _AF_API.budget.can():
            rows = h2h.from_af(_AF_API, hid, aid, today)
            return rows, h2h.summary(rows, m["home"]), ({m["home"]}, {m["away"]})
    except Exception as e:
        print(f"  ! H2H {m['home']} – {m['away']}: {e}")
    return [], None, ({m["home"]}, {m["away"]})


def target_date(now, tz):
    """Den, pro který se tipuje: BOT_DAY=today|tomorrow (výchozí zítřek, běh v 18:00)."""
    d = now.astimezone(tz).date()
    return d if os.environ.get("BOT_DAY", "tomorrow") == "today" else d + timedelta(days=1)


def in_target(m, now, tz):
    k = parse_dt(m["date"])
    return k > now and k.astimezone(tz).date() == target_date(now, tz)


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def write(payload):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "tips.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_html(payload))


def collect_fd(key, now, tz):
    from . import footballdata as FD
    today = now.astimezone(tz).date()
    upcoming, team_hist = FD.collect(key, today, C.HISTORY_DAYS, C.TEAM_LAST_N)
    upcoming = [m for m in upcoming if in_target(m, now, tz)]
    warning = ("Záložní zdroj football-data.org: jen tipy na góly a jen hlavní ligy a LM "
               "(rohy, karty a střely vyžadují API-Football).")
    return upcoming, team_hist, upcoming, warning, None, None


def collect_fduk(now, tz):
    from . import fduk
    today = now.astimezone(tz).date()
    hist = fduk.history(today)
    team_hist = {}
    for x in sorted(hist, key=lambda x: x["date"], reverse=True):
        for t in (x["home_id"], x["away_id"]):
            lst = team_hist.setdefault(t, [])
            if len(lst) < C.TEAM_LAST_N:
                lst.append(x)
    up = [m for m in fduk.upcoming() if in_target(m, now, tz)]
    print(f"football-data.co.uk: nadcházejících {len(up)}, odehraných {len(hist)}")
    return up, team_hist


def collect_af(key, now, tz):
    global _AF_API
    budget = AF.Budget(C.DAILY_BUDGET)
    api = AF.Client(key, budget)
    _AF_API = api
    warning = None

    # 1) zápasy cílového dne (1 dotaz), jen sledované soutěže
    upcoming = []
    local_today = now.astimezone(tz).date()
    for fx in api.fixtures_on(target_date(now, tz).isoformat(), C.TIMEZONE):
        lid = fx["league"]["id"]
        if lid not in C.COMPETITIONS:
            continue
        m = AF.to_match(fx)
        if m["status"] in ("NS", "TBD") and in_target(m, now, tz):
            m["competition"] = C.COMPETITIONS[lid]
            m["fduk_div"] = C.FDUK_LEAGUE_IDS.get(lid)
            upcoming.append(m)
    upcoming.sort(key=lambda m: m["date"])
    print(f"Nadcházejících zápasů: {len(upcoming)}")

    # 2) historie: free tarif dovolí zápasy jen od včerejška, takže si bot každý den
    #    uloží včerejší výsledky do cache a historie se postupně nabaluje.
    history = {}
    days_cached = 0
    for back in range(1, C.HISTORY_DAYS + 1):
        d = (local_today - timedelta(days=back)).isoformat()
        cached = os.path.exists(os.path.join(AF.CACHE_DIR, f"af_date_{d}.json"))
        if not cached and back > 1:
            continue  # starší dny free tarif nepustí
        try:
            day = api.fixtures_on(d, C.TIMEZONE, cache=True)
        except Exception as e:
            print(f"! historie {d}: {e}")
            continue
        days_cached += 1
        for fx in day:
            x = AF.to_match(fx)
            if x["status"] in AF.FINISHED:
                history[x["id"]] = x
    # detaily (rohy, karty, střely) pro včerejší zápasy sledovaných soutěží hned,
    # dokud je API ještě vydá
    yday = [x["id"] for x in history.values()
            if x["league"] in C.COMPETITIONS and x["date"][:10] >= (local_today - timedelta(days=2)).isoformat()]
    try:
        api.details(yday)
    except Exception as e:
        print(f"! detaily včerejška: {e}")
    if days_cached < 14 and any(not m.get("fduk_div") for m in upcoming):
        warning = (f"Evropské poháry: historie se teprve sbírá ({days_cached} dní), střely hráčů "
                   f"a tipy na poháry naběhnou postupně. Domácí ligy mají data za celou sezónu.")
    print(f"Odehraných zápasů v historii: {len(history)}")

    team_hist = {}
    for x in sorted(history.values(), key=lambda x: x["date"], reverse=True):
        for t in (x["home_id"], x["away_id"]):
            lst = team_hist.setdefault(t, [])
            if len(lst) < C.TEAM_LAST_N:
                lst.append(x)

    # 3) detaily (rohy, karty, střely hráčů) pro zápasy, dokud stačí limit
    analysed = []
    try:
        for m in upcoming:
            if m.get("fduk_div"):
                analysed.append(m)  # statistiky z football-data.co.uk
                continue
            ids = [x["id"] for t in (m["home_id"], m["away_id"]) for x in team_hist.get(t, []) if "stats" not in x]
            if ids and not budget.can(len(ids)):
                warning = f"Kvůli dennímu limitu free API rozebráno jen {len(analysed)} z {len(upcoming)} zápasů."
                break
            if ids:
                det = api.details(ids)
                for t in (m["home_id"], m["away_id"]):
                    for x in team_hist.get(t, []):
                        if x["id"] in det:
                            AF.add_details(x, det[x["id"]])
            analysed.append(m)
    except AF.PlanError as e:
        warning = f"Free tarif API-Football nepovoluje detaily zápasů: {e}"
        print("!", warning)
    except Exception as e:
        warning = f"Chyba při stahování detailů: {e}"
        print("!", warning)
    return upcoming, team_hist, analysed, warning, budget.used, budget.remaining


TEAM_BLOCKS = ("Rohy", "Karty", "Výsledek")   # Výsledek = výhra / neprohra favorita (uživatel 21. 12.)


def tips_from_reasons(reasons):
    """Hlavní tipy = jen safe tipy, které prošly všemi kontrolami (sezóna, forma, směr, kurz)."""
    safe = sorted((x for x in reasons if x["kind"] == "safe"), key=lambda x: -x["p"])
    return [{"tip": x["tip"], "market": x.get("player") or x["block"], "price": x["price"], "real": x["real"],
             "stars": f"{x['book']} @{x['odds']}" if x["real"] else f"@{x['odds']} odhad", "strength": x["p"],
             "hits": f"{x['ok']}/{x['n']}", "form": x.get("form"), "odds_txt": x["odds"],
             "why": f"vyšlo {x['ok']}/{x['n']}, forma {x['form']}, " + (f"{x['book']} {x['odds']}" if x["real"] else f"odhad kurzu {x['odds']}")}
            for x in safe]


def top_and_builders(results):
    top = sorted(({**t, "match": r["match"], "kickoff": r["kickoff"], "competition": r["competition"]}
                  for r in results for t in r["tips"]), key=lambda t: t["strength"], reverse=True)[: C.TOP_TIPS]
    builders = sorted(({**r["builder"], "match": r["match"], "kickoff": r["kickoff"]} for r in results if r["builder"]),
                      key=lambda b: -b["prob"])[:8]
    return top, builders


def _fmt(x):
    return f"{x:.2f}".replace(".", ",")


TICKET_TARGETS = (("🟢 Jistý tiket", 2.0), ("🟡 Středně jistý tiket", 4.5), ("🔴 Riskantní tiket", 10.0))
# Styl tiketů. Uživatel 20. 12.: „nedělej tři tikety, kde budou stejné věci… riziko bude u těch jiných větší“
# → "oddelene" = 3 tikety bez společných noh (nejjistější nohy do prvního), "vnorene" = styl 18.–19. 12.
TICKET_STYLE = "oddelene"
SEPARATE_TARGETS = (("🟢 Jistý tiket", 2.0), ("🟡 Střední tiket", 4.5), ("🔴 Riskantní tiket", 10.0))  # simulace 20. 12.: s ~2 vyjde aspoň 1 tiket v 63 % dnů
SEPARATE_MAX_PER_MATCH = 2
SEPARATE_LEGS = (("🟢 Jistý tiket", 3), ("🟡 Střední tiket", 5), ("🔴 Riskantní tiket", 8))  # uživatel 21. 12. (karta): kratší tikety 3 / 5 / 8
SEPARATE_LEG_MIN_P = 0.80
# Tikety vycházejí v 16:12 a uživatel sází ~16–17 h → zápasy s výkopem před 16:30 do tiketu nedávat
# (20. 12. se do Riskantního dostal Freiburg 15:30). Platí natvrdo – raději kratší tikety.
TICKET_MIN_KO = (16, 30)
TICKET_MIN_LATE_LEGS = 8
# Max. noh stejného druhu (např. karty „méně“) v jednom tiketu: když se model u jednoho trhu plete,
# shodí to všechny jeho nohy naráz (20. 12. 9 z 15 noh byly karty méně). Hráčů se to netýká.
SEPARATE_MAX_SAME_KIND = 3
TICKET_MATCHES = 4      # kolik zápasů tvoří základ (jako 18. 12.: Frosinone, Bayern, Lecce, Antwerp)
TICKET_FROM_HOUR = 17
LEG_MIN_P, LEG_MIN_P_RISK = 0.75, 0.65
# Betano u bet builderu (víc noh z jednoho zápasu) kurz krátí. 19. 12. skutečné kurzy vs. součin:
# 2 nohy 0,98–0,99, 3 nohy 0,97 (bez Nico Paze, jehož kurz spadl). → ~2 % za každou další nohu v zápase.
BB_CUT_PER_LEG = 0.98


def betano_price(legs):
    """Odhad kurzu tiketu po krácení bet builderu: součin kurzů × 0,98^(další nohy ve stejném zápase)."""
    price, per = 1.0, {}
    for x in legs:
        price *= x["price"]
        per[x["match"]] = per.get(x["match"], 0) + 1
    return price * BB_CUT_PER_LEG ** sum(n - 1 for n in per.values())   # uživatel sází večer → přednostně zápasy od 17:00


def _kind(t):
    """Druh nohy v zápase: rohy více/méně, karty více/méně, hráč. Dvě nohy stejného druhu v jednom zápase nedáváme."""
    if t["market"] in ("Rohy", "Karty", "Góly", "Fauly", "Střely"):
        return f"{t['market']} {'méně' if t['tip'].startswith('Pod') else 'více'}"
    return "hráč " + t["market"]


def _penalty(t, r):
    """Srážka podle poučení z vyhodnocených tiketů (data/pouceni.md):
    - rohy „méně“ jsou dlouhodobě přeceněné (backtest 17. 12.), u domácího týmu nejvíc (19. 12. AC Milan 7 rohů),
    - střelec hostů je slabší než jeho průměr (backtest: outsider −2–5 b., 19. 12. Guirassy 0 SnB v Lipsku)."""
    pen = 0.0
    tip = t.get("tip") or ""
    if t.get("market") == "Rohy" and tip.startswith("Pod"):
        pen += 0.08 if r.get("home") and r["home"] in tip else 0.04
    away = {p.get("name") for p in ((r.get("players") or {}).get("away") or [])}
    if t.get("market") in away:
        pen += 0.04
    return pen


NESTED_AWAY_MIN = 0.80


def _nested_risky(t, r):
    """Poučení 19. 12. (ranní kontrola 20. 12.): tikety jsou vnořené, 1 slabá noha shodí dva tikety.
    Proto do nich nedáváme rohy „méně“ (domácí Milan 7 rohů, backtest: rohy pod přeceněné)
    a hráče hostů jen se šancí ≥ 80 % po srážce (Guirassy 0 SnB v Lipsku)."""
    tip = t.get("tip") or ""
    if t.get("market") == "Rohy" and tip.startswith("Pod"):
        return True
    away = {p.get("name") for p in ((r.get("players") or {}).get("away") or [])}
    return t.get("market") in away and _rank(dict(t, _pen=_penalty(t, r))) < NESTED_AWAY_MIN


def _rank(t):
    """Pořadí jistoty: síla ze statistik; karty „více“ penalizujeme (poučení 18. 12.), odhad kurzu až za skutečným,
    srážka z poučení (_penalty) se počítá v nested_tickets."""
    k = _kind(t)
    return t["strength"] - (0.05 if k == "Karty více" else 0) - (0.03 if not t["real"] else 0) - t.get("_pen", 0.0)


def nested_tickets(results, leg):
    """3 do sebe vnořené tikety ve stylu 18. 12. (2,4 / 4,5 / 15), který uživateli vyšel:
    1. kolo = nejjistější noha z každého ze 4 nejlepších zápasů (🟢 jistý ≈2),
    2. kolo = druhá noha ze stejných zápasů (🟡 střední ≈4–5),
    3. kolo = střelci a další nohy, případně další zápasy (🔴 riskantní ≈10+).
    Každý další tiket obsahuje celý předchozí."""
    def hour(r):
        try:
            return datetime.fromisoformat(r["kickoff"]).astimezone(ZoneInfo(C.TIMEZONE)).hour
        except (TypeError, ValueError):
            return 0
    per = []
    for r in results:
        for t in r.get("tips") or []:
            t["_pen"] = _penalty(t, r)
        seen, ts = set(), []
        for t in sorted(r.get("tips") or [], key=_rank, reverse=True):
            if _nested_risky(t, r):
                continue
            if _kind(t) not in seen and t.get("price") and t["price"] > 1.01:
                seen.add(_kind(t))
                ts.append(t)
        if ts:
            per.append((r, ts))
    late = [x for x in per if hour(x[0]) >= TICKET_FROM_HOUR]
    if len(late) >= 3:
        per = late + [x for x in per if x not in late]
    per.sort(key=lambda x: (x not in late, -_rank(x[1][0])))
    base, rest = per[:TICKET_MATCHES], per[TICKET_MATCHES:]
    sure = lambda t: _rank(t) >= LEG_MIN_P       # jistý a střední tiket: jen nohy s šancí ≥ 75 %
    ok = lambda t: _rank(t) >= LEG_MIN_P_RISK     # riskantní: stačí ≥ 65 %
    seq = [(r, ts[0]) for r, ts in base if sure(ts[0])]
    seq += [(r, ts[1]) for r, ts in base if len(ts) > 1 and sure(ts[1])]
    # 3. kolo jako 18. 12.: další nohy ze STEJNÝCH zápasů, střelci napřed
    extra = [(r, t) for r, ts in base for t in ts[1:] if ok(t) and (r, t) not in seq]
    extra.sort(key=lambda x: (not _kind(x[1]).startswith("hráč"), -_rank(x[1])))
    seq += extra
    # teprve když to nestačí: další zápasy
    seq += [(r, ts[0]) for r, ts in rest if sure(ts[0])]
    seq += [(r, t) for r, ts in rest for t in ts[1:] if ok(t) and (r, t) not in seq]
    seq = [leg(r, t) for r, t in seq]

    out, n = [], 0
    for name, target in TICKET_TARGETS:
        price = betano_price(seq[:n]) if n else 1.0
        while n < len(seq) and price < target * 0.95 and n < 14:
            nxt = betano_price(seq[:n + 1])
            if price >= target * 0.85 and nxt > target * 1.3:
                break  # další noha by kurz přestřelila daleko za cíl – radši o kousek méně
            price = nxt
            n += 1
        if n < 2 or price < target * 0.8 or (out and n <= len(out[-1]["legs"])):
            continue
        part = seq[:n]
        prob = 1.0
        for x in part:
            prob *= x["p"]
        out.append({"name": name, "legs": sorted(part, key=lambda x: (x["kickoff"], x["match"])), "odds": price,
                    "odds_txt": _fmt(price), "prob": prob})
    return out


_PREFIX = {"fc", "sc", "ac", "afc", "ssc", "cd", "cf", "rc", "rcd", "ud", "sv", "vfb", "vfl", "tsg", "fk", "sk", "1.", "ca", "acf", "bc",
           "real", "union", "sporting", "atlético", "atletico", "athletic", "inter", "borussia", "club", "olympique", "racing"}


def _team_word(name):
    """První „významné“ slovo názvu týmu (bez FC, SC, 1. …) malými písmeny."""
    plain = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode()   # Marítimo = Maritimo
    for w in plain.lower().replace("-", " ").split():
        if w not in _PREFIX and len(w) > 2:
            return w
    return plain.lower()


def fixture_groups(results):
    """Stejný zápas bývá v datech 2× pod jinými názvy (Arsenal – Manchester United / Arsenal – Man United).
    Vrátí {id(r): klíč zápasu}: stejný výkop a shodné první slovo domácích NEBO hostů = stejný zápas."""
    out, seen = {}, []
    for r in results:
        home, away = (r.get("match") or " – ").split(" – ", 1) if " – " in (r.get("match") or "") else (r.get("match"), "")
        h, a = _team_word(r.get("home") or home), _team_word(r.get("away") or away)
        key = None
        for ko, sh, sa, k in seen:
            if ko == r.get("kickoff") and (sh == h or sa == a):
                key = k
                break
        if key is None:
            key = r.get("match")
            seen.append((r.get("kickoff"), h, a, key))
        out[id(r)] = key
    return out


def merge_duplicate_fixtures(results):
    """Hodina 20. 12. 19:11: tips.json měl stejný zápas 2× (Atalanta BC – SSC Napoli / Atalanta – Napoli,
    Deportivo – Real / La Coruna – Real) → web ukazoval tipy dvakrát a tikety/builder je mohly zdvojit.
    Sloučí je do záznamu s nejvíc daty (tabulka + kurzy), tipy doplní z ostatních (bez opakování)."""
    group = fixture_groups(results)
    out, by_key = [], {}
    def score(r):
        return (bool((r.get("bookmaker") or {}).get("url")), len(r.get("table") or []), len(r.get("tips") or []))
    for r in results:
        k = group[id(r)]
        if k not in by_key:
            by_key[k] = [r]
            out.append(k)
        else:
            by_key[k].append(r)
    merged = []
    for k in out:
        rs = sorted(by_key[k], key=score, reverse=True)
        best = rs[0]
        have = {t.get("tip") for t in best.get("tips") or []}
        for other in rs[1:]:
            for t in other.get("tips") or []:
                if t.get("tip") not in have:
                    best.setdefault("tips", []).append(t)
                    have.add(t.get("tip"))
        if len(rs) > 1:
            best["builder"] = _builder(best.get("tips") or [])
        merged.append(best)
    return merged


def separate_tickets(results, leg):
    """3 tikety BEZ společných noh (uživatel 20. 12.): jedna špatná noha shodí jen jeden tiket.
    Nohy seřazené od nejjistější; první tiket (~2) bere ty nejlepší, další dva čerpají z dalších
    v pořadí, takže riziko (i kurz ~4,5 a ~10) stoupá. V jednom tiketu max. 2 nohy z jednoho zápasu,
    stejné síto jako u vnořených (_nested_risky), přednost zápasy od TICKET_FROM_HOUR."""
    def hour(r):
        try:
            return datetime.fromisoformat(r["kickoff"]).astimezone(ZoneInfo(C.TIMEZONE)).hour
        except (TypeError, ValueError):
            return 0
    group = fixture_groups(results)
    pool, kinds = [], {}
    for r in results:
        seen = kinds.setdefault(group[id(r)], set())   # stejný zápas pod jiným názvem sdílí druhy noh
        for t in r.get("tips") or []:
            t["_pen"] = _penalty(t, r)
        for t in sorted(r.get("tips") or [], key=_rank, reverse=True):
            if _nested_risky(t, r) or _kind(t) in seen or not (t.get("price") and t["price"] > 1.01):
                continue
            seen.add(_kind(t))
            if _rank(t) >= LEG_MIN_P_RISK:
                pool.append((r, t))
    def after_min(r):
        try:
            k = datetime.fromisoformat(r["kickoff"]).astimezone(ZoneInfo(C.TIMEZONE))
        except (TypeError, ValueError, KeyError):
            return True
        return (k.hour, k.minute) >= TICKET_MIN_KO
    pool = [x for x in pool if _rank(x[1]) >= SEPARATE_LEG_MIN_P]   # všechny nohy ≥ 80 % (uživatel 20. 12.)
    pool = [x for x in pool if after_min(x[0])]   # natvrdo: zápas před 16:30 uživatel už nevsadí
    late = sum(1 for r in {id(r): r for r, _ in pool}.values() if hour(r) >= TICKET_FROM_HOUR) >= 3
    pool.sort(key=lambda x: (late and hour(x[0]) < TICKET_FROM_HOUR, -_rank(x[1])))
    # Uživatel 20. 12. odpoledne: „nechci nižší procenta, jen víc věcí“ → VŠECHNY nohy ≥ 80 %,
    # tikety se liší jen počtem noh (jistotka ~5, střední ~10, větší ~15), ne slabšími sázkami.
    # Uživatel (karta 21. 12.): 3 / 5 / 8 (dřív 5 / 10 / 15) → napřed nepoužité nohy, a když nestačí,
    # doplní se nejlepšími nohami z předchozích tiketů (pak se nohy opakují).
    sizes = [n for _, n in SEPARATE_LEGS]
    used, out = set(), []
    for (name, _), size in zip(SEPARATE_LEGS, sizes):
        legs, per, kinds = [], {}, {}
        cap = max(SEPARATE_MAX_SAME_KIND, -(-size * 2 // 5))   # max. ~40 % tiketu z jednoho týmového trhu
        # 1. průchod s limitem stejného trhu, 2. průchod bez něj (jen když by tiket jinak zůstal krátký)
        mine, reuse = set(), False
        for r, t in pool + [(None, None)] + pool + [(None, None)] + pool:
            if r is None:
                if cap < 10 ** 6:
                    cap = 10 ** 6
                else:
                    reuse = True          # 3. průchod: smí se vzít i noha z předchozího tiketu
                continue
            if len(legs) >= size:
                break
            g = group[id(r)]
            if id(t) in mine or (id(t) in used and not reuse) or per.get(g, 0) >= SEPARATE_MAX_PER_MATCH:
                continue
            kd = _kind(t)          # hráči jsou každý jiný druh – střelce (hlavní zbraň) neomezujeme
            if not kd.startswith("hráč") and kinds.get(kd, 0) >= cap:
                continue
            x = leg(r, t)
            if t.get("_pen"):
                x["p"] = round(max(0.01, x["p"] - t["_pen"]), 3)   # šance po srážce z poučení (poctivější kalibrace)
            legs.append(x)
            mine.add(id(t))
            per[g] = per.get(g, 0) + 1
            kinds[kd] = kinds.get(kd, 0) + 1
        used |= mine
        if len(legs) < 2 or (out and len(legs) <= len(out[-1]["legs"])):
            continue
        price = betano_price(legs)
        prob = 1.0
        for x in legs:
            prob *= x["p"]
        out.append({"name": name, "legs": sorted(legs, key=lambda x: (x["kickoff"], x["match"])), "odds": price,
                    "odds_txt": _fmt(price), "prob": prob})
    return out


def picks(results):
    """Doporučení dne: nejlepší bet builder (jeden zápas) a 3 tikety přes víc zápasů.
    Jen safe tipy, které prošly kontrolou sezóny, formy i AI; tikety jen se skutečným kurzem sázkovky."""
    def leg(r, t):
        return {"match": r["match"], "kickoff": r["kickoff"], "tip": t["tip"], "odds": t["odds_txt"],
                "real": t["real"], "hits": t["hits"], "form": t.get("form"), "p": t["strength"], "price": t["price"],
                "why": t.get("why") or "", "url": (r.get("bookmaker") or {}).get("url") or ""}

    best = None
    for r in results:
        b = r.get("builder")
        if not b:
            continue
        legs = [leg(r, t) for name in b["legs"] for t in r["tips"] if t["tip"] == name]
        key = (all(x["real"] for x in legs), len(legs) >= 3, b["prob"])
        if best is None or key > best[0]:
            best = (key, {"match": r["match"], "kickoff": r["kickoff"], "legs": legs, "odds": b["odds"],
                          "odds_txt": _fmt(b["odds"]), "prob": b["prob"], "real": key[0]})
    best = best[1] if best else None

    tickets = separate_tickets(results, leg) if TICKET_STYLE == "oddelene" else nested_tickets(results, leg)
    return {"builder": best, "tickets": tickets}


def _builder(tips):
    """Bet builder ze 2–3 nejjistějších safe tipů z různých trhů."""
    legs, seen = [], set()
    for t in tips:
        if t["market"] not in seen:
            legs.append(t)
            seen.add(t["market"])
        if len(legs) == 3:
            break
    if len(legs) < 2:
        return None
    prob, price = 1.0, 1.0
    for t in legs:
        prob *= t["strength"]
        price *= t["price"]
    real = all(t["real"] for t in legs)
    odds = f"{price:.2f}".replace(".", ",")
    return {"legs": [t["tip"] for t in legs], "stars": f"@{odds}" if real else f"@~{odds} odhad", "odds": price, "prob": prob}


def collect_sources(af_key, fd_key, now, tz):
    """API-Football → záloha football-data.org; když selžou oba, prázdno (ligy pak z football-data.co.uk)."""
    data = None
    if not af_key and not fd_key:
        data = ([], {}, [], "Chybí klíč API-Football: evropské poháry se přeskočí.", None, None)
    if af_key:
        try:
            data = collect_af(af_key, now, tz)
        except Exception as e:
            print(f"! API-Football nefunguje: {e}")
            if not fd_key:
                data = ([], {}, [], f"API-Football nefunguje ({e}), evropské poháry přeskočeny.", None, None)
    if data is None:
        try:
            data = collect_fd(fd_key, now, tz)
        except Exception as e:  # 28. 12. football-data.org vracel 500 → celý den bez tips.json
            print(f"! football-data.org nefunguje: {e}")
            data = ([], {}, [], f"football-data.org nefunguje ({e}), jedeme jen z football-data.co.uk.", None, None)
    return data


def main():
    tz = ZoneInfo(C.TIMEZONE)
    now = datetime.now(timezone.utc)
    af_key, fd_key = os.environ.get("API_FOOTBALL_KEY"), os.environ.get("FOOTBALL_DATA_KEY")
    data = collect_sources(af_key, fd_key, now, tz)
    upcoming, team_hist, analysed, warning, used, remaining = data

    # domácí ligy z football-data.co.uk (rohy, karty, střely týmů za celou sezónu)
    try:
        from .names import match_team
        up_uk, hist_uk = collect_fduk(now, tz)
        team_hist = {**team_hist, **hist_uk}
        names_by_div = {}
        for key in hist_uk:
            div, name = key.split(":", 1)
            names_by_div.setdefault(div, []).append(name)
        for m in upcoming:  # zápasy z API-Football napojit na historii z football-data.co.uk
            div = m.get("fduk_div")
            if not div:
                continue
            for side in ("home", "away"):
                hit = match_team(m[side], names_by_div.get(div, []))
                if hit:
                    m.setdefault(f"af_{side}_id", m[f"{side}_id"])
                    m[f"{side}_id"] = f"{div}:{hit}"
                else:
                    print(f"  ! nenašel jsem tým {m[side]} v {div}")
        known = {(m.get("fduk_div"), m["home_id"]) for m in upcoming}
        extra = [m for m in up_uk if (m["home_id"].split(":")[0], m["home_id"]) not in known]
        upcoming = upcoming + extra
        analysed = analysed + extra
    except Exception as e:
        print(f"! football-data.co.uk: {e}")
    analysed.sort(key=lambda m: m["date"])

    # střelci za celou sezónu (football-data.org, volitelný klíč FOOTBALL_DATA_KEY)
    sc_db = None
    if fd_key and analysed:
        try:
            from . import scorers as SC
            sc_db = SC.load(fd_key, now.astimezone(tz).date().isoformat())
            for m in analysed:
                div = m.get("fduk_div") or (str(m["home_id"]).split(":")[0] if ":" in str(m.get("home_id")) else None)
                code = SC.code_for({**m, "fduk_div": div})
                if not code:
                    continue
                sides = {}
                found = []
                for side in ("home", "away"):
                    alt = str(m[f"{side}_id"]).split(":", 1)[1] if ":" in str(m.get(f"{side}_id")) else None
                    hit, lst = SC.for_team(sc_db, code, m[side], alt)
                    sides[side] = [{**p, "recent": SC.recent_form(sc_db, p["id"])} for p in lst[:3]]
                    found.append(f"{m[side]} -> {hit or '?'}")
                print(f"  střelci {code}: " + ", ".join(found))
                if sides["home"] or sides["away"]:
                    m["scorers"] = sides
        except Exception as e:
            print(f"! střelci (football-data.org): {e}")

    # střely na branku a góly hráčů zápas po zápase (cache API-Football)
    try:
        from . import player_sot as PS
        ps_db = PS.load()
        print(f"Hráčská data: {len(ps_db)} týmů v cache API-Football")
        pitch_db, pitch_up = {}, []
        if os.environ.get("PITCHAPI_KEY"):
            try:
                from . import pitch as PT
                PT.sync(os.environ["PITCHAPI_KEY"])
                pitch_db = PT.load()
                pitch_up = PT.upcoming(os.environ["PITCHAPI_KEY"])
                print(f"Hráčská data PitchAPI: {len(pitch_db)} týmů")
            except Exception as e:
                print(f"! PitchAPI: {e}")
        for m in analysed:
            sides = {}
            for side in ("home", "away"):
                tid = m.get(f"af_{side}_id")
                if tid is None and not str(m.get(f"{side}_id")).count(":"):
                    tid = m.get(f"{side}_id")
                alt = str(m[f"{side}_id"]).split(":", 1)[1] if ":" in str(m.get(f"{side}_id")) else None
                # PitchAPI má celou sezónu, proto přednost; jinak to, co se nasbíralo z API-Football
                sides[side] = (PS.for_team(pitch_db, None, m[side], alt) if pitch_db else []) or PS.for_team(ps_db, tid, m[side], alt)
            m["shooters"] = sides
            # forma střelců z tabulky (góly v posl. 5 zápasech), když ještě nejsou denní snímky
            for side in ("home", "away"):
                for sc in (m.get("scorers") or {}).get(side, []):
                    if sc.get("recent"):
                        continue
                    last = sc["name"].split()[-1].lower()
                    same = [p for p in sides[side] if p["name"].split()[-1].lower() == last]
                    if len(same) == 1 and same[0]["apps"] >= PS.MIN_APPS:
                        sc["recent"] = (sum(same[0]["goals"][:5]), 5)
    except Exception as e:
        print(f"! hráčská data: {e}")

    results = []
    prepared = []
    for m in analysed:
        hh = sorted((x for x in team_hist.get(m["home_id"], []) if "stats" in x), key=lambda x: x["date"], reverse=True)
        ah = sorted((x for x in team_hist.get(m["away_id"], []) if "stats" in x), key=lambda x: x["date"], reverse=True)
        prepared.append((m, team_profile(m["home_id"], hh[: C.TEAM_LAST_N]), team_profile(m["away_id"], ah[: C.TEAM_LAST_N])))
    odds_by_idx = {}
    ok_key = os.environ.get("ODDSPAPI_KEY")
    if ok_key and prepared:
        try:
            from . import odds as OD
            odds_by_idx = OD.fetch(ok_key, [m for m, _, _ in prepared], target_date(now, tz))
        except Exception as e:
            print(f"! OddsPapi: {e}")
    p_avg = None
    if C.PLAYER_ONLY and pitch_db:
        from . import props as PR
        p_avg = PR._league_avg(pitch_db)
    base = baselines([p for _, hp, ap in prepared for p in (hp, ap) if p["n"] >= C.MIN_MATCHES])
    for i, (m, hp, ap) in enumerate(prepared):
        tips, exp, compare = evaluate(m, hp, ap, base)
        h2h_rows, h2h_sum, (hn_set, an_set) = get_h2h(m, now.astimezone(tz).date())
        print(f"== {m['home']} – {m['away']}")
        players_rows, lineup_info = None, None
        if C.PLAYER_ONLY and pitch_db:
            from . import props as PR
            players_rows, reasons, lineup_info = PR.analyse(m, pitch_db, pitch_up, p_avg,
                                                            (odds_by_idx.get(i) or {}).get("players"))
            table_rows = []
            # uživatel 19. 12.: na webu chce i rohy a karty (týmová tabulka + tipy), nejen hráče
            try:
                table_rows, team_reasons = sheet.build(m, hp, ap, exp, h2h_rows, hn_set, an_set, odds_by_idx.get(i))
                reasons = reasons + [x for x in team_reasons if x.get("block") in TEAM_BLOCKS]
            except Exception as e:  # noqa: BLE001 – týmová část nesmí shodit hráčskou
                print(f"  ! týmové statistiky: {e}")
        else:
            table_rows, reasons = sheet.build(m, hp, ap, exp, h2h_rows, hn_set, an_set, odds_by_idx.get(i))
        for x in reasons:
            print(f"    {x['kind']} {x['block']}: {x['tip']} @{x['odds']} {'(' + x['book'] + ')' if x['real'] else '(odhad)'} {x['ok']}/{x['n']} forma {x['form']}")
        # hlavní tipy = jen safe tipy, které prošly všemi kontrolami (sezóna, forma, směr)
        tips = tips_from_reasons(reasons)
        if players_rows is not None:
            analysis = [f"Sestava: {lineup_info['lineup']}" + ("" if lineup_info["found"] else " (zápas jsem v PitchAPI nenašel)") + "."]
        else:
            analysis = [l for l in write_analysis(m, hp, ap, exp, compare, []) if not l.startswith("👉")]
        if h2h_sum:
            analysis.append(h2h_sum)
        if tips:
            analysis.append("👉 Safe tipy: " + ", ".join(f"{t['tip']} {t['stars']}" for t in tips) + ".")
        results.append({
            "match": f"{m['home']} – {m['away']}",
            "competition": m["competition"],
            "kickoff": parse_dt(m["date"]).astimezone(tz).isoformat(),
            "home": m["home"], "away": m["away"],
            "table": table_rows,
            "players": players_rows,
            "reasons": reasons,
            "bookmaker": {k: (odds_by_idx.get(i) or {}).get(k) for k in ("book", "url", "slips")},
            "analysis": analysis,
            "h2h": h2h_rows,
            "tips": tips,
            "builder": _builder(tips),
        })

    results = merge_duplicate_fixtures(results)
    top, builders = top_and_builders(results)
    pk = picks(results)
    comps = sorted({m["competition"] for m in upcoming})
    td = target_date(now, tz)
    payload = {"generated": now.astimezone(tz).isoformat(), "day_label": f"{td:%d.%m.%Y}", "day": td.isoformat(), "competitions": comps or ["dnes nic"],
               "matches": results, "top": top, "builders": builders, "picks": pk, "warning": warning,
               "requests_used": used, "requests_remaining": remaining}
    write(payload)
    print(f"Hotovo: {len(results)} zápasů, {len(top)} top tipů, dotazů {used} (zbývá {remaining}).")


if __name__ == "__main__":
    main()
