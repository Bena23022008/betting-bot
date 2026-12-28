"""Kontrola přesnosti tiketů před zveřejněním na webu.

Najde chyby, které by na stránce vypadaly jako pravda, ale nejsou:
noha, která v tiketu chybí, nesmyslná hranice („více než 2“ místo 1,5), kurz pod 1,01,
pravděpodobnost mimo 0–1, dva různé tipy na stejnou věc v jednom tiketu, špatné časy,
výsledek, který nesedí se skutečným číslem.

Použití:  python -m bot.kontrola data/2026-12-19/tikety.json
Vypíše seznam problémů; skončí kódem 1, jen když je chyba vážná (stránka by byla rozbitá).
"""
import re
import sys
from datetime import datetime, timezone

from .tickets import load

MARKETS = {"player_sot", "player_shots", "player_goal", "player_fouls", "team_sot", "team_corners", "team_cards",
           "total_corners", "total_cards", "total_goals", "total_fouls", "total_sot",
           "team_goals", "team_goal_diff"}  # 21. 12.: Betis pod 2,5 gólu; neprohra = rozdíl gólů > −0,5


# Tikety od 23. 12. 2026 (uživatel 22. 12.: „nech všechny pravidla, jenom uprav, že to bude kurz 5+“)
NEW_RULE_DAY = "2026-12-23"
MIN_TOTAL = 5.0
# od 24. 12. (uživatel 23. 12. 23:34 „sázet jistoty“, „kurz neřeš“): kurz 5+ neplatí
JISTOTY_DAY = "2026-12-24"
MIN_LEG_P = 0.80
# tiket jistot (od 24. 12.): nohy kolem 85 %+ (backtest_trhy: koš 85–90 % čekáno 87,1, vyšlo 89,0 %)
JISTOTY_LEG_P = 0.85
MAX_MATCHES = 3
# od 23. 12. 18:03 (uživatel: „pojď se soustředit na top 5 lig“)
TOP5_DAY = "2026-12-24"
TOP5 = ("premier league", "la liga", "laliga", "bundesliga", "serie a", "ligue 1")
# stejné názvy mají i jiné ligy (2. Bundesliga, ruská/egyptská Premier League, brazilská Serie A…)
NOT_TOP5 = ("2.", "2 bundesliga", "russia", "ukrain", "egypt", "brasil", "brazil", "ecuador", "kenya",
            "ghana", "bangladesh", "zambia", "malawi", "uganda", "tanzania", "jamaica", "women", "u19", "u21")


def is_top5(league):
    """True jen pro anglickou PL, LaLigu, Bundesligu, Serii A a Ligue 1 (uživatel 23. 12.)."""
    lg = str(league or "").lower()
    return any(x in lg for x in TOP5) and not any(x in lg for x in NOT_TOP5)

def _ko(leg):
    try:
        return datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00"))
    except ValueError:
        return None


