"""Pozdní běh tips.yml nesmí ze dne vyhodit zápasy, které už začaly.

bot.main bere jen zápasy s výkopem v budoucnu. Když cron tips.yml přijde pozdě
(27. 12. až v 18:18), nové tips.json by mělo jen zbytek dne a živé sledování
(live_all) i web by dřívější zápasy ztratily. Tady je doplníme ze starého souboru.

Použití: python -m bot.tips_merge site/tips.json  (starý soubor z větve data)
"""
import json
import subprocess
import sys


def _key(m):
    return (m.get("home"), m.get("away"))


def merge(new, old):
    """Do new přidá zápasy ze starého tips.json téhož dne, které v new chybí."""
    if not old or old.get("day") != new.get("day"):
        return new, 0
    have = {_key(m) for m in new.get("matches") or []}
    add = [m for m in old.get("matches") or [] if _key(m) not in have]
    if add:
        new["matches"] = sorted(add + list(new.get("matches") or []), key=lambda m: str(m.get("kickoff") or ""))
    return new, len(add)


def _old(day):
    try:
        subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", "data"], check=True, capture_output=True)
        out = subprocess.run(["git", "show", f"FETCH_HEAD:data/{day}/tips.json"], check=True, capture_output=True, text=True).stdout
        return json.loads(out)
    except (subprocess.CalledProcessError, ValueError, OSError):
        return None


def main(path):
    with open(path, encoding="utf-8") as f:
        new = json.load(f)
    new, n = merge(new, _old(new.get("day")))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, indent=1)
    print(f"tips_merge: doplněno {n} dřívějších zápasů")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site/tips.json")
