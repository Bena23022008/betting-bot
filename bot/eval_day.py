"""Výpis skutečných statistik odehraných zápasů daného dne z cache PitchAPI (pro vyhodnocení tipů).
Použití: BOT_EVAL_DAY=2026-12-14 python -m bot.eval_day"""
import glob, json, os

from .pitch import CACHE_DIR, _fouls


def main():
    day = os.environ.get("BOT_EVAL_DAY", "")
    for path in sorted(glob.glob(os.path.join(CACHE_DIR, "pitchv5_m_*.json"))):
        try:
            m = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not str(m.get("date") or "").startswith(day):
            continue
        teams = m.get("teams") or {}
        ts = m.get("team_shots") or {}
        goals = {tid: 0 for tid in teams}
        for p in (m.get("players") or {}).values():
            goals[p.get("tid")] = goals.get(p.get("tid"), 0) + int((p.get("st") or {}).get("goals") or 0)
        print("==", " – ".join(f"{n} {goals.get(t, 0)}" for t, n in teams.items()), m.get("date"))
        print("   střely (celkem/na bránu):", {teams.get(t, t): v for t, v in ts.items()})
        for tid, name in teams.items():
            rows = [p for p in (m.get("players") or {}).values() if p.get("tid") == tid]
            rows.sort(key=lambda p: -(p.get("shots") or 0))
            print("  ", name + ":", "; ".join(
                f"{p['name']} {p.get('shots',0)}/{p.get('sot',0)} f{_fouls(p.get('st') or {}) or 0}"
                + (f" ŽK" if p.get("yc") else "") + (" (stř.)" if p.get("sub") else "")
                + f" {(p.get('st') or {}).get('minutes_played') or 0}'" for p in rows))


if __name__ == "__main__":
    main()
