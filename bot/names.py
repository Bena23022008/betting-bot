"""Párování názvů týmů mezi API-Football a football-data.co.uk."""
import difflib
import re
import unicodedata

ALIASES = {
    "manchester united": "man united", "manchester city": "man city",
    "nottingham forest": "nott'm forest", "wolverhampton wanderers": "wolves", "wolverhampton": "wolves",
    "newcastle united": "newcastle", "tottenham hotspur": "tottenham", "west ham united": "west ham",
    "brighton & hove albion": "brighton", "leeds united": "leeds", "ipswich town": "ipswich",
    "paris saint germain": "paris sg", "paris saint-germain": "paris sg",
    "bayern munchen": "bayern munich", "bayern münchen": "bayern munich",
    "borussia monchengladbach": "m'gladbach", "borussia mönchengladbach": "m'gladbach",
    "borussia dortmund": "dortmund", "bayer leverkusen": "leverkusen", "eintracht frankfurt": "ein frankfurt",
    "1. fc köln": "fc koln", "fc koln": "fc koln", "1899 hoffenheim": "hoffenheim", "vfb stuttgart": "stuttgart",
    "athletic club": "ath bilbao", "atletico madrid": "ath madrid", "real betis": "betis", "celta vigo": "celta",
    "rayo vallecano": "vallecano", "real sociedad": "sociedad", "espanyol": "espanol",
    "inter": "inter", "ac milan": "milan", "as roma": "roma", "hellas verona": "verona",
    "sporting cp": "sp lisbon", "sporting lisbon": "sp lisbon", "fc porto": "porto", "sc braga": "sp braga",
    "psv eindhoven": "psv eindhoven", "az alkmaar": "az alkmaar", "fc twente": "twente",
    "union st. gilloise": "st. gilloise", "club brugge kv": "club brugge",
    "fenerbahce": "fenerbahce", "galatasaray": "galatasaray", "besiktas": "besiktas",
}
STOP = {"fc", "cf", "afc", "ac", "sc", "ssc", "as", "ss", "club", "cd", "ud", "sd", "rc", "fk", "sk", "kv", "1."}


def _norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = ALIASES.get(s, s)
    return " ".join(w for w in re.split(r"[\s\-]+", s) if w not in STOP)


def match_team(name, candidates):
    if not candidates:
        return None
    raw = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().strip()
    alias = ALIASES.get(name.lower().strip()) or ALIASES.get(raw)
    norm = {_norm(c): c for c in candidates}
    for key in (alias, _norm(name)):
        if key and key in norm:
            return norm[key]
        if key and _norm(key) in norm:
            return norm[_norm(key)]
    target = _norm(name)
    for k, c in norm.items():  # jedno slovo v druhém (např. "Lazio" vs "SS Lazio")
        if k and (k in target or target in k):
            return c
    best = difflib.get_close_matches(target, list(norm), n=1, cutoff=0.6)
    return norm[best[0]] if best else None
