"""Zpětný test celých TIKETŮ (uživatel 24. 12.: „najdi 80% úspěšnost v sázení, je jedno jestli tiket o 5 nohou
nebo 10, najdi nejlepší strategii“).

Postup (bez nahlížení do budoucnosti): pro každý hrací den spočítá trhy každého zápasu top 5 lig jen
z PŘEDCHOZÍCH zápasů (trhy.compute, jen sázky, které Betano nabízí), seřadí nohy podle % a postaví tiket
z k nejsilnějších (max. 1 noha na zápas). Tiket vyhraje, když vyjdou všechny nohy.

Strategie = (počet noh k, min. % na nohu). Vybírá se jen na TRÉNINKOVÉ části (prvních 60 % hracích dní),
výsledek se hlásí na TESTOVACÍ části (zbylých 40 %), kterou výběr neviděl.

Laťka předem: strategie je „80% strategie“, když na testu vyhraje ≥ 80 % tiketů na ≥ 30 tiketech.
Zisk: kurz nohy = MARZE / p (odhad, skutečné kurzy rohů/karet/střel v datech nejsou) → ROI je jen orientační.
"""
import json
import os
from datetime import datetime, timezone

from . import trhy

TOP5_DIV = ("E0", "SP1", "D1", "I1", "F1")
KS = (1, 2, 3, 4, 5, 6, 8, 10)
MINP = (0.85, 0.90)
PER_MATCH = (1, 2)  # max. noh z jednoho zápasu (2 = malý builder)
MARZE = 0.92  # Betano u vedlejších trhů bere zhruba 8 %
TRAIN = 0.6
BAR_WIN, BAR_N = 0.80, 30


def legs_by_day(hist, preds=None):
    """{den: [(p, hit, zápas, sázka)]} – nohy každého zápasu, spočítané jen z dřívějších zápasů.
    preds = bot.cisla.zpetne(): předpověď nového modelu jen z dat před dnem zápasu (bez preds starý výpočet)."""
    trhy._CALIB = {}
    hist = sorted(hist, key=lambda m: m["date"])
    out = {}
    for i, m in enumerate(hist):
        if not str(m.get("id", "")).split("-")[0] in TOP5_DIV:
            continue
        day = m["date"][:10]
        prior = [x for x in hist[:i] if x["date"][:10] < day]
        pred = None
        if preds is not None:
            pred = preds.get((str(m.get("home_id", "")).split(":")[0], day, m["home"], m["away"]))
            if pred is None:
                continue
        rows = trhy.compute(prior, m["home"], m["away"], pred)
        g = trhy._view([m], m["home"], True)
        if not rows or not g:
            continue
        zap = f"{m['home']} – {m['away']}"
        for r in rows:
            k = r.get("key")
            if not k or not trhy.on_betano(k):
                continue
            out.setdefault(day, []).append((r["p"], bool(trhy.outcome(k, g[0])), zap, r["sazka"], str(k[0])))
    return out


def ticket(legs, k, minp, per_match=1):
    """k nejsilnějších noh ≥ minp, max. per_match na zápas; None když jich není dost."""
    seen, pick = {}, []
    for p, hit, zap, s, *_ in sorted(legs, key=lambda x: -x[0]):
        if p < minp or seen.get(zap, 0) >= per_match:
            continue
        seen[zap] = seen.get(zap, 0) + 1
        pick.append((p, hit))
        if len(pick) == k:
            return pick
    return None


def by_market(days, by_day, k=4, minp=0.85, per_match=1):
    """Které druhy trhů se do tiketů dostávají a jak často padnou: {trh: [vybráno, vyšlo]}."""
    out = {}
    for d in days:
        seen, n = {}, 0
        for p, hit, zap, s, *rest in sorted(by_day[d], key=lambda x: -x[0]):
            if p < minp or seen.get(zap, 0) >= per_match:
                continue
            seen[zap] = seen.get(zap, 0) + 1
            c = out.setdefault(rest[0] if rest else "?", [0, 0])
            c[0] += 1
            c[1] += bool(hit)
            n += 1
            if n == k:
                break
    return out


def evaluate(days, by_day, k, minp, per_match=1):
    n = won = 0
    profit = 0.0
    for d in days:
        t = ticket(by_day[d], k, minp, per_match)
        if not t:
            continue
        n += 1
        odds = 1.0
        for p, _ in t:
            odds *= MARZE / p
        if all(h for _, h in t):
            won += 1
            profit += odds - 1
        else:
            profit -= 1
    return {"n": n, "won": won, "rate": won / n if n else 0.0, "roi": profit / n if n else 0.0}


