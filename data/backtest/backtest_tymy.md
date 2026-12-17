# Zpětný test – rohy a žluté karty (football-data.co.uk, 9 lig, 2 sezóny)

Zápasů v testu: 3207. Šance jen z dřívějších zápasů sezóny (≥ 6 zápasů obou týmů).

## Rohy celkem 8+ (nad 7,5) – v realitě 72 %
- A útok+obrana · Poisson: Brier 0.1985, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2004, n=3207
- A útok+obrana · NB(r=12): Brier 0.2014, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=158, předpověď 56.8 %, vyšlo 63.9 %
  60–70 %: n=752, předpověď 66.0 %, vyšlo 67.0 %
  70–80 %: n=1588, předpověď 75.1 %, vyšlo 73.2 %
  80–90 %: n=681, předpověď 83.2 %, vyšlo 78.7 %

## Rohy celkem 9+ (nad 8,5) – v realitě 62 %
- A útok+obrana · Poisson: Brier 0.2350, n=3207
- A útok+obrana · NB(r=12): Brier 0.2365, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2376, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  40–50 %: n=304, předpověď 46.2 %, vyšlo 53.0 %
  50–60 %: n=914, předpověď 55.6 %, vyšlo 58.1 %
  60–70 %: n=1337, předpověď 64.8 %, vyšlo 63.7 %
  70–80 %: n=575, předpověď 73.6 %, vyšlo 68.7 %
  80–90 %: n=43, předpověď 82.5 %, vyšlo 72.1 %

## Rohy celkem 10+ (nad 9,5) – v realitě 51 %
- A útok+obrana · NB(r=12): Brier 0.2501, n=3207
- A útok+obrana · Poisson: Brier 0.2507, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2525, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  30–40 %: n=530, předpověď 36.5 %, vyšlo 43.6 %
  40–50 %: n=1533, předpověď 45.4 %, vyšlo 50.2 %
  50–60 %: n=1026, předpověď 53.9 %, vyšlo 55.3 %
  60–70 %: n=87, předpověď 62.9 %, vyšlo 56.3 %

## Rohy celkem 11+ (nad 10,5) – v realitě 39 %
- A útok+obrana · NB(r=12): Brier 0.2368, n=3207
- A útok+obrana · Poisson: Brier 0.2385, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2388, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  20–30 %: n=420, předpověď 26.8 %, vyšlo 31.9 %
  30–40 %: n=1542, předpověď 35.5 %, vyšlo 37.4 %
  40–50 %: n=1099, předpověď 44.0 %, vyšlo 43.3 %
  50–60 %: n=130, předpověď 52.7 %, vyšlo 50.0 %

## Rohy celkem pod 10,5 – v realitě 61 %
- A útok+obrana · NB(r=12): Brier 0.2368, n=3207
- A útok+obrana · Poisson: Brier 0.2385, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2388, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  40–50 %: n=130, předpověď 47.3 %, vyšlo 50.0 %
  50–60 %: n=1099, předpověď 56.0 %, vyšlo 56.7 %
  60–70 %: n=1542, předpověď 64.5 %, vyšlo 62.6 %
  70–80 %: n=420, předpověď 73.2 %, vyšlo 68.1 %

## Rohy celkem pod 11,5 – v realitě 71 %
- A útok+obrana · NB(r=12): Brier 0.2021, n=3207
- A útok+obrana · Poisson: Brier 0.2031, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2033, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  50–60 %: n=206, předpověď 57.4 %, vyšlo 65.0 %
  60–70 %: n=1341, předpověď 65.9 %, vyšlo 67.0 %
  70–80 %: n=1443, předpověď 74.2 %, vyšlo 75.2 %
  80–90 %: n=209, předpověď 82.3 %, vyšlo 80.4 %

