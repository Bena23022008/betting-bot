# Zpětný test – týmové trhy: rohy, žluté, fauly, střely, na bránu (football-data.co.uk, 9 lig, 2 sezóny)

Zápasů v testu: 3305. Šance jen z dřívějších zápasů sezóny (≥ 6 zápasů obou týmů).

## Rohy celkem 8+ (nad 7,5) – v realitě 73 %
- A útok+obrana · Poisson: Brier 0.1973, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1995, n=3305
- A útok+obrana · NB(r=12): Brier 0.2005, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=159, předpověď 56.8 %, vyšlo 64.2 %
  60–70 %: n=770, předpověď 66.0 %, vyšlo 66.9 %
  70–80 %: n=1635, předpověď 75.1 %, vyšlo 73.5 %
  80–90 %: n=712, předpověď 83.2 %, vyšlo 79.1 %

## Rohy celkem 9+ (nad 8,5) – v realitě 62 %
- A útok+obrana · Poisson: Brier 0.2344, n=3305
- A útok+obrana · NB(r=12): Brier 0.2361, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2372, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  40–50 %: n=309, předpověď 46.2 %, vyšlo 52.8 %
  50–60 %: n=937, předpověď 55.6 %, vyšlo 58.4 %
  60–70 %: n=1379, předpověď 64.8 %, vyšlo 63.9 %
  70–80 %: n=600, předpověď 73.6 %, vyšlo 68.7 %
  80–90 %: n=46, předpověď 82.5 %, vyšlo 73.9 %

## Rohy celkem 10+ (nad 9,5) – v realitě 51 %
- A útok+obrana · NB(r=12): Brier 0.2501, n=3305
- A útok+obrana · Poisson: Brier 0.2507, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2525, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  30–40 %: n=541, předpověď 36.5 %, vyšlo 43.6 %
  40–50 %: n=1576, předpověď 45.4 %, vyšlo 50.5 %
  50–60 %: n=1067, předpověď 53.9 %, vyšlo 55.0 %
  60–70 %: n=90, předpověď 62.9 %, vyšlo 56.7 %

## Rohy celkem 11+ (nad 10,5) – v realitě 39 %
- A útok+obrana · NB(r=12): Brier 0.2372, n=3305
- A útok+obrana · Poisson: Brier 0.2390, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2392, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  20–30 %: n=427, předpověď 26.8 %, vyšlo 31.9 %
  30–40 %: n=1586, předpověď 35.5 %, vyšlo 37.7 %
  40–50 %: n=1143, předpověď 44.0 %, vyšlo 43.0 %
  50–60 %: n=133, předpověď 52.7 %, vyšlo 49.6 %

## Rohy celkem pod 10,5 – v realitě 61 %
- A útok+obrana · NB(r=12): Brier 0.2372, n=3305
- A útok+obrana · Poisson: Brier 0.2390, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2392, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  40–50 %: n=133, předpověď 47.3 %, vyšlo 50.4 %
  50–60 %: n=1143, předpověď 56.0 %, vyšlo 57.0 %
  60–70 %: n=1586, předpověď 64.5 %, vyšlo 62.3 %
  70–80 %: n=427, předpověď 73.2 %, vyšlo 68.1 %

## Rohy celkem pod 11,5 – v realitě 71 %
- A útok+obrana · NB(r=12): Brier 0.2026, n=3305
- A útok+obrana · Poisson: Brier 0.2037, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2038, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  50–60 %: n=216, předpověď 57.4 %, vyšlo 65.3 %
  60–70 %: n=1390, předpověď 65.9 %, vyšlo 67.3 %
  70–80 %: n=1480, předpověď 74.2 %, vyšlo 74.9 %
  80–90 %: n=211, předpověď 82.3 %, vyšlo 80.1 %

## Favorit 4+ rohy – v realitě 76 %
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1845, n=3305
- A útok+obrana · Poisson: Brier 0.1859, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.1872, n=3305
Nejlepší: **C doma/venku + liga + rozhodčí · Poisson**. Kalibrace:
  50–60 %: n=174, předpověď 56.3 %, vyšlo 66.1 %
  60–70 %: n=696, předpověď 65.9 %, vyšlo 69.0 %
  70–80 %: n=1480, předpověď 75.3 %, vyšlo 76.9 %
  80–90 %: n=862, předpověď 83.9 %, vyšlo 80.0 %
  90–100 %: n=64, předpověď 91.4 %, vyšlo 87.5 %

## Favorit 5+ rohů – v realitě 62 %
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2379, n=3305
- A útok+obrana · Poisson: Brier 0.2391, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2401, n=3305
Nejlepší: **C doma/venku + liga + rozhodčí · Poisson**. Kalibrace:
  30–40 %: n=162, předpověď 36.2 %, vyšlo 53.1 %
  40–50 %: n=567, předpověď 45.8 %, vyšlo 57.1 %
  50–60 %: n=1092, předpověď 55.4 %, vyšlo 61.1 %
  60–70 %: n=1007, předpověď 64.5 %, vyšlo 63.9 %
  70–80 %: n=404, předpověď 74.0 %, vyšlo 70.5 %
  80–90 %: n=48, předpověď 82.4 %, vyšlo 75.0 %

## Favorit 6+ rohů – v realitě 48 %
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2536, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2539, n=3305
- B doma/venku · NB(r=12): Brier 0.2541, n=3305
Nejlepší: **C doma/venku + liga + rozhodčí · NB(r=12)**. Kalibrace:
  10–20 %: n=41, předpověď 17.2 %, vyšlo 24.4 %
  20–30 %: n=408, předpověď 26.3 %, vyšlo 43.1 %
  30–40 %: n=1150, předpověď 35.5 %, vyšlo 44.1 %
  40–50 %: n=1198, předpověď 44.5 %, vyšlo 50.3 %
  50–60 %: n=432, předpověď 53.9 %, vyšlo 59.3 %
  60–70 %: n=73, předpověď 62.5 %, vyšlo 64.4 %

## Outsider 3+ rohy – v realitě 71 %
- A útok+obrana · NB(r=12): Brier 0.2085, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2090, n=3305
- B doma/venku · NB(r=12): Brier 0.2092, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  50–60 %: n=81, předpověď 57.5 %, vyšlo 50.6 %
  60–70 %: n=471, předpověď 66.2 %, vyšlo 62.8 %
  70–80 %: n=1565, předpověď 75.5 %, vyšlo 69.8 %
  80–90 %: n=1149, předpověď 83.5 %, vyšlo 76.4 %

## Outsider pod 4,5 rohu – v realitě 62 %
- A útok+obrana · NB(r=12): Brier 0.2361, n=3305
- C doma/venku + liga + rozhodčí · NB(r=12): Brier 0.2364, n=3305
- B doma/venku · NB(r=12): Brier 0.2369, n=3305
Nejlepší: **A útok+obrana · NB(r=12)**. Kalibrace:
  30–40 %: n=167, předpověď 36.5 %, vyšlo 45.5 %
  40–50 %: n=813, předpověď 46.0 %, vyšlo 55.4 %
  50–60 %: n=1227, předpověď 55.1 %, vyšlo 62.2 %
  60–70 %: n=802, předpověď 64.1 %, vyšlo 67.2 %
  70–80 %: n=264, předpověď 73.8 %, vyšlo 73.1 %

## Žluté celkem 3+ (nad 2,5) – v realitě 75 %
- A útok+obrana · Poisson: Brier 0.1858, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1870, n=3305
- A útok+obrana · NB(r=10): Brier 0.1877, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=186, předpověď 56.0 %, vyšlo 68.8 %
  60–70 %: n=746, předpověď 65.9 %, vyšlo 67.4 %
  70–80 %: n=1293, předpověď 75.2 %, vyšlo 75.8 %
  80–90 %: n=924, předpověď 84.3 %, vyšlo 81.5 %
  90–100 %: n=114, předpověď 91.6 %, vyšlo 81.6 %

## Žluté celkem 4+ (nad 3,5) – v realitě 55 %
- A útok+obrana · Poisson: Brier 0.2399, n=3305
- A útok+obrana · NB(r=10): Brier 0.2399, n=3305
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2414, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  20–30 %: n=67, předpověď 26.7 %, vyšlo 37.3 %
  30–40 %: n=244, předpověď 36.1 %, vyšlo 39.8 %
  40–50 %: n=762, předpověď 45.5 %, vyšlo 47.2 %
  50–60 %: n=991, předpověď 54.9 %, vyšlo 55.0 %
  60–70 %: n=804, předpověď 64.5 %, vyšlo 62.2 %
  70–80 %: n=374, předpověď 74.3 %, vyšlo 71.1 %
  80–90 %: n=57, předpověď 82.5 %, vyšlo 66.7 %

## Žluté celkem 5+ (nad 4,5) – v realitě 37 %
- A útok+obrana · NB(r=10): Brier 0.2237, n=3305
- A útok+obrana · Poisson: Brier 0.2244, n=3305
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2259, n=3305
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  10–20 %: n=139, předpověď 16.7 %, vyšlo 21.6 %
  20–30 %: n=757, předpověď 26.0 %, vyšlo 24.7 %
  30–40 %: n=1196, předpověď 34.9 %, vyšlo 35.6 %
  40–50 %: n=829, předpověď 44.4 %, vyšlo 45.1 %
  50–60 %: n=325, předpověď 54.0 %, vyšlo 52.3 %
  60–70 %: n=52, předpověď 62.4 %, vyšlo 51.9 %

## Žluté celkem pod 4,5 – v realitě 63 %
- A útok+obrana · NB(r=10): Brier 0.2237, n=3305
- A útok+obrana · Poisson: Brier 0.2244, n=3305
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2259, n=3305
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  30–40 %: n=52, předpověď 37.6 %, vyšlo 48.1 %
  40–50 %: n=325, předpověď 46.0 %, vyšlo 47.7 %
  50–60 %: n=829, předpověď 55.6 %, vyšlo 54.9 %
  60–70 %: n=1196, předpověď 65.1 %, vyšlo 64.4 %
  70–80 %: n=757, předpověď 74.0 %, vyšlo 75.3 %
  80–90 %: n=139, předpověď 83.3 %, vyšlo 78.4 %

