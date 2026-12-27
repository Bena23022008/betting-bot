# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0876, n=11222, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0877, n=11222, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0877, n=11222, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0878, n=11222, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0892, n=11222, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0901, n=11222, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0904, n=11222, četnost 11 %; 69 tipů ≥70 %: vyšlo 51 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0975, n=11222, četnost 11 %; 121 tipů ≥70 %: vyšlo 43 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5843, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2538, předpověď 14.6 %, vyšlo 10.5 %
  20–30 %: n=1393, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=756, předpověď 34.6 %, vyšlo 25.7 %
  40–50 %: n=368, předpověď 44.5 %, vyšlo 30.7 %
  50–60 %: n=193, předpověď 54.4 %, vyšlo 44.0 %
  60–70 %: n=131, předpověď 63.8 %, vyšlo 47.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6888, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=2011, předpověď 14.4 %, vyšlo 13.0 %
  20–30 %: n=1145, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=600, předpověď 34.7 %, vyšlo 29.5 %
  40–50 %: n=319, předpověď 44.8 %, vyšlo 34.2 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=73, předpověď 64.0 %, vyšlo 53.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6888, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=2011, předpověď 14.4 %, vyšlo 13.0 %
  20–30 %: n=1145, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=600, předpověď 34.7 %, vyšlo 29.5 %
  40–50 %: n=319, předpověď 44.8 %, vyšlo 34.2 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=73, předpověď 64.0 %, vyšlo 53.4 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1623, n=11222, četnost 27 %; 626 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1623, n=11222, četnost 27 %; 645 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1623, n=11222, četnost 27 %; 627 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1633, n=11222, četnost 27 %; 610 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1636, n=11222, četnost 27 %; 626 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1650, n=11222, četnost 27 %; 733 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1656, n=11222, četnost 27 %; 425 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1752, n=11222, četnost 27 %; 1045 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2790, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=2054, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1798, předpověď 25.0 %, vyšlo 22.1 %
  30–40 %: n=1257, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1056, předpověď 44.9 %, vyšlo 41.1 %
  50–60 %: n=940, předpověď 54.9 %, vyšlo 50.4 %
  60–70 %: n=701, předpověď 64.9 %, vyšlo 60.5 %
  70–80 %: n=439, předpověď 74.6 %, vyšlo 65.4 %
  80–90 %: n=187, předpověď 83.8 %, vyšlo 74.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3499, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1938, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1528, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=1168, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=960, předpověď 44.9 %, vyšlo 43.0 %
  50–60 %: n=831, předpověď 54.8 %, vyšlo 53.2 %
  60–70 %: n=672, předpověď 64.5 %, vyšlo 59.1 %
  70–80 %: n=427, předpověď 74.5 %, vyšlo 66.0 %
  80–90 %: n=163, předpověď 83.6 %, vyšlo 76.1 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3499, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1938, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1528, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=1168, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=960, předpověď 44.9 %, vyšlo 43.0 %
  50–60 %: n=831, předpověď 54.8 %, vyšlo 53.2 %
  60–70 %: n=672, předpověď 64.5 %, vyšlo 59.1 %
  70–80 %: n=427, předpověď 74.5 %, vyšlo 66.0 %
  80–90 %: n=163, předpověď 83.6 %, vyšlo 76.1 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0656, n=11222, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0657, n=11222, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0657, n=11222, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0657, n=11222, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0675, n=11222, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=11222, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0687, n=11222, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0764, n=11222, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7370, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1870, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=988, předpověď 24.8 %, vyšlo 21.2 %
  30–40 %: n=548, předpověď 34.6 %, vyšlo 24.6 %
  40–50 %: n=289, předpověď 44.3 %, vyšlo 33.2 %
  50–60 %: n=96, předpověď 54.5 %, vyšlo 39.6 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8247, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1365, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=812, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=410, předpověď 34.7 %, vyšlo 26.6 %
  40–50 %: n=226, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=99, předpověď 53.7 %, vyšlo 43.4 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8247, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1365, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=812, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=410, předpověď 34.7 %, vyšlo 26.6 %
  40–50 %: n=226, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=99, předpověď 53.7 %, vyšlo 43.4 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1008, n=11222, četnost 15 %; 232 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1009, n=11222, četnost 15 %; 227 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1010, n=11222, četnost 15 %; 234 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1018, n=11222, četnost 15 %; 191 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=11222, četnost 15 %; 197 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1055, n=11222, četnost 15 %; 240 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1055, n=11222, četnost 15 %; 131 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1148, n=11222, četnost 15 %; 404 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5771, předpověď 4.8 %, vyšlo 3.8 %
  10–20 %: n=2008, předpověď 14.5 %, vyšlo 11.6 %
  20–30 %: n=1085, předpověď 24.7 %, vyšlo 22.9 %
  30–40 %: n=802, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=657, předpověď 44.7 %, vyšlo 37.4 %
  50–60 %: n=436, předpověď 54.5 %, vyšlo 45.9 %
  60–70 %: n=266, předpověď 64.3 %, vyšlo 55.6 %
  70–80 %: n=123, předpověď 74.4 %, vyšlo 57.7 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6808, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1413, předpověď 14.6 %, vyšlo 16.8 %
  20–30 %: n=883, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=731, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=521, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=394, předpověď 54.7 %, vyšlo 48.0 %
  60–70 %: n=240, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=152, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6808, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1413, předpověď 14.6 %, vyšlo 16.8 %
  20–30 %: n=883, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=731, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=521, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=394, předpověď 54.7 %, vyšlo 48.0 %
  60–70 %: n=240, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=152, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1752, n=11222, četnost 54 %; 4053 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1753, n=11222, četnost 54 %; 4053 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1753, n=11222, četnost 54 %; 4042 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1762, n=11222, četnost 54 %; 4099 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1772, n=11222, četnost 54 %; 3854 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1796, n=11222, četnost 54 %; 3875 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1837, n=11222, četnost 54 %; 2882 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1902, n=11222, četnost 54 %; 4292 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1432, předpověď 4.0 %, vyšlo 2.0 %
  10–20 %: n=417, předpověď 15.3 %, vyšlo 27.3 %
  20–30 %: n=696, předpověď 25.7 %, vyšlo 36.9 %
  30–40 %: n=1023, předpověď 35.3 %, vyšlo 41.0 %
  40–50 %: n=1200, předpověď 45.2 %, vyšlo 47.4 %
  50–60 %: n=1335, předpověď 55.0 %, vyšlo 53.6 %
  60–70 %: n=1265, předpověď 65.0 %, vyšlo 63.0 %
  70–80 %: n=1296, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1398, předpověď 84.8 %, vyšlo 83.1 %
  90–100 %: n=1160, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1539, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=454, předpověď 15.2 %, vyšlo 32.4 %
  20–30 %: n=729, předpověď 25.3 %, vyšlo 35.0 %
  30–40 %: n=967, předpověď 35.2 %, vyšlo 41.5 %
  40–50 %: n=1156, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1145, předpověď 55.1 %, vyšlo 53.4 %
  60–70 %: n=1179, předpověď 65.0 %, vyšlo 60.6 %
  70–80 %: n=1218, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1473, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1362, předpověď 94.3 %, vyšlo 93.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1539, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=454, předpověď 15.2 %, vyšlo 32.4 %
  20–30 %: n=729, předpověď 25.3 %, vyšlo 35.0 %
  30–40 %: n=967, předpověď 35.2 %, vyšlo 41.5 %
  40–50 %: n=1156, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1145, předpověď 55.1 %, vyšlo 53.4 %
  60–70 %: n=1179, předpověď 65.0 %, vyšlo 60.6 %
  70–80 %: n=1218, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1473, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1362, předpověď 94.3 %, vyšlo 93.6 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1543, n=11222, četnost 29 %; 1143 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1545, n=11222, četnost 29 %; 1188 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=11222, četnost 29 %; 1156 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1551, n=11222, četnost 29 %; 1188 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1567, n=11222, četnost 29 %; 1093 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1590, n=11222, četnost 29 %; 1158 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1600, n=11222, četnost 29 %; 746 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1694, n=11222, četnost 29 %; 1447 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3154, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1950, předpověď 15.0 %, vyšlo 15.7 %
  20–30 %: n=1343, předpověď 24.9 %, vyšlo 23.5 %
  30–40 %: n=1119, předpověď 35.0 %, vyšlo 33.5 %
  40–50 %: n=903, předpověď 44.9 %, vyšlo 41.3 %
  50–60 %: n=822, předpověď 55.0 %, vyšlo 51.9 %
  60–70 %: n=838, předpověď 64.9 %, vyšlo 61.8 %
  70–80 %: n=634, předpověď 74.6 %, vyšlo 69.4 %
  80–90 %: n=333, předpověď 84.3 %, vyšlo 75.1 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3832, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1702, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=1258, předpověď 24.9 %, vyšlo 26.1 %
  30–40 %: n=961, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=820, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=756, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=750, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=585, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=402, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=156, předpověď 93.2 %, vyšlo 87.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3832, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1702, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=1258, předpověď 24.9 %, vyšlo 26.1 %
  30–40 %: n=961, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=820, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=756, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=750, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=585, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=402, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=156, předpověď 93.2 %, vyšlo 87.2 %