## Favorit 4+ rohy – v realitě 75 %
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1862, n=3207
- A útok+obrana · Poisson: Brier 0.1875, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.1886, n=3207
Nejlepší: **C doma/venku + liga + rozhodčí · Poisson**. Kalibrace:
  50–60 %: n=173, předpověď 56.2 %, vyšlo 65.9 %
  60–70 %: n=683, předpověď 65.9 %, vyšlo 68.7 %
  70–80 %: n=1431, předpověď 75.3 %, vyšlo 76.6 %
  80–90 %: n=830, předpověď 83.9 %, vyšlo 79.8 %
  90–100 %: n=61, předpověď 91.4 %, vyšlo 86.9 %

## Favorit 5+ rohů – v realitě 62 %
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2389, n=3207
- A útok+obrana · Poisson: Brier 0.2398, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2408, n=3207
Nejlepší: **C doma/venku + liga + rozhodčí · Poisson**. Kalibrace:
  30–40 %: n=161, předpověď 36.2 %, vyšlo 52.8 %
  40–50 %: n=555, předpověď 45.8 %, vyšlo 56.6 %
  50–60 %: n=1059, předpověď 55.3 %, vyšlo 61.1 %
  60–70 %: n=970, předpověď 64.5 %, vyšlo 63.2 %
  70–80 %: n=390, předpověď 73.9 %, vyšlo 70.0 %
  80–90 %: n=47, předpověď 82.4 %, vyšlo 74.5 %

## Favorit 6+ rohů – v realitě 48 %
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2532, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2536, n=3207
- B doma/venku · NB(r=12): Brier 0.2538, n=3207
Nejlepší: **C doma/venku + liga + rozhodčí · NB(r=12)**. Kalibrace:
  10–20 %: n=41, předpověď 17.2 %, vyšlo 24.4 %
  20–30 %: n=399, předpověď 26.3 %, vyšlo 42.4 %
  30–40 %: n=1122, předpověď 35.5 %, vyšlo 44.1 %
  40–50 %: n=1153, předpověď 44.5 %, vyšlo 49.9 %
  50–60 %: n=419, předpověď 53.8 %, vyšlo 58.9 %
  60–70 %: n=70, předpověď 62.5 %, vyšlo 62.9 %

## Outsider 3+ rohy – v realitě 71 %
- A útok+obrana · NB(r=12): Brier 0.2077, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2082, n=3207
- B doma/venku · NB(r=12): Brier 0.2085, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  50–60 %: n=79, předpověď 57.5 %, vyšlo 49.4 %
  60–70 %: n=462, předpověď 66.2 %, vyšlo 63.0 %
  70–80 %: n=1523, předpověď 75.5 %, vyšlo 69.9 %
  80–90 %: n=1105, předpověď 83.5 %, vyšlo 76.7 %

## Outsider pod 4,5 rohu – v realitě 62 %
- A útok+obrana · NB(r=12): Brier 0.2359, n=3207
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2363, n=3207
- B doma/venku · NB(r=12): Brier 0.2369, n=3207
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  30–40 %: n=157, předpověď 36.5 %, vyšlo 46.5 %
  40–50 %: n=785, předpověď 45.9 %, vyšlo 54.9 %
  50–60 %: n=1195, předpověď 55.1 %, vyšlo 61.8 %
  60–70 %: n=778, předpověď 64.1 %, vyšlo 67.4 %
  70–80 %: n=262, předpověď 73.8 %, vyšlo 73.7 %

## Žluté celkem 3+ (nad 2,5) – v realitě 75 %
- A útok+obrana · Poisson: Brier 0.1860, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1870, n=3207
- A útok+obrana · NB(r=10): Brier 0.1879, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=176, předpověď 56.0 %, vyšlo 71.0 %
  60–70 %: n=727, předpověď 66.0 %, vyšlo 67.1 %
  70–80 %: n=1250, předpověď 75.2 %, vyšlo 75.8 %
  80–90 %: n=901, předpověď 84.3 %, vyšlo 81.5 %
  90–100 %: n=112, předpověď 91.6 %, vyšlo 81.2 %

