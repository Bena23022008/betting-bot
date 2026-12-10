"""Nastavení asistenta. Všechny prahy jsou tady, aby šly snadno měnit."""

# Soutěže: ESPN kód -> český název.
# Top 10 lig podle koeficientu UEFA (pořadí je odhad, uprav podle aktuálního žebříčku)
# + evropské a světové soutěže. Soutěž, kterou ESPN nezná, se jen přeskočí.
COMPETITIONS = {
    "eng.1": "Premier League",
    "ita.1": "Serie A",
    "esp.1": "La Liga",
    "ger.1": "Bundesliga",
    "fra.1": "Ligue 1",
    "ned.1": "Eredivisie",
    "por.1": "Liga Portugal",
    "bel.1": "Jupiler Pro League",
    "tur.1": "Süper Lig",
    "cze.1": "Chance Liga",
    "uefa.champions": "Liga mistrů",
    "uefa.europa": "Evropská liga",
    "uefa.europa.conf": "Konferenční liga",
    "uefa.nations": "Liga národů",
    "uefa.euro": "Mistrovství Evropy",
    "uefa.euroq": "Kvalifikace ME",
    "fifa.world": "Mistrovství světa",
    "fifa.worldq.uefa": "Kvalifikace MS (UEFA)",
    "fifa.cwc": "MS klubů",
}

TIMEZONE = "Europe/Prague"
DAYS_AHEAD = 3          # kolik dní dopředu hledat zápasy
HISTORY_DAYS = 150      # jak daleko zpět brát odehrané zápasy pro statistiky
CARDS_LAST_N = 10       # karty: posledních N zápasů týmu (jako ve sheetu)
MIN_MATCHES = 3         # minimum odehraných zápasů týmu, jinak „málo dat“

# --- Rohy ---
CORNERS_UNDER_MAX_TOTAL = 7.5   # domácí doma + hosté venku <= tohle -> „Rohy pod 9,5“
CORNERS_UNDER_LINE = 9.5
CORNERS_TEAM_OVER_MIN = 7.0     # tým v daném prostředí kope aspoň tolik -> „Rohy týmu nad“
CORNERS_TEAM_OVER_LINE = 4.5

# --- Karty (žluté) ---
CARDS_OVER_MIN_TOTAL = 5.0      # součet průměrů obou týmů >= -> „Karty nad 4,5“
CARDS_UNDER_MAX_TOTAL = 3.2     # součet <= -> „Karty pod 4,5“
CARDS_LINE = 4.5

# --- Střely na branku hráče ---
SOT_MIN_AVG = 1.2               # průměr střel na branku na zápas
SOT_MIN_HIT_RATE = 0.75         # aspoň 1 SnB v tolika procentech zápasů
SOT_MIN_APPS = 5

# --- Góly ---
UNDER25_MAX_AVG_TOTAL = 2.2     # průměr gólů v zápasech obou týmů <= -> „Pod 2,5 gólu“
BTTS_MIN_SCORE_RATE = 0.70      # tým skóroval aspoň v tolika zápasech
BTTS_MIN_CONCEDE_RATE = 0.60    # a inkasoval aspoň v tolika

TOP_TIPS = 10                   # kolik tipů dát do „Top tipy“