## Žluté celkem pod 5,5 – v realitě 78 %
- A útok+obrana · NB(r=10): Brier 0.1681, n=3305
- A útok+obrana · Poisson: Brier 0.1683, n=3305
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.1690, n=3305
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  50–60 %: n=171, předpověď 56.3 %, vyšlo 66.1 %
  60–70 %: n=618, předpověď 65.8 %, vyšlo 67.6 %
  70–80 %: n=1294, předpověď 75.3 %, vyšlo 77.1 %
  80–90 %: n=1093, předpověď 84.0 %, vyšlo 85.5 %
  90–100 %: n=114, předpověď 92.3 %, vyšlo 87.7 %

## Outsider 2+ žluté – v realitě 65 %
- A útok+obrana · Poisson: Brier 0.2292, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2299, n=3305
- A útok+obrana · NB(r=10): Brier 0.2318, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=105, předpověď 36.9 %, vyšlo 52.4 %
  40–50 %: n=446, předpověď 46.1 %, vyšlo 56.5 %
  50–60 %: n=1102, předpověď 55.4 %, vyšlo 61.0 %
  60–70 %: n=1119, předpověď 64.7 %, vyšlo 70.3 %
  70–80 %: n=486, předpověď 73.9 %, vyšlo 72.6 %

## Favorit 2+ žluté – v realitě 55 %
- A útok+obrana · NB(r=10): Brier 0.2398, n=3305
- A útok+obrana · Poisson: Brier 0.2404, n=3305
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2405, n=3305
Nejlepší: **A útok+obrana · NB(r=10)**. Kalibrace:
  30–40 %: n=163, předpověď 36.5 %, vyšlo 39.3 %
  40–50 %: n=763, předpověď 46.0 %, vyšlo 46.4 %
  50–60 %: n=1315, předpověď 55.1 %, vyšlo 55.4 %
  60–70 %: n=887, předpověď 64.1 %, vyšlo 64.0 %
  70–80 %: n=151, předpověď 72.9 %, vyšlo 70.2 %

## Fauly celkem 22+ (nad 21,5) – v realitě 65 %
- A útok+obrana · Poisson: Brier 0.1999, n=3305
- A útok+obrana · NB(r=30): Brier 0.2007, n=3305
- B doma/venku · NB(r=30): Brier 0.2040, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=150, předpověď 36.0 %, vyšlo 35.3 %
  40–50 %: n=389, předpověď 45.5 %, vyšlo 42.4 %
  50–60 %: n=542, předpověď 55.1 %, vyšlo 47.8 %
  60–70 %: n=587, předpověď 64.9 %, vyšlo 63.2 %
  70–80 %: n=645, předpověď 75.0 %, vyšlo 70.5 %
  80–90 %: n=734, předpověď 85.0 %, vyšlo 83.9 %
  90–100 %: n=231, předpověď 92.7 %, vyšlo 90.5 %

## Fauly celkem 24+ (nad 23,5) – v realitě 50 %
- A útok+obrana · Poisson: Brier 0.2143, n=3305
- A útok+obrana · NB(r=30): Brier 0.2155, n=3305
- B doma/venku · NB(r=30): Brier 0.2194, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=62, předpověď 17.0 %, vyšlo 17.7 %
  20–30 %: n=318, předpověď 25.8 %, vyšlo 19.2 %
  30–40 %: n=540, předpověď 35.2 %, vyšlo 31.9 %
  40–50 %: n=572, předpověď 45.1 %, vyšlo 41.6 %
  50–60 %: n=509, předpověď 55.2 %, vyšlo 53.0 %
  60–70 %: n=511, předpověď 65.0 %, vyšlo 60.3 %
  70–80 %: n=514, předpověď 74.7 %, vyšlo 71.6 %
  80–90 %: n=250, předpověď 83.8 %, vyšlo 83.2 %

## Fauly celkem pod 24,5 – v realitě 57 %
- A útok+obrana · Poisson: Brier 0.2089, n=3305
- A útok+obrana · NB(r=30): Brier 0.2109, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2140, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=101, předpověď 16.3 %, vyšlo 16.8 %
  20–30 %: n=320, předpověď 25.7 %, vyšlo 25.3 %
  30–40 %: n=485, předpověď 35.0 %, vyšlo 36.9 %
  40–50 %: n=489, předpověď 45.0 %, vyšlo 51.9 %
  50–60 %: n=526, předpověď 55.0 %, vyšlo 56.7 %
  60–70 %: n=593, předpověď 65.0 %, vyšlo 68.8 %
  70–80 %: n=543, předpověď 74.6 %, vyšlo 78.6 %
  80–90 %: n=227, předpověď 83.4 %, vyšlo 85.0 %

## Outsider 11+ faulů – v realitě 64 %
- A útok+obrana · Poisson: Brier 0.2086, n=3305
- A útok+obrana · NB(r=30): Brier 0.2094, n=3305
- B doma/venku · NB(r=30): Brier 0.2123, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=137, předpověď 36.5 %, vyšlo 32.1 %
  40–50 %: n=373, předpověď 45.7 %, vyšlo 47.2 %
  50–60 %: n=665, předpověď 55.2 %, vyšlo 52.2 %
  60–70 %: n=797, předpověď 65.1 %, vyšlo 64.4 %
  70–80 %: n=753, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=508, předpověď 84.5 %, vyšlo 84.3 %
  90–100 %: n=57, předpověď 91.6 %, vyšlo 87.7 %

## Outsider 13+ faulů – v realitě 44 %
- A útok+obrana · Poisson: Brier 0.2176, n=3305
- A útok+obrana · NB(r=30): Brier 0.2187, n=3305
- B doma/venku · NB(r=30): Brier 0.2223, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  10–20 %: n=161, předpověď 16.8 %, vyšlo 10.6 %
  20–30 %: n=535, předpověď 25.7 %, vyšlo 26.5 %
  30–40 %: n=729, předpověď 35.1 %, vyšlo 31.1 %
  40–50 %: n=699, předpověď 44.9 %, vyšlo 45.9 %
  50–60 %: n=588, předpověď 54.9 %, vyšlo 57.1 %
  60–70 %: n=378, předpověď 64.8 %, vyšlo 64.3 %
  70–80 %: n=188, předpověď 73.6 %, vyšlo 77.7 %

## Favorit pod 12,5 faulu – v realitě 60 %
- A útok+obrana · Poisson: Brier 0.2049, n=3305
- A útok+obrana · NB(r=30): Brier 0.2066, n=3305
- B doma/venku · Poisson: Brier 0.2104, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  20–30 %: n=148, předpověď 26.3 %, vyšlo 18.9 %
  30–40 %: n=436, předpověď 35.5 %, vyšlo 35.6 %
  40–50 %: n=550, předpověď 45.2 %, vyšlo 43.3 %
  50–60 %: n=622, předpověď 55.0 %, vyšlo 64.0 %
  60–70 %: n=708, předpověď 65.0 %, vyšlo 71.6 %
  70–80 %: n=605, předpověď 74.7 %, vyšlo 79.7 %
  80–90 %: n=193, předpověď 82.8 %, vyšlo 87.0 %

## Střely celkem 22+ (nad 21,5) – v realitě 78 %
- A útok+obrana · Poisson: Brier 0.1613, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.1643, n=3305
- B doma/venku · Poisson: Brier 0.1658, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  50–60 %: n=100, předpověď 56.8 %, vyšlo 61.0 %
  60–70 %: n=517, předpověď 65.8 %, vyšlo 66.0 %
  70–80 %: n=1090, předpověď 75.2 %, vyšlo 72.9 %
  80–90 %: n=1051, předpověď 85.0 %, vyšlo 84.9 %
  90–100 %: n=536, předpověď 93.4 %, vyšlo 91.8 %

## Střely celkem 25+ (nad 24,5) – v realitě 61 %
- A útok+obrana · Poisson: Brier 0.2204, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2243, n=3305
- B doma/venku · Poisson: Brier 0.2260, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  30–40 %: n=243, předpověď 36.5 %, vyšlo 38.7 %
  40–50 %: n=651, předpověď 45.5 %, vyšlo 47.3 %
  50–60 %: n=875, předpověď 54.9 %, vyšlo 56.6 %
  60–70 %: n=654, předpověď 64.9 %, vyšlo 67.6 %
  70–80 %: n=557, předpověď 74.7 %, vyšlo 74.7 %
  80–90 %: n=245, předpověď 84.4 %, vyšlo 81.6 %
  90–100 %: n=48, předpověď 92.6 %, vyšlo 87.5 %

## Favorit 14+ střel – v realitě 60 %
- B doma/venku · Poisson: Brier 0.2279, n=3305
- B doma/venku · NB(r=15): Brier 0.2295, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2296, n=3305
Nejlepší: **B doma/venku · Poisson**. Kalibrace:
  10–20 %: n=87, předpověď 16.5 %, vyšlo 34.5 %
  20–30 %: n=248, předpověď 25.6 %, vyšlo 38.7 %
  30–40 %: n=440, předpověď 35.2 %, vyšlo 46.1 %
  40–50 %: n=537, předpověď 45.5 %, vyšlo 53.3 %
  50–60 %: n=588, předpověď 55.0 %, vyšlo 57.1 %
  60–70 %: n=589, předpověď 64.9 %, vyšlo 66.9 %
  70–80 %: n=462, předpověď 74.9 %, vyšlo 72.7 %
  80–90 %: n=254, předpověď 84.4 %, vyšlo 82.3 %
  90–100 %: n=91, předpověď 93.0 %, vyšlo 89.0 %

