# Zpětný test – týmové trhy: rohy, žluté, fauly, střely, na bránu (football-data.co.uk, 9 lig, 2 sezóny)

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

## Fauly celkem 22+ (nad 21,5) – v realitě 65 %
- A útok+obrana · Poisson: Brier 0.2000, n=3207
- A útok+obrana · NB(r=30): Brier 0.2007, n=3207
- B doma/venku · NB(r=30): Brier 0.2040, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=147, předpověď 36.0 %, vyšlo 35.4 %
  40–50 %: n=373, předpověď 45.4 %, vyšlo 42.6 %
  50–60 %: n=527, předpověď 55.1 %, vyšlo 47.4 %
  60–70 %: n=562, předpověď 64.9 %, vyšlo 63.3 %
  70–80 %: n=626, předpověď 75.0 %, vyšlo 70.4 %
  80–90 %: n=718, předpověď 85.0 %, vyšlo 83.7 %
  90–100 %: n=230, předpověď 92.7 %, vyšlo 90.4 %

## Fauly celkem 24+ (nad 23,5) – v realitě 50 %
- A útok+obrana · Poisson: Brier 0.2146, n=3207
- A útok+obrana · NB(r=30): Brier 0.2156, n=3207
- B doma/venku · NB(r=30): Brier 0.2194, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=59, předpověď 17.0 %, vyšlo 18.6 %
  20–30 %: n=310, předpověď 25.8 %, vyšlo 18.7 %
  30–40 %: n=519, předpověď 35.2 %, vyšlo 32.2 %
  40–50 %: n=552, předpověď 45.1 %, vyšlo 41.5 %
  50–60 %: n=491, předpověď 55.3 %, vyšlo 52.7 %
  60–70 %: n=496, předpověď 65.0 %, vyšlo 59.9 %
  70–80 %: n=502, předpověď 74.8 %, vyšlo 71.1 %
  80–90 %: n=249, předpověď 83.8 %, vyšlo 83.1 %

## Fauly celkem pod 24,5 – v realitě 57 %
- A útok+obrana · Poisson: Brier 0.2091, n=3207
- A útok+obrana · NB(r=30): Brier 0.2109, n=3207
- B doma/venku · Poisson: Brier 0.2140, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=101, předpověď 16.3 %, vyšlo 16.8 %
  20–30 %: n=318, předpověď 25.7 %, vyšlo 25.5 %
  30–40 %: n=471, předpověď 35.0 %, vyšlo 37.6 %
  40–50 %: n=474, předpověď 45.0 %, vyšlo 51.9 %
  50–60 %: n=508, předpověď 55.0 %, vyšlo 57.1 %
  60–70 %: n=572, předpověď 65.0 %, vyšlo 69.1 %
  70–80 %: n=521, předpověď 74.6 %, vyšlo 78.5 %
  80–90 %: n=221, předpověď 83.3 %, vyšlo 85.1 %

## Outsider 11+ faulů – v realitě 64 %
- A útok+obrana · Poisson: Brier 0.2083, n=3207
- A útok+obrana · NB(r=30): Brier 0.2090, n=3207
- B doma/venku · NB(r=30): Brier 0.2122, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=130, předpověď 36.5 %, vyšlo 31.5 %
  40–50 %: n=364, předpověď 45.7 %, vyšlo 47.0 %
  50–60 %: n=646, předpověď 55.1 %, vyšlo 52.2 %
  60–70 %: n=766, předpověď 65.1 %, vyšlo 64.4 %
  70–80 %: n=725, předpověď 75.0 %, vyšlo 74.1 %
  80–90 %: n=504, předpověď 84.5 %, vyšlo 84.3 %
  90–100 %: n=57, předpověď 91.6 %, vyšlo 87.7 %

## Outsider 13+ faulů – v realitě 44 %
- A útok+obrana · Poisson: Brier 0.2174, n=3207
- A útok+obrana · NB(r=30): Brier 0.2185, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2224, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=154, předpověď 16.8 %, vyšlo 11.0 %
  20–30 %: n=524, předpověď 25.7 %, vyšlo 26.5 %
  30–40 %: n=701, předpověď 35.1 %, vyšlo 30.8 %
  40–50 %: n=676, předpověď 44.9 %, vyšlo 45.9 %
  50–60 %: n=564, předpověď 54.9 %, vyšlo 57.3 %
  60–70 %: n=374, předpověď 64.8 %, vyšlo 64.4 %
  70–80 %: n=187, předpověď 73.6 %, vyšlo 77.5 %

## Favorit pod 12,5 faulu – v realitě 60 %
- A útok+obrana · Poisson: Brier 0.2053, n=3207
- A útok+obrana · NB(r=30): Brier 0.2069, n=3207
- B doma/venku · Poisson: Brier 0.2110, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  20–30 %: n=147, předpověď 26.3 %, vyšlo 19.0 %
  30–40 %: n=428, předpověď 35.5 %, vyšlo 36.0 %
  40–50 %: n=531, předpověď 45.2 %, vyšlo 44.3 %
  50–60 %: n=605, předpověď 55.1 %, vyšlo 63.8 %
  60–70 %: n=687, předpověď 65.0 %, vyšlo 71.5 %
  70–80 %: n=585, předpověď 74.6 %, vyšlo 80.0 %
  80–90 %: n=181, předpověď 82.8 %, vyšlo 86.7 %

## Střely celkem 22+ (nad 21,5) – v realitě 78 %
- A útok+obrana · Poisson: Brier 0.1629, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1659, n=3207
- B doma/venku · Poisson: Brier 0.1675, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=100, předpověď 56.8 %, vyšlo 61.0 %
  60–70 %: n=517, předpověď 65.8 %, vyšlo 66.0 %
  70–80 %: n=1076, předpověď 75.2 %, vyšlo 72.9 %
  80–90 %: n=1016, předpověď 85.0 %, vyšlo 85.0 %
  90–100 %: n=487, předpověď 93.4 %, vyšlo 91.6 %

## Střely celkem 25+ (nad 24,5) – v realitě 60 %
- A útok+obrana · Poisson: Brier 0.2218, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2258, n=3207
- B doma/venku · Poisson: Brier 0.2276, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=243, předpověď 36.5 %, vyšlo 38.7 %
  40–50 %: n=649, předpověď 45.5 %, vyšlo 47.3 %
  50–60 %: n=862, předpověď 54.9 %, vyšlo 56.5 %
  60–70 %: n=637, předpověď 64.9 %, vyšlo 67.8 %
  70–80 %: n=516, předpověď 74.6 %, vyšlo 74.6 %
  80–90 %: n=224, předpověď 84.2 %, vyšlo 80.8 %
  90–100 %: n=44, předpověď 92.7 %, vyšlo 86.4 %

## Favorit 14+ střel – v realitě 59 %
- B doma/venku · Poisson: Brier 0.2282, n=3207
- B doma/venku · NB(r=15): Brier 0.2299, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2300, n=3207
Nejlepší: **B doma/venku · Poisson**. Kalibrace:
  10–20 %: n=87, předpověď 16.5 %, vyšlo 34.5 %
  20–30 %: n=248, předpověď 25.6 %, vyšlo 38.7 %
  30–40 %: n=434, předpověď 35.2 %, vyšlo 45.6 %
  40–50 %: n=529, předpověď 45.5 %, vyšlo 53.3 %
  50–60 %: n=570, předpověď 54.9 %, vyšlo 57.4 %
  60–70 %: n=568, předpověď 64.8 %, vyšlo 66.9 %
  70–80 %: n=439, předpověď 74.9 %, vyšlo 72.7 %
  80–90 %: n=238, předpověď 84.3 %, vyšlo 82.4 %
  90–100 %: n=85, předpověď 93.0 %, vyšlo 89.4 %

## Favorit 16+ střel – v realitě 44 %
- B doma/venku · NB(r=15): Brier 0.2319, n=3207
- B doma/venku · Poisson: Brier 0.2355, n=3207
- C doma/venku + liga + rozhodčí · NB(r=15): Brier 0.2364, n=3207
Nejlepší: **B doma/venku · NB(r=15)**. Kalibrace:
  10–20 %: n=312, předpověď 16.2 %, vyšlo 24.7 %
  20–30 %: n=693, předpověď 25.2 %, vyšlo 30.7 %
  30–40 %: n=844, předpověď 34.9 %, vyšlo 39.9 %
  40–50 %: n=695, předpověď 44.6 %, vyšlo 51.9 %
  50–60 %: n=412, předpověď 54.4 %, vyšlo 59.2 %
  60–70 %: n=166, předpověď 64.1 %, vyšlo 70.5 %
  70–80 %: n=53, předpověď 73.7 %, vyšlo 77.4 %