def check(d):
    """Vrátí (vážné, varování) jako dva seznamy textů."""
    errs, warns = [], []
    if not isinstance(d, dict) or not isinstance(d.get("legs"), dict) or not isinstance(d.get("tickets"), list):
        return ["Soubor nemá části „legs“ a „tickets“."], []
    legs = d["legs"]
    for lid, l in legs.items():
        tag = f"{lid} ({l.get('player') or l.get('team') or ''} {l.get('match', '')})".strip()
        if l.get("market") not in MARKETS:
            errs.append(f"{tag}: neznámý trh „{l.get('market')}“.")
        if l.get("side") not in ("over", "under"):
            errs.append(f"{tag}: strana musí být over/under, je „{l.get('side')}“.")
        if _ko(l) is None:
            errs.append(f"{tag}: chybí nebo je špatný čas výkopu.")
        if not l.get("match"):
            errs.append(f"{tag}: chybí zápas.")
        try:
            line = float(l.get("line"))
            if abs(abs(line) % 1 - 0.5) > 1e-9:  # −0,5 (neprohra) je taky „,5“
                warns.append(f"{tag}: hranice {line:g} není „,5“ – při přesném čísle by šlo o vrácení sázky.")
        except (TypeError, ValueError):
            errs.append(f"{tag}: chybí hranice (line).")
            line = None
        if str(l.get("market", "")).startswith("player_") and not l.get("player"):
            errs.append(f"{tag}: hráčská sázka bez jména hráče.")
        if str(l.get("market", "")).startswith("team_") and not l.get("team"):
            errs.append(f"{tag}: týmová sázka bez týmu.")
        o = l.get("odds")
        if o is not None and (not isinstance(o, (int, float)) or o < 1.01 or o > 50):
            warns.append(f"{tag}: podezřelý kurz {o}.")
        p = l.get("p")
        if p is not None and not (0 < float(p) <= 1):
            errs.append(f"{tag}: pravděpodobnost {p} mimo 0–1.")
        if o and p and float(p) * float(o) < 0.85:
            warns.append(f"{tag}: kurz {o} × šance {p:.0%} = {float(p) * float(o):.2f} – sázka vypadá hodně nevýhodně.")
        # poučení (data/pouceni.md, zpětný test): tyhle nohy nám dlouhodobě padají
        m, side = l.get("market"), l.get("side")
        if m == "player_shots" and side == "over" and line is not None and line < 1:
            warns.append(f"{tag}: Betano nenabízí „1+ střela“ hráče (20. 12. Fernandes, Madueke, Asllani, Hložek) – dej 2+ střely nebo 1+ na bránu.")
        if str(m or "").startswith("player_") and o is None and not l.get("removed"):
            warns.append(f"{tag}: hráčská sázka bez kurzu z Betana – ověř, že ten trh vůbec nabízí.")
        hr = re.search(r"(\d+)\s*/\s*(\d+)", str(l.get("why") or ""))
        if p is not None and float(p) >= 0.80 and hr and 0 < int(hr.group(2)) < 12 and int(hr.group(1)) / int(hr.group(2)) < 0.78:
            warns.append(f"{tag}: šance {float(p):.0%}, ale skutečně jen {hr.group(1)}/{hr.group(2)} – málo zápasů, model přestřeluje (van Hooijdonk 20. 12.).")
        if str(m or "").startswith("player_") and hr and int(hr.group(2)) < 12:
            warns.append(f"{tag}: hráč má jen {hr.group(2)} zápasů – jistota u hráče až od 12 (zpětný test 21. 12.: 2+ střely 74 % → 78 % od 12+).")
        if m == "player_fouls" and (line or 0) >= 1.5:
            warns.append(f"{tag}: 2+ fauly hráče se nedají předpovědět (zpětný test 45–48 %) – raději vynech.")
        if m in ("team_corners", "total_corners") and side == "under":
            home = str(l.get("match", "")).split(" – ")[0]
            if m == "total_corners" or l.get("team") == home:
                warns.append(f"{tag}: rohy „méně“ u domácího týmu/celkem nám padají (19. 12. AC Milan 7 rohů) – zvaž náhradu.")
        h2h = re.search(r"vzájemn\w*\s*⌀\s*(\d+(?:[.,]\d+)?)", str(l.get("why") or ""))
        if h2h and m.endswith("_cards") and side == "under" and l.get("line") is not None \
                and float(h2h.group(1).replace(",", ".")) > float(l["line"]):
            warns.append(f"{tag}: vzájemné zápasy mají ⌀ {h2h.group(1)} karet, víc než čára {l['line']} – "
                         f"pod je riskantní (20. 12. Getafe–Levante 7 karet).")
        if m in ("team_cards",) and side == "over":
            warns.append(f"{tag}: karty „více“ u týmu – u favorita padají (18. 12. Bayern 0 karet).")
        res, act = l.get("result"), l.get("actual")
        if res in ("win", "loss") and isinstance(act, (int, float)) and line is not None:
            should = "win" if (act > line) == (l.get("side") == "over") else "loss"
            if should != res:
                errs.append(f"{tag}: výsledek „{res}“ nesedí se skutečností {act:g} vůči {line:g}.")
        if res not in (None, "win", "loss", "void"):
            errs.append(f"{tag}: neznámý výsledek „{res}“.")
    for t in d["tickets"]:
        name = t.get("name") or t.get("id")
        ids = t.get("legs") or []
        if not ids:
            errs.append(f"Tiket {name}: nemá žádné nohy.")
        if len(ids) != len(set(ids)):
            errs.append(f"Tiket {name}: stejná noha je tam dvakrát.")
        miss = [i for i in ids if i not in legs]
        if miss:
            errs.append(f"Tiket {name}: chybí nohy {', '.join(miss)}.")
        seen = {}
        for i in ids:
            l = legs.get(i) or {}
            key = (l.get("match"), l.get("market"), l.get("player") or l.get("team"))
            if key in seen and l.get("side") != legs[seen[key]].get("side"):
                errs.append(f"Tiket {name}: {seen[key]} a {i} si odporují (více i méně na totéž).")
            seen.setdefault(key, i)
        if t.get("odds") and ids and not miss:
            prod = 1.0
            for i in ids:
                if (legs[i] or {}).get("result") != "void":
                    prod *= float(legs[i].get("odds") or 1)
            r = float(t["odds"]) / prod
            if r < 0.75 or r > 1.1:
                warns.append(f"Tiket {name}: zadaný kurz {t['odds']} je {r:.0%} součinu noh ({prod:.2f}) – překlep, nebo se kurzy hodně pohnuly?")
        if t.get("stake") is not None and float(t["stake"]) <= 0:
            errs.append(f"Tiket {name}: vklad musí být kladný.")
    # od 23. 12. (uživatel 22. 12. 23:18): celkový kurz 5+, buildery z víc zápasů smí být v jednom tiketu, nohy dál ≥ 80 %
    new_rule = str(d.get("day") or "") >= NEW_RULE_DAY
    for t in d["tickets"]:
        if not t.get("wave") or not new_rule:
            continue
        nm = t.get("name") or t.get("id")
        if (t.get("stake") or 100) != 100:
            warns.append(f"Tiket {nm}: vklad {t.get('stake')} Kč – pravidlo je 100 Kč.")
        if str(d.get("day") or "") >= TOP5_DAY:
            for i in t.get("legs") or []:
                lg = str((legs.get(i) or {}).get("league") or "")
                if not lg:
                    warns.append(f"Tiket {nm}: noha {i} nemá vyplněnou ligu (\"league\") – nejde ověřit top 5.")
                elif not is_top5(lg):
                    warns.append(f"Tiket {nm}: noha {i} je z ligy {lg} – od 24. 12. jen top 5 lig.")
        zap = {(legs.get(i) or {}).get("match") for i in t.get("legs") or []} - {None}
        zl = [(legs.get(i) or {}).get("match") for i in t.get("legs") or []]
        if str(d.get("day") or "") >= JISTOTY_DAY and len([z for z in zl if z]) > len(zap):
            warns.append(f"Tiket {nm}: víc noh z jednoho zápasu – tiket jistot má max. 1 nohu na zápas (backtest 24. 12.).")
        if len(zap) > MAX_MATCHES:
            warns.append(f"Tiket {nm}: {len(zap)} zápasů – max. {MAX_MATCHES} (INSTRUKCE „Tiket s kurzem 5+“).")
        odds = [(legs.get(i) or {}).get("odds") for i in t.get("legs") or []]
        tot = t.get("odds")
        if tot is None and odds and all(isinstance(o, (int, float)) for o in odds):
            tot = 1.0
            for o in odds:
                tot *= o
        if tot is not None and float(tot) < MIN_TOTAL and str(d.get("day") or "") < JISTOTY_DAY:
            warns.append(f"Tiket {nm}: celkový kurz {float(tot):.2f} – od 23. 12. má být aspoň {MIN_TOTAL:g}.")
        for i in t.get("legs") or []:
            p = (legs.get(i) or {}).get("p")
            lim = JISTOTY_LEG_P if str(d.get("day") or "") >= JISTOTY_DAY else MIN_LEG_P
            if isinstance(p, (int, float)) and p < lim:
                warns.append(f"Tiket {nm}: noha {i} má jen {p * 100:.0f} % – nejméně {lim * 100:.0f} %.")
    # 21.–22. 12. (uživatel 21. 12. 12:06): sázíme po zápasech – 1 bet builder = 1 zápas, 3–5 noh ≥ 80 %, 100 Kč
    for t in d["tickets"]:
        if not t.get("wave") or new_rule:
            continue
        nm = t.get("name") or t.get("id")
        zap = {(legs.get(i) or {}).get("match") for i in t.get("legs") or []} - {None}
        if len(zap) > 1:
            warns.append(f"Builder {nm}: nohy z {len(zap)} zápasů – od 21. 12. jeden builder = jeden zápas.")
        n = len(t.get("legs") or [])
        if n and not 3 <= n <= 5:
            warns.append(f"Builder {nm}: {n} noh – má mít 3–5.")
        if (t.get("stake") or 100) != 100:
            warns.append(f"Builder {nm}: vklad {t.get('stake')} Kč – pravidlo je 100 Kč.")
        for i in t.get("legs") or []:
            p = (legs.get(i) or {}).get("p")
            if isinstance(p, (int, float)) and p < 0.8:
                warns.append(f"Builder {nm}: noha {i} má jen {p * 100:.0f} % – do builderu jen ≥ 80 %.")
    # od 21. 12. tikety 3 / 5 / 8 noh (karta uživatele): delší tiket = víc šancí, že padne
    want = {"Jistotka": 3, "Střední": 5, "Větší": 8}
    for t in d["tickets"]:
        nm, n = str(t.get("name") or ""), len(t.get("legs") or [])
        lim = next((v for k, v in want.items() if k.lower() in nm.lower()), None)
        if lim and n > lim:
            warns.append(f"Tiket {nm}: {n} noh, od 21. 12. má mít max. {lim} (3 / 5 / 8).")
    # od 20. 12. jsou tikety oddělené: stejná noha ve dvou tiketech by shodila oba (INSTRUKCE „Tikety bez společných sázek“)
    where = {}
    for t in d["tickets"]:
        for i in set(t.get("legs") or []):
            where.setdefault(i, []).append(t.get("name") or t.get("id"))
    for i, names in where.items():
        if len(names) > 1:
            warns.append(f"{i}: noha je ve více tiketech ({', '.join(map(str, names))}) – tikety mají být bez společných sázek.")
    for t in d["tickets"]:
        kinds = {}
        for i in t.get("legs") or []:
            l = legs.get(i) or {}
            if str(l.get("market", "")).startswith(("team_", "total_")):
                k = (l.get("market"), l.get("side"))
                kinds[k] = kinds.get(k, 0) + 1
        for (m, side), n in kinds.items():
            if n > 3:
                warns.append(f"Tiket {t.get('name') or t.get('id')}: {n}× {m} {side} – když se u tohohle trhu spleteme, padnou všechny naráz (max. 3).")
    for t in d["tickets"]:
        per = {}
        for i in t.get("legs") or []:
            m = (legs.get(i) or {}).get("match")
            per[m] = per.get(m, 0) + 1
        for m, n in per.items():
            if m and n > 3 and len(per) > 1 and not (new_rule and t.get("wave")):  # builder na jeden zápas (od 21. 12.) má nohy jen z něj
                warns.append(f"Tiket {t.get('name') or t.get('id')}: {n} nohou ze zápasu {m} – jeden špatný zápas shodí celý tiket.")
    now = datetime.now(timezone.utc)
    for key, m in (d.get("live_matches") or {}).items():
        if m.get("minute") == "konec" or not m.get("at"):
            continue
        try:
            age = (now - datetime.fromisoformat(m["at"])).total_seconds() / 60
        except ValueError:
            continue
        if 20 < age < 180:
            warns.append(f"{key}: živý stav je {age:.0f} min starý – běží živé sledování?")
    return errs, warns


def main(path):
    errs, warns = check(load(path))
    for e in errs:
        print("❌", e)
    for w in warns:
        print("⚠️", w)
    if not errs and not warns:
        print("✅ Tikety v pořádku.")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
