"""Letošní sestavy a hráči z PitchAPI pro bot/model.py (síla základní jedenáctky). Bez kurzů.

Ukládá site/sestavy.json (workflow sestavy.yml ho dá do větve data jako data/sestavy/sestavy.json):
  {"cas", "hraci": {pid: jméno},
   "zapasy": [[den, id domácích, id hostů, [řádky domácích], [řádky hostů]]]   řádek = [pid, minuty, góly, asistence, žluté, základ 1/0]
   "tymy": {id: jméno},
   "dalsi": [[výkop UTC, id domácích, id hostů, [pid domácích], [pid hostů], potvrzená 1/0]]}
Odehrané zápasy bere z cache, kterou plní backtest.yml; chybějící dotáhne pitch.sync.
Použití: python -m bot.sestavy        všechno (ráno)
         python -m bot.sestavy brzy   jen když do 80 minut začíná zápas, který ještě nemá potvrzenou sestavu: stáhne ji a přepočítá
                                      čísla → site/cisla-<den>.json (všechny zápasy dne spočítané s oficiální sestavou, jak postupně vycházely)
         python -m bot.sestavy hlidej 5.5   workflow: jednou denně všechno, pak až 5,5 h čeká na výkopy a každé 3 minuty se ptá na sestavy.
                                      Plánované běhy GitHubu chodí nespolehlivě (25. 12. jen 3 místo 45), proto jeden dlouhý běh.
                                      Když po něm ještě dnes něco začíná, zapíše site/pokracovat a workflow spustí další.
"""
import glob
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from . import hraci as modul
from . import pitch


def radky(m, tid):
    out = []
    for pid, p in (m.get("players") or {}).items():
        if str(p.get("tid")) == tid:
            st = p.get("st") or {}
            out.append([pid, int(st.get("minutes_played") or 0), int(st.get("goals") or 0), int(st.get("assists") or 0),
                        int(p.get("yc") or 0), 0 if p.get("sub") else 1])
    return out


def odehrane(cache=None):
    zapasy, hraci, tymy = [], {}, {}
    for path in sorted(glob.glob(os.path.join(cache or pitch.CACHE_DIR, "pitchv5_m_*.json"))):
        try:
            with open(path, encoding="utf-8") as f:
                m = json.load(f)
        except (OSError, ValueError):
            continue
        tids = [str(t) for t in m.get("teams") or {}]
        if len(tids) != 2 or not m.get("date"):
            continue
        tymy.update({t: n for t, n in m["teams"].items() if n})
        hraci.update({pid: p.get("name") or "" for pid, p in (m.get("players") or {}).items()})
        zapasy.append([m["date"], tids[0], tids[1], radky(m, tids[0]), radky(m, tids[1])])
    zapasy.sort(key=lambda z: z[0])
    return zapasy, hraci, tymy


def nadchazejici(key, hraci, tymy, days=2):
    # 28. 12. chyba 502 vrátila prázdný seznam, hlídání skončilo hodinu před výkopem Porta
    for pokus in range(3):
        try:
            zapasy = pitch.upcoming(key, days, strict=True)
            break
        except (RuntimeError, OSError) as e:
            print(f"  ! PitchAPI: {e}", flush=True)
            if pokus == 2:
                raise
            time.sleep(30)
    out = []
    for u in zapasy:
        h, a = u["home_id"], u["away_id"]
        tymy.update({h: u["home"] or "", a: u["away"] or ""})
        for side, tid in (("home", h), ("away", a)):
            hraci.update({p: n for p, n in zip(u["lineup"].get(tid) or [], u.get("lineup_names_" + side) or []) if n})
        out.append([u["time_utc"], h, a, u["lineup"].get(h) or [], u["lineup"].get(a) or [], int(u["confirmed"])])
    return out


def brzy_zacina(dalsi, now):
    """Zápasy bez potvrzené sestavy s výkopem do 80 minut (nebo právě začaly)."""
    t = [datetime.fromisoformat(z[0].replace("Z", "+00:00")) for z in dalsi if not z[5]]
    return sum(now - timedelta(minutes=10) <= x <= now + timedelta(minutes=80) for x in t)


def dalsi_kontrola(dalsi, now):
    """Za kolik sekund se znovu ptát: 180, když se čeká na sestavu, jinak do 80 minut před dalším výkopem. None = do 24 hodin nic."""
    if brzy_zacina(dalsi, now):
        return 180
    t = [datetime.fromisoformat(z[0].replace("Z", "+00:00")) - timedelta(minutes=80) for z in dalsi if not z[5]]
    t = [x for x in t if x > now and x < now + timedelta(hours=24)]
    return max(1, int((min(t) - now).total_seconds())) if t else None