## Outsider pod 10,5 střely – v realitě 49 %
- B doma/venku · NB(r=15): Brier 0.2365, n=3207
- C doma/venku + liga + rozhodčí · NB(r=15): Brier 0.2412, n=3207
- A útok+obrana · NB(r=15): Brier 0.2436, n=3207
Nejlepší: **B doma/venku · NB(r=15)**. Kalibrace:
  10–20 %: n=111, předpověď 16.5 %, vyšlo 20.7 %
  20–30 %: n=405, předpověď 25.9 %, vyšlo 31.9 %
  30–40 %: n=729, předpověď 35.4 %, vyšlo 39.8 %
  40–50 %: n=805, předpověď 45.0 %, vyšlo 50.9 %
  50–60 %: n=680, předpověď 54.6 %, vyšlo 59.6 %
  60–70 %: n=335, předpověď 64.3 %, vyšlo 62.4 %
  70–80 %: n=108, předpověď 73.5 %, vyšlo 77.8 %

## Na bránu celkem 8+ (nad 7,5) – v realitě 67 %
- A útok+obrana · Poisson: Brier 0.2160, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2177, n=3207
- B doma/venku · Poisson: Brier 0.2207, n=3207
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  40–50 %: n=211, předpověď 46.5 %, vyšlo 57.3 %
  50–60 %: n=869, předpověď 55.8 %, vyšlo 59.0 %
  60–70 %: n=1121, předpověď 64.6 %, vyšlo 64.8 %
  70–80 %: n=616, předpověď 74.5 %, vyšlo 75.2 %
  80–90 %: n=365, předpověď 83.9 %, vyšlo 83.6 %

## Favorit 5+ na bránu – v realitě 58 %
- B doma/venku · Poisson: Brier 0.2352, n=3207
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2362, n=3207
- A útok+obrana · Poisson: Brier 0.2364, n=3207
Nejlepší: **B doma/venku · Poisson**. Kalibrace:
  20–30 %: n=127, předpověď 26.5 %, vyšlo 41.7 %
  30–40 %: n=418, předpověď 35.7 %, vyšlo 46.4 %
  40–50 %: n=727, předpověď 45.3 %, vyšlo 46.9 %
  50–60 %: n=765, předpověď 55.1 %, vyšlo 58.4 %
  60–70 %: n=651, předpověď 64.9 %, vyšlo 66.4 %
  70–80 %: n=360, předpověď 74.1 %, vyšlo 73.9 %
  80–90 %: n=119, předpověď 83.4 %, vyšlo 83.2 %

## Favorit 6+ na bránu – v realitě 44 %
- B doma/venku · NB(r=10): Brier 0.2400, n=3207
- B doma/venku · Poisson: Brier 0.2409, n=3207
- A útok+obrana · NB(r=10): Brier 0.2420, n=3207
Nejlepší: **B doma/venku · NB(r=10)**. Kalibrace:
  10–20 %: n=181, předpověď 16.4 %, vyšlo 31.5 %
  20–30 %: n=765, předpověď 25.5 %, vyšlo 33.3 %
  30–40 %: n=968, předpověď 35.0 %, vyšlo 40.3 %
  40–50 %: n=774, předpověď 44.7 %, vyšlo 48.8 %
  50–60 %: n=373, předpověď 54.0 %, vyšlo 60.1 %
  60–70 %: n=116, předpověď 63.7 %, vyšlo 70.7 %

## Outsider pod 3,5 na bránu – v realitě 52 %
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2488, n=3207
- A útok+obrana · NB(r=10): Brier 0.2488, n=3207
- B doma/venku · NB(r=10): Brier 0.2490, n=3207
Nejlepší: **C doma/venku + liga + rozhodčí · NB(r=10)**. Kalibrace:
  20–30 %: n=152, předpověď 26.7 %, vyšlo 36.2 %
  30–40 %: n=635, předpověď 35.9 %, vyšlo 47.6 %
  40–50 %: n=1352, předpověď 45.2 %, vyšlo 49.1 %
  50–60 %: n=853, předpověď 54.1 %, vyšlo 57.6 %
  60–70 %: n=198, předpověď 63.3 %, vyšlo 67.2 %