def run(hist, old=None, preds=None):
    """old = zápasy minulých sezón → trénink na nich, test na celé aktuální sezóně (čistě mimo výběr).
    Bez old: trénink prvních 60 % dní aktuální sezóny, test zbytek."""
    by_day = legs_by_day(hist, preds)
    if old:
        old_days = {}
        for h in old:
            old_days.update(legs_by_day(h, preds))
        train, test = sorted(old_days), sorted(by_day)
        by_day = {**old_days, **by_day}
    else:
        days = sorted(by_day)
        cut = int(len(days) * TRAIN)
        train, test = days[:cut], days[cut:]
    res = []
    for pm in PER_MATCH:
        for k in KS:
            for mp in MINP:
                tr, te = evaluate(train, by_day, k, mp, pm), evaluate(test, by_day, k, mp, pm)
                res.append({"k": k, "minp": mp, "pm": pm, "train": tr, "test": te})
    return res, train, test, by_market(train + test, by_day)


def report(res, train, test, trhy_stat=None):
    lines = ["# Zpětný test tiketů – hledání 80% strategie", "",
             f"Trénink: {train[0] if train else '–'} až {train[-1] if train else '–'} ({len(train)} dní), "
             f"test: {test[0] if test else '–'} až {test[-1] if test else '–'} ({len(test)} dní). 1 tiket na den, top 5 lig, jen trhy Betana.", "",
             f"Laťka předem: na testu ≥ {BAR_WIN * 100:.0f} % vyhraných tiketů na ≥ {BAR_N} tiketech. ROI je odhad (kurz = {MARZE} / p).", "",
             "„Kurz na nulu“ = jaký celkový kurz by tiket musel mít, aby se při téhle úspěšnosti nic neprodělalo.", "",
             "| Na zápas | Noh | Min. % | Trénink tiketů | Trénink vyhráno | Test tiketů | Test vyhráno | Kurz na nulu | Test ROI (odhad) |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in res:
        tr, te = r["train"], r["test"]
        if not tr["n"]:
            continue
        lines.append(f"| {r.get('pm', 1)} | {r['k']} | {r['minp'] * 100:.0f} % | {tr['n']} | {tr['rate'] * 100:.0f} % | {te['n']} | {te['rate'] * 100:.0f} % | {(1 / te['rate']) if te['rate'] else 0:.2f} | {te['roi'] * 100:+.0f} % |")
    ok_train = [r for r in res if r["train"]["n"] >= BAR_N and r["train"]["rate"] >= BAR_WIN]
    best = max(ok_train, key=lambda r: (r["k"], r["train"]["roi"]), default=None)
    lines.append("")
    if best:
        te = best["test"]
        passed = te["n"] >= BAR_N and te["rate"] >= BAR_WIN
        lines.append(f"**Vybráno na tréninku: {best['k']} noh (max. {best.get('pm', 1)} na zápas), min. {best['minp'] * 100:.0f} % → test {te['won']}/{te['n']} "
                     f"({te['rate'] * 100:.0f} %), ROI ~{te['roi'] * 100:+.0f} % → {'PROŠLO' if passed else 'NEPROŠLO'} laťkou.**")
    else:
        lines.append("**Žádná strategie nedala na tréninku 80 % – laťka nesplněna.**")
    if trhy_stat:
        lines += ["", "## Druhy trhů v tiketu jistot (4 nohy ≥ 85 %, 1 na zápas, trénink + test)", "",
                  "| Trh | Vybráno | Vyšlo |", "|---|---|---|"]
        for t, (n, h) in sorted(trhy_stat.items(), key=lambda x: x[1][1] / x[1][0] if x[1][0] else 0):
            lines.append(f"| {t} | {n} | {h / n * 100:.0f} % |")
    return "\n".join(lines), best


def main():
    from . import fduk
    now = datetime.now(timezone.utc)
    old = [fduk.history(now, back=b) for b in (1, 2, 3)]
    res, train, test, ts = run(fduk.history(now), [h for h in old if h])
    md, best = report(res, train, test, ts)
    os.makedirs("site", exist_ok=True)
    with open("site/backtest_tikety.md", "w", encoding="utf-8") as f:
        f.write(md)
    with open("site/backtest_tikety.json", "w", encoding="utf-8") as f:
        json.dump({"best": best, "all": res, "trhy": ts}, f, ensure_ascii=False, indent=1)
    print(md)
    # Nový model (24. 12.): učil se do 2024/25 → poctivě jen trénink 2025/26, test 2026/27.
    try:
        from .cisla import zpetne
        preds = zpetne(("2526", "2627"))
    except Exception as e:
        print(f"! nový model nejde: {e!r}")
        return
    res2, tr2, te2, ts2 = run(fduk.history(now), [old[0]] if old[0] else [], preds)
    md2, best2 = report(res2, tr2, te2, ts2)
    md2 = md2.replace("# Zpětný test tiketů – hledání 80% strategie", "# Zpětný test tiketů – NOVÝ MODEL (trénink 2025/26, test 2026/27)", 1)
    with open("site/backtest_tikety_model.md", "w", encoding="utf-8") as f:
        f.write(md2)
    with open("site/backtest_tikety_model.json", "w", encoding="utf-8") as f:
        json.dump({"best": best2, "all": res2, "trhy": ts2}, f, ensure_ascii=False, indent=1)
    print(md2)


if __name__ == "__main__":
    main()