## Favorit 16+ střel – v realitě 44 %
- B doma/venku · NB(r=15): Brier 0.2318, n=3305
- B doma/venku · Poisson: Brier 0.2352, n=3305
- C doma/venku + liga + rozhodčí · NB(r=15): Brier 0.2364, n=3305
Nejlepší: **B doma/venku · NB(r=15)**. Kalibrace:
  10–20 %: n=312, předpověď 16.2 %, vyšlo 24.7 %
  20–30 %: n=702, předpověď 25.2 %, vyšlo 30.6 %
  30–40 %: n=867, předpověď 34.9 %, vyšlo 40.0 %
  40–50 %: n=724, předpověď 44.6 %, vyšlo 51.9 %
  50–60 %: n=432, předpověď 54.4 %, vyšlo 59.7 %
  60–70 %: n=179, předpověď 64.2 %, vyšlo 70.9 %
  70–80 %: n=57, předpověď 73.7 %, vyšlo 77.2 %

## Outsider pod 10,5 střely – v realitě 49 %
- B doma/venku · NB(r=15): Brier 0.2364, n=3305
- C doma/venku + liga + rozhodčí · NB(r=15): Brier 0.2412, n=3305
- A útok+obrana · NB(r=15): Brier 0.2437, n=3305
Nejlepší: **B doma/venku · NB(r=15)**. Kalibrace:
  10–20 %: n=119, předpověď 16.6 %, vyšlo 21.8 %
  20–30 %: n=425, předpověď 25.9 %, vyšlo 32.0 %
  30–40 %: n=755, předpověď 35.3 %, vyšlo 39.7 %
  40–50 %: n=831, předpověď 45.0 %, vyšlo 50.5 %
  50–60 %: n=692, předpověď 54.6 %, vyšlo 59.8 %
  60–70 %: n=340, předpověď 64.3 %, vyšlo 62.9 %
  70–80 %: n=109, předpověď 73.6 %, vyšlo 78.0 %

## Na bránu celkem 8+ (nad 7,5) – v realitě 67 %
- A útok+obrana · Poisson: Brier 0.2155, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2173, n=3305
- B doma/venku · Poisson: Brier 0.2204, n=3305
Nejlepší: **A útok+obrana · Poisson**. Kalibrace:
  40–50 %: n=214, předpověď 46.5 %, vyšlo 57.0 %
  50–60 %: n=880, předpověď 55.8 %, vyšlo 59.2 %
  60–70 %: n=1150, předpověď 64.6 %, vyšlo 65.0 %
  70–80 %: n=651, předpověď 74.6 %, vyšlo 75.1 %
  80–90 %: n=384, předpověď 83.9 %, vyšlo 83.3 %

## Favorit 5+ na bránu – v realitě 58 %
- B doma/venku · Poisson: Brier 0.2354, n=3305
- A útok+obrana · Poisson: Brier 0.2362, n=3305
- C doma/venku + liga + rozhodčí · Poisson: Brier 0.2363, n=3305
Nejlepší: **B doma/venku · Poisson**. Kalibrace:
  20–30 %: n=130, předpověď 26.4 %, vyšlo 42.3 %
  30–40 %: n=422, předpověď 35.7 %, vyšlo 46.7 %
  40–50 %: n=746, předpověď 45.3 %, vyšlo 47.2 %
  50–60 %: n=792, předpověď 55.1 %, vyšlo 58.2 %
  60–70 %: n=677, předpověď 64.9 %, vyšlo 66.6 %
  70–80 %: n=374, předpověď 74.1 %, vyšlo 73.5 %
  80–90 %: n=124, předpověď 83.5 %, vyšlo 83.1 %

## Favorit 6+ na bránu – v realitě 44 %
- B doma/venku · NB(r=10): Brier 0.2403, n=3305
- B doma/venku · Poisson: Brier 0.2412, n=3305
- A útok+obrana · NB(r=10): Brier 0.2420, n=3305
Nejlepší: **B doma/venku · NB(r=10)**. Kalibrace:
  10–20 %: n=186, předpověď 16.4 %, vyšlo 31.7 %
  20–30 %: n=777, předpověď 25.6 %, vyšlo 33.7 %
  30–40 %: n=997, předpověď 35.0 %, vyšlo 39.9 %
  40–50 %: n=804, předpověď 44.8 %, vyšlo 49.1 %
  50–60 %: n=390, předpověď 54.0 %, vyšlo 60.3 %
  60–70 %: n=121, předpověď 63.8 %, vyšlo 71.1 %

## Outsider pod 3,5 na bránu – v realitě 51 %
- C doma/venku + liga + rozhodčí · NB(r=10): Brier 0.2486, n=3305
- A útok+obrana · NB(r=10): Brier 0.2486, n=3305
- B doma/venku · NB(r=10): Brier 0.2488, n=3305
Nejlepší: **C doma/venku + liga + rozhodčí · NB(r=10)**. Kalibrace:
  20–30 %: n=157, předpověď 26.6 %, vyšlo 35.0 %
  30–40 %: n=673, předpověď 35.9 %, vyšlo 47.7 %
  40–50 %: n=1384, předpověď 45.2 %, vyšlo 48.7 %
  50–60 %: n=873, předpověď 54.1 %, vyšlo 57.5 %
  60–70 %: n=201, předpověď 63.3 %, vyšlo 67.2 %