## 1+ faul
- Poisson sezóna: Brier 0.2088, n=11222, četnost 53 %; 2941 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=11222, četnost 53 %; 3140 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2167, n=11222, četnost 53 %; 1824 tipů ≥70 %: vyšlo 71 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1384, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=230, předpověď 15.5 %, vyšlo 33.5 %
  20–30 %: n=389, předpověď 25.2 %, vyšlo 40.4 %
  30–40 %: n=917, předpověď 36.0 %, vyšlo 47.9 %
  40–50 %: n=1156, předpověď 45.9 %, vyšlo 54.5 %
  50–60 %: n=2107, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2098, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1908, předpověď 74.6 %, vyšlo 69.0 %
  80–90 %: n=936, předpověď 83.9 %, vyšlo 77.5 %
  90–100 %: n=97, předpověď 92.4 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1677, n=11222, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1700, n=11222, četnost 23 %; 126 tipů ≥70 %: vyšlo 49 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1708, n=11222, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2934, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2324, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2181, předpověď 24.6 %, vyšlo 23.7 %
  30–40 %: n=1910, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1058, předpověď 44.7 %, vyšlo 36.7 %
  50–60 %: n=575, předpověď 54.9 %, vyšlo 43.7 %
  60–70 %: n=176, předpověď 64.5 %, vyšlo 45.5 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1301, n=11222, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1312, n=11222, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1312, n=11222, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4953, předpověď 3.9 %, vyšlo 11.6 %
  10–20 %: n=3687, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1770, předpověď 24.3 %, vyšlo 19.5 %
  30–40 %: n=747, předpověď 33.8 %, vyšlo 19.7 %
  40–50 %: n=58, předpověď 44.6 %, vyšlo 20.7 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3202, vyšlo 64.2 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1837, vyšlo 74.4 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1677, vyšlo 71.4 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2055, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3202, vyšlo 85.2 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3140, vyšlo 85.1 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=440, vyšlo 59.5 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=445, vyšlo 66.3 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=265, vyšlo 69.8 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=391, vyšlo 69.8 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=383, vyšlo 70.0 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=278, vyšlo 61.2 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=196, vyšlo 66.8 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=214, vyšlo 48.1 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=430, vyšlo 74.9 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=752, vyšlo 73.7 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=727, vyšlo 73.6 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=289, vyšlo 55.0 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=262, vyšlo 69.1 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=107, vyšlo 52.3 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=55, vyšlo 58.2 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=72, vyšlo 47.2 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=424, vyšlo 72.6 %, model 69.0 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1977, vyšlo 53.6 %, model 51.9 % → +1.7 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1886, vyšlo 50.8 %, model 45.0 % → +5.8 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 44.1 %, model 44.4 % → -0.3 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 53.7 %, model 53.2 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1834, vyšlo 84.6 %, model 86.8 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1227, vyšlo 85.7 %, model 87.2 % → -1.5 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3001, vyšlo 57.8 %, model 54.1 % → +3.7 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3404, vyšlo 51.0 %, model 53.2 % → -2.2 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=661, vyšlo 46.4 %, model 50.1 % → -3.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 60.6 %, model 58.2 % → +2.4 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 65.1 %, model 61.4 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 53.9 %, model 53.0 % → +0.9 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.7 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=424, vyšlo 35.8 %, model 38.8 % → -2.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2544, vyšlo 28.5 %, model 32.3 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2660, vyšlo 26.6 %, model 25.8 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 26.9 %, model 28.6 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=254, vyšlo 70.9 %, model 80.8 % → -9.9 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2998, vyšlo 31.2 %, model 29.7 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3757, vyšlo 24.2 %, model 28.5 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=661, vyšlo 20.9 %, model 26.9 % → -6.0 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 33.7 %, model 33.0 % → +0.7 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 32.8 %, model 33.0 % → -0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 26.9 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=424, vyšlo 40.1 %, model 41.6 % → -1.5 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1977, vyšlo 24.8 %, model 26.2 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1886, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 28.7 %, model 30.2 % → -1.5 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=501, vyšlo 74.9 %, model 83.6 % → -8.8 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=298, vyšlo 76.5 %, model 83.4 % → -6.9 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3001, vyšlo 31.7 %, model 31.1 % → +0.6 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3404, vyšlo 25.9 %, model 30.6 % → -4.7 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=661, vyšlo 21.0 %, model 27.2 % → -6.2 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 36.6 %, model 36.4 % → +0.2 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 37.6 %, model 35.1 % → +2.5 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 28.4 %, model 29.8 % → -1.4 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=424, vyšlo 10.6 %, model 14.4 % → -3.8 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2544, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2660, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 5.0 %, model 9.2 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2998, vyšlo 9.8 %, model 11.8 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3757, vyšlo 6.9 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=661, vyšlo 6.7 %, model 10.5 % → -3.9 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 11.5 %, model 13.6 % → -2.0 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 10.4 %, model 12.3 % → -1.9 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 7.4 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=424, vyšlo 20.3 %, model 22.6 % → -2.4 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1977, vyšlo 10.5 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1886, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 10.0 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 14.7 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3001, vyšlo 17.3 %, model 17.8 % → -0.5 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3404, vyšlo 12.4 %, model 17.5 % → -5.1 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=661, vyšlo 11.8 %, model 15.2 % → -3.4 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 20.3 %, model 21.4 % → -1.0 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 19.0 %, model 19.5 % → -0.5 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 14.3 %, model 17.0 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=424, vyšlo 14.6 %, model 16.9 % → -2.3 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2008, vyšlo 14.9 %, model 22.5 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2435, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6447, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7482, vyšlo 10.5 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2998, vyšlo 12.7 %, model 14.5 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=3757, vyšlo 8.9 %, model 13.9 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=661, vyšlo 8.2 %, model 13.0 % → -4.8 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1102, vyšlo 14.1 %, model 16.5 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1215, vyšlo 14.1 %, model 15.5 % → -1.4 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5080, vyšlo 10.5 %, model 13.9 % → -3.4 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
