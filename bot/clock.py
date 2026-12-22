"""Spolehlivé „hodiny“ pro tikety: GitHub plánované běhy (cron) někdy hodiny nechodí (19. 12. vůbec).
Tenhle skript běží v jednom jobu až ~5,8 h a sám ve správnou chvíli spouští tikety.yml (workflow_dispatch):
 - živě každé 3 min, ale jen když běží (nebo za chvíli začne) zápas z dnešních tiketů nebo s tipem,
 - sestavy každých 30 min 14:00–22:30 Praha,
 - kurzy 17:20, vyhodnocení 22:15 a 23:50 Praha,
 - 5 min před koncem spustí další hodiny (eval.yml hodiny=5.8), takže běží nonstop
   (21. 12. hodiny skončily v 16:00 a večer nikdo živá data neobnovoval; CLOCK_CHAIN=0 vypne).
Použití (v Actions): GH_TOKEN, GITHUB_REPOSITORY, CLOCK_HOURS → python -m bot.clock
"""
import json
import os
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

PRAHA = ZoneInfo("Europe/Prague")

REPO = os.environ.get("GITHUB_REPOSITORY", "Bena23022008/betting-bot")
TOKEN = os.environ.get("GH_TOKEN", "")
API = "https://api.github.com"


def _req(method, path, body=None, raw=False):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github.raw+json" if raw else "application/vnd.github+json",
                                          "User-Agent": "betting-bot-clock"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    return data


def dispatch(mode, day):
    try:
        _req("POST", f"/repos/{REPO}/actions/workflows/tikety.yml/dispatches", {"ref": "main", "inputs": {"mode": mode, "day": day}})
        print(f"{datetime.now(timezone.utc):%H:%M} → tikety.yml {mode} {day}", flush=True)
    except Exception as e:  # noqa: BLE001 – hodiny nesmí spadnout
        print(f"  ! dispatch {mode}: {e}", flush=True)


def relaunch(hours="5.8"):
    """Další hodiny; díky concurrency „hodiny“ počká ve frontě, než tahle skončí."""
    try:
        _req("POST", f"/repos/{REPO}/actions/workflows/eval.yml/dispatches", {"ref": "main", "inputs": {"hodiny": hours}})
        print("  → další hodiny spuštěny", flush=True)
        return True
    except Exception as e:  # noqa: BLE001
        print(f"  ! další hodiny: {e}", flush=True)
        return False


def tips_ran_today(now):
    """Běžel dnes (UTC) už tips.yml? Při chybě API raději ano (nespouštět dvakrát)."""
    try:
        runs = json.loads(_req("GET", f"/repos/{REPO}/actions/workflows/tips.yml/runs?per_page=5") or b"{}")
        return any(str(r.get("created_at", ""))[:10] == now.date().isoformat() for r in runs.get("workflow_runs") or [])
    except Exception as e:  # noqa: BLE001
        print(f"  ! tips runs: {e}", flush=True)
        return True


def dispatch_tips():
    try:
        _req("POST", f"/repos/{REPO}/actions/workflows/tips.yml/dispatches", {"ref": "main", "inputs": {"day": "today"}})
        print("  → tips.yml spuštěn (cron nevyběhl)", flush=True)
    except Exception as e:  # noqa: BLE001
        print(f"  ! tips.yml: {e}", flush=True)


def catch_up(prague):
    """Které dny vyhodnotit hned po startu hodin: dnešek po 22:15, včerejšek do 12:00."""
    out = []
    if (prague.hour, prague.minute) >= (22, 15):
        out.append((prague.date().isoformat(), "po 22:15"))
    if prague.hour < 12:
        out.append(((prague.date() - timedelta(days=1)).isoformat(), "včerejšek"))
    return out


def kickoffs(day):
    try:
        d = json.loads(_req("GET", f"/repos/{REPO}/contents/data/{day}/tikety.json?ref=data", raw=True))
    except Exception:  # noqa: BLE001
        return []
    out = []
    for leg in (d.get("legs") or {}).values():
        try:
            out.append(datetime.fromisoformat(str(leg.get("kickoff")).replace("Z", "+00:00")))
        except ValueError:
            pass
    return sorted(set(out))


def tip_kickoffs(day):
    """Výkopy zápasů s tipy (tips.json) – živě sledujeme i zápasy mimo tikety (uživatel 20. 12.)."""
    try:
        d = json.loads(_req("GET", f"/repos/{REPO}/contents/data/{day}/tips.json?ref=data", raw=True))
    except Exception:  # noqa: BLE001
        return []
    out = []
    for r in d.get("matches") or []:
        if not r.get("tips"):
            continue
        try:
            out.append(datetime.fromisoformat(str(r.get("kickoff")).replace("Z", "+00:00")))
        except ValueError:
            pass
    return sorted(set(out))


def main():
    hours = float(os.environ.get("CLOCK_HOURS", "5.8"))
    end = datetime.now(timezone.utc) + timedelta(hours=hours)
    ko_cache, ko_at = [], None
    chain = os.environ.get("CLOCK_CHAIN", "1") != "0"
    first = True
    while datetime.now(timezone.utc) < end:
        now = datetime.now(timezone.utc)
        if chain and end - now <= timedelta(minutes=5):
            chain = not relaunch()  # při chybě zkusit znovu za minutu
        prague = now.astimezone(PRAHA)
        day = prague.date().isoformat()
        if ko_at is None or (now - ko_at).total_seconds() > 1800:
            ko_cache, ko_at = sorted(set(kickoffs(day)) | set(tip_kickoffs(day))), now
            print(f"{now:%H:%M} výkopy dnes: {[k.strftime('%H:%M') for k in ko_cache]}", flush=True)
        hm = (prague.hour, prague.minute)
        if first:
            first = False
            # 21. 12.: hodiny začaly 0:13 a vyhodnocení 23:50 se nespustilo → po startu dohnat
            for d, why in catch_up(prague):
                print(f"  doháním vyhodnocení {d} ({why})", flush=True)
                dispatch("vyhodnoceni", d)
        if prague.minute % 30 == 0 and 14 <= prague.hour <= 22:
            dispatch("sestavy", day)
        elif hm == (17, 20):
            dispatch("kurzy", day)
        elif hm in ((22, 15), (23, 50)):
            dispatch("vyhodnoceni", day)
        elif hm == (12, 5):
            # 22. 12.: cron tips.yml (12:00) nevyběhl → bez dat dne nejsou rozbory ani buildery
            if not tips_ran_today(now):
                dispatch_tips()
        elif hm == (7, 10):
            dispatch("vyhodnoceni", (prague.date() - timedelta(days=1)).isoformat())
        elif prague.minute % 3 == 1 and any(k - timedelta(minutes=5) <= now <= k + timedelta(minutes=130) for k in ko_cache):
            dispatch("live", day)
        # počkat na další celou minutu
        time.sleep(max(1, 60 - datetime.now(timezone.utc).second))


if __name__ == "__main__":
    main()