## Žluté celkem 4+ (nad 3,5) – v realitě 55 %
- A útok+obrana · NB(r=10): Brier 0.2400, n=3207
- A útok+obrana · Poisson: Brier 0.2400, n=3207
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2413, n=3207
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  20–30 %: n=50, předpověď 26.3 %, vyšlo 34.0 %
  30–40 %: n=302, předpověď 36.2 %, vyšlo 42.1 %
  40–50 %: n=953, předpověď 45.6 %, vyšlo 47.3 %
  50–60 %: n=1104, předpověď 54.9 %, vyšlo 58.9 %
  60–70 %: n=632, předpověď 64.3 %, vyšlo 66.3 %
  70–80 %: n=160, předpověď 73.0 %, vyšlo 67.5 %

## Žluté celkem 5+ (nad 4,5) – v realitě 37 %
- A útok+obrana · NB(r=10): Brier 0.2232, n=3207
- A útok+obrana · Poisson: Brier 0.2239, n=3207
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2254, n=3207
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  10–20 %: n=133, předpověď 16.6 %, vyšlo 21.1 %
  20–30 %: n=734, předpověď 26.0 %, vyšlo 24.5 %
  30–40 %: n=1161, předpověď 34.9 %, vyšlo 35.4 %
  40–50 %: n=801, předpověď 44.4 %, vyšlo 44.9 %
  50–60 %: n=319, předpověď 54.0 %, vyšlo 51.7 %
  60–70 %: n=52, předpověď 62.4 %, vyšlo 51.9 %

## Žluté celkem pod 4,5 – v realitě 63 %
- A útok+obrana · NB(r=10): Brier 0.2232, n=3207
- A útok+obrana · Poisson: Brier 0.2239, n=3207
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2254, n=3207
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  30–40 %: n=52, předpověď 37.6 %, vyšlo 48.1 %
  40–50 %: n=319, předpověď 46.0 %, vyšlo 48.3 %
  50–60 %: n=801, předpověď 55.6 %, vyšlo 55.1 %
  60–70 %: n=1161, předpověď 65.1 %, vyšlo 64.6 %
  70–80 %: n=734, předpověď 74.0 %, vyšlo 75.5 %
  80–90 %: n=133, předpověď 83.4 %, vyšlo 78.9 %

## Žluté celkem pod 5,5 – v realitě 78 %
- A útok+obrana · NB(r=10): Brier 0.1684, n=3207
- A útok+obrana · Poisson: Brier 0.1686, n=3207
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.1694, n=3207
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  50–60 %: n=168, předpověď 56.3 %, vyšlo 66.7 %
  60–70 %: n=601, předpověď 65.7 %, vyšlo 67.1 %
  70–80 %: n=1252, předpověď 75.3 %, vyšlo 77.0 %
  80–90 %: n=1061, předpověď 84.0 %, vyšlo 85.8 %
  90–100 %: n=110, předpověď 92.3 %, vyšlo 87.3 %

## Outsider 2+ žluté – v realitě 65 %
- A útok+obrana · Poisson: Brier 0.2297, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2301, n=3207
- A útok+obrana · NB(r=10): Brier 0.2322, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=100, předpověď 36.8 %, vyšlo 55.0 %
  40–50 %: n=430, předpověď 46.1 %, vyšlo 56.5 %
  50–60 %: n=1071, předpověď 55.4 %, vyšlo 60.8 %
  60–70 %: n=1090, předpověď 64.7 %, vyšlo 70.2 %
  70–80 %: n=469, předpověď 74.0 %, vyšlo 72.5 %

