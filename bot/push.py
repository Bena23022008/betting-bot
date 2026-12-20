"""Push notifikace na mobil přes ntfy (zdarma, aplikace ntfy pro iPhone/Android, uživatel 20. 12.: „push notifikace na sázení“).

Téma (topic) je v GitHub secretu NTFY_TOPIC – kdo ho zná, notifikace vidí, proto není v kódu.
Když NTFY_TOPIC chybí, nic se neposílá (jen výpis do logu).

check(root, day) po každém běhu tikety.yml pošle jen novinky (stav v data/<den>/push_stav.json):
 - 🎫 dnešní tikety jsou venku (zatím nesázet, čeká se na sestavy),
 - ✅ tiket má všechny nohy ověřené po sestavách → můžeš vsadit,
 - 🔁 / ❌ změna nohy po sestavě (výměna, vyřazení),
 - 🎉 tiket vyšel / ❌ tiket nevyšel.

Použití: python -m bot.push <složka s data/> <den>
"""
import json
import os
import sys
import urllib.request

from .tickets import label, load, save, ticket_odds, ticket_result

SERVER = os.environ.get("NTFY_SERVER", "https://ntfy.sh")
PAGE = "https://bena23022008.github.io/betting-bot/tikety.html"


def send(title, text, tags="", priority=3):
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic:
        print(f"[push vypnutý – chybí NTFY_TOPIC] {title}: {text}")
        return False
    body = {"topic": topic, "title": title, "message": text, "click": PAGE, "priority": priority}
    if tags:
        body["tags"] = [tags]
    req = urllib.request.Request(SERVER, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "betting-bot/1.0"})
    try:
        urllib.request.urlopen(req, timeout=20).read()
        print(f"push: {title}")
        return True
    except Exception as e:  # noqa: BLE001 – notifikace nesmí shodit běh
        print(f"  ! push selhal: {e}")
        return False


def events(d, state):
    """Seznam (klíč, titulek, text, tag, priorita) – jen ty, co ještě nebyly poslané."""
    legs = d.get("legs") or {}
    out = []
    tks = d.get("tickets") or []
    if tks:
        names = ", ".join(f"{t.get('name')} ({len(t.get('legs') or [])} nohou)" for t in tks)
        out.append(("nove", "🎫 Dnešní tikety jsou venku", f"{names}. Vsaď až po ✅ ověřeno po sestavách.", "ticket", 3))
    for t in tks:
        tid = str(t.get("id") or t.get("name"))
        ids = [l for l in t.get("legs") or [] if l in legs]
        res = ticket_result(t, legs)
        if res == "win":
            out.append((f"vyslo:{tid}", f"🎉 Tiket {t.get('name')} VYŠEL", f"Kurz {ticket_odds(t, legs)} · {len(ids)} nohou. Žádná záruka.", "tada", 4))
        elif res == "loss":
            bad = next((label(legs[l]) for l in ids if legs[l].get("result") == "loss"), "")
            out.append((f"nevyslo:{tid}", f"❌ Tiket {t.get('name')} nevyšel", f"Shodila to noha: {bad}.", "x", 2))
        elif ids and not t.get("placed") and all(legs[l].get("overeno") or legs[l].get("result") for l in ids):
            out.append((f"overeno:{tid}", f"✅ Tiket {t.get('name')} – můžeš vsadit",
                        f"Všechny nohy ověřené po sestavách · kurz {ticket_odds(t, legs)} · {len(ids)} nohou · 100 Kč. Žádná záruka.",
                        "white_check_mark", 5))
    for lid, leg in legs.items():
        if leg.get("replaced"):
            out.append((f"vymena:{lid}", "🔁 Výměna po sestavě",
                        f"{leg['replaced'].get('player')} nehraje → {label(leg)} ({leg.get('match')})", "repeat", 4))
        elif leg.get("removed"):
            out.append((f"vyrazeno:{lid}", "🚫 Noha vyřazena po sestavě", f"{label(leg)} ({leg.get('match')}) – nehraje v základu", "no_entry", 4))
    return [e for e in out if e[0] not in state["sent"]]


def check(root, day):
    d = load(os.path.join(root, "data", day, "tikety.json"))
    if not d:
        print(f"{day}: žádné tikety.json – žádné push")
        return []
    sp = os.path.join(root, "data", day, "push_stav.json")
    state = load(sp) or {"sent": []}
    new = events(d, state)
    for key, title, text, tag, prio in new:
        send(title, text, tag, prio)
        state["sent"].append(key)
    save(sp, state)
    return new


if __name__ == "__main__":
    check(sys.argv[1], sys.argv[2])
