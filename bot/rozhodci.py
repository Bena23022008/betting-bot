"""Letošní rozhodčí z football-data.org (zdarma, klíč FOOTBALL_DATA_KEY): 7 lig, 1 dotaz na ligu.

Stáhne celou aktuální sezónu a uloží site/rozhodci.json: {div: [[den, id domácích, id hostů, góly d., góly h., rozhodčí]]}.
Soubor denně ukládá .github/workflows/rozhodci.yml do větve data, čte ho bot/cisla.py. Kluby se párují podle dne a skóre.
Použití: python -m bot.rozhodci
"""
import json
import os
import time
import urllib.request

API = "https://api.football-data.org/v4/competitions/{}/matches"
COMPS = {"E0": "PL", "I1": "SA", "SP1": "PD", "D1": "BL1", "F1": "FL1", "N1": "DED", "P1": "PPL"}


def hlavni(refs):
    """Jméno hlavního rozhodčího ze seznamu (bez asistentů a videa)."""
    for r in refs or []:
        if r.get("type") in (None, "REFEREE") and r.get("name"):
            return r["name"]
    return ""


def stahni(key):
    out = {}
    for i, (div, code) in enumerate(COMPS.items()):
        if i:
            time.sleep(7)  # limit 10 dotazů za minutu
        req = urllib.request.Request(API.format(code), headers={"X-Auth-Token": key})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                ms = json.loads(r.read().decode("utf-8")).get("matches") or []
        except Exception as e:
            print(f"  ! {div}: {e}")
            continue
        rows = []
        for m in ms:
            ft = (m.get("score") or {}).get("fullTime") or {}
            rows.append([(m.get("utcDate") or "")[:10], m["homeTeam"].get("id"), m["awayTeam"].get("id"),
                         ft.get("home"), ft.get("away"), hlavni(m.get("referees"))])
        out[div] = rows
        played = [r for r in rows if r[3] is not None]
        nxt = sorted(r for r in rows if r[3] is None)[:10]
        print(f"  {div}: odehráno {len(played)}, z toho s rozhodčím {sum(1 for r in played if r[5])}; "
              f"nejbližších {len(nxt)} s rozhodčím {sum(1 for r in nxt if r[5])}, např. {[r[5] for r in played[-3:]]}")
    return out


def main():
    data = stahni(os.environ["FOOTBALL_DATA_KEY"].strip())
    if not data:
        raise SystemExit("žádná data")
    os.makedirs("site", exist_ok=True)
    with open("site/rozhodci.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
