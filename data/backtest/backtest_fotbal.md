# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0876, n=11758, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0877, n=11758, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0877, n=11758, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0878, n=11758, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0892, n=11758, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0900, n=11758, četnost 11 %; 32 tipů ≥70 %: vyšlo 59 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0904, n=11758, četnost 11 %; 73 tipů ≥70 %: vyšlo 52 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0976, n=11758, četnost 11 %; 125 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6160, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2644, předpověď 14.5 %, vyšlo 10.7 %
  20–30 %: n=1452, předpověď 24.8 %, vyšlo 18.3 %
  30–40 %: n=781, předpověď 34.6 %, vyšlo 26.0 %
  40–50 %: n=390, předpověď 44.5 %, vyšlo 30.5 %
  50–60 %: n=197, předpověď 54.4 %, vyšlo 43.1 %
  60–70 %: n=134, předpověď 63.9 %, vyšlo 47.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7264, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2075, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1200, předpověď 24.5 %, vyšlo 20.3 %
  30–40 %: n=619, předpověď 34.8 %, vyšlo 28.9 %
  40–50 %: n=335, předpověď 44.7 %, vyšlo 34.6 %
  50–60 %: n=164, předpověď 54.3 %, vyšlo 37.8 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7264, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2075, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1200, předpověď 24.5 %, vyšlo 20.3 %
  30–40 %: n=619, předpověď 34.8 %, vyšlo 28.9 %
  40–50 %: n=335, předpověď 44.7 %, vyšlo 34.6 %
  50–60 %: n=164, předpověď 54.3 %, vyšlo 37.8 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1621, n=11758, četnost 27 %; 642 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1621, n=11758, četnost 27 %; 645 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1621, n=11758, četnost 27 %; 659 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1630, n=11758, četnost 27 %; 621 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- dnešní model: Brier 0.1635, n=11758, četnost 27 %; 645 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1649, n=11758, četnost 27 %; 760 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1655, n=11758, četnost 27 %; 441 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1752, n=11758, četnost 27 %; 1088 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2930, předpověď 4.6 %, vyšlo 6.8 %
  10–20 %: n=2185, předpověď 15.1 %, vyšlo 16.3 %
  20–30 %: n=1878, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1299, předpověď 34.9 %, vyšlo 30.7 %
  40–50 %: n=1099, předpověď 44.9 %, vyšlo 41.3 %
  50–60 %: n=980, předpověď 54.9 %, vyšlo 50.7 %
  60–70 %: n=742, předpověď 64.9 %, vyšlo 59.8 %
  70–80 %: n=453, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=192, předpověď 83.7 %, vyšlo 74.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3673, předpověď 3.0 %, vyšlo 7.9 %
  10–20 %: n=2059, předpověď 14.9 %, vyšlo 17.7 %
  20–30 %: n=1600, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1213, předpověď 34.8 %, vyšlo 33.3 %
  40–50 %: n=996, předpověď 45.0 %, vyšlo 43.1 %
  50–60 %: n=864, předpověď 54.8 %, vyšlo 53.2 %
  60–70 %: n=711, předpověď 64.5 %, vyšlo 58.8 %
  70–80 %: n=435, předpověď 74.5 %, vyšlo 66.4 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3673, předpověď 3.0 %, vyšlo 7.9 %
  10–20 %: n=2059, předpověď 14.9 %, vyšlo 17.7 %
  20–30 %: n=1600, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1213, předpověď 34.8 %, vyšlo 33.3 %
  40–50 %: n=996, předpověď 45.0 %, vyšlo 43.1 %
  50–60 %: n=864, předpověď 54.8 %, vyšlo 53.2 %
  60–70 %: n=711, předpověď 64.5 %, vyšlo 58.8 %
  70–80 %: n=435, předpověď 74.5 %, vyšlo 66.4 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0652, n=11758, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0652, n=11758, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0652, n=11758, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0653, n=11758, četnost 8 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní model: Brier 0.0671, n=11758, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0680, n=11758, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0681, n=11758, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0758, n=11758, četnost 8 %; 72 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7731, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1968, předpověď 14.5 %, vyšlo 10.8 %
  20–30 %: n=1032, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=566, předpověď 34.6 %, vyšlo 25.4 %
  40–50 %: n=302, předpověď 44.2 %, vyšlo 33.1 %
  50–60 %: n=96, předpověď 54.6 %, vyšlo 39.6 %
  60–70 %: n=40, předpověď 64.2 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8664, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1421, předpověď 14.4 %, vyšlo 16.0 %
  20–30 %: n=849, předpověď 24.6 %, vyšlo 22.1 %
  30–40 %: n=424, předpověď 34.7 %, vyšlo 27.6 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8664, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1421, předpověď 14.4 %, vyšlo 16.0 %
  20–30 %: n=849, předpověď 24.6 %, vyšlo 22.1 %
  30–40 %: n=424, předpověď 34.7 %, vyšlo 27.6 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.0998, n=11758, četnost 15 %; 238 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0999, n=11758, četnost 15 %; 231 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1001, n=11758, četnost 15 %; 238 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1009, n=11758, četnost 15 %; 195 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1028, n=11758, četnost 15 %; 199 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1046, n=11758, četnost 15 %; 248 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1047, n=11758, četnost 15 %; 135 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1141, n=11758, četnost 15 %; 411 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6066, předpověď 4.8 %, vyšlo 3.7 %
  10–20 %: n=2100, předpověď 14.5 %, vyšlo 11.4 %
  20–30 %: n=1136, předpověď 24.7 %, vyšlo 22.7 %
  30–40 %: n=832, předpověď 35.0 %, vyšlo 33.8 %
  40–50 %: n=692, předpověď 44.7 %, vyšlo 38.4 %
  50–60 %: n=462, předpověď 54.6 %, vyšlo 45.5 %
  60–70 %: n=271, předpověď 64.4 %, vyšlo 56.1 %
  70–80 %: n=125, předpověď 74.4 %, vyšlo 57.6 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7158, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1460, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=933, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=760, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=546, předpověď 44.6 %, vyšlo 41.6 %
  50–60 %: n=418, předpověď 54.7 %, vyšlo 50.0 %
  60–70 %: n=245, předpověď 64.3 %, vyšlo 56.3 %
  70–80 %: n=157, předpověď 74.4 %, vyšlo 62.4 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7158, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1460, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=933, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=760, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=546, předpověď 44.6 %, vyšlo 41.6 %
  50–60 %: n=418, předpověď 54.7 %, vyšlo 50.0 %
  60–70 %: n=245, předpověď 64.3 %, vyšlo 56.3 %
  70–80 %: n=157, předpověď 74.4 %, vyšlo 62.4 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1754, n=11758, četnost 54 %; 4217 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1754, n=11758, četnost 54 %; 4223 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1755, n=11758, četnost 54 %; 4214 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1762, n=11758, četnost 54 %; 4283 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1773, n=11758, četnost 54 %; 4025 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1796, n=11758, četnost 54 %; 4060 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1836, n=11758, četnost 54 %; 3043 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1903, n=11758, četnost 54 %; 4497 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1495, předpověď 4.0 %, vyšlo 1.9 %
  10–20 %: n=431, předpověď 15.3 %, vyšlo 27.1 %
  20–30 %: n=738, předpověď 25.7 %, vyšlo 36.4 %
  30–40 %: n=1083, předpověď 35.3 %, vyšlo 41.3 %
  40–50 %: n=1269, předpověď 45.1 %, vyšlo 47.2 %
  50–60 %: n=1386, předpověď 55.0 %, vyšlo 53.7 %
  60–70 %: n=1331, předpověď 65.1 %, vyšlo 62.5 %
  70–80 %: n=1342, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1469, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1214, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1605, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=480, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=770, předpověď 25.3 %, vyšlo 35.5 %
  30–40 %: n=1028, předpověď 35.2 %, vyšlo 41.2 %
  40–50 %: n=1212, předpověď 45.0 %, vyšlo 47.2 %
  50–60 %: n=1203, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1243, předpověď 65.0 %, vyšlo 60.2 %
  70–80 %: n=1257, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1542, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1418, předpověď 94.3 %, vyšlo 93.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1605, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=480, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=770, předpověď 25.3 %, vyšlo 35.5 %
  30–40 %: n=1028, předpověď 35.2 %, vyšlo 41.2 %
  40–50 %: n=1212, předpověď 45.0 %, vyšlo 47.2 %
  50–60 %: n=1203, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1243, předpověď 65.0 %, vyšlo 60.2 %
  70–80 %: n=1257, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1542, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1418, předpověď 94.3 %, vyšlo 93.5 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1538, n=11758, četnost 29 %; 1196 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1540, n=11758, četnost 29 %; 1209 tipů ≥70 %: vyšlo 75 % (čekáno 80 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1541, n=11758, četnost 29 %; 1234 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1545, n=11758, četnost 29 %; 1240 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1560, n=11758, četnost 29 %; 1134 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1582, n=11758, četnost 29 %; 1208 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1594, n=11758, četnost 29 %; 775 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1690, n=11758, četnost 29 %; 1503 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3316, předpověď 5.1 %, vyšlo 5.6 %
  10–20 %: n=2048, předpověď 14.9 %, vyšlo 15.8 %
  20–30 %: n=1417, předpověď 24.8 %, vyšlo 23.2 %
  30–40 %: n=1164, předpověď 35.0 %, vyšlo 33.1 %
  40–50 %: n=941, předpověď 44.9 %, vyšlo 41.7 %
  50–60 %: n=857, předpověď 55.0 %, vyšlo 52.7 %
  60–70 %: n=881, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=660, předpověď 74.6 %, vyšlo 70.0 %
  80–90 %: n=342, předpověď 84.2 %, vyšlo 75.1 %
  90–100 %: n=132, předpověď 92.6 %, vyšlo 84.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=4032, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1784, předpověď 14.6 %, vyšlo 17.7 %
  20–30 %: n=1316, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=1003, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=854, předpověď 44.9 %, vyšlo 44.8 %
  50–60 %: n=797, předpověď 55.0 %, vyšlo 51.2 %
  60–70 %: n=776, předpověď 64.9 %, vyšlo 61.6 %
  70–80 %: n=624, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=415, předpověď 84.4 %, vyšlo 78.1 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=4032, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1784, předpověď 14.6 %, vyšlo 17.7 %
  20–30 %: n=1316, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=1003, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=854, předpověď 44.9 %, vyšlo 44.8 %
  50–60 %: n=797, předpověď 55.0 %, vyšlo 51.2 %
  60–70 %: n=776, předpověď 64.9 %, vyšlo 61.6 %
  70–80 %: n=624, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=415, předpověď 84.4 %, vyšlo 78.1 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %

## 1+ faul
- Poisson sezóna: Brier 0.2096, n=11758, četnost 53 %; 3104 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2133, n=11758, četnost 53 %; 3301 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2175, n=11758, četnost 53 %; 1951 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1443, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=243, předpověď 15.4 %, vyšlo 33.3 %
  20–30 %: n=399, předpověď 25.1 %, vyšlo 41.1 %
  30–40 %: n=952, předpověď 35.9 %, vyšlo 48.1 %
  40–50 %: n=1204, předpověď 45.8 %, vyšlo 54.0 %
  50–60 %: n=2188, předpověď 55.6 %, vyšlo 57.6 %
  60–70 %: n=2225, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=2018, předpověď 74.7 %, vyšlo 68.9 %
  80–90 %: n=991, předpověď 83.9 %, vyšlo 77.0 %
  90–100 %: n=95, předpověď 92.4 %, vyšlo 78.9 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1680, n=11758, četnost 23 %; 64 tipů ≥70 %: vyšlo 53 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1704, n=11758, četnost 23 %; 124 tipů ≥70 %: vyšlo 46 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1712, n=11758, četnost 23 %; 45 tipů ≥70 %: vyšlo 42 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=3054, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2412, předpověď 15.3 %, vyšlo 21.9 %
  20–30 %: n=2311, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1998, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1129, předpověď 44.7 %, vyšlo 36.2 %
  50–60 %: n=605, předpověď 54.9 %, vyšlo 44.1 %
  60–70 %: n=185, předpověď 64.3 %, vyšlo 45.9 %
  70–80 %: n=50, předpověď 73.2 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1299, n=11758, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1310, n=11758, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1313, n=11758, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5175, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3860, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1848, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=804, předpověď 33.8 %, vyšlo 20.9 %
  40–50 %: n=65, předpověď 44.3 %, vyšlo 20.0 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3385, vyšlo 64.2 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1944, vyšlo 73.9 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1772, vyšlo 71.4 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2151, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3348, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3281, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=469, vyšlo 59.3 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=464, vyšlo 67.2 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=272, vyšlo 69.1 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=404, vyšlo 69.3 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=396, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=293, vyšlo 60.4 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=200, vyšlo 67.0 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=223, vyšlo 47.5 % (model čekal 65.6 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=444, vyšlo 75.2 % (model čekal 84.7 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=779, vyšlo 73.6 % (model čekal 82.9 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=752, vyšlo 73.4 % (model čekal 83.1 %)
- 2+ střely | safe filtr a model 62–70 %: n=302, vyšlo 55.0 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=274, vyšlo 70.4 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=82, vyšlo 68.3 % (model čekal 78.3 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=129, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=127, vyšlo 70.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=108, vyšlo 53.7 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=56, vyšlo 57.1 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=74, vyšlo 47.3 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=450, vyšlo 72.9 %, model 69.2 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=2077, vyšlo 52.8 %, model 51.7 % → +1.1 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1984, vyšlo 50.3 %, model 45.0 % → +5.3 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 44.0 %, model 44.3 % → -0.4 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 53.7 %, model 53.2 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1915, vyšlo 84.8 %, model 86.9 % → -2.1 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1327, vyšlo 85.5 %, model 87.2 % → -1.7 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3127, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3618, vyšlo 50.9 %, model 53.1 % → -2.2 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=711, vyšlo 46.1 %, model 49.9 % → -3.8 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 60.5 %, model 58.2 % → +2.3 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 64.7 %, model 61.3 % → +3.4 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 53.7 %, model 53.0 % → +0.7 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 54.4 %, model 53.7 % → +0.8 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=450, vyšlo 36.2 %, model 39.1 % → -2.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2682, vyšlo 28.2 %, model 32.3 % → -4.0 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2796, vyšlo 26.8 %, model 25.7 % → +1.1 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 20.2 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 26.8 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=263, vyšlo 70.7 %, model 80.8 % → -10.1 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3176, vyšlo 30.9 %, model 29.5 % → +1.4 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=4005, vyšlo 24.2 %, model 28.4 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=711, vyšlo 20.8 %, model 26.6 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 33.0 %, model 32.9 % → +0.2 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 32.7 %, model 32.9 % → -0.2 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 26.8 %, model 28.4 % → -1.6 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 27.0 %, model 29.5 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=450, vyšlo 41.1 %, model 41.9 % → -0.8 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=2077, vyšlo 24.4 %, model 26.1 % → -1.7 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1984, vyšlo 23.3 %, model 20.6 % → +2.7 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 21.0 %, model 23.7 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 28.7 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=521, vyšlo 74.9 %, model 83.6 % → -8.8 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=319, vyšlo 75.9 %, model 83.3 % → -7.4 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3127, vyšlo 31.5 %, model 31.1 % → +0.4 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3618, vyšlo 26.0 %, model 30.4 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=711, vyšlo 20.8 %, model 26.8 % → -6.0 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 36.2 %, model 36.2 % → +0.0 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 37.3 %, model 35.0 % → +2.3 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 28.2 %, model 29.7 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 29.0 %, model 32.0 % → -3.0 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=450, vyšlo 11.3 %, model 14.4 % → -3.1 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2682, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2796, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 5.1 %, model 9.1 % → -4.0 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 7.7 %, model 11.0 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3176, vyšlo 9.8 %, model 11.7 % → -1.9 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=4005, vyšlo 6.9 %, model 11.1 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=711, vyšlo 6.3 %, model 10.3 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 11.2 %, model 13.5 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 10.3 %, model 12.2 % → -1.9 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 7.4 %, model 11.0 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 8.4 %, model 12.1 % → -3.7 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=450, vyšlo 20.7 %, model 22.7 % → -2.1 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=2077, vyšlo 10.4 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1984, vyšlo 9.5 %, model 10.8 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 9.9 %, model 13.4 % → -3.5 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 14.6 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3127, vyšlo 16.9 %, model 17.8 % → -0.9 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3618, vyšlo 12.4 %, model 17.3 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=711, vyšlo 11.4 %, model 14.9 % → -3.6 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 19.9 %, model 21.3 % → -1.4 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 18.6 %, model 19.4 % → -0.8 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 14.2 %, model 16.9 % → -2.7 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 14.4 %, model 18.6 % → -4.2 b.
- Gól | bývá střídán (⌀ < 70 min): n=450, vyšlo 15.1 %, model 17.3 % → -2.2 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2114, vyšlo 14.8 %, model 22.4 % → -7.7 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2562, vyšlo 14.1 %, model 16.9 % → -2.9 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6752, vyšlo 7.4 %, model 11.4 % → -4.0 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7846, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3176, vyšlo 12.6 %, model 14.4 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=4005, vyšlo 8.9 %, model 13.8 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=711, vyšlo 7.7 %, model 12.7 % → -5.0 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1148, vyšlo 14.0 %, model 16.4 % → -2.4 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1258, vyšlo 14.1 %, model 15.4 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5297, vyšlo 10.6 %, model 13.8 % → -3.2 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1510, vyšlo 11.9 %, model 14.7 % → -2.8 b.
