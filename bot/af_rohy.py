"""Rohy automaticky z API-Football, aby je uživatel nemusel dopisovat ručně.

PitchAPI rohy nemá. API-Football (free, klíč API_FOOTBALL_KEY) má u odehraného zápasu statistiku
„Corner Kicks“ pro oba týmy. Pro každý den s tikety, kde je noha na rohy bez výsledku a bez ručního
doplnění, stáhne zápasy dne (1 dotaz) a detail každého potřebného odehraného zápasu (1 dotaz na zápas)
a zapíše do data/<den>/doplneni.json → {"rohy": {"Zápas": [domácí, hosté]}, "rohy_zdroj": {...}}.
Ruční čísla od uživatele mají přednost a nikdy se nepřepisují.

Použití: python -m bot.af_rohy <složka s data/> <den> [<den> …]
"""
import os
import sys

from . import apifootball as AF
from .names import match_team
from .tickets import load, save

MAX_REQ = int(os.environ.get("AF_ROHY_MAX_REQ", "15"))


def needed(data, extra):
    """Zápasy (název → noha), kde chybí rohy."""
    have = extra.get("rohy") or {}
    out = {}
    for leg in (data.get("legs") or {}).values():
        if "corners" in (leg.get("market") or "") and leg.get("result") is None and leg.get("match") not in have:
            out.setdefault(leg["match"], leg)
    return out


def find_fixture(fixtures, leg):
    for fx in fixtures:
        h, a = fx["teams"]["home"]["name"], fx["teams"]["away"]["name"]
        if match_team(leg.get("home") or "", [h]) and match_team(leg.get("away") or "", [a]):
            return fx
    return None


def corners(fx):
    """[domácí, hosté] z detailu zápasu, nebo None."""
    home_id = fx["teams"]["home"]["id"]
    vals = {}
    for block in fx.get("statistics") or []:
        st = {s.get("type"): s.get("value") for s in block.get("statistics") or []}
        if st.get("Corner Kicks") is None and st:
            st["Corner Kicks"] = 0
        if "Corner Kicks" in st:
            vals[block["team"]["id"]] = int(st["Corner Kicks"] or 0)
    if len(vals) != 2:
        return None
    away = next(k for k in vals if k != home_id)
    return [vals.get(home_id, 0), vals[away]]


def run(root, day, client):
    path = os.path.join(root, "data", day, "tikety.json")
    data = load(path)
    if not data:
        return 0
    xpath = os.path.join(root, "data", day, "doplneni.json")
    extra = load(xpath) or {}
    need = needed(data, extra)
    if not need:
        print(f"{day}: rohy nepotřeba")
        return 0
    fixtures = client.get("fixtures", date=day, timezone="Europe/Prague")
    got = 0
    for match, leg in need.items():
        fx = find_fixture(fixtures, leg)
        if not fx:
            print(f"  {match}: zápas v API-Football nenalezen")
            continue
        if (fx["fixture"].get("status") or {}).get("short") not in AF.FINISHED:
            print(f"  {match}: ještě neskončil ({(fx['fixture'].get('status') or {}).get('short')})")
            continue
        if not client.budget.can():
            print("  ! došel limit dotazů")
            break
        det = client.get("fixtures", id=fx["fixture"]["id"])
        c = corners(det[0]) if det else None
        if c is None:
            print(f"  {match}: statistika rohů chybí")
            continue
        extra.setdefault("rohy", {})[match] = c
        extra.setdefault("rohy_zdroj", {})[match] = "API-Football"
        got += 1
        print(f"  {match}: rohy {c[0]}:{c[1]}")
    if got:
        save(xpath, extra)
    return got


def main(root, days):
    key = os.environ.get("API_FOOTBALL_KEY")
    if not key:
        print("chybí API_FOOTBALL_KEY – rohy se doplní ručně")
        return
    client = AF.Client(key, AF.Budget(MAX_REQ))
    for d in days:
        try:
            run(root, d, client)
        except Exception as e:  # rohy jsou doplněk – vyhodnocení nesmí spadnout
            print(f"{d}: rohy se nepodařilo stáhnout ({e})")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
