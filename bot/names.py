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


# zkratky z football-data.co.uk -> plné oficiální názvy (pro zobrazení)
FULL = {
    # Premier League
    "Man United": "Manchester United", "Man City": "Manchester City", "Nott'm Forest": "Nottingham Forest",
    "Wolves": "Wolverhampton Wanderers", "Newcastle": "Newcastle United", "Tottenham": "Tottenham Hotspur",
    "West Ham": "West Ham United", "Brighton": "Brighton & Hove Albion", "Leeds": "Leeds United",
    "Ipswich": "Ipswich Town", "Leicester": "Leicester City", "Bournemouth": "AFC Bournemouth",
    "Sheffield United": "Sheffield United", "Luton": "Luton Town", "Burnley": "Burnley", "Sunderland": "Sunderland",
    # Bundesliga
    "Bayern Munich": "Bayern München", "Dortmund": "Borussia Dortmund", "Leverkusen": "Bayer Leverkusen",
    "M'gladbach": "Borussia Mönchengladbach", "Ein Frankfurt": "Eintracht Frankfurt", "FC Koln": "1. FC Köln",
    "Hoffenheim": "TSG Hoffenheim", "Stuttgart": "VfB Stuttgart", "Wolfsburg": "VfL Wolfsburg",
    "Freiburg": "SC Freiburg", "Mainz": "1. FSV Mainz 05", "Augsburg": "FC Augsburg", "Union Berlin": "1. FC Union Berlin",
    "Werder Bremen": "Werder Bremen", "Heidenheim": "1. FC Heidenheim", "Bochum": "VfL Bochum",
    "St Pauli": "FC St. Pauli", "Hamburg": "Hamburger SV", "Holstein Kiel": "Holstein Kiel", "Schalke 04": "FC Schalke 04",
    "RB Leipzig": "RB Leipzig", "Darmstadt": "SV Darmstadt 98", "Hertha": "Hertha BSC",
    # La Liga
    "Ath Bilbao": "Athletic Club", "Ath Madrid": "Atlético Madrid", "Betis": "Real Betis", "Celta": "Celta Vigo",
    "Vallecano": "Rayo Vallecano", "Sociedad": "Real Sociedad", "Espanol": "Espanyol", "Alaves": "Deportivo Alavés",
    "Cadiz": "Cádiz", "Almeria": "Almería", "Leganes": "Leganés", "Valladolid": "Real Valladolid", "Oviedo": "Real Oviedo",
    "Las Palmas": "UD Las Palmas", "Mallorca": "RCD Mallorca", "Girona": "Girona FC", "Elche": "Elche CF",
    "Sevilla": "Sevilla FC", "Villarreal": "Villarreal CF", "Valencia": "Valencia CF", "Getafe": "Getafe CF",
    "Osasuna": "CA Osasuna", "Levante": "Levante UD",
    # Serie A
    "Milan": "AC Milan", "Inter": "Inter Milan", "Roma": "AS Roma", "Verona": "Hellas Verona", "Napoli": "SSC Napoli",
    "Lazio": "SS Lazio", "Atalanta": "Atalanta BC", "Fiorentina": "ACF Fiorentina", "Torino": "Torino FC",
    "Bologna": "Bologna FC", "Genoa": "Genoa CFC", "Udinese": "Udinese Calcio", "Parma": "Parma Calcio",
    "Cagliari": "Cagliari Calcio", "Lecce": "US Lecce", "Como": "Como 1907", "Sassuolo": "US Sassuolo",
    "Cremonese": "US Cremonese", "Pisa": "Pisa SC", "Monza": "AC Monza", "Empoli": "Empoli FC", "Venezia": "Venezia FC",
    "Frosinone": "Frosinone Calcio", "Juventus": "Juventus",
    # Ligue 1
    "Paris SG": "Paris Saint-Germain", "Marseille": "Olympique de Marseille", "Lyon": "Olympique Lyonnais",
    "St Etienne": "AS Saint-Étienne", "Monaco": "AS Monaco", "Lille": "LOSC Lille", "Rennes": "Stade Rennais",
    "Nice": "OGC Nice", "Lens": "RC Lens", "Nantes": "FC Nantes", "Strasbourg": "RC Strasbourg",
    "Brest": "Stade Brestois", "Reims": "Stade de Reims", "Toulouse": "Toulouse FC", "Auxerre": "AJ Auxerre",
    "Angers": "Angers SCO", "Le Havre": "Le Havre AC", "Lorient": "FC Lorient", "Metz": "FC Metz", "Paris FC": "Paris FC",
    # Eredivisie, Portugal, Belgie, Turecko
    "PSV Eindhoven": "PSV", "Ajax": "AFC Ajax", "Feyenoord": "Feyenoord", "AZ Alkmaar": "AZ", "Twente": "FC Twente",
    "Utrecht": "FC Utrecht", "Groningen": "FC Groningen", "For Sittard": "Fortuna Sittard", "Nijmegen": "NEC Nijmegen",
    "Sp Lisbon": "Sporting CP", "Porto": "FC Porto", "Benfica": "SL Benfica", "Sp Braga": "SC Braga",
    "Guimaraes": "Vitória de Guimarães", "Club Brugge": "Club Brugge", "St. Gilloise": "Union Saint-Gilloise",
    "Anderlecht": "RSC Anderlecht", "Genk": "KRC Genk", "Gent": "KAA Gent", "Antwerp": "Royal Antwerp",
    "Standard": "Standard Liège", "Oud-Heverlee Leuven": "OH Leuven", "Galatasaray": "Galatasaray",
    "Fenerbahce": "Fenerbahçe", "Besiktas": "Beşiktaş", "Trabzonspor": "Trabzonspor", "Buyuksehyr": "İstanbul Başakşehir",
}


def full_name(name):
    return FULL.get(name, name)
