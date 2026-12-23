"""Týmová čísla z football-data.co.uk (rohy, žluté karty, fauly) pro ruční Bet Buildery.
BOT_TEAMS = "E0:Liverpool,I1:Napoli" (kód ligy:jméno týmu jako v CSV)."""
import os
from datetime import datetime, timezone

from . import fduk


def _rate(vals, line):
    v = [x for x in vals if x is not None]
    return f"{sum(1 for x in v if x > line)}/{len(v)}" if v else "-"


def main():
    teams = [t.strip() for t in os.environ.get("BOT_TEAMS", "").split(",") if t.strip()]
    if not teams:
        return
    for t in teams:  # ruční dotaz smí i na ligu mimo web (např. G1 Řecko); denní běh zůstává beze změny
        if ":" in t:
            code = t.split(":")[0]
            fduk.LEAGUES.setdefault(code, code)
    hist = fduk.history(datetime.now(timezone.utc))
    for t in teams:
        tid = t if ":" in t else None
        rows = [m for m in hist if tid in (m["home_id"], m["away_id"])]
        rows.sort(key=lambda m: m["date"])
        if not rows:
            print(f"{t}: nic")
            continue
        def side(m, key, own=True):
            me = tid
            op = m["away_id"] if m["home_id"] == tid else m["home_id"]
            return m["stats"][me if own else op].get(key)
        def tot(m, key):
            a, b = side(m, key), side(m, key, False)
            return None if a is None or b is None else a + b
        n = len(rows)
        avg = lambda xs: sum(x for x in xs if x is not None) / max(1, len([x for x in xs if x is not None]))
        c_for = [side(m, "corners") for m in rows]; c_ag = [side(m, "corners", False) for m in rows]
        c_tot = [tot(m, "corners") for m in rows]
        y_for = [side(m, "yellow") for m in rows]; y_tot = [tot(m, "yellow") for m in rows]
        f_for = [side(m, "fouls") for m in rows]; f_tot = [tot(m, "fouls") for m in rows]
        s_for = [side(m, "sot") for m in rows]; s_ag = [side(m, "sot", False) for m in rows]
        last = lambda xs: "-".join(str(int(x)) for x in xs[-5:] if x is not None)
        print(f"== {t}: {n} zápasů")
        print(f"  rohy: vlastní {avg(c_for):.1f}, soupeř {avg(c_ag):.1f}, celkem {avg(c_tot):.1f} | celkem >7.5 {_rate(c_tot,7.5)} >8.5 {_rate(c_tot,8.5)} >9.5 {_rate(c_tot,9.5)} >10.5 {_rate(c_tot,10.5)} | vlastní >3.5 {_rate(c_for,3.5)} >4.5 {_rate(c_for,4.5)} >5.5 {_rate(c_for,5.5)} | posl.5 celkem {last(c_tot)}")
        print(f"  žluté: vlastní {avg(y_for):.1f}, celkem {avg(y_tot):.1f} | celkem >2.5 {_rate(y_tot,2.5)} >3.5 {_rate(y_tot,3.5)} >4.5 {_rate(y_tot,4.5)} | vlastní >0.5 {_rate(y_for,0.5)} >1.5 {_rate(y_for,1.5)} | posl.5 celkem {last(y_tot)}")
        print(f"  fauly: vlastní {avg(f_for):.1f}, celkem {avg(f_tot):.1f} | celkem >20.5 {_rate(f_tot,20.5)} >22.5 {_rate(f_tot,22.5)} >24.5 {_rate(f_tot,24.5)} | posl.5 celkem {last(f_tot)}")
        for lab, sub in (("doma", [m for m in rows if m["home_id"] == tid]), ("venku", [m for m in rows if m["away_id"] == tid])):
            cf = [side(m, "corners") for m in sub]; ca = [side(m, "corners", False) for m in sub]; ct = [tot(m, "corners") for m in sub]
            yt = [tot(m, "yellow") for m in sub]
            print(f"  {lab} ({len(sub)}): rohy vlastní {avg(cf):.1f} >2.5 {_rate(cf,2.5)} >3.5 {_rate(cf,3.5)} >4.5 {_rate(cf,4.5)} | soupeř {avg(ca):.1f} | celkem {avg(ct):.1f} >8.5 {_rate(ct,8.5)} | žluté celkem >1.5 {_rate(yt,1.5)} >2.5 {_rate(yt,2.5)}")
            print(f"    vlastní rohy po zápasech: {'-'.join(str(int(x)) for x in cf if x is not None)} | celkem: {'-'.join(str(int(x)) for x in ct if x is not None)}")
        print(f"  střely na bránu: vlastní {avg(s_for):.1f}, soupeř {avg(s_ag):.1f} | vlastní >3.5 {_rate(s_for,3.5)} >4.5 {_rate(s_for,4.5)} >5.5 {_rate(s_for,5.5)}")
        # uživatel 21. 12.: procenta ke každé sázce → vypiš každý zápas, ať jde spočítat jakákoli hranice
        st = lambda m, k: "-" if m["stats"][m["home_id"]].get(k) is None else f"{int(m['stats'][m['home_id']][k])}:{int(m['stats'][m['away_id']][k])}"
        for m in rows[-25:]:
            print(f"    {m['date'][:10]} {m['home']} {int(m['home_score'])}:{int(m['away_score'])} {m['away']}"
                  f" | SnB {st(m, 'sot')} | rohy {st(m, 'corners')} | žluté {st(m, 'yellow')} | fauly {st(m, 'fouls')}")


if __name__ == "__main__":
    main()