## Situace (model A, NB) – liga = kde model sedí / nesedí – skutečnost vs. model
- Fauly celkem 22+ (nad 21,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 55.2 %, model 61.2 % → -6.0 b.
- Fauly celkem 22+ (nad 21,5) | liga Bundesliga: n=315, vyšlo 41.6 %, model 50.3 % → -8.7 b.
- Fauly celkem 22+ (nad 21,5) | liga Eredivisie: n=340, vyšlo 51.2 %, model 50.5 % → +0.7 b.
- Fauly celkem 22+ (nad 21,5) | liga Jupiler Pro League: n=333, vyšlo 59.2 %, model 57.5 % → +1.7 b.
- Fauly celkem 22+ (nad 21,5) | liga La Liga: n=421, vyšlo 71.7 %, model 67.3 % → +4.4 b.
- Fauly celkem 22+ (nad 21,5) | liga Liga Portugal: n=322, vyšlo 82.6 %, model 78.3 % → +4.3 b.
- Fauly celkem 22+ (nad 21,5) | liga Ligue 1: n=324, vyšlo 68.2 %, model 65.9 % → +2.3 b.
- Fauly celkem 22+ (nad 21,5) | liga Premier League: n=410, vyšlo 53.7 %, model 50.7 % → +3.0 b.
- Fauly celkem 22+ (nad 21,5) | liga Serie A: n=410, vyšlo 68.8 %, model 68.2 % → +0.6 b.
- Fauly celkem 22+ (nad 21,5) | liga Süper Lig: n=332, vyšlo 84.6 %, model 76.3 % → +8.3 b.
- Fauly celkem 22+ (nad 21,5) | model ≥ 70 %: n=1105, vyšlo 83.2 %, model 77.5 % → +5.7 b.
- Fauly celkem 22+ (nad 21,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 72.7 %, model 64.9 % → +7.8 b.
- Fauly celkem 24+ (nad 23,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 40.8 %, model 49.6 % → -8.8 b.
- Fauly celkem 24+ (nad 23,5) | liga Bundesliga: n=315, vyšlo 25.1 %, model 38.0 % → -12.9 b.
- Fauly celkem 24+ (nad 23,5) | liga Eredivisie: n=340, vyšlo 36.2 %, model 38.3 % → -2.1 b.
- Fauly celkem 24+ (nad 23,5) | liga Jupiler Pro League: n=333, vyšlo 44.4 %, model 45.1 % → -0.7 b.
- Fauly celkem 24+ (nad 23,5) | liga La Liga: n=421, vyšlo 60.1 %, model 55.8 % → +4.3 b.
- Fauly celkem 24+ (nad 23,5) | liga Liga Portugal: n=322, vyšlo 71.1 %, model 68.7 % → +2.4 b.
- Fauly celkem 24+ (nad 23,5) | liga Ligue 1: n=324, vyšlo 52.5 %, model 54.3 % → -1.8 b.
- Fauly celkem 24+ (nad 23,5) | liga Premier League: n=410, vyšlo 36.6 %, model 38.4 % → -1.8 b.
- Fauly celkem 24+ (nad 23,5) | liga Serie A: n=410, vyšlo 53.4 %, model 57.3 % → -3.9 b.
- Fauly celkem 24+ (nad 23,5) | liga Süper Lig: n=332, vyšlo 72.6 %, model 66.1 % → +6.5 b.
- Fauly celkem 24+ (nad 23,5) | model ≥ 70 %: n=354, vyšlo 81.6 %, model 74.7 % → +6.9 b.
- Fauly celkem 24+ (nad 23,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 57.9 %, model 53.6 % → +4.3 b.
- Fauly celkem pod 24,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 66.7 %, model 56.0 % → +10.7 b.
- Fauly celkem pod 24,5 | liga Bundesliga: n=315, vyšlo 80.3 %, model 67.6 % → +12.7 b.
- Fauly celkem pod 24,5 | liga Eredivisie: n=340, vyšlo 70.6 %, model 67.3 % → +3.3 b.
- Fauly celkem pod 24,5 | liga Jupiler Pro League: n=333, vyšlo 65.2 %, model 60.7 % → +4.4 b.
- Fauly celkem pod 24,5 | liga La Liga: n=421, vyšlo 47.3 %, model 50.0 % → -2.7 b.
- Fauly celkem pod 24,5 | liga Liga Portugal: n=322, vyšlo 33.2 %, model 36.5 % → -3.2 b.
- Fauly celkem pod 24,5 | liga Ligue 1: n=324, vyšlo 55.6 %, model 51.6 % → +4.0 b.
- Fauly celkem pod 24,5 | liga Premier League: n=410, vyšlo 69.0 %, model 67.3 % → +1.8 b.
- Fauly celkem pod 24,5 | liga Serie A: n=410, vyšlo 53.9 %, model 48.2 % → +5.7 b.
- Fauly celkem pod 24,5 | liga Süper Lig: n=332, vyšlo 34.3 %, model 39.4 % → -5.1 b.
- Fauly celkem pod 24,5 | model ≥ 70 %: n=512, vyšlo 82.4 %, model 75.3 % → +7.1 b.
- Fauly celkem pod 24,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 49.6 %, model 52.0 % → -2.4 b.
- Favorit 14+ střel | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 80.4 %, model 58.3 % → +22.2 b.
- Favorit 14+ střel | liga Bundesliga: n=315, vyšlo 61.0 %, model 52.1 % → +8.8 b.
- Favorit 14+ střel | liga Eredivisie: n=340, vyšlo 67.4 %, model 60.6 % → +6.7 b.
- Favorit 14+ střel | liga Jupiler Pro League: n=333, vyšlo 62.5 %, model 50.2 % → +12.3 b.
- Favorit 14+ střel | liga La Liga: n=421, vyšlo 57.5 %, model 46.7 % → +10.8 b.
- Favorit 14+ střel | liga Liga Portugal: n=322, vyšlo 53.4 %, model 45.3 % → +8.1 b.
- Favorit 14+ střel | liga Ligue 1: n=324, vyšlo 56.2 %, model 44.4 % → +11.8 b.
- Favorit 14+ střel | liga Premier League: n=410, vyšlo 62.2 %, model 44.7 % → +17.5 b.
- Favorit 14+ střel | liga Serie A: n=410, vyšlo 58.5 %, model 49.1 % → +9.5 b.
- Favorit 14+ střel | liga Süper Lig: n=332, vyšlo 56.3 %, model 49.5 % → +6.8 b.
- Favorit 14+ střel | model ≥ 70 %: n=159, vyšlo 87.4 %, model 74.9 % → +12.5 b.
- Favorit 14+ střel | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 42.0 %, model 41.9 % → +0.1 b.
- Favorit 16+ střel | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 64.9 %, model 44.2 % → +20.7 b.
- Favorit 16+ střel | liga Bundesliga: n=315, vyšlo 47.0 %, model 38.0 % → +8.9 b.
- Favorit 16+ střel | liga Eredivisie: n=340, vyšlo 53.5 %, model 46.7 % → +6.8 b.
- Favorit 16+ střel | liga Jupiler Pro League: n=333, vyšlo 48.9 %, model 36.0 % → +12.9 b.
- Favorit 16+ střel | liga La Liga: n=421, vyšlo 43.7 %, model 33.0 % → +10.7 b.
- Favorit 16+ střel | liga Liga Portugal: n=322, vyšlo 36.0 %, model 31.4 % → +4.6 b.
- Favorit 16+ střel | liga Ligue 1: n=324, vyšlo 40.7 %, model 30.5 % → +10.2 b.
- Favorit 16+ střel | liga Premier League: n=410, vyšlo 42.0 %, model 30.8 % → +11.1 b.
- Favorit 16+ střel | liga Serie A: n=410, vyšlo 39.8 %, model 35.1 % → +4.6 b.
- Favorit 16+ střel | liga Süper Lig: n=332, vyšlo 42.5 %, model 35.3 % → +7.1 b.
- Favorit 16+ střel | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 27.6 %, model 28.3 % → -0.7 b.
- Favorit 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 43.6 %, model 52.8 % → -9.2 b.
- Favorit 2+ žluté | liga Bundesliga: n=315, vyšlo 53.3 %, model 55.3 % → -2.0 b.
- Favorit 2+ žluté | liga Eredivisie: n=340, vyšlo 42.4 %, model 46.7 % → -4.4 b.
- Favorit 2+ žluté | liga Jupiler Pro League: n=333, vyšlo 54.4 %, model 53.2 % → +1.1 b.
- Favorit 2+ žluté | liga La Liga: n=421, vyšlo 64.1 %, model 59.0 % → +5.2 b.
- Favorit 2+ žluté | liga Liga Portugal: n=322, vyšlo 67.1 %, model 66.3 % → +0.8 b.
- Favorit 2+ žluté | liga Ligue 1: n=324, vyšlo 55.2 %, model 53.0 % → +2.2 b.
- Favorit 2+ žluté | liga Premier League: n=410, vyšlo 52.7 %, model 51.7 % → +1.0 b.
- Favorit 2+ žluté | liga Serie A: n=410, vyšlo 47.3 %, model 50.4 % → -3.1 b.
- Favorit 2+ žluté | liga Süper Lig: n=332, vyšlo 61.7 %, model 61.4 % → +0.3 b.
- Favorit 2+ žluté | model ≥ 70 %: n=147, vyšlo 69.4 %, model 72.9 % → -3.5 b.
- Favorit 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 64.4 %, model 56.7 % → +7.7 b.
- Favorit 4+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 86.7 %, model 74.5 % → +12.2 b.
- Favorit 4+ rohy | liga Bundesliga: n=315, vyšlo 75.6 %, model 69.5 % → +6.0 b.
- Favorit 4+ rohy | liga Eredivisie: n=340, vyšlo 78.5 %, model 74.6 % → +4.0 b.
- Favorit 4+ rohy | liga Jupiler Pro League: n=333, vyšlo 81.1 %, model 71.7 % → +9.4 b.
- Favorit 4+ rohy | liga La Liga: n=421, vyšlo 74.1 %, model 69.9 % → +4.2 b.
- Favorit 4+ rohy | liga Liga Portugal: n=322, vyšlo 77.3 %, model 68.6 % → +8.8 b.
- Favorit 4+ rohy | liga Ligue 1: n=324, vyšlo 73.1 %, model 68.2 % → +4.9 b.
- Favorit 4+ rohy | liga Premier League: n=410, vyšlo 76.1 %, model 70.5 % → +5.6 b.
- Favorit 4+ rohy | liga Serie A: n=410, vyšlo 71.2 %, model 67.0 % → +4.3 b.
- Favorit 4+ rohy | liga Süper Lig: n=332, vyšlo 70.8 %, model 68.2 % → +2.6 b.
- Favorit 4+ rohy | model ≥ 70 %: n=1630, vyšlo 77.9 %, model 76.0 % → +1.8 b.
- Favorit 4+ rohy | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 65.0 %, model 65.7 % → -0.7 b.
- Favorit 5+ na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 77.9 %, model 57.9 % → +20.0 b.
- Favorit 5+ na bránu | liga Bundesliga: n=315, vyšlo 60.6 %, model 54.4 % → +6.3 b.
- Favorit 5+ na bránu | liga Eredivisie: n=340, vyšlo 67.6 %, model 61.9 % → +5.7 b.
- Favorit 5+ na bránu | liga Jupiler Pro League: n=333, vyšlo 60.1 %, model 48.6 % → +11.4 b.
- Favorit 5+ na bránu | liga La Liga: n=421, vyšlo 56.5 %, model 48.7 % → +7.8 b.
- Favorit 5+ na bránu | liga Liga Portugal: n=322, vyšlo 51.6 %, model 47.6 % → +4.0 b.
- Favorit 5+ na bránu | liga Ligue 1: n=324, vyšlo 58.3 %, model 47.8 % → +10.5 b.
- Favorit 5+ na bránu | liga Premier League: n=410, vyšlo 53.2 %, model 43.8 % → +9.4 b.
- Favorit 5+ na bránu | liga Serie A: n=410, vyšlo 55.9 %, model 46.8 % → +9.1 b.
- Favorit 5+ na bránu | liga Süper Lig: n=332, vyšlo 57.5 %, model 48.3 % → +9.3 b.
- Favorit 5+ na bránu | model ≥ 70 %: n=103, vyšlo 81.6 %, model 73.7 % → +7.9 b.
- Favorit 5+ na bránu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 42.1 %, model 43.2 % → -1.1 b.
- Favorit 5+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 76.1 %, model 60.5 % → +15.6 b.
- Favorit 5+ rohů | liga Bundesliga: n=315, vyšlo 65.4 %, model 54.5 % → +10.9 b.
- Favorit 5+ rohů | liga Eredivisie: n=340, vyšlo 65.6 %, model 60.7 % → +4.9 b.
- Favorit 5+ rohů | liga Jupiler Pro League: n=333, vyšlo 65.5 %, model 57.0 % → +8.4 b.
- Favorit 5+ rohů | liga La Liga: n=421, vyšlo 60.3 %, model 55.1 % → +5.3 b.
- Favorit 5+ rohů | liga Liga Portugal: n=322, vyšlo 64.6 %, model 53.3 % → +11.3 b.
- Favorit 5+ rohů | liga Ligue 1: n=324, vyšlo 58.3 %, model 52.9 % → +5.4 b.
- Favorit 5+ rohů | liga Premier League: n=410, vyšlo 62.0 %, model 55.5 % → +6.4 b.
- Favorit 5+ rohů | liga Serie A: n=410, vyšlo 58.0 %, model 51.5 % → +6.6 b.
- Favorit 5+ rohů | liga Süper Lig: n=332, vyšlo 56.9 %, model 52.8 % → +4.1 b.
- Favorit 5+ rohů | model ≥ 70 %: n=154, vyšlo 76.6 %, model 73.5 % → +3.1 b.
- Favorit 5+ rohů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 50.6 %, model 50.0 % → +0.6 b.
- Favorit 6+ na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 65.3 %, model 44.2 % → +21.1 b.
- Favorit 6+ na bránu | liga Bundesliga: n=315, vyšlo 47.9 %, model 40.6 % → +7.4 b.
- Favorit 6+ na bránu | liga Eredivisie: n=340, vyšlo 50.3 %, model 48.4 % → +1.9 b.
- Favorit 6+ na bránu | liga Jupiler Pro League: n=333, vyšlo 44.4 %, model 34.7 % → +9.7 b.
- Favorit 6+ na bránu | liga La Liga: n=421, vyšlo 44.2 %, model 35.0 % → +9.2 b.
- Favorit 6+ na bránu | liga Liga Portugal: n=322, vyšlo 36.6 %, model 33.7 % → +2.9 b.
- Favorit 6+ na bránu | liga Ligue 1: n=324, vyšlo 42.6 %, model 34.0 % → +8.6 b.
- Favorit 6+ na bránu | liga Premier League: n=410, vyšlo 40.7 %, model 30.1 % → +10.7 b.
- Favorit 6+ na bránu | liga Serie A: n=410, vyšlo 41.7 %, model 33.1 % → +8.6 b.
- Favorit 6+ na bránu | liga Süper Lig: n=332, vyšlo 44.6 %, model 34.6 % → +10.0 b.
- Favorit 6+ na bránu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 28.8 %, model 29.6 % → -0.9 b.
- Favorit 6+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 63.8 %, model 46.4 % → +17.4 b.
- Favorit 6+ rohů | liga Bundesliga: n=315, vyšlo 51.1 %, model 40.3 % → +10.8 b.
- Favorit 6+ rohů | liga Eredivisie: n=340, vyšlo 50.3 %, model 46.7 % → +3.6 b.
- Favorit 6+ rohů | liga Jupiler Pro League: n=333, vyšlo 49.5 %, model 42.8 % → +6.8 b.
- Favorit 6+ rohů | liga La Liga: n=421, vyšlo 47.3 %, model 40.9 % → +6.4 b.
- Favorit 6+ rohů | liga Liga Portugal: n=322, vyšlo 50.6 %, model 39.0 % → +11.6 b.
- Favorit 6+ rohů | liga Ligue 1: n=324, vyšlo 45.7 %, model 38.6 % → +7.1 b.
- Favorit 6+ rohů | liga Premier League: n=410, vyšlo 50.5 %, model 41.2 % → +9.3 b.
- Favorit 6+ rohů | liga Serie A: n=410, vyšlo 46.1 %, model 37.2 % → +8.9 b.
- Favorit 6+ rohů | liga Süper Lig: n=332, vyšlo 41.6 %, model 38.4 % → +3.1 b.
- Favorit 6+ rohů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 37.7 %, model 35.7 % → +2.0 b.
- Favorit pod 12,5 faulu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 70.4 %, model 59.1 % → +11.3 b.
- Favorit pod 12,5 faulu | liga Bundesliga: n=315, vyšlo 78.4 %, model 67.7 % → +10.7 b.
- Favorit pod 12,5 faulu | liga Eredivisie: n=340, vyšlo 72.9 %, model 67.5 % → +5.5 b.
- Favorit pod 12,5 faulu | liga Jupiler Pro League: n=333, vyšlo 69.1 %, model 61.9 % → +7.1 b.
- Favorit pod 12,5 faulu | liga La Liga: n=421, vyšlo 53.9 %, model 54.5 % → -0.6 b.
- Favorit pod 12,5 faulu | liga Liga Portugal: n=322, vyšlo 47.5 %, model 42.9 % → +4.6 b.
- Favorit pod 12,5 faulu | liga Ligue 1: n=324, vyšlo 56.8 %, model 53.8 % → +3.0 b.
- Favorit pod 12,5 faulu | liga Premier League: n=410, vyšlo 71.7 %, model 68.7 % → +3.0 b.
- Favorit pod 12,5 faulu | liga Serie A: n=410, vyšlo 55.1 %, model 52.1 % → +3.1 b.
- Favorit pod 12,5 faulu | liga Süper Lig: n=332, vyšlo 37.7 %, model 42.8 % → -5.2 b.
- Favorit pod 12,5 faulu | model ≥ 70 %: n=652, vyšlo 82.2 %, model 75.6 % → +6.6 b.
- Favorit pod 12,5 faulu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 50.3 %, model 54.8 % → -4.5 b.
- Na bránu celkem 8+ (nad 7,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 76.5 %, model 60.7 % → +15.8 b.
- Na bránu celkem 8+ (nad 7,5) | liga Bundesliga: n=315, vyšlo 72.1 %, model 64.7 % → +7.4 b.
- Na bránu celkem 8+ (nad 7,5) | liga Eredivisie: n=340, vyšlo 82.1 %, model 71.7 % → +10.4 b.
- Na bránu celkem 8+ (nad 7,5) | liga Jupiler Pro League: n=333, vyšlo 68.2 %, model 59.3 % → +8.8 b.
- Na bránu celkem 8+ (nad 7,5) | liga La Liga: n=421, vyšlo 68.6 %, model 58.3 % → +10.4 b.
- Na bránu celkem 8+ (nad 7,5) | liga Liga Portugal: n=322, vyšlo 58.4 %, model 53.9 % → +4.5 b.
- Na bránu celkem 8+ (nad 7,5) | liga Ligue 1: n=324, vyšlo 66.4 %, model 57.2 % → +9.2 b.
- Na bránu celkem 8+ (nad 7,5) | liga Premier League: n=410, vyšlo 63.7 %, model 53.3 % → +10.3 b.
- Na bránu celkem 8+ (nad 7,5) | liga Serie A: n=410, vyšlo 59.5 %, model 55.0 % → +4.5 b.
- Na bránu celkem 8+ (nad 7,5) | liga Süper Lig: n=332, vyšlo 64.5 %, model 57.1 % → +7.3 b.
- Na bránu celkem 8+ (nad 7,5) | model ≥ 70 %: n=390, vyšlo 82.8 %, model 73.9 % → +9.0 b.
- Na bránu celkem 8+ (nad 7,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 60.7 %, model 57.2 % → +3.5 b.
- Outsider 11+ faulů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 59.8 %, model 61.6 % → -1.7 b.
- Outsider 11+ faulů | liga Bundesliga: n=315, vyšlo 44.1 %, model 52.2 % → -8.1 b.
- Outsider 11+ faulů | liga Eredivisie: n=340, vyšlo 55.6 %, model 52.4 % → +3.2 b.
- Outsider 11+ faulů | liga Jupiler Pro League: n=333, vyšlo 62.8 %, model 57.4 % → +5.3 b.
- Outsider 11+ faulů | liga La Liga: n=421, vyšlo 70.5 %, model 66.6 % → +4.0 b.
- Outsider 11+ faulů | liga Liga Portugal: n=322, vyšlo 82.3 %, model 75.5 % → +6.8 b.
- Outsider 11+ faulů | liga Ligue 1: n=324, vyšlo 62.0 %, model 63.8 % → -1.8 b.
- Outsider 11+ faulů | liga Premier League: n=410, vyšlo 59.3 %, model 53.8 % → +5.4 b.
- Outsider 11+ faulů | liga Serie A: n=410, vyšlo 66.3 %, model 66.3 % → +0.1 b.
- Outsider 11+ faulů | liga Süper Lig: n=332, vyšlo 72.9 %, model 70.9 % → +2.0 b.
- Outsider 11+ faulů | model ≥ 70 %: n=949, vyšlo 81.1 %, model 76.9 % → +4.2 b.
- Outsider 11+ faulů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 68.3 %, model 63.6 % → +4.7 b.
- Outsider 13+ faulů | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 39.2 %, model 43.1 % → -3.9 b.
- Outsider 13+ faulů | liga Bundesliga: n=315, vyšlo 24.8 %, model 33.3 % → -8.5 b.
- Outsider 13+ faulů | liga Eredivisie: n=340, vyšlo 36.2 %, model 33.5 % → +2.7 b.
- Outsider 13+ faulů | liga Jupiler Pro League: n=333, vyšlo 37.2 %, model 38.3 % → -1.1 b.
- Outsider 13+ faulů | liga La Liga: n=421, vyšlo 52.3 %, model 48.1 % → +4.2 b.
- Outsider 13+ faulů | liga Liga Portugal: n=322, vyšlo 64.0 %, model 58.9 % → +5.1 b.
- Outsider 13+ faulů | liga Ligue 1: n=324, vyšlo 42.9 %, model 44.9 % → -2.0 b.
- Outsider 13+ faulů | liga Premier League: n=410, vyšlo 36.3 %, model 34.8 % → +1.6 b.
- Outsider 13+ faulů | liga Serie A: n=410, vyšlo 46.1 %, model 48.5 % → -2.4 b.
- Outsider 13+ faulů | liga Süper Lig: n=332, vyšlo 55.1 %, model 53.2 % → +1.9 b.
- Outsider 13+ faulů | model ≥ 70 %: n=82, vyšlo 84.1 %, model 72.9 % → +11.3 b.
- Outsider 13+ faulů | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 47.6 %, model 45.4 % → +2.2 b.
- Outsider 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 60.9 %, model 57.9 % → +3.0 b.
- Outsider 2+ žluté | liga Bundesliga: n=315, vyšlo 57.8 %, model 55.3 % → +2.5 b.
- Outsider 2+ žluté | liga Eredivisie: n=340, vyšlo 54.4 %, model 47.1 % → +7.3 b.
- Outsider 2+ žluté | liga Jupiler Pro League: n=333, vyšlo 65.2 %, model 56.0 % → +9.1 b.
- Outsider 2+ žluté | liga La Liga: n=421, vyšlo 71.0 %, model 61.8 % → +9.2 b.
- Outsider 2+ žluté | liga Liga Portugal: n=322, vyšlo 75.8 %, model 68.5 % → +7.3 b.
- Outsider 2+ žluté | liga Ligue 1: n=324, vyšlo 59.0 %, model 53.2 % → +5.7 b.
- Outsider 2+ žluté | liga Premier League: n=410, vyšlo 67.8 %, model 55.1 % → +12.7 b.
- Outsider 2+ žluté | liga Serie A: n=410, vyšlo 62.2 %, model 54.5 % → +7.6 b.
- Outsider 2+ žluté | liga Süper Lig: n=332, vyšlo 69.9 %, model 63.3 % → +6.6 b.
- Outsider 2+ žluté | model ≥ 70 %: n=274, vyšlo 74.5 %, model 73.0 % → +1.4 b.
- Outsider 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 66.6 %, model 56.9 % → +9.7 b.
- Outsider 3+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 58.7 %, model 71.5 % → -12.9 b.
- Outsider 3+ rohy | liga Bundesliga: n=315, vyšlo 72.4 %, model 79.3 % → -6.9 b.
- Outsider 3+ rohy | liga Eredivisie: n=340, vyšlo 75.3 %, model 78.4 % → -3.1 b.
- Outsider 3+ rohy | liga Jupiler Pro League: n=333, vyšlo 75.7 %, model 79.0 % → -3.3 b.
- Outsider 3+ rohy | liga La Liga: n=421, vyšlo 73.4 %, model 77.1 % → -3.7 b.
- Outsider 3+ rohy | liga Liga Portugal: n=322, vyšlo 64.6 %, model 71.0 % → -6.4 b.
- Outsider 3+ rohy | liga Ligue 1: n=324, vyšlo 66.4 %, model 76.3 % → -9.9 b.
- Outsider 3+ rohy | liga Premier League: n=410, vyšlo 74.9 %, model 78.1 % → -3.2 b.
- Outsider 3+ rohy | liga Serie A: n=410, vyšlo 64.6 %, model 72.5 % → -7.9 b.
- Outsider 3+ rohy | liga Süper Lig: n=332, vyšlo 69.0 %, model 77.3 % → -8.4 b.
- Outsider 3+ rohy | model ≥ 70 %: n=2657, vyšlo 72.8 %, model 79.0 % → -6.2 b.
- Outsider 3+ rohy | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 77.3 %, model 79.2 % → -1.9 b.
- Outsider pod 10,5 střely | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 65.4 %, model 48.9 % → +16.5 b.
- Outsider pod 10,5 střely | liga Bundesliga: n=315, vyšlo 44.1 %, model 35.3 % → +8.9 b.
- Outsider pod 10,5 střely | liga Eredivisie: n=340, vyšlo 40.0 %, model 34.2 % → +5.8 b.
- Outsider pod 10,5 střely | liga Jupiler Pro League: n=333, vyšlo 43.2 %, model 37.7 % → +5.5 b.
- Outsider pod 10,5 střely | liga La Liga: n=421, vyšlo 53.4 %, model 43.2 % → +10.3 b.
- Outsider pod 10,5 střely | liga Liga Portugal: n=322, vyšlo 54.7 %, model 49.6 % → +5.1 b.
- Outsider pod 10,5 střely | liga Ligue 1: n=324, vyšlo 54.9 %, model 43.0 % → +12.0 b.
- Outsider pod 10,5 střely | liga Premier League: n=410, vyšlo 48.3 %, model 44.6 % → +3.7 b.
- Outsider pod 10,5 střely | liga Serie A: n=410, vyšlo 52.9 %, model 43.4 % → +9.5 b.
- Outsider pod 10,5 střely | liga Süper Lig: n=332, vyšlo 47.6 %, model 39.4 % → +8.2 b.
- Outsider pod 10,5 střely | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 39.0 %, model 36.4 % → +2.6 b.
- Outsider pod 3,5 na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 63.8 %, model 52.9 % → +10.9 b.
- Outsider pod 3,5 na bránu | liga Bundesliga: n=315, vyšlo 47.3 %, model 41.6 % → +5.8 b.
- Outsider pod 3,5 na bránu | liga Eredivisie: n=340, vyšlo 44.1 %, model 37.0 % → +7.1 b.
- Outsider pod 3,5 na bránu | liga Jupiler Pro League: n=333, vyšlo 49.5 %, model 44.6 % → +4.9 b.
- Outsider pod 3,5 na bránu | liga La Liga: n=421, vyšlo 51.3 %, model 46.7 % → +4.6 b.
- Outsider pod 3,5 na bránu | liga Liga Portugal: n=322, vyšlo 54.0 %, model 53.2 % → +0.8 b.
- Outsider pod 3,5 na bránu | liga Ligue 1: n=324, vyšlo 53.1 %, model 47.7 % → +5.4 b.
- Outsider pod 3,5 na bránu | liga Premier League: n=410, vyšlo 53.9 %, model 49.6 % → +4.3 b.
- Outsider pod 3,5 na bránu | liga Serie A: n=410, vyšlo 57.3 %, model 50.1 % → +7.3 b.
- Outsider pod 3,5 na bránu | liga Süper Lig: n=332, vyšlo 52.7 %, model 48.1 % → +4.6 b.
- Outsider pod 3,5 na bránu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 43.4 %, model 42.4 % → +1.0 b.
- Outsider pod 4,5 rohu | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 75.2 %, model 62.4 % → +12.8 b.
- Outsider pod 4,5 rohu | liga Bundesliga: n=315, vyšlo 63.2 %, model 51.9 % → +11.3 b.
- Outsider pod 4,5 rohu | liga Eredivisie: n=340, vyšlo 55.6 %, model 52.9 % → +2.7 b.
- Outsider pod 4,5 rohu | liga Jupiler Pro League: n=333, vyšlo 56.8 %, model 52.4 % → +4.4 b.
- Outsider pod 4,5 rohu | liga La Liga: n=421, vyšlo 60.8 %, model 54.9 % → +5.9 b.
- Outsider pod 4,5 rohu | liga Liga Portugal: n=322, vyšlo 65.5 %, model 63.0 % → +2.5 b.
- Outsider pod 4,5 rohu | liga Ligue 1: n=324, vyšlo 63.3 %, model 56.1 % → +7.2 b.
- Outsider pod 4,5 rohu | liga Premier League: n=410, vyšlo 59.3 %, model 53.8 % → +5.5 b.
- Outsider pod 4,5 rohu | liga Serie A: n=410, vyšlo 67.6 %, model 61.4 % → +6.2 b.
- Outsider pod 4,5 rohu | liga Süper Lig: n=332, vyšlo 63.9 %, model 54.9 % → +9.0 b.
- Outsider pod 4,5 rohu | model ≥ 70 %: n=281, vyšlo 74.4 %, model 74.5 % → -0.1 b.
- Outsider pod 4,5 rohu | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 53.7 %, model 52.0 % → +1.7 b.
- Rohy celkem 10+ (nad 9,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 54.0 %, model 47.0 % → +7.0 b.
- Rohy celkem 10+ (nad 9,5) | liga Bundesliga: n=315, vyšlo 51.4 %, model 49.1 % → +2.3 b.
- Rohy celkem 10+ (nad 9,5) | liga Eredivisie: n=340, vyšlo 54.7 %, model 52.8 % → +1.9 b.
- Rohy celkem 10+ (nad 9,5) | liga Jupiler Pro League: n=333, vyšlo 57.1 %, model 50.4 % → +6.7 b.
- Rohy celkem 10+ (nad 9,5) | liga La Liga: n=421, vyšlo 50.6 %, model 47.7 % → +2.9 b.
- Rohy celkem 10+ (nad 9,5) | liga Liga Portugal: n=322, vyšlo 50.9 %, model 41.6 % → +9.3 b.
- Rohy celkem 10+ (nad 9,5) | liga Ligue 1: n=324, vyšlo 47.5 %, model 45.4 % → +2.1 b.
- Rohy celkem 10+ (nad 9,5) | liga Premier League: n=410, vyšlo 56.1 %, model 48.5 % → +7.6 b.
- Rohy celkem 10+ (nad 9,5) | liga Serie A: n=410, vyšlo 42.9 %, model 41.3 % → +1.6 b.
- Rohy celkem 10+ (nad 9,5) | liga Süper Lig: n=332, vyšlo 45.8 %, model 46.1 % → -0.3 b.
- Rohy celkem 10+ (nad 9,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 46.3 %, model 46.0 % → +0.3 b.
- Rohy celkem 11+ (nad 10,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 42.8 %, model 38.0 % → +4.8 b.
- Rohy celkem 11+ (nad 10,5) | liga Bundesliga: n=315, vyšlo 39.0 %, model 40.0 % → -1.0 b.
- Rohy celkem 11+ (nad 10,5) | liga Eredivisie: n=340, vyšlo 45.0 %, model 43.7 % → +1.3 b.
- Rohy celkem 11+ (nad 10,5) | liga Jupiler Pro League: n=333, vyšlo 44.7 %, model 41.3 % → +3.5 b.
- Rohy celkem 11+ (nad 10,5) | liga La Liga: n=421, vyšlo 39.2 %, model 38.7 % → +0.5 b.
- Rohy celkem 11+ (nad 10,5) | liga Liga Portugal: n=322, vyšlo 39.1 %, model 32.8 % → +6.4 b.
- Rohy celkem 11+ (nad 10,5) | liga Ligue 1: n=324, vyšlo 35.2 %, model 36.4 % → -1.2 b.
- Rohy celkem 11+ (nad 10,5) | liga Premier League: n=410, vyšlo 42.0 %, model 39.4 % → +2.6 b.
- Rohy celkem 11+ (nad 10,5) | liga Serie A: n=410, vyšlo 32.9 %, model 32.5 % → +0.5 b.
- Rohy celkem 11+ (nad 10,5) | liga Süper Lig: n=332, vyšlo 36.1 %, model 37.0 % → -0.9 b.
- Rohy celkem 11+ (nad 10,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 35.4 %, model 37.0 % → -1.6 b.
- Rohy celkem 8+ (nad 7,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 74.4 %, model 66.5 % → +7.9 b.
- Rohy celkem 8+ (nad 7,5) | liga Bundesliga: n=315, vyšlo 74.6 %, model 68.3 % → +6.3 b.
- Rohy celkem 8+ (nad 7,5) | liga Eredivisie: n=340, vyšlo 80.3 %, model 71.5 % → +8.8 b.
- Rohy celkem 8+ (nad 7,5) | liga Jupiler Pro League: n=333, vyšlo 79.9 %, model 69.5 % → +10.4 b.
- Rohy celkem 8+ (nad 7,5) | liga La Liga: n=421, vyšlo 71.0 %, model 67.1 % → +3.9 b.
- Rohy celkem 8+ (nad 7,5) | liga Liga Portugal: n=322, vyšlo 70.2 %, model 61.7 % → +8.5 b.
- Rohy celkem 8+ (nad 7,5) | liga Ligue 1: n=324, vyšlo 67.3 %, model 65.1 % → +2.2 b.
- Rohy celkem 8+ (nad 7,5) | liga Premier League: n=410, vyšlo 75.9 %, model 67.8 % → +8.1 b.
- Rohy celkem 8+ (nad 7,5) | liga Serie A: n=410, vyšlo 67.1 %, model 61.4 % → +5.7 b.
- Rohy celkem 8+ (nad 7,5) | liga Süper Lig: n=332, vyšlo 66.9 %, model 65.8 % → +1.1 b.
- Rohy celkem 8+ (nad 7,5) | model ≥ 70 %: n=960, vyšlo 77.8 %, model 73.5 % → +4.3 b.
- Rohy celkem 8+ (nad 7,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 68.5 %, model 65.6 % → +3.0 b.
- Rohy celkem 9+ (nad 8,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 64.7 %, model 56.7 % → +8.1 b.
- Rohy celkem 9+ (nad 8,5) | liga Bundesliga: n=315, vyšlo 61.9 %, model 58.7 % → +3.2 b.
- Rohy celkem 9+ (nad 8,5) | liga Eredivisie: n=340, vyšlo 70.0 %, model 62.2 % → +7.8 b.
- Rohy celkem 9+ (nad 8,5) | liga Jupiler Pro League: n=333, vyšlo 67.3 %, model 60.0 % → +7.3 b.
- Rohy celkem 9+ (nad 8,5) | liga La Liga: n=421, vyšlo 61.5 %, model 57.4 % → +4.2 b.
- Rohy celkem 9+ (nad 8,5) | liga Liga Portugal: n=322, vyšlo 61.8 %, model 51.4 % → +10.4 b.
- Rohy celkem 9+ (nad 8,5) | liga Ligue 1: n=324, vyšlo 57.4 %, model 55.1 % → +2.3 b.
- Rohy celkem 9+ (nad 8,5) | liga Premier League: n=410, vyšlo 67.3 %, model 58.1 % → +9.2 b.
- Rohy celkem 9+ (nad 8,5) | liga Serie A: n=410, vyšlo 54.4 %, model 51.1 % → +3.3 b.
- Rohy celkem 9+ (nad 8,5) | liga Süper Lig: n=332, vyšlo 55.7 %, model 55.8 % → -0.1 b.
- Rohy celkem 9+ (nad 8,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 57.6 %, model 55.7 % → +1.9 b.
- Rohy celkem pod 10,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 57.2 %, model 62.0 % → -4.8 b.
- Rohy celkem pod 10,5 | liga Bundesliga: n=315, vyšlo 61.0 %, model 60.0 % → +1.0 b.
- Rohy celkem pod 10,5 | liga Eredivisie: n=340, vyšlo 55.0 %, model 56.3 % → -1.3 b.
- Rohy celkem pod 10,5 | liga Jupiler Pro League: n=333, vyšlo 55.3 %, model 58.7 % → -3.5 b.
- Rohy celkem pod 10,5 | liga La Liga: n=421, vyšlo 60.8 %, model 61.3 % → -0.5 b.
- Rohy celkem pod 10,5 | liga Liga Portugal: n=322, vyšlo 60.9 %, model 67.2 % → -6.4 b.
- Rohy celkem pod 10,5 | liga Ligue 1: n=324, vyšlo 64.8 %, model 63.6 % → +1.2 b.
- Rohy celkem pod 10,5 | liga Premier League: n=410, vyšlo 58.0 %, model 60.6 % → -2.6 b.
- Rohy celkem pod 10,5 | liga Serie A: n=410, vyšlo 67.1 %, model 67.5 % → -0.5 b.
- Rohy celkem pod 10,5 | liga Süper Lig: n=332, vyšlo 63.9 %, model 63.0 % → +0.9 b.
- Rohy celkem pod 10,5 | model ≥ 70 %: n=433, vyšlo 67.7 %, model 73.4 % → -5.8 b.
- Rohy celkem pod 10,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 64.6 %, model 63.0 % → +1.6 b.
- Rohy celkem pod 11,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 67.4 %, model 70.0 % → -2.7 b.
- Rohy celkem pod 11,5 | liga Bundesliga: n=315, vyšlo 69.5 %, model 68.2 % → +1.4 b.
- Rohy celkem pod 11,5 | liga Eredivisie: n=340, vyšlo 66.2 %, model 64.7 % → +1.5 b.
- Rohy celkem pod 11,5 | liga Jupiler Pro League: n=333, vyšlo 68.2 %, model 67.0 % → +1.2 b.
- Rohy celkem pod 11,5 | liga La Liga: n=421, vyšlo 69.8 %, model 69.4 % → +0.4 b.
- Rohy celkem pod 11,5 | liga Liga Portugal: n=322, vyšlo 74.5 %, model 74.9 % → -0.3 b.
- Rohy celkem pod 11,5 | liga Ligue 1: n=324, vyšlo 73.1 %, model 71.6 % → +1.6 b.
- Rohy celkem pod 11,5 | liga Premier League: n=410, vyšlo 69.5 %, model 68.8 % → +0.7 b.
- Rohy celkem pod 11,5 | liga Serie A: n=410, vyšlo 77.3 %, model 75.1 % → +2.2 b.
- Rohy celkem pod 11,5 | liga Süper Lig: n=332, vyšlo 75.0 %, model 71.0 % → +4.0 b.
- Rohy celkem pod 11,5 | model ≥ 70 %: n=1652, vyšlo 75.8 %, model 75.2 % → +0.6 b.
- Rohy celkem pod 11,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 75.1 %, model 71.0 % → +4.1 b.
- Střely celkem 22+ (nad 21,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 83.9 %, model 68.7 % → +15.2 b.
- Střely celkem 22+ (nad 21,5) | liga Bundesliga: n=315, vyšlo 83.8 %, model 71.8 % → +12.0 b.
- Střely celkem 22+ (nad 21,5) | liga Eredivisie: n=340, vyšlo 89.7 %, model 77.2 % → +12.5 b.
- Střely celkem 22+ (nad 21,5) | liga Jupiler Pro League: n=333, vyšlo 82.3 %, model 69.7 % → +12.6 b.
- Střely celkem 22+ (nad 21,5) | liga La Liga: n=421, vyšlo 75.5 %, model 65.2 % → +10.4 b.
- Střely celkem 22+ (nad 21,5) | liga Liga Portugal: n=322, vyšlo 70.8 %, model 61.2 % → +9.6 b.
- Střely celkem 22+ (nad 21,5) | liga Ligue 1: n=324, vyšlo 75.0 %, model 64.0 % → +11.0 b.
- Střely celkem 22+ (nad 21,5) | liga Premier League: n=410, vyšlo 79.3 %, model 63.2 % → +16.0 b.
- Střely celkem 22+ (nad 21,5) | liga Serie A: n=410, vyšlo 72.0 %, model 66.2 % → +5.8 b.
- Střely celkem 22+ (nad 21,5) | liga Süper Lig: n=332, vyšlo 75.6 %, model 68.6 % → +7.0 b.
- Střely celkem 22+ (nad 21,5) | model ≥ 70 %: n=1166, vyšlo 88.9 %, model 75.9 % → +13.0 b.
- Střely celkem 22+ (nad 21,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 72.7 %, model 66.0 % → +6.7 b.
- Střely celkem 25+ (nad 24,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 66.3 %, model 54.7 % → +11.6 b.
- Střely celkem 25+ (nad 24,5) | liga Bundesliga: n=315, vyšlo 65.4 %, model 58.4 % → +7.0 b.
- Střely celkem 25+ (nad 24,5) | liga Eredivisie: n=340, vyšlo 75.0 %, model 64.7 % → +10.3 b.
- Střely celkem 25+ (nad 24,5) | liga Jupiler Pro League: n=333, vyšlo 70.0 %, model 55.7 % → +14.2 b.
- Střely celkem 25+ (nad 24,5) | liga La Liga: n=421, vyšlo 57.7 %, model 50.6 % → +7.1 b.
- Střely celkem 25+ (nad 24,5) | liga Liga Portugal: n=322, vyšlo 50.6 %, model 46.1 % → +4.5 b.
- Střely celkem 25+ (nad 24,5) | liga Ligue 1: n=324, vyšlo 55.2 %, model 49.2 % → +6.0 b.
- Střely celkem 25+ (nad 24,5) | liga Premier League: n=410, vyšlo 57.6 %, model 48.5 % → +9.1 b.
- Střely celkem 25+ (nad 24,5) | liga Serie A: n=410, vyšlo 52.7 %, model 51.8 % → +0.9 b.
- Střely celkem 25+ (nad 24,5) | liga Süper Lig: n=332, vyšlo 60.8 %, model 54.4 % → +6.4 b.
- Střely celkem 25+ (nad 24,5) | model ≥ 70 %: n=147, vyšlo 86.4 %, model 74.2 % → +12.2 b.
- Střely celkem 25+ (nad 24,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 54.8 %, model 51.6 % → +3.2 b.
- Žluté celkem 3+ (nad 2,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 67.0 %, model 69.2 % → -2.2 b.
- Žluté celkem 3+ (nad 2,5) | liga Bundesliga: n=315, vyšlo 71.7 %, model 69.4 % → +2.3 b.
- Žluté celkem 3+ (nad 2,5) | liga Eredivisie: n=340, vyšlo 62.4 %, model 59.6 % → +2.8 b.
- Žluté celkem 3+ (nad 2,5) | liga Jupiler Pro League: n=333, vyšlo 73.6 %, model 68.6 % → +5.0 b.
- Žluté celkem 3+ (nad 2,5) | liga La Liga: n=421, vyšlo 82.4 %, model 74.9 % → +7.5 b.
- Žluté celkem 3+ (nad 2,5) | liga Liga Portugal: n=322, vyšlo 83.9 %, model 81.5 % → +2.4 b.
- Žluté celkem 3+ (nad 2,5) | liga Ligue 1: n=324, vyšlo 74.4 %, model 66.9 % → +7.5 b.
- Žluté celkem 3+ (nad 2,5) | liga Premier League: n=410, vyšlo 73.2 %, model 67.3 % → +5.8 b.
- Žluté celkem 3+ (nad 2,5) | liga Serie A: n=410, vyšlo 73.4 %, model 66.1 % → +7.3 b.
- Žluté celkem 3+ (nad 2,5) | liga Süper Lig: n=332, vyšlo 79.5 %, model 76.7 % → +2.9 b.
- Žluté celkem 3+ (nad 2,5) | model ≥ 70 %: n=1670, vyšlo 79.8 %, model 76.7 % → +3.0 b.
- Žluté celkem 3+ (nad 2,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 78.9 %, model 70.7 % → +8.2 b.
- Žluté celkem 4+ (nad 3,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 44.8 %, model 51.7 % → -6.9 b.
- Žluté celkem 4+ (nad 3,5) | liga Bundesliga: n=315, vyšlo 50.2 %, model 51.6 % → -1.4 b.
- Žluté celkem 4+ (nad 3,5) | liga Eredivisie: n=340, vyšlo 39.4 %, model 40.5 % → -1.1 b.
- Žluté celkem 4+ (nad 3,5) | liga Jupiler Pro League: n=333, vyšlo 53.5 %, model 50.7 % → +2.8 b.
- Žluté celkem 4+ (nad 3,5) | liga La Liga: n=421, vyšlo 65.6 %, model 58.3 % → +7.2 b.
- Žluté celkem 4+ (nad 3,5) | liga Liga Portugal: n=322, vyšlo 70.8 %, model 67.4 % → +3.4 b.
- Žluté celkem 4+ (nad 3,5) | liga Ligue 1: n=324, vyšlo 52.8 %, model 48.6 % → +4.2 b.
- Žluté celkem 4+ (nad 3,5) | liga Premier League: n=410, vyšlo 57.1 %, model 49.1 % → +8.0 b.
- Žluté celkem 4+ (nad 3,5) | liga Serie A: n=410, vyšlo 48.8 %, model 47.8 % → +1.0 b.
- Žluté celkem 4+ (nad 3,5) | liga Süper Lig: n=332, vyšlo 59.3 %, model 60.8 % → -1.5 b.
- Žluté celkem 4+ (nad 3,5) | model ≥ 70 %: n=162, vyšlo 67.9 %, model 73.1 % → -5.2 b.
- Žluté celkem 4+ (nad 3,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 61.5 %, model 53.5 % → +8.0 b.
- Žluté celkem 5+ (nad 4,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 27.3 %, model 35.9 % → -8.6 b.
- Žluté celkem 5+ (nad 4,5) | liga Bundesliga: n=315, vyšlo 31.4 %, model 35.4 % → -4.0 b.
- Žluté celkem 5+ (nad 4,5) | liga Eredivisie: n=340, vyšlo 23.5 %, model 25.3 % → -1.7 b.
- Žluté celkem 5+ (nad 4,5) | liga Jupiler Pro League: n=333, vyšlo 38.1 %, model 34.6 % → +3.5 b.
- Žluté celkem 5+ (nad 4,5) | liga La Liga: n=421, vyšlo 46.1 %, model 42.2 % → +3.9 b.
- Žluté celkem 5+ (nad 4,5) | liga Liga Portugal: n=322, vyšlo 54.3 %, model 52.4 % → +2.0 b.
- Žluté celkem 5+ (nad 4,5) | liga Ligue 1: n=324, vyšlo 30.6 %, model 32.6 % → -2.0 b.
- Žluté celkem 5+ (nad 4,5) | liga Premier League: n=410, vyšlo 34.6 %, model 33.0 % → +1.6 b.
- Žluté celkem 5+ (nad 4,5) | liga Serie A: n=410, vyšlo 29.8 %, model 31.8 % → -2.1 b.
- Žluté celkem 5+ (nad 4,5) | liga Süper Lig: n=332, vyšlo 40.7 %, model 45.0 % → -4.3 b.
- Žluté celkem 5+ (nad 4,5) | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 43.5 %, model 37.7 % → +5.9 b.
- Žluté celkem pod 4,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 72.7 %, model 64.1 % → +8.6 b.
- Žluté celkem pod 4,5 | liga Bundesliga: n=315, vyšlo 68.6 %, model 64.6 % → +4.0 b.
- Žluté celkem pod 4,5 | liga Eredivisie: n=340, vyšlo 76.5 %, model 74.7 % → +1.7 b.
- Žluté celkem pod 4,5 | liga Jupiler Pro League: n=333, vyšlo 61.9 %, model 65.4 % → -3.5 b.
- Žluté celkem pod 4,5 | liga La Liga: n=421, vyšlo 53.9 %, model 57.8 % → -3.9 b.
- Žluté celkem pod 4,5 | liga Liga Portugal: n=322, vyšlo 45.7 %, model 47.6 % → -2.0 b.
- Žluté celkem pod 4,5 | liga Ligue 1: n=324, vyšlo 69.4 %, model 67.4 % → +2.0 b.
- Žluté celkem pod 4,5 | liga Premier League: n=410, vyšlo 65.4 %, model 67.0 % → -1.6 b.
- Žluté celkem pod 4,5 | liga Serie A: n=410, vyšlo 70.2 %, model 68.2 % → +2.1 b.
- Žluté celkem pod 4,5 | liga Süper Lig: n=332, vyšlo 59.3 %, model 55.0 % → +4.3 b.
- Žluté celkem pod 4,5 | model ≥ 70 %: n=873, vyšlo 76.1 %, model 75.5 % → +0.5 b.
- Žluté celkem pod 4,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 56.5 %, model 62.3 % → -5.9 b.
- Žluté celkem pod 5,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=757, vyšlo 83.5 %, model 76.5 % → +7.0 b.
- Žluté celkem pod 5,5 | liga Bundesliga: n=315, vyšlo 84.1 %, model 77.3 % → +6.9 b.
- Žluté celkem pod 5,5 | liga Eredivisie: n=340, vyšlo 86.8 %, model 85.3 % → +1.4 b.
- Žluté celkem pod 5,5 | liga Jupiler Pro League: n=333, vyšlo 79.9 %, model 77.9 % → +1.9 b.
- Žluté celkem pod 5,5 | liga La Liga: n=421, vyšlo 68.4 %, model 71.5 % → -3.1 b.
- Žluté celkem pod 5,5 | liga Liga Portugal: n=322, vyšlo 63.4 %, model 61.7 % → +1.7 b.
- Žluté celkem pod 5,5 | liga Ligue 1: n=324, vyšlo 84.3 %, model 79.6 % → +4.6 b.
- Žluté celkem pod 5,5 | liga Premier League: n=410, vyšlo 79.0 %, model 79.3 % → -0.3 b.
- Žluté celkem pod 5,5 | liga Serie A: n=410, vyšlo 84.1 %, model 80.2 % → +3.9 b.
- Žluté celkem pod 5,5 | liga Süper Lig: n=332, vyšlo 70.8 %, model 68.8 % → +2.0 b.
- Žluté celkem pod 5,5 | model ≥ 70 %: n=2423, vyšlo 81.3 %, model 79.9 % → +1.4 b.
- Žluté celkem pod 5,5 | vyrovnaný zápas (favorit < 45 %): n=779, vyšlo 73.6 %, model 75.1 % → -1.5 b.

## Simulace tiketů (nohy z různých zápasů téhož dne, šance = skutečná úspěšnost typu nohy)
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 2 nohy, nohy ~1,45–1,8: tiketů 123, vyšlo 50 % (čekáno 42 %) → férový kurz tiketu ~2.0
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 2 nohy, nohy ~1,1–1,45: tiketů 123, vyšlo 76 % (čekáno 75 %) → férový kurz tiketu ~1.3
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 3 nohy, nohy ~1,45–1,8: tiketů 104, vyšlo 35 % (čekáno 27 %) → férový kurz tiketu ~2.9
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 3 nohy, nohy ~1,1–1,45: tiketů 104, vyšlo 61 % (čekáno 64 %) → férový kurz tiketu ~1.7
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 4 nohy, nohy ~1,45–1,8: tiketů 82, vyšlo 27 % (čekáno 17 %) → férový kurz tiketu ~3.7
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 4 nohy, nohy ~1,1–1,45: tiketů 82, vyšlo 51 % (čekáno 55 %) → férový kurz tiketu ~2.0
- karty/fauly ve vyrovnaném zápase | 2 nohy, nohy ~1,45–1,8: tiketů 129, vyšlo 72 % (čekáno 45 %) → férový kurz tiketu ~1.4
- karty/fauly ve vyrovnaném zápase | 2 nohy, nohy ~1,1–1,45: tiketů 129, vyšlo 70 % (čekáno 60 %) → férový kurz tiketu ~1.4
- karty/fauly ve vyrovnaném zápase | 3 nohy, nohy ~1,45–1,8: tiketů 103, vyšlo 60 % (čekáno 31 %) → férový kurz tiketu ~1.7
- karty/fauly ve vyrovnaném zápase | 3 nohy, nohy ~1,1–1,45: tiketů 103, vyšlo 59 % (čekáno 47 %) → férový kurz tiketu ~1.7
- karty/fauly ve vyrovnaném zápase | 4 nohy, nohy ~1,45–1,8: tiketů 87, vyšlo 45 % (čekáno 20 %) → férový kurz tiketu ~2.2
- karty/fauly ve vyrovnaném zápase | 4 nohy, nohy ~1,1–1,45: tiketů 87, vyšlo 49 % (čekáno 36 %) → férový kurz tiketu ~2.0
- mix obou | 2 nohy, nohy ~1,45–1,8: tiketů 168, vyšlo 48 % (čekáno 37 %) → férový kurz tiketu ~2.1
- mix obou | 2 nohy, nohy ~1,1–1,45: tiketů 168, vyšlo 64 % (čekáno 60 %) → férový kurz tiketu ~1.6
- mix obou | 3 nohy, nohy ~1,45–1,8: tiketů 139, vyšlo 38 % (čekáno 23 %) → férový kurz tiketu ~2.6
- mix obou | 3 nohy, nohy ~1,1–1,45: tiketů 139, vyšlo 52 % (čekáno 47 %) → férový kurz tiketu ~1.9
- mix obou | 4 nohy, nohy ~1,45–1,8: tiketů 120, vyšlo 32 % (čekáno 14 %) → férový kurz tiketu ~3.2
- mix obou | 4 nohy, nohy ~1,1–1,45: tiketů 120, vyšlo 50 % (čekáno 37 %) → férový kurz tiketu ~2.0
