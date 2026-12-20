"""CLV (closing line value): za jaký kurz jsme nohu brali vs. pozdější kurz Betana.

Kurz nohy v tikety.json je „odds“ (vzatý kurz), pozdější kurzy ukládá hlídání kurzů (bot/oddswatch.py)
do „odds_history“. Poslední záznam ber jako kurz těsně před výkopem.
CLV = vzatý / pozdější − 1. Kladné = brali jsme lepší kurz, než trh dal později → dlouhodobě
nejlepší znamení, že naše nohy mají hodnotu (video Unabated, uživatel 20. 12.).
"""


def leg_clv(leg):
    """CLV jedné nohy, nebo None (chybí kurz nebo pozdější kurz)."""
    hist = leg.get("odds_history") or []
    try:
        took = float(leg.get("odds"))
        close = float(hist[-1]["odds"]) if hist else None
    except (TypeError, ValueError, KeyError):
        return None
    if not close or took <= 1 or close <= 1 or leg.get("removed"):
        return None
    return took / close - 1


def summary(days):
    """Souhrn přes dny: počet noh se srovnáním, průměrné CLV a podíl noh s kladným CLV."""
    vals = [c for d in days for leg in (d.get("legs") or {}).values() if (c := leg_clv(leg)) is not None]
    if not vals:
        return {"n": 0, "mean": None, "pos": None}
    return {"n": len(vals), "mean": round(sum(vals) / len(vals), 4), "pos": round(sum(v > 0 for v in vals) / len(vals), 3)}


def text(s):
    if not s["n"]:
        return "zatím bez dat"
    return f"{100 * s['mean']:+.1f} % ({s['n']} noh, lepší kurz u {100 * s['pos']:.0f} %)".replace(".", ",")
