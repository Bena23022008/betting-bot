"""Krok 3: spojí statistiky (tips.json z kroku 1) s rozborem AI (ai.json z kroku 2), všechno zkontroluje
a připraví finální site/tips.json + index.html pro Discord a web.

AI smí: napsat rozbor (zprávy, absence, forma, motivace) a u každého safe/value tipu říct "nechat" nebo
"vyřadit" s důvodem. AI nesmí přidávat nové tipy ani měnit čísla: ta jsou vždy ze statistik a kurzů.

Použití: python -m bot.final <tips.json> [ai.json]
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

from .main import _builder, picks, tips_from_reasons, top_and_builders, write

MAX_SUMMARY = 700
MAX_ITEM = 260
MAX_ITEMS = 6


def _clean(text, limit):
    text = re.sub(r"@(everyone|here)", "(at)\\1", str(text or ""))   # Discord: žádné hromadné pingy
    text = re.sub(r"<@[!&]?\d+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[: limit - 1] + "…" if len(text) > limit else text


def _contradicts(a, b):
    """Nad X a Pod Y ve stejném trhu, které nemůžou vyjít zároveň (Pod Y <= Nad X)."""
    ma = re.match(r"(Nad|Pod) (\d+,\d) (.+)", a["tip"])
    mb = re.match(r"(Nad|Pod) (\d+,\d) (.+)", b["tip"])
    if not ma or not mb or ma.group(3) != mb.group(3) or ma.group(1) == mb.group(1):
        return False
    over, under = (ma, mb) if ma.group(1) == "Nad" else (mb, ma)
    return float(under.group(2).replace(",", ".")) <= float(over.group(2).replace(",", "."))


MIN_LEAD_MIN = int(os.environ.get("MIN_LEAD_MIN", "20"))   # zápasy, které začínají dřív, se neposílají


def _drop_started_and_dupes(payload, report, now=None):
    """Vyřadí zápasy, které už začaly (nebo začnou do MIN_LEAD_MIN minut), a duplicity
    (stejný výkop a stejný domácí nebo hostující tým pod jiným názvem)."""
    now = now or datetime.now(timezone.utc)
    limit = now + timedelta(minutes=MIN_LEAD_MIN)
    keep, seen = [], set()
    for r in payload["matches"]:
        ko = r.get("kickoff")
        try:
            t = datetime.fromisoformat(ko) if ko else None
        except ValueError:
            t = None
        if t and t.tzinfo and t <= limit:
            report.append(f"{r['match']}: výkop {t.strftime('%H:%M')} už proběhl nebo je moc blízko, neposílám.")
            continue
        keys = {(ko, "h", r.get("home")), (ko, "a", r.get("away"))}
        if ko and keys & seen:
            report.append(f"{r['match']}: duplicita jiného zápasu ve stejný čas, vynechávám.")
            continue
        seen |= keys
        keep.append(r)
    payload["matches"] = keep


def merge(payload, ai):
    report = []
    _drop_started_and_dupes(payload, report)
    matches = {r["match"]: r for r in payload["matches"]}
    ai_matches = {}
    if ai is None:
        report.append("AI rozbor chybí: posílám jen statistiky.")
    elif ai.get("day") != payload.get("day"):
        report.append(f"AI rozbor je pro jiný den ({ai.get('day')} místo {payload.get('day')}): ignoruji ho.")
    else:
        ai_matches = ai.get("matches") or {}
        for key in ai_matches:
            if key not in matches:
                report.append(f"AI poslala neznámý zápas „{_clean(key, 80)}“: ignoruji.")

    dropped_total = analysed = 0
    for key, r in matches.items():
        a = ai_matches.get(key)
        reasons = r.get("reasons") or []
        if not a:
            if reasons:
                r["ai"] = {"missing": True}
            continue
        analysed += 1
        info = {
            "summary": _clean(a.get("summary"), MAX_SUMMARY),
            "form": _clean(a.get("form"), MAX_SUMMARY),
            "news": [_clean(x, MAX_ITEM) for x in (a.get("news") or [])[:MAX_ITEMS] if str(x).strip()],
            "sources": [str(u)[:200] for u in (a.get("sources") or [])[:5] if str(u).startswith("http")],
            "dropped": [],
        }
        known = {(x["kind"], x["tip"]): x for x in reasons}
        for v in a.get("verdicts") or []:
            k = (v.get("kind"), v.get("tip"))
            x = known.get(k)
            if not x:
                report.append(f"{key}: AI hodnotí tip, který neexistuje („{_clean(v.get('tip'), 60)}“): ignoruji.")
                continue
            why = _clean(v.get("reason"), MAX_ITEM)
            if v.get("keep") is False:
                if not why:
                    report.append(f"{key}: AI chce vyřadit „{x['tip']}“ bez důvodu: nechávám ho.")
                    continue
                x["ai_dropped"] = why
                info["dropped"].append({"kind": x["kind"], "block": x["block"], "tip": x["tip"], "reason": why})
                dropped_total += 1
            elif why:
                x["ai_ok"] = why
        # tipy, které AI vyřadila, pryč z tabulky i z tipů
        r["reasons"] = [x for x in reasons if not x.get("ai_dropped")]
        for row in r.get("table") or []:
            if row[3] in ("safe", "value"):
                hit = next((d for d in info["dropped"] if d["kind"] == row[3] and row[1].startswith(d["tip"])), None)
                if hit:
                    row[1] = "– vyřazeno AI (důvod v rozboru)"
        for x in r["reasons"]:
            if x.get("ai_ok"):
                x["why"] += f" AI: {x['ai_ok']}"
        r["ai"] = info

    # kontrola rozporů mezi tipy ve stejném zápase
    for r in matches.values():
        keep = []
        for x in r.get("reasons") or []:
            clash = next((y for y in keep if _contradicts(x, y)), None)
            if clash:
                report.append(f"{r['match']}: „{x['tip']}“ odporuje „{clash['tip']}“: vyřazuji {x['kind']} tip.")
                for row in r.get("table") or []:
                    if row[3] == x["kind"] and row[1].startswith(x["tip"]):
                        row[1] = "– vyřazeno kontrolou (rozpor)"
                continue
            keep.append(x)
        r["reasons"] = keep
        r["tips"] = tips_from_reasons(keep)
        r["builder"] = _builder(r["tips"])
        r["analysis"] = [l for l in r.get("analysis", []) if not l.startswith("👉")]
        if r["tips"]:
            r["analysis"].append("👉 Safe tipy: " + ", ".join(f"{t['tip']} {t['stars']}" for t in r["tips"]) + ".")

    payload["top"], payload["builders"] = top_and_builders(payload["matches"])
    payload["picks"] = picks(payload["matches"])
    payload["ai_report"] = {"analysed": analysed, "dropped": dropped_total, "notes": report}
    return payload


def main():
    tips_path = sys.argv[1] if len(sys.argv) > 1 else "site/tips.json"
    ai_path = sys.argv[2] if len(sys.argv) > 2 else None
    with open(tips_path, encoding="utf-8") as f:
        payload = json.load(f)
    ai = None
    if ai_path and os.path.exists(ai_path):
        try:
            with open(ai_path, encoding="utf-8") as f:
                ai = json.load(f)
        except Exception as e:
            print(f"! ai.json nejde přečíst: {e}")
    payload = merge(payload, ai)
    write(payload)
    rep = payload["ai_report"]
    print(f"Kontrola: AI rozebrala {rep['analysed']} zápasů, vyřadila {rep['dropped']} tipů, top tipů {len(payload['top'])}.")
    for n in rep["notes"]:
        print("  - " + n)


if __name__ == "__main__":
    main()
