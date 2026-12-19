import os
"""Nastavení asistenta. Všechny prahy jsou tady, aby šly snadno měnit."""

# Soutěže: ID v API-Football -> český název.
# Top 10 lig podle koeficientu UEFA (pořadí je odhad, uprav podle aktuálního žebříčku)
# + evropské a světové soutěže.
COMPETITIONS = {
    39: "Premier League",
    135: "Serie A",
    140: "La Liga",
    78: "Bundesliga",
    61: "Ligue 1",
    88: "Eredivisie",
    94: "Liga Portugal",
    144: "Jupiler Pro League",
    203: "Süper Lig",
    345: "Chance Liga",
    2: "Liga mistrů",
    3: "Evropská liga",
    848: "Konferenční liga",
    5: "Liga národů",
    4: "Mistrovství Evropy",
    960: "Kvalifikace ME",
    1: "Mistrovství světa",
    32: "Kvalifikace MS (Evropa)",
    15: "MS klubů",
}

# Domácí ligy, které bere football-data.co.uk (celá sezóna zdarma) – API-Football je pak přeskočí
FDUK_LEAGUE_IDS = {39: "E0", 135: "I1", 140: "SP1", 78: "D1", 61: "F1", 88: "N1", 94: "P1", 144: "B1", 203: "T1"}

DAILY_BUDGET = 95       # free tarif má 100 dotazů denně, 5 nechávám v záloze
TEAM_LAST_N = 15        # z kolika posledních zápasů týmu počítat statistiky
HISTORY_DAYS = 35       # kolik dní zpět stahovat odehrané zápasy (1 dotaz na den, pak z cache)
TIMEZONE = "Europe/Prague"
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

# --- Fauly ---
FOULS_LINE = 23.5
FOULS_OVER_MIN_TOTAL = 26.0     # součet průměrů faulů obou týmů >= -> „Fauly nad 23,5“
FOULS_UNDER_MAX_TOTAL = 20.5    # <= -> „Fauly pod 23,5“

# --- Poločas ---
HT_DRAW_MIN_RATE = 0.55         # oba týmy remizují v poločase aspoň v tolika zápasech -> „Remíza v poločase“
HT_LEAD_MIN_RATE = 0.55         # domácí vedou doma v poločase a hosté venku prohrávají -> „Domácí vedou v poločase“
HT_UNDER15_MAX_AVG = 0.9        # průměr gólů v 1. poločase obou týmů <= -> „1. poločas pod 1,5 gólu“

# --- Střelec gólu ---
SCORER_MIN_RATE = 0.45          # gólů na zápas
SCORER_MIN_APPS = 5

TOP_TIPS = 12                   # kolik tipů dát do „Top tipy“

# Tipy jen na jednotlivé hráče (gól, asistence, střely, karta, fauly) – přání Béni od 13. 12. 2026.
# False = zpět na týmové trhy (góly, rohy, karty, fauly zápasu).
PLAYER_ONLY = os.environ.get("PLAYER_ONLY", "1") != "0"

# Discord vypnutý (uživatel 19. 12. 2026: „místo [Discordu] web, Discord vypni“). Vše jde na web (tikety.html, bilance.html).
# Zapnout zpět: DISCORD_ENABLED = True, nebo jednorázově proměnná prostředí DISCORD_FORCE=1.
DISCORD_ENABLED = False