## Favorit 2+ žluté – v realitě 55 %
- A útok+obrana · NB(r=10): Brier 0.2397, n=3207
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2402, n=3207
- A útok+obrana · Poisson: Brier 0.2403, n=3207
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  30–40 %: n=157, předpověď 36.6 %, vyšlo 39.5 %
  40–50 %: n=742, předpověď 46.0 %, vyšlo 46.2 %
  50–60 %: n=1275, předpověď 55.1 %, vyšlo 55.3 %
  60–70 %: n=861, předpověď 64.1 %, vyšlo 64.3 %
  70–80 %: n=147, předpověď 72.9 %, vyšlo 69.4 %

## Situace (model C, NB) – skutečnost vs. model
- Favorit 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 43.6 %, model 51.8 % → -8.2 b.
- Favorit 2+ žluté | model C ≥ 70 %: n=164, vyšlo 67.7 %, model 73.3 % → -5.6 b.
- Favorit 2+ žluté | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 41.2 %, model 39.1 % → +2.0 b.
- Favorit 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 64.4 %, model 56.2 % → +8.3 b.
- Favorit 4+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 86.7 %, model 73.8 % → +12.9 b.
- Favorit 4+ rohy | model C ≥ 70 %: n=1652, vyšlo 78.6 %, model 75.7 % → +2.9 b.
- Favorit 4+ rohy | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 77.6 %, model 68.6 % → +9.0 b.
- Favorit 4+ rohy | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 65.0 %, model 66.2 % → -1.2 b.
- Favorit 5+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 76.1 %, model 59.7 % → +16.4 b.
- Favorit 5+ rohů | model C ≥ 70 %: n=164, vyšlo 71.3 %, model 72.9 % → -1.6 b.
- Favorit 5+ rohů | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 68.2 %, model 53.3 % → +14.9 b.
- Favorit 5+ rohů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 50.6 %, model 50.5 % → +0.0 b.
- Favorit 6+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 63.8 %, model 45.6 % → +18.2 b.
- Favorit 6+ rohů | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 56.5 %, model 38.9 % → +17.5 b.
- Favorit 6+ rohů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 37.7 %, model 36.2 % → +1.5 b.
- Outsider 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 60.9 %, model 58.2 % → +2.7 b.
- Outsider 2+ žluté | model C ≥ 70 %: n=282, vyšlo 73.4 %, model 73.3 % → +0.1 b.
- Outsider 2+ žluté | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 65.9 %, model 43.6 % → +22.3 b.
- Outsider 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 66.6 %, model 57.3 % → +9.4 b.
- Outsider 3+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 58.7 %, model 73.0 % → -14.3 b.
- Outsider 3+ rohy | model C ≥ 70 %: n=2744, vyšlo 72.6 %, model 78.8 % → -6.1 b.
- Outsider 3+ rohy | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 72.9 %, model 79.1 % → -6.2 b.
- Outsider 3+ rohy | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 77.3 %, model 79.0 % → -1.7 b.
- Outsider pod 4,5 rohu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 75.2 %, model 60.8 % → +14.4 b.
- Outsider pod 4,5 rohu | model C ≥ 70 %: n=186, vyšlo 72.0 %, model 74.0 % → -2.0 b.
- Outsider pod 4,5 rohu | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 56.5 %, model 52.3 % → +4.2 b.
- Outsider pod 4,5 rohu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 53.7 %, model 52.5 % → +1.2 b.
- Rohy celkem 10+ (nad 9,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 54.0 %, model 47.3 % → +6.7 b.
- Rohy celkem 10+ (nad 9,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 58.8 %, model 47.9 % → +10.9 b.
- Rohy celkem 10+ (nad 9,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 46.3 %, model 46.0 % → +0.3 b.
- Rohy celkem 11+ (nad 10,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 42.8 %, model 38.3 % → +4.5 b.
- Rohy celkem 11+ (nad 10,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 49.4 %, model 38.9 % → +10.5 b.
- Rohy celkem 11+ (nad 10,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 35.4 %, model 37.0 % → -1.6 b.
- Rohy celkem 8+ (nad 7,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 74.4 %, model 66.7 % → +7.7 b.
- Rohy celkem 8+ (nad 7,5) | model C ≥ 70 %: n=959, vyšlo 77.7 %, model 73.5 % → +4.2 b.
- Rohy celkem 8+ (nad 7,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 78.8 %, model 67.3 % → +11.5 b.
- Rohy celkem 8+ (nad 7,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 68.5 %, model 65.6 % → +3.0 b.
- Rohy celkem 9+ (nad 8,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 64.7 %, model 56.9 % → +7.8 b.
- Rohy celkem 9+ (nad 8,5) | model C ≥ 70 %: n=76, vyšlo 68.4 %, model 72.3 % → -3.9 b.
- Rohy celkem 9+ (nad 8,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 70.6 %, model 57.6 % → +13.0 b.
- Rohy celkem 9+ (nad 8,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 57.6 %, model 55.7 % → +1.9 b.
- Rohy celkem pod 10,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 57.2 %, model 61.7 % → -4.5 b.
- Rohy celkem pod 10,5 | model C ≥ 70 %: n=446, vyšlo 65.2 %, model 73.2 % → -8.0 b.
- Rohy celkem pod 10,5 | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 50.6 %, model 61.1 % → -10.5 b.
- Rohy celkem pod 10,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 64.6 %, model 63.0 % → +1.6 b.
- Rohy celkem pod 11,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 67.4 %, model 69.8 % → -2.4 b.
- Rohy celkem pod 11,5 | model C ≥ 70 %: n=1632, vyšlo 75.0 %, model 75.3 % → -0.3 b.
- Rohy celkem pod 11,5 | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 69.4 %, model 69.3 % → +0.2 b.
- Rohy celkem pod 11,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 75.1 %, model 71.0 % → +4.1 b.
- Žluté celkem 3+ (nad 2,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 67.0 %, model 68.7 % → -1.8 b.
- Žluté celkem 3+ (nad 2,5) | model C ≥ 70 %: n=1660, vyšlo 79.6 %, model 76.8 % → +2.8 b.
- Žluté celkem 3+ (nad 2,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 69.4 %, model 52.7 % → +16.7 b.
- Žluté celkem 3+ (nad 2,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 78.9 %, model 70.7 % → +8.3 b.
- Žluté celkem 4+ (nad 3,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 44.8 %, model 51.3 % → -6.5 b.
- Žluté celkem 4+ (nad 3,5) | model C ≥ 70 %: n=179, vyšlo 69.3 %, model 73.4 % → -4.1 b.
- Žluté celkem 4+ (nad 3,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 51.8 %, model 33.6 % → +18.2 b.
- Žluté celkem 4+ (nad 3,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 61.5 %, model 53.5 % → +8.0 b.
- Žluté celkem 5+ (nad 4,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 27.3 %, model 35.6 % → -8.3 b.
- Žluté celkem 5+ (nad 4,5) | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 34.1 %, model 19.5 % → +14.6 b.
- Žluté celkem 5+ (nad 4,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 43.5 %, model 37.6 % → +5.9 b.
- Žluté celkem pod 4,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 72.7 %, model 64.4 % → +8.3 b.
- Žluté celkem pod 4,5 | model C ≥ 70 %: n=888, vyšlo 74.4 %, model 76.2 % → -1.7 b.
- Žluté celkem pod 4,5 | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 65.9 %, model 80.5 % → -14.6 b.
- Žluté celkem pod 4,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 56.5 %, model 62.4 % → -5.9 b.
- Žluté celkem pod 5,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 83.5 %, model 76.7 % → +6.8 b.
- Žluté celkem pod 5,5 | model C ≥ 70 %: n=2417, vyšlo 80.8 %, model 80.1 % → +0.7 b.
- Žluté celkem pod 5,5 | mírný rozhodčí (PL, ⌀ žlutých ≤ 3,3): n=85, vyšlo 80.0 %, model 89.5 % → -9.5 b.
- Žluté celkem pod 5,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 73.6 %, model 75.1 % → -1.6 b.