def slouc(stare, nove):
    """Záznamy dne: nový zápas přidá, už zapsaný nechá, aby čísla zůstala taková, jaká byla před výkopem."""
    k = lambda z: (z["div"], z["domaci"], z["hoste"])
    mam = {k(z) for z in stare}
    return stare + [z for z in nove if k(z) not in mam]


def uloz(name, data):
    os.makedirs("site", exist_ok=True)
    with open(f"site/{name}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))


def zapsane(den):
    """Čísla dne, která už máme: z tohoto běhu (web má pět minut starou kopii), jinak z větve data."""
    path = f"site/cisla-{den}.json"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    try:
        with urllib.request.urlopen(modul.URL.replace("sestavy.json", f"cisla-{den}.json"), timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        return []


def brzy(key, data=None):
    """Vrací (data, True když přibyla potvrzená sestava)."""
    data, now = data or modul.z_vetve(), datetime.now(timezone.utc)
    n = brzy_zacina(data["dalsi"], now)
    if not n:
        print("do 80 minut nezačíná nic, co by čekalo na sestavu")
        return data, False
    pred = {tuple(z[:3]) for z in data["dalsi"] if z[5]}
    data["dalsi"] = nadchazejici(key, data["hraci"], data["tymy"])
    data["cas"] = now.isoformat(timespec="minutes")
    uloz("sestavy.json", data)
    ok = {tuple(z[:3]) for z in data["dalsi"] if z[5]}
    print(f"{now:%H:%M} UTC čekalo {n} zápasů, potvrzených sestav teď {len(ok)}", flush=True)
    if not ok - pred:
        return data, False
    from . import cisla
    cisla.main([])
    with open("site/cisla.json", encoding="utf-8") as f:
        nove = [z for z in json.load(f) if z["sestavy"].startswith("oficiální")]
    for den in {z["den"] for z in nove}:
        uloz(f"cisla-{den}.json", slouc(zapsane(den), [z for z in nove if z["den"] == den]))
    return data, True


def do_vetve():
    files = ["site/sestavy.json"] + sorted(glob.glob("site/cisla-*.json"))
    subprocess.run(["scripts/save_data.sh", "sestavy", *files], check=True)
    subprocess.run(["git", "worktree", "remove", "--force", "/tmp/datawt"], check=False)


def hlidej(key, hodin):
    konec = datetime.now(timezone.utc) + timedelta(hours=hodin)
    data = modul.z_vetve()
    if data.get("vse") != datetime.now(timezone.utc).date().isoformat():
        data = vsechno(key)
        do_vetve()
    while True:
        now = datetime.now(timezone.utc)
        cekat = dalsi_kontrola(data["dalsi"], now)
        if cekat is None:
            print("do 24 hodin se na žádnou sestavu nečeká")
            return
        if now + timedelta(seconds=cekat) > konec:
            time.sleep(max(0, (konec - now).total_seconds()))  # další běh až po vypršení, jinak by se spouštěly dokola
            os.makedirs("site", exist_ok=True)
            with open("site/pokracovat", "w", encoding="utf-8") as f:
                f.write("1")
            return
        if cekat > 180:
            print(f"{now:%H:%M} UTC další kontrola za {cekat // 60} min", flush=True)
            time.sleep(cekat)
        try:
            data, nove = brzy(key, data)
            if nove:
                do_vetve()
        except Exception as e:  # výpadek zdroje nesmí ukončit hlídání, za 3 minuty se zkusí znovu
            print(f"  ! {e!r}", flush=True)
            for z in data["dalsi"]:
                z[5] = 0  # ať se potvrzené sestavy přepočítají znovu; zapsaná čísla slouc() nezmění
        time.sleep(180)


def vsechno(key):
    pitch.sync(key)
    zapasy, hraci, tymy = odehrane()
    dalsi = nadchazejici(key, hraci, tymy)
    data = {"cas": datetime.now(timezone.utc).isoformat(timespec="minutes"), "vse": datetime.now(timezone.utc).date().isoformat(),
            "hraci": hraci, "tymy": tymy, "zapasy": zapasy, "dalsi": dalsi}
    uloz("sestavy.json", data)
    print(f"sestavy: {len(zapasy)} odehraných, {len(hraci)} hráčů, {len(dalsi)} nadcházejících ({sum(z[5] for z in dalsi)} potvrzených)")
    return data


def main(args=()):
    key = os.environ.get("PITCHAPI_KEY", "")
    if not key:
        raise SystemExit("Chybí PITCHAPI_KEY")
    if "brzy" in args:
        brzy(key)
    elif "hlidej" in args:
        hlidej(key, float(args[1]))
    else:
        vsechno(key)


if __name__ == "__main__":
    main(sys.argv[1:])