## Situace (model A, NB) – liga = kde model sedí / nesedí – skutečnost vs. model
- Fauly celkem 22+ (nad 21,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 55.0 %, model 61.1 % → -6.2 b.
- Fauly celkem 22+ (nad 21,5) | liga Bundesliga: n=324, vyšlo 41.7 %, model 50.2 % → -8.5 b.
- Fauly celkem 22+ (nad 21,5) | liga Eredivisie: n=349, vyšlo 51.0 %, model 50.5 % → +0.5 b.
- Fauly celkem 22+ (nad 21,5) | liga Jupiler Pro League: n=351, vyšlo 58.7 %, model 57.3 % → +1.3 b.
- Fauly celkem 22+ (nad 21,5) | liga La Liga: n=431, vyšlo 71.7 %, model 67.3 % → +4.4 b.
- Fauly celkem 22+ (nad 21,5) | liga Liga Portugal: n=335, vyšlo 82.1 %, model 78.1 % → +4.0 b.
- Fauly celkem 22+ (nad 21,5) | liga Ligue 1: n=324, vyšlo 68.2 %, model 65.9 % → +2.3 b.
- Fauly celkem 22+ (nad 21,5) | liga Premier League: n=430, vyšlo 54.2 %, model 51.0 % → +3.1 b.
- Fauly celkem 22+ (nad 21,5) | liga Serie A: n=420, vyšlo 68.8 %, model 67.8 % → +1.0 b.
- Fauly celkem 22+ (nad 21,5) | liga Süper Lig: n=341, vyšlo 84.8 %, model 76.2 % → +8.6 b.
- Fauly celkem 22+ (nad 21,5) | model ≥ 70 %: n=1127, vyšlo 83.3 %, model 77.5 % → +5.9 b.
- Fauly celkem 22+ (nad 21,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 72.5 %, model 64.8 % → +7.8 b.
- Fauly celkem 24+ (nad 23,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 40.7 %, model 49.6 % → -8.9 b.
- Fauly celkem 24+ (nad 23,5) | liga Bundesliga: n=324, vyšlo 25.0 %, model 38.0 % → -13.0 b.
- Fauly celkem 24+ (nad 23,5) | liga Eredivisie: n=349, vyšlo 35.8 %, model 38.3 % → -2.4 b.
- Fauly celkem 24+ (nad 23,5) | liga Jupiler Pro League: n=351, vyšlo 44.4 %, model 45.0 % → -0.6 b.
- Fauly celkem 24+ (nad 23,5) | liga La Liga: n=431, vyšlo 60.3 %, model 55.8 % → +4.5 b.
- Fauly celkem 24+ (nad 23,5) | liga Liga Portugal: n=335, vyšlo 71.0 %, model 68.5 % → +2.6 b.
- Fauly celkem 24+ (nad 23,5) | liga Ligue 1: n=324, vyšlo 52.5 %, model 54.3 % → -1.8 b.
- Fauly celkem 24+ (nad 23,5) | liga Premier League: n=430, vyšlo 37.2 %, model 38.8 % → -1.5 b.
- Fauly celkem 24+ (nad 23,5) | liga Serie A: n=420, vyšlo 53.3 %, model 56.9 % → -3.5 b.
- Fauly celkem 24+ (nad 23,5) | liga Süper Lig: n=341, vyšlo 73.0 %, model 66.0 % → +7.1 b.
- Fauly celkem 24+ (nad 23,5) | model ≥ 70 %: n=355, vyšlo 81.7 %, model 74.7 % → +7.0 b.
- Fauly celkem 24+ (nad 23,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 58.1 %, model 53.5 % → +4.6 b.
- Fauly celkem pod 24,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 66.7 %, model 56.0 % → +10.7 b.
- Fauly celkem pod 24,5 | liga Bundesliga: n=324, vyšlo 80.9 %, model 67.6 % → +13.2 b.
- Fauly celkem pod 24,5 | liga Eredivisie: n=349, vyšlo 70.8 %, model 67.3 % → +3.4 b.
- Fauly celkem pod 24,5 | liga Jupiler Pro League: n=351, vyšlo 65.2 %, model 60.9 % → +4.4 b.
- Fauly celkem pod 24,5 | liga La Liga: n=431, vyšlo 46.9 %, model 50.0 % → -3.2 b.
- Fauly celkem pod 24,5 | liga Liga Portugal: n=335, vyšlo 33.4 %, model 36.7 % → -3.3 b.
- Fauly celkem pod 24,5 | liga Ligue 1: n=324, vyšlo 55.6 %, model 51.6 % → +4.0 b.
- Fauly celkem pod 24,5 | liga Premier League: n=430, vyšlo 68.4 %, model 66.9 % → +1.5 b.
- Fauly celkem pod 24,5 | liga Serie A: n=420, vyšlo 53.8 %, model 48.7 % → +5.1 b.
- Fauly celkem pod 24,5 | liga Süper Lig: n=341, vyšlo 34.0 %, model 39.5 % → -5.5 b.
- Fauly celkem pod 24,5 | model ≥ 70 %: n=533, vyšlo 82.4 %, model 75.3 % → +7.1 b.
- Fauly celkem pod 24,5 | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 49.3 %, model 52.1 % → -2.8 b.
- Favorit 14+ střel | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 80.1 %, model 58.5 % → +21.6 b.
- Favorit 14+ střel | liga Bundesliga: n=324, vyšlo 61.7 %, model 52.6 % → +9.2 b.
- Favorit 14+ střel | liga Eredivisie: n=349, vyšlo 67.0 %, model 60.7 % → +6.4 b.
- Favorit 14+ střel | liga Jupiler Pro League: n=351, vyšlo 62.7 %, model 50.5 % → +12.2 b.
- Favorit 14+ střel | liga La Liga: n=431, vyšlo 58.5 %, model 46.9 % → +11.5 b.
- Favorit 14+ střel | liga Liga Portugal: n=335, vyšlo 54.3 %, model 45.4 % → +8.9 b.
- Favorit 14+ střel | liga Ligue 1: n=324, vyšlo 56.2 %, model 44.4 % → +11.8 b.
- Favorit 14+ střel | liga Premier League: n=430, vyšlo 62.8 %, model 45.3 % → +17.5 b.
- Favorit 14+ střel | liga Serie A: n=420, vyšlo 57.9 %, model 49.2 % → +8.6 b.
- Favorit 14+ střel | liga Süper Lig: n=341, vyšlo 56.0 %, model 49.6 % → +6.4 b.
- Favorit 14+ střel | model ≥ 70 %: n=169, vyšlo 87.6 %, model 74.9 % → +12.7 b.
- Favorit 14+ střel | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 42.3 %, model 42.1 % → +0.3 b.
- Favorit 16+ střel | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 64.5 %, model 44.4 % → +20.2 b.
- Favorit 16+ střel | liga Bundesliga: n=324, vyšlo 47.8 %, model 38.5 % → +9.3 b.
- Favorit 16+ střel | liga Eredivisie: n=349, vyšlo 53.6 %, model 46.8 % → +6.8 b.
- Favorit 16+ střel | liga Jupiler Pro League: n=351, vyšlo 49.6 %, model 36.3 % → +13.3 b.
- Favorit 16+ střel | liga La Liga: n=431, vyšlo 44.3 %, model 33.2 % → +11.1 b.
- Favorit 16+ střel | liga Liga Portugal: n=335, vyšlo 36.1 %, model 31.5 % → +4.6 b.
- Favorit 16+ střel | liga Ligue 1: n=324, vyšlo 40.7 %, model 30.5 % → +10.2 b.
- Favorit 16+ střel | liga Premier League: n=430, vyšlo 43.0 %, model 31.4 % → +11.6 b.
- Favorit 16+ střel | liga Serie A: n=420, vyšlo 39.5 %, model 35.3 % → +4.3 b.
- Favorit 16+ střel | liga Süper Lig: n=341, vyšlo 42.2 %, model 35.5 % → +6.8 b.
- Favorit 16+ střel | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 27.7 %, model 28.5 % → -0.8 b.
- Favorit 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 43.5 %, model 52.8 % → -9.3 b.
- Favorit 2+ žluté | liga Bundesliga: n=324, vyšlo 53.4 %, model 55.2 % → -1.8 b.
- Favorit 2+ žluté | liga Eredivisie: n=349, vyšlo 42.1 %, model 46.6 % → -4.5 b.
- Favorit 2+ žluté | liga Jupiler Pro League: n=351, vyšlo 54.1 %, model 53.3 % → +0.9 b.
- Favorit 2+ žluté | liga La Liga: n=431, vyšlo 64.5 %, model 59.1 % → +5.4 b.
- Favorit 2+ žluté | liga Liga Portugal: n=335, vyšlo 66.3 %, model 66.1 % → +0.1 b.
- Favorit 2+ žluté | liga Ligue 1: n=324, vyšlo 55.2 %, model 53.0 % → +2.2 b.
- Favorit 2+ žluté | liga Premier League: n=430, vyšlo 53.3 %, model 51.9 % → +1.3 b.
- Favorit 2+ žluté | liga Serie A: n=420, vyšlo 47.6 %, model 50.3 % → -2.7 b.
- Favorit 2+ žluté | liga Süper Lig: n=341, vyšlo 61.6 %, model 61.3 % → +0.3 b.
- Favorit 2+ žluté | model ≥ 70 %: n=151, vyšlo 70.2 %, model 72.9 % → -2.7 b.
- Favorit 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 64.3 %, model 56.7 % → +7.6 b.
- Favorit 4+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 87.0 %, model 74.5 % → +12.5 b.
- Favorit 4+ rohy | liga Bundesliga: n=324, vyšlo 76.2 %, model 69.7 % → +6.6 b.
- Favorit 4+ rohy | liga Eredivisie: n=349, vyšlo 78.8 %, model 74.5 % → +4.3 b.
- Favorit 4+ rohy | liga Jupiler Pro League: n=351, vyšlo 80.9 %, model 71.8 % → +9.2 b.
- Favorit 4+ rohy | liga La Liga: n=431, vyšlo 74.7 %, model 70.0 % → +4.7 b.
- Favorit 4+ rohy | liga Liga Portugal: n=335, vyšlo 77.9 %, model 68.5 % → +9.4 b.
- Favorit 4+ rohy | liga Ligue 1: n=324, vyšlo 73.1 %, model 68.2 % → +4.9 b.
- Favorit 4+ rohy | liga Premier League: n=430, vyšlo 76.5 %, model 70.5 % → +6.0 b.
- Favorit 4+ rohy | liga Serie A: n=420, vyšlo 71.0 %, model 67.0 % → +4.0 b.
- Favorit 4+ rohy | liga Süper Lig: n=341, vyšlo 71.6 %, model 68.2 % → +3.4 b.
- Favorit 4+ rohy | model ≥ 70 %: n=1684, vyšlo 78.2 %, model 76.0 % → +2.2 b.
- Favorit 4+ rohy | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 65.3 %, model 65.7 % → -0.4 b.
- Favorit 5+ na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 77.9 %, model 58.0 % → +20.0 b.
- Favorit 5+ na bránu | liga Bundesliga: n=324, vyšlo 61.4 %, model 54.6 % → +6.8 b.
- Favorit 5+ na bránu | liga Eredivisie: n=349, vyšlo 66.5 %, model 61.9 % → +4.5 b.
- Favorit 5+ na bránu | liga Jupiler Pro League: n=351, vyšlo 60.7 %, model 48.8 % → +11.9 b.
- Favorit 5+ na bránu | liga La Liga: n=431, vyšlo 56.8 %, model 48.8 % → +8.0 b.
- Favorit 5+ na bránu | liga Liga Portugal: n=335, vyšlo 51.9 %, model 47.5 % → +4.5 b.
- Favorit 5+ na bránu | liga Ligue 1: n=324, vyšlo 58.3 %, model 47.8 % → +10.5 b.
- Favorit 5+ na bránu | liga Premier League: n=430, vyšlo 54.0 %, model 44.0 % → +10.0 b.
- Favorit 5+ na bránu | liga Serie A: n=420, vyšlo 56.0 %, model 46.9 % → +9.1 b.
- Favorit 5+ na bránu | liga Süper Lig: n=341, vyšlo 57.2 %, model 48.4 % → +8.8 b.
- Favorit 5+ na bránu | model ≥ 70 %: n=106, vyšlo 81.1 %, model 73.6 % → +7.5 b.
- Favorit 5+ na bránu | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 41.8 %, model 43.2 % → -1.4 b.
- Favorit 5+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 76.4 %, model 60.5 % → +15.9 b.
- Favorit 5+ rohů | liga Bundesliga: n=324, vyšlo 66.0 %, model 54.7 % → +11.3 b.
- Favorit 5+ rohů | liga Eredivisie: n=349, vyšlo 65.9 %, model 60.6 % → +5.3 b.
- Favorit 5+ rohů | liga Jupiler Pro League: n=351, vyšlo 65.5 %, model 57.1 % → +8.4 b.
- Favorit 5+ rohů | liga La Liga: n=431, vyšlo 61.0 %, model 55.1 % → +5.9 b.
- Favorit 5+ rohů | liga Liga Portugal: n=335, vyšlo 65.4 %, model 53.3 % → +12.1 b.
- Favorit 5+ rohů | liga Ligue 1: n=324, vyšlo 58.3 %, model 52.9 % → +5.4 b.
- Favorit 5+ rohů | liga Premier League: n=430, vyšlo 62.3 %, model 55.5 % → +6.8 b.
- Favorit 5+ rohů | liga Serie A: n=420, vyšlo 57.9 %, model 51.5 % → +6.4 b.
- Favorit 5+ rohů | liga Süper Lig: n=341, vyšlo 57.8 %, model 52.8 % → +5.0 b.
- Favorit 5+ rohů | model ≥ 70 %: n=162, vyšlo 76.5 %, model 73.4 % → +3.1 b.
- Favorit 5+ rohů | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 50.9 %, model 50.0 % → +1.0 b.
- Favorit 6+ na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 65.2 %, model 44.2 % → +20.9 b.
- Favorit 6+ na bránu | liga Bundesliga: n=324, vyšlo 49.1 %, model 40.8 % → +8.3 b.
- Favorit 6+ na bránu | liga Eredivisie: n=349, vyšlo 49.6 %, model 48.4 % → +1.2 b.
- Favorit 6+ na bránu | liga Jupiler Pro League: n=351, vyšlo 45.3 %, model 34.9 % → +10.4 b.
- Favorit 6+ na bránu | liga La Liga: n=431, vyšlo 44.8 %, model 35.1 % → +9.7 b.
- Favorit 6+ na bránu | liga Liga Portugal: n=335, vyšlo 36.7 %, model 33.7 % → +3.0 b.
- Favorit 6+ na bránu | liga Ligue 1: n=324, vyšlo 42.6 %, model 34.0 % → +8.6 b.
- Favorit 6+ na bránu | liga Premier League: n=430, vyšlo 41.2 %, model 30.3 % → +10.9 b.
- Favorit 6+ na bránu | liga Serie A: n=420, vyšlo 41.7 %, model 33.2 % → +8.5 b.
- Favorit 6+ na bránu | liga Süper Lig: n=341, vyšlo 44.0 %, model 34.7 % → +9.3 b.
- Favorit 6+ na bránu | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 28.6 %, model 29.7 % → -1.1 b.
- Favorit 6+ rohů | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 64.3 %, model 46.5 % → +17.8 b.
- Favorit 6+ rohů | liga Bundesliga: n=324, vyšlo 51.9 %, model 40.5 % → +11.4 b.
- Favorit 6+ rohů | liga Eredivisie: n=349, vyšlo 50.7 %, model 46.6 % → +4.1 b.
- Favorit 6+ rohů | liga Jupiler Pro League: n=351, vyšlo 49.6 %, model 42.8 % → +6.8 b.
- Favorit 6+ rohů | liga La Liga: n=431, vyšlo 47.8 %, model 41.0 % → +6.8 b.
- Favorit 6+ rohů | liga Liga Portugal: n=335, vyšlo 51.6 %, model 39.0 % → +12.6 b.
- Favorit 6+ rohů | liga Ligue 1: n=324, vyšlo 45.7 %, model 38.6 % → +7.1 b.
- Favorit 6+ rohů | liga Premier League: n=430, vyšlo 50.5 %, model 41.1 % → +9.3 b.
- Favorit 6+ rohů | liga Serie A: n=420, vyšlo 46.0 %, model 37.2 % → +8.8 b.
- Favorit 6+ rohů | liga Süper Lig: n=341, vyšlo 41.9 %, model 38.4 % → +3.5 b.
- Favorit 6+ rohů | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 37.6 %, model 35.7 % → +1.9 b.
- Favorit pod 12,5 faulu | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 70.2 %, model 59.1 % → +11.0 b.
- Favorit pod 12,5 faulu | liga Bundesliga: n=324, vyšlo 79.0 %, model 67.8 % → +11.2 b.
- Favorit pod 12,5 faulu | liga Eredivisie: n=349, vyšlo 72.8 %, model 67.6 % → +5.1 b.
- Favorit pod 12,5 faulu | liga Jupiler Pro League: n=351, vyšlo 69.2 %, model 62.0 % → +7.2 b.
- Favorit pod 12,5 faulu | liga La Liga: n=431, vyšlo 53.8 %, model 54.5 % → -0.7 b.
- Favorit pod 12,5 faulu | liga Liga Portugal: n=335, vyšlo 46.9 %, model 43.0 % → +3.9 b.
- Favorit pod 12,5 faulu | liga Ligue 1: n=324, vyšlo 56.8 %, model 53.8 % → +3.0 b.
- Favorit pod 12,5 faulu | liga Premier League: n=430, vyšlo 71.2 %, model 68.4 % → +2.7 b.
- Favorit pod 12,5 faulu | liga Serie A: n=420, vyšlo 55.2 %, model 52.5 % → +2.8 b.
- Favorit pod 12,5 faulu | liga Süper Lig: n=341, vyšlo 37.2 %, model 43.0 % → -5.7 b.
- Favorit pod 12,5 faulu | model ≥ 70 %: n=680, vyšlo 82.1 %, model 75.6 % → +6.4 b.
- Favorit pod 12,5 faulu | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 49.9 %, model 55.0 % → -5.0 b.
- Na bránu celkem 8+ (nad 7,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 76.5 %, model 60.9 % → +15.7 b.
- Na bránu celkem 8+ (nad 7,5) | liga Bundesliga: n=324, vyšlo 72.8 %, model 64.9 % → +7.9 b.
- Na bránu celkem 8+ (nad 7,5) | liga Eredivisie: n=349, vyšlo 80.8 %, model 71.7 % → +9.1 b.
- Na bránu celkem 8+ (nad 7,5) | liga Jupiler Pro League: n=351, vyšlo 68.4 %, model 59.6 % → +8.8 b.
- Na bránu celkem 8+ (nad 7,5) | liga La Liga: n=431, vyšlo 69.1 %, model 58.4 % → +10.8 b.
- Na bránu celkem 8+ (nad 7,5) | liga Liga Portugal: n=335, vyšlo 58.8 %, model 53.9 % → +5.0 b.
- Na bránu celkem 8+ (nad 7,5) | liga Ligue 1: n=324, vyšlo 66.4 %, model 57.2 % → +9.2 b.
- Na bránu celkem 8+ (nad 7,5) | liga Premier League: n=430, vyšlo 64.4 %, model 53.6 % → +10.8 b.
- Na bránu celkem 8+ (nad 7,5) | liga Serie A: n=420, vyšlo 60.0 %, model 55.3 % → +4.7 b.
- Na bránu celkem 8+ (nad 7,5) | liga Süper Lig: n=341, vyšlo 64.2 %, model 57.3 % → +6.9 b.
- Na bránu celkem 8+ (nad 7,5) | model ≥ 70 %: n=410, vyšlo 82.7 %, model 73.9 % → +8.8 b.
- Na bránu celkem 8+ (nad 7,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 60.5 %, model 57.3 % → +3.2 b.
- Outsider 11+ faulů | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 59.2 %, model 61.5 % → -2.3 b.
- Outsider 11+ faulů | liga Bundesliga: n=324, vyšlo 44.4 %, model 52.2 % → -7.7 b.
- Outsider 11+ faulů | liga Eredivisie: n=349, vyšlo 55.9 %, model 52.5 % → +3.3 b.
- Outsider 11+ faulů | liga Jupiler Pro League: n=351, vyšlo 63.2 %, model 57.4 % → +5.9 b.
- Outsider 11+ faulů | liga La Liga: n=431, vyšlo 70.5 %, model 66.5 % → +4.0 b.
- Outsider 11+ faulů | liga Liga Portugal: n=335, vyšlo 80.9 %, model 75.2 % → +5.7 b.
- Outsider 11+ faulů | liga Ligue 1: n=324, vyšlo 62.0 %, model 63.8 % → -1.8 b.
- Outsider 11+ faulů | liga Premier League: n=430, vyšlo 59.3 %, model 54.1 % → +5.2 b.
- Outsider 11+ faulů | liga Serie A: n=420, vyšlo 66.7 %, model 66.0 % → +0.7 b.
- Outsider 11+ faulů | liga Süper Lig: n=341, vyšlo 72.7 %, model 70.9 % → +1.9 b.
- Outsider 11+ faulů | model ≥ 70 %: n=971, vyšlo 81.3 %, model 76.9 % → +4.4 b.
- Outsider 11+ faulů | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 68.4 %, model 63.5 % → +4.9 b.
- Outsider 13+ faulů | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 38.6 %, model 43.1 % → -4.4 b.
- Outsider 13+ faulů | liga Bundesliga: n=324, vyšlo 25.6 %, model 33.3 % → -7.6 b.
- Outsider 13+ faulů | liga Eredivisie: n=349, vyšlo 36.1 %, model 33.6 % → +2.5 b.
- Outsider 13+ faulů | liga Jupiler Pro League: n=351, vyšlo 37.9 %, model 38.2 % → -0.3 b.
- Outsider 13+ faulů | liga La Liga: n=431, vyšlo 52.0 %, model 48.0 % → +4.0 b.
- Outsider 13+ faulů | liga Liga Portugal: n=335, vyšlo 62.7 %, model 58.5 % → +4.1 b.
- Outsider 13+ faulů | liga Ligue 1: n=324, vyšlo 42.9 %, model 44.9 % → -2.0 b.
- Outsider 13+ faulů | liga Premier League: n=430, vyšlo 36.5 %, model 35.1 % → +1.4 b.
- Outsider 13+ faulů | liga Serie A: n=420, vyšlo 46.0 %, model 48.2 % → -2.2 b.
- Outsider 13+ faulů | liga Süper Lig: n=341, vyšlo 54.8 %, model 53.2 % → +1.7 b.
- Outsider 13+ faulů | model ≥ 70 %: n=82, vyšlo 84.1 %, model 72.9 % → +11.3 b.
- Outsider 13+ faulů | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 47.4 %, model 45.3 % → +2.2 b.
- Outsider 2+ žluté | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 60.8 %, model 57.9 % → +2.9 b.
- Outsider 2+ žluté | liga Bundesliga: n=324, vyšlo 58.6 %, model 55.3 % → +3.4 b.
- Outsider 2+ žluté | liga Eredivisie: n=349, vyšlo 53.6 %, model 47.1 % → +6.5 b.
- Outsider 2+ žluté | liga Jupiler Pro League: n=351, vyšlo 64.1 %, model 55.7 % → +8.4 b.
- Outsider 2+ žluté | liga La Liga: n=431, vyšlo 71.2 %, model 61.8 % → +9.4 b.
- Outsider 2+ žluté | liga Liga Portugal: n=335, vyšlo 75.5 %, model 68.3 % → +7.2 b.
- Outsider 2+ žluté | liga Ligue 1: n=324, vyšlo 59.0 %, model 53.2 % → +5.7 b.
- Outsider 2+ žluté | liga Premier League: n=430, vyšlo 68.6 %, model 55.4 % → +13.2 b.
- Outsider 2+ žluté | liga Serie A: n=420, vyšlo 61.9 %, model 54.4 % → +7.5 b.
- Outsider 2+ žluté | liga Süper Lig: n=341, vyšlo 70.4 %, model 63.2 % → +7.2 b.
- Outsider 2+ žluté | model ≥ 70 %: n=279, vyšlo 74.2 %, model 73.0 % → +1.2 b.
- Outsider 2+ žluté | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 66.5 %, model 56.8 % → +9.7 b.
- Outsider 3+ rohy | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 58.5 %, model 71.6 % → -13.0 b.
- Outsider 3+ rohy | liga Bundesliga: n=324, vyšlo 72.5 %, model 79.3 % → -6.8 b.
- Outsider 3+ rohy | liga Eredivisie: n=349, vyšlo 74.5 %, model 78.4 % → -3.9 b.
- Outsider 3+ rohy | liga Jupiler Pro League: n=351, vyšlo 74.6 %, model 79.1 % → -4.4 b.
- Outsider 3+ rohy | liga La Liga: n=431, vyšlo 73.3 %, model 77.1 % → -3.8 b.
- Outsider 3+ rohy | liga Liga Portugal: n=335, vyšlo 64.5 %, model 71.0 % → -6.6 b.
- Outsider 3+ rohy | liga Ligue 1: n=324, vyšlo 66.4 %, model 76.3 % → -9.9 b.
- Outsider 3+ rohy | liga Premier League: n=430, vyšlo 74.2 %, model 78.1 % → -3.9 b.
- Outsider 3+ rohy | liga Serie A: n=420, vyšlo 65.5 %, model 72.8 % → -7.3 b.
- Outsider 3+ rohy | liga Süper Lig: n=341, vyšlo 69.2 %, model 77.3 % → -8.1 b.
- Outsider 3+ rohy | model ≥ 70 %: n=2744, vyšlo 72.6 %, model 79.0 % → -6.5 b.
- Outsider 3+ rohy | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 77.3 %, model 79.3 % → -2.0 b.
- Outsider pod 10,5 střely | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 65.8 %, model 48.6 % → +17.2 b.
- Outsider pod 10,5 střely | liga Bundesliga: n=324, vyšlo 44.4 %, model 35.0 % → +9.5 b.
- Outsider pod 10,5 střely | liga Eredivisie: n=349, vyšlo 40.7 %, model 34.2 % → +6.5 b.
- Outsider pod 10,5 střely | liga Jupiler Pro League: n=351, vyšlo 42.7 %, model 37.3 % → +5.5 b.
- Outsider pod 10,5 střely | liga La Liga: n=431, vyšlo 52.7 %, model 43.1 % → +9.6 b.
- Outsider pod 10,5 střely | liga Liga Portugal: n=335, vyšlo 54.9 %, model 49.4 % → +5.5 b.
- Outsider pod 10,5 střely | liga Ligue 1: n=324, vyšlo 54.9 %, model 43.0 % → +12.0 b.
- Outsider pod 10,5 střely | liga Premier League: n=430, vyšlo 48.4 %, model 44.2 % → +4.2 b.
- Outsider pod 10,5 střely | liga Serie A: n=420, vyšlo 51.9 %, model 43.0 % → +8.9 b.
- Outsider pod 10,5 střely | liga Süper Lig: n=341, vyšlo 48.4 %, model 39.3 % → +9.1 b.
- Outsider pod 10,5 střely | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 38.7 %, model 36.2 % → +2.5 b.
- Outsider pod 3,5 na bránu | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 63.4 %, model 52.7 % → +10.6 b.
- Outsider pod 3,5 na bránu | liga Bundesliga: n=324, vyšlo 46.9 %, model 41.3 % → +5.6 b.
- Outsider pod 3,5 na bránu | liga Eredivisie: n=349, vyšlo 44.4 %, model 37.0 % → +7.4 b.
- Outsider pod 3,5 na bránu | liga Jupiler Pro League: n=351, vyšlo 49.6 %, model 44.4 % → +5.2 b.
- Outsider pod 3,5 na bránu | liga La Liga: n=431, vyšlo 51.0 %, model 46.7 % → +4.4 b.
- Outsider pod 3,5 na bránu | liga Liga Portugal: n=335, vyšlo 53.4 %, model 53.3 % → +0.2 b.
- Outsider pod 3,5 na bránu | liga Ligue 1: n=324, vyšlo 53.1 %, model 47.7 % → +5.4 b.
- Outsider pod 3,5 na bránu | liga Premier League: n=430, vyšlo 53.5 %, model 49.5 % → +4.0 b.
- Outsider pod 3,5 na bránu | liga Serie A: n=420, vyšlo 56.4 %, model 49.7 % → +6.8 b.
- Outsider pod 3,5 na bránu | liga Süper Lig: n=341, vyšlo 52.8 %, model 47.9 % → +4.8 b.
- Outsider pod 3,5 na bránu | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 43.1 %, model 42.3 % → +0.8 b.
- Outsider pod 4,5 rohu | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 75.0 %, model 62.3 % → +12.7 b.
- Outsider pod 4,5 rohu | liga Bundesliga: n=324, vyšlo 62.7 %, model 51.8 % → +10.8 b.
- Outsider pod 4,5 rohu | liga Eredivisie: n=349, vyšlo 55.9 %, model 52.9 % → +3.0 b.
- Outsider pod 4,5 rohu | liga Jupiler Pro League: n=351, vyšlo 57.5 %, model 52.3 % → +5.3 b.
- Outsider pod 4,5 rohu | liga La Liga: n=431, vyšlo 61.0 %, model 54.9 % → +6.1 b.
- Outsider pod 4,5 rohu | liga Liga Portugal: n=335, vyšlo 65.7 %, model 62.9 % → +2.8 b.
- Outsider pod 4,5 rohu | liga Ligue 1: n=324, vyšlo 63.3 %, model 56.1 % → +7.2 b.
- Outsider pod 4,5 rohu | liga Premier League: n=430, vyšlo 59.8 %, model 53.8 % → +6.0 b.
- Outsider pod 4,5 rohu | liga Serie A: n=420, vyšlo 66.9 %, model 61.0 % → +5.9 b.
- Outsider pod 4,5 rohu | liga Süper Lig: n=341, vyšlo 63.9 %, model 54.9 % → +9.0 b.
- Outsider pod 4,5 rohu | model ≥ 70 %: n=284, vyšlo 73.9 %, model 74.5 % → -0.6 b.
- Outsider pod 4,5 rohu | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 53.6 %, model 51.9 % → +1.7 b.
- Rohy celkem 10+ (nad 9,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 54.7 %, model 47.1 % → +7.7 b.
- Rohy celkem 10+ (nad 9,5) | liga Bundesliga: n=324, vyšlo 51.9 %, model 49.2 % → +2.6 b.
- Rohy celkem 10+ (nad 9,5) | liga Eredivisie: n=349, vyšlo 55.0 %, model 52.8 % → +2.2 b.
- Rohy celkem 10+ (nad 9,5) | liga Jupiler Pro League: n=351, vyšlo 56.4 %, model 50.5 % → +5.9 b.
- Rohy celkem 10+ (nad 9,5) | liga La Liga: n=431, vyšlo 50.6 %, model 47.8 % → +2.8 b.
- Rohy celkem 10+ (nad 9,5) | liga Liga Portugal: n=335, vyšlo 51.3 %, model 41.7 % → +9.7 b.
- Rohy celkem 10+ (nad 9,5) | liga Ligue 1: n=324, vyšlo 47.5 %, model 45.4 % → +2.1 b.
- Rohy celkem 10+ (nad 9,5) | liga Premier League: n=430, vyšlo 56.0 %, model 48.4 % → +7.6 b.
- Rohy celkem 10+ (nad 9,5) | liga Serie A: n=420, vyšlo 43.1 %, model 41.5 % → +1.6 b.
- Rohy celkem 10+ (nad 9,5) | liga Süper Lig: n=341, vyšlo 46.0 %, model 46.0 % → +0.0 b.
- Rohy celkem 10+ (nad 9,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 46.3 %, model 46.1 % → +0.3 b.
- Rohy celkem 11+ (nad 10,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 43.2 %, model 38.0 % → +5.2 b.
- Rohy celkem 11+ (nad 10,5) | liga Bundesliga: n=324, vyšlo 39.5 %, model 40.2 % → -0.7 b.
- Rohy celkem 11+ (nad 10,5) | liga Eredivisie: n=349, vyšlo 45.6 %, model 43.7 % → +1.9 b.
- Rohy celkem 11+ (nad 10,5) | liga Jupiler Pro League: n=351, vyšlo 44.2 %, model 41.4 % → +2.8 b.
- Rohy celkem 11+ (nad 10,5) | liga La Liga: n=431, vyšlo 39.0 %, model 38.7 % → +0.2 b.
- Rohy celkem 11+ (nad 10,5) | liga Liga Portugal: n=335, vyšlo 39.7 %, model 32.8 % → +6.9 b.
- Rohy celkem 11+ (nad 10,5) | liga Ligue 1: n=324, vyšlo 35.2 %, model 36.4 % → -1.2 b.
- Rohy celkem 11+ (nad 10,5) | liga Premier League: n=430, vyšlo 41.4 %, model 39.3 % → +2.1 b.
- Rohy celkem 11+ (nad 10,5) | liga Serie A: n=420, vyšlo 33.1 %, model 32.7 % → +0.4 b.
- Rohy celkem 11+ (nad 10,5) | liga Süper Lig: n=341, vyšlo 36.4 %, model 37.0 % → -0.6 b.
- Rohy celkem 11+ (nad 10,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 35.3 %, model 37.1 % → -1.7 b.
- Rohy celkem 8+ (nad 7,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 75.0 %, model 66.5 % → +8.5 b.
- Rohy celkem 8+ (nad 7,5) | liga Bundesliga: n=324, vyšlo 75.0 %, model 68.4 % → +6.6 b.
- Rohy celkem 8+ (nad 7,5) | liga Eredivisie: n=349, vyšlo 80.2 %, model 71.4 % → +8.8 b.
- Rohy celkem 8+ (nad 7,5) | liga Jupiler Pro League: n=351, vyšlo 79.2 %, model 69.6 % → +9.6 b.
- Rohy celkem 8+ (nad 7,5) | liga La Liga: n=431, vyšlo 71.2 %, model 67.1 % → +4.1 b.
- Rohy celkem 8+ (nad 7,5) | liga Liga Portugal: n=335, vyšlo 70.7 %, model 61.8 % → +9.0 b.
- Rohy celkem 8+ (nad 7,5) | liga Ligue 1: n=324, vyšlo 67.3 %, model 65.1 % → +2.2 b.
- Rohy celkem 8+ (nad 7,5) | liga Premier League: n=430, vyšlo 76.0 %, model 67.8 % → +8.3 b.
- Rohy celkem 8+ (nad 7,5) | liga Serie A: n=420, vyšlo 67.4 %, model 61.6 % → +5.8 b.
- Rohy celkem 8+ (nad 7,5) | liga Süper Lig: n=341, vyšlo 67.4 %, model 65.7 % → +1.7 b.
- Rohy celkem 8+ (nad 7,5) | model ≥ 70 %: n=1000, vyšlo 77.9 %, model 73.5 % → +4.4 b.
- Rohy celkem 8+ (nad 7,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 68.8 %, model 65.6 % → +3.2 b.
- Rohy celkem 9+ (nad 8,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 65.4 %, model 56.7 % → +8.7 b.
- Rohy celkem 9+ (nad 8,5) | liga Bundesliga: n=324, vyšlo 62.7 %, model 58.8 % → +3.8 b.
- Rohy celkem 9+ (nad 8,5) | liga Eredivisie: n=349, vyšlo 69.9 %, model 62.2 % → +7.7 b.
- Rohy celkem 9+ (nad 8,5) | liga Jupiler Pro League: n=351, vyšlo 67.0 %, model 60.1 % → +6.9 b.
- Rohy celkem 9+ (nad 8,5) | liga La Liga: n=431, vyšlo 61.3 %, model 57.4 % → +3.9 b.
- Rohy celkem 9+ (nad 8,5) | liga Liga Portugal: n=335, vyšlo 61.8 %, model 51.5 % → +10.3 b.
- Rohy celkem 9+ (nad 8,5) | liga Ligue 1: n=324, vyšlo 57.4 %, model 55.1 % → +2.3 b.
- Rohy celkem 9+ (nad 8,5) | liga Premier League: n=430, vyšlo 67.7 %, model 58.1 % → +9.6 b.
- Rohy celkem 9+ (nad 8,5) | liga Serie A: n=420, vyšlo 54.8 %, model 51.3 % → +3.5 b.
- Rohy celkem 9+ (nad 8,5) | liga Süper Lig: n=341, vyšlo 56.3 %, model 55.8 % → +0.5 b.
- Rohy celkem 9+ (nad 8,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 57.8 %, model 55.7 % → +2.1 b.
- Rohy celkem pod 10,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 56.8 %, model 62.0 % → -5.2 b.
- Rohy celkem pod 10,5 | liga Bundesliga: n=324, vyšlo 60.5 %, model 59.8 % → +0.7 b.
- Rohy celkem pod 10,5 | liga Eredivisie: n=349, vyšlo 54.4 %, model 56.3 % → -1.9 b.
- Rohy celkem pod 10,5 | liga Jupiler Pro League: n=351, vyšlo 55.8 %, model 58.6 % → -2.8 b.
- Rohy celkem pod 10,5 | liga La Liga: n=431, vyšlo 61.0 %, model 61.3 % → -0.2 b.
- Rohy celkem pod 10,5 | liga Liga Portugal: n=335, vyšlo 60.3 %, model 67.2 % → -6.9 b.
- Rohy celkem pod 10,5 | liga Ligue 1: n=324, vyšlo 64.8 %, model 63.6 % → +1.2 b.
- Rohy celkem pod 10,5 | liga Premier League: n=430, vyšlo 58.6 %, model 60.7 % → -2.1 b.
- Rohy celkem pod 10,5 | liga Serie A: n=420, vyšlo 66.9 %, model 67.3 % → -0.4 b.
- Rohy celkem pod 10,5 | liga Süper Lig: n=341, vyšlo 63.6 %, model 63.0 % → +0.6 b.
- Rohy celkem pod 10,5 | model ≥ 70 %: n=440, vyšlo 67.7 %, model 73.4 % → -5.7 b.
- Rohy celkem pod 10,5 | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 64.7 %, model 62.9 % → +1.7 b.
- Rohy celkem pod 11,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 67.2 %, model 70.0 % → -2.8 b.
- Rohy celkem pod 11,5 | liga Bundesliga: n=324, vyšlo 69.4 %, model 68.0 % → +1.4 b.
- Rohy celkem pod 11,5 | liga Eredivisie: n=349, vyšlo 65.6 %, model 64.7 % → +0.9 b.
- Rohy celkem pod 11,5 | liga Jupiler Pro League: n=351, vyšlo 69.2 %, model 66.9 % → +2.3 b.
- Rohy celkem pod 11,5 | liga La Liga: n=431, vyšlo 69.8 %, model 69.3 % → +0.5 b.
- Rohy celkem pod 11,5 | liga Liga Portugal: n=335, vyšlo 74.0 %, model 74.8 % → -0.8 b.
- Rohy celkem pod 11,5 | liga Ligue 1: n=324, vyšlo 73.1 %, model 71.6 % → +1.6 b.
- Rohy celkem pod 11,5 | liga Premier League: n=430, vyšlo 69.8 %, model 68.8 % → +0.9 b.
- Rohy celkem pod 11,5 | liga Serie A: n=420, vyšlo 77.1 %, model 74.9 % → +2.2 b.
- Rohy celkem pod 11,5 | liga Süper Lig: n=341, vyšlo 74.8 %, model 71.1 % → +3.7 b.
- Rohy celkem pod 11,5 | model ≥ 70 %: n=1691, vyšlo 75.6 %, model 75.2 % → +0.4 b.
- Rohy celkem pod 11,5 | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 75.3 %, model 70.9 % → +4.4 b.
- Střely celkem 22+ (nad 21,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 83.8 %, model 68.9 % → +14.9 b.
- Střely celkem 22+ (nad 21,5) | liga Bundesliga: n=324, vyšlo 84.3 %, model 72.2 % → +12.1 b.
- Střely celkem 22+ (nad 21,5) | liga Eredivisie: n=349, vyšlo 89.7 %, model 77.2 % → +12.4 b.
- Střely celkem 22+ (nad 21,5) | liga Jupiler Pro League: n=351, vyšlo 82.3 %, model 70.1 % → +12.3 b.
- Střely celkem 22+ (nad 21,5) | liga La Liga: n=431, vyšlo 75.9 %, model 65.3 % → +10.5 b.
- Střely celkem 22+ (nad 21,5) | liga Liga Portugal: n=335, vyšlo 71.3 %, model 61.4 % → +10.0 b.
- Střely celkem 22+ (nad 21,5) | liga Ligue 1: n=324, vyšlo 75.0 %, model 64.0 % → +11.0 b.
- Střely celkem 22+ (nad 21,5) | liga Premier League: n=430, vyšlo 79.8 %, model 63.8 % → +16.0 b.
- Střely celkem 22+ (nad 21,5) | liga Serie A: n=420, vyšlo 72.6 %, model 66.5 % → +6.1 b.
- Střely celkem 22+ (nad 21,5) | liga Süper Lig: n=341, vyšlo 75.1 %, model 68.7 % → +6.4 b.
- Střely celkem 22+ (nad 21,5) | model ≥ 70 %: n=1245, vyšlo 88.8 %, model 76.0 % → +12.8 b.
- Střely celkem 22+ (nad 21,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 73.0 %, model 66.2 % → +6.8 b.
- Střely celkem 25+ (nad 24,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 66.5 %, model 55.0 % → +11.5 b.
- Střely celkem 25+ (nad 24,5) | liga Bundesliga: n=324, vyšlo 66.0 %, model 58.8 % → +7.3 b.
- Střely celkem 25+ (nad 24,5) | liga Eredivisie: n=349, vyšlo 75.1 %, model 64.8 % → +10.3 b.
- Střely celkem 25+ (nad 24,5) | liga Jupiler Pro League: n=351, vyšlo 70.4 %, model 56.2 % → +14.2 b.
- Střely celkem 25+ (nad 24,5) | liga La Liga: n=431, vyšlo 58.5 %, model 50.8 % → +7.7 b.
- Střely celkem 25+ (nad 24,5) | liga Liga Portugal: n=335, vyšlo 51.0 %, model 46.3 % → +4.8 b.
- Střely celkem 25+ (nad 24,5) | liga Ligue 1: n=324, vyšlo 55.2 %, model 49.2 % → +6.0 b.
- Střely celkem 25+ (nad 24,5) | liga Premier League: n=430, vyšlo 58.1 %, model 49.1 % → +9.1 b.
- Střely celkem 25+ (nad 24,5) | liga Serie A: n=420, vyšlo 53.3 %, model 52.2 % → +1.2 b.
- Střely celkem 25+ (nad 24,5) | liga Süper Lig: n=341, vyšlo 60.7 %, model 54.6 % → +6.1 b.
- Střely celkem 25+ (nad 24,5) | model ≥ 70 %: n=165, vyšlo 87.3 %, model 74.1 % → +13.2 b.
- Střely celkem 25+ (nad 24,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 55.3 %, model 51.8 % → +3.5 b.
- Žluté celkem 3+ (nad 2,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 66.7 %, model 69.2 % → -2.5 b.
- Žluté celkem 3+ (nad 2,5) | liga Bundesliga: n=324, vyšlo 71.9 %, model 69.3 % → +2.6 b.
- Žluté celkem 3+ (nad 2,5) | liga Eredivisie: n=349, vyšlo 61.9 %, model 59.5 % → +2.4 b.
- Žluté celkem 3+ (nad 2,5) | liga Jupiler Pro League: n=351, vyšlo 73.2 %, model 68.5 % → +4.7 b.
- Žluté celkem 3+ (nad 2,5) | liga La Liga: n=431, vyšlo 82.6 %, model 75.0 % → +7.6 b.
- Žluté celkem 3+ (nad 2,5) | liga Liga Portugal: n=335, vyšlo 83.6 %, model 81.3 % → +2.2 b.
- Žluté celkem 3+ (nad 2,5) | liga Ligue 1: n=324, vyšlo 74.4 %, model 66.9 % → +7.5 b.
- Žluté celkem 3+ (nad 2,5) | liga Premier League: n=430, vyšlo 73.7 %, model 67.6 % → +6.1 b.
- Žluté celkem 3+ (nad 2,5) | liga Serie A: n=420, vyšlo 73.3 %, model 66.0 % → +7.4 b.
- Žluté celkem 3+ (nad 2,5) | liga Süper Lig: n=341, vyšlo 79.5 %, model 76.5 % → +3.0 b.
- Žluté celkem 3+ (nad 2,5) | model ≥ 70 %: n=1724, vyšlo 79.9 %, model 76.7 % → +3.2 b.
- Žluté celkem 3+ (nad 2,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 78.8 %, model 70.7 % → +8.1 b.
- Žluté celkem 4+ (nad 3,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 44.8 %, model 51.7 % → -6.9 b.
- Žluté celkem 4+ (nad 3,5) | liga Bundesliga: n=324, vyšlo 50.3 %, model 51.5 % → -1.2 b.
- Žluté celkem 4+ (nad 3,5) | liga Eredivisie: n=349, vyšlo 39.0 %, model 40.5 % → -1.5 b.
- Žluté celkem 4+ (nad 3,5) | liga Jupiler Pro League: n=351, vyšlo 52.7 %, model 50.5 % → +2.2 b.
- Žluté celkem 4+ (nad 3,5) | liga La Liga: n=431, vyšlo 66.1 %, model 58.4 % → +7.7 b.
- Žluté celkem 4+ (nad 3,5) | liga Liga Portugal: n=335, vyšlo 70.1 %, model 67.2 % → +2.9 b.
- Žluté celkem 4+ (nad 3,5) | liga Ligue 1: n=324, vyšlo 52.8 %, model 48.6 % → +4.2 b.
- Žluté celkem 4+ (nad 3,5) | liga Premier League: n=430, vyšlo 58.1 %, model 49.4 % → +8.7 b.
- Žluté celkem 4+ (nad 3,5) | liga Serie A: n=420, vyšlo 49.0 %, model 47.6 % → +1.4 b.
- Žluté celkem 4+ (nad 3,5) | liga Süper Lig: n=341, vyšlo 59.5 %, model 60.6 % → -1.1 b.
- Žluté celkem 4+ (nad 3,5) | model ≥ 70 %: n=165, vyšlo 68.5 %, model 73.1 % → -4.6 b.
- Žluté celkem 4+ (nad 3,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 61.2 %, model 53.4 % → +7.7 b.
- Žluté celkem 5+ (nad 4,5) | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 27.8 %, model 35.9 % → -8.1 b.
- Žluté celkem 5+ (nad 4,5) | liga Bundesliga: n=324, vyšlo 31.2 %, model 35.3 % → -4.2 b.
- Žluté celkem 5+ (nad 4,5) | liga Eredivisie: n=349, vyšlo 23.2 %, model 25.2 % → -2.0 b.
- Žluté celkem 5+ (nad 4,5) | liga Jupiler Pro League: n=351, vyšlo 37.6 %, model 34.4 % → +3.2 b.
- Žluté celkem 5+ (nad 4,5) | liga La Liga: n=431, vyšlo 46.9 %, model 42.2 % → +4.6 b.
- Žluté celkem 5+ (nad 4,5) | liga Liga Portugal: n=335, vyšlo 54.0 %, model 52.1 % → +1.9 b.
- Žluté celkem 5+ (nad 4,5) | liga Ligue 1: n=324, vyšlo 30.6 %, model 32.6 % → -2.0 b.
- Žluté celkem 5+ (nad 4,5) | liga Premier League: n=430, vyšlo 35.6 %, model 33.3 % → +2.3 b.
- Žluté celkem 5+ (nad 4,5) | liga Serie A: n=420, vyšlo 30.2 %, model 31.7 % → -1.5 b.
- Žluté celkem 5+ (nad 4,5) | liga Süper Lig: n=341, vyšlo 41.1 %, model 44.8 % → -3.7 b.
- Žluté celkem 5+ (nad 4,5) | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 43.3 %, model 37.6 % → +5.7 b.
- Žluté celkem pod 4,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 72.2 %, model 64.1 % → +8.1 b.
- Žluté celkem pod 4,5 | liga Bundesliga: n=324, vyšlo 68.8 %, model 64.7 % → +4.2 b.
- Žluté celkem pod 4,5 | liga Eredivisie: n=349, vyšlo 76.8 %, model 74.8 % → +2.0 b.
- Žluté celkem pod 4,5 | liga Jupiler Pro League: n=351, vyšlo 62.4 %, model 65.6 % → -3.2 b.
- Žluté celkem pod 4,5 | liga La Liga: n=431, vyšlo 53.1 %, model 57.8 % → -4.6 b.
- Žluté celkem pod 4,5 | liga Liga Portugal: n=335, vyšlo 46.0 %, model 47.9 % → -1.9 b.
- Žluté celkem pod 4,5 | liga Ligue 1: n=324, vyšlo 69.4 %, model 67.4 % → +2.0 b.
- Žluté celkem pod 4,5 | liga Premier League: n=430, vyšlo 64.4 %, model 66.7 % → -2.3 b.
- Žluté celkem pod 4,5 | liga Serie A: n=420, vyšlo 69.8 %, model 68.3 % → +1.5 b.
- Žluté celkem pod 4,5 | liga Süper Lig: n=341, vyšlo 58.9 %, model 55.2 % → +3.7 b.
- Žluté celkem pod 4,5 | model ≥ 70 %: n=902, vyšlo 75.8 %, model 75.6 % → +0.3 b.
- Žluté celkem pod 4,5 | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 56.7 %, model 62.4 % → -5.7 b.
- Žluté celkem pod 5,5 | favorit ≥ 65 % (kurz ≤ ~1,5): n=784, vyšlo 83.5 %, model 76.5 % → +7.0 b.
- Žluté celkem pod 5,5 | liga Bundesliga: n=324, vyšlo 84.3 %, model 77.3 % → +6.9 b.
- Žluté celkem pod 5,5 | liga Eredivisie: n=349, vyšlo 87.1 %, model 85.4 % → +1.7 b.
- Žluté celkem pod 5,5 | liga Jupiler Pro League: n=351, vyšlo 79.8 %, model 78.1 % → +1.7 b.
- Žluté celkem pod 5,5 | liga La Liga: n=431, vyšlo 68.4 %, model 71.4 % → -3.0 b.
- Žluté celkem pod 5,5 | liga Liga Portugal: n=335, vyšlo 64.2 %, model 61.9 % → +2.3 b.
- Žluté celkem pod 5,5 | liga Ligue 1: n=324, vyšlo 84.3 %, model 79.6 % → +4.6 b.
- Žluté celkem pod 5,5 | liga Premier League: n=430, vyšlo 78.8 %, model 79.0 % → -0.2 b.
- Žluté celkem pod 5,5 | liga Serie A: n=420, vyšlo 83.8 %, model 80.3 % → +3.5 b.
- Žluté celkem pod 5,5 | liga Süper Lig: n=341, vyšlo 71.3 %, model 68.9 % → +2.3 b.
- Žluté celkem pod 5,5 | model ≥ 70 %: n=2501, vyšlo 81.3 %, model 79.9 % → +1.4 b.
- Žluté celkem pod 5,5 | vyrovnaný zápas (favorit < 45 %): n=801, vyšlo 73.5 %, model 75.2 % → -1.6 b.

## Simulace tiketů (nohy z různých zápasů téhož dne, šance = skutečná úspěšnost typu nohy)
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 2 nohy, nohy ~1,45–1,8: tiketů 130, vyšlo 50 % (čekáno 42 %) → férový kurz tiketu ~2.0
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 2 nohy, nohy ~1,1–1,45: tiketů 130, vyšlo 77 % (čekáno 75 %) → férový kurz tiketu ~1.3
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 3 nohy, nohy ~1,45–1,8: tiketů 108, vyšlo 34 % (čekáno 27 %) → férový kurz tiketu ~2.9
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 3 nohy, nohy ~1,1–1,45: tiketů 108, vyšlo 61 % (čekáno 65 %) → férový kurz tiketu ~1.6
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 4 nohy, nohy ~1,45–1,8: tiketů 84, vyšlo 27 % (čekáno 17 %) → férový kurz tiketu ~3.7
- favorit dominuje (rohy/střely/na bránu favorita, kurz favorita ≤ 1,5) | 4 nohy, nohy ~1,1–1,45: tiketů 84, vyšlo 52 % (čekáno 56 %) → férový kurz tiketu ~1.9
- karty/fauly ve vyrovnaném zápase | 2 nohy, nohy ~1,45–1,8: tiketů 133, vyšlo 73 % (čekáno 45 %) → férový kurz tiketu ~1.4
- karty/fauly ve vyrovnaném zápase | 2 nohy, nohy ~1,1–1,45: tiketů 133, vyšlo 70 % (čekáno 60 %) → férový kurz tiketu ~1.4
- karty/fauly ve vyrovnaném zápase | 3 nohy, nohy ~1,45–1,8: tiketů 106, vyšlo 59 % (čekáno 31 %) → férový kurz tiketu ~1.7
- karty/fauly ve vyrovnaném zápase | 3 nohy, nohy ~1,1–1,45: tiketů 106, vyšlo 59 % (čekáno 47 %) → férový kurz tiketu ~1.7
- karty/fauly ve vyrovnaném zápase | 4 nohy, nohy ~1,45–1,8: tiketů 89, vyšlo 45 % (čekáno 20 %) → férový kurz tiketu ~2.2
- karty/fauly ve vyrovnaném zápase | 4 nohy, nohy ~1,1–1,45: tiketů 89, vyšlo 49 % (čekáno 36 %) → férový kurz tiketu ~2.0
- mix obou | 2 nohy, nohy ~1,45–1,8: tiketů 175, vyšlo 47 % (čekáno 37 %) → férový kurz tiketu ~2.1
- mix obou | 2 nohy, nohy ~1,1–1,45: tiketů 175, vyšlo 64 % (čekáno 60 %) → férový kurz tiketu ~1.6
- mix obou | 3 nohy, nohy ~1,45–1,8: tiketů 145, vyšlo 38 % (čekáno 23 %) → férový kurz tiketu ~2.6
- mix obou | 3 nohy, nohy ~1,1–1,45: tiketů 145, vyšlo 52 % (čekáno 47 %) → férový kurz tiketu ~1.9
- mix obou | 4 nohy, nohy ~1,45–1,8: tiketů 124, vyšlo 32 % (čekáno 14 %) → férový kurz tiketu ~3.1
- mix obou | 4 nohy, nohy ~1,1–1,45: tiketů 124, vyšlo 51 % (čekáno 37 %) → férový kurz tiketu ~2.0
