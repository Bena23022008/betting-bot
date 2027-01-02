# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0877, n=11933, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0878, n=11933, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0879, n=11933, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0880, n=11933, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0894, n=11933, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0902, n=11933, četnost 11 %; 32 tipů ≥70 %: vyšlo 59 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0905, n=11933, četnost 11 %; 73 tipů ≥70 %: vyšlo 52 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0978, n=11933, četnost 11 %; 126 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6256, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2681, předpověď 14.5 %, vyšlo 10.7 %
  20–30 %: n=1470, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=799, předpověď 34.6 %, vyšlo 26.3 %
  40–50 %: n=395, předpověď 44.5 %, vyšlo 30.4 %
  50–60 %: n=198, předpověď 54.4 %, vyšlo 42.9 %
  60–70 %: n=134, předpověď 63.9 %, vyšlo 47.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7370, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2110, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1215, předpověď 24.5 %, vyšlo 20.7 %
  30–40 %: n=634, předpověď 34.7 %, vyšlo 29.0 %
  40–50 %: n=339, předpověď 44.7 %, vyšlo 34.5 %
  50–60 %: n=165, předpověď 54.3 %, vyšlo 37.6 %
  60–70 %: n=77, předpověď 64.0 %, vyšlo 53.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7370, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2110, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1215, předpověď 24.5 %, vyšlo 20.7 %
  30–40 %: n=634, předpověď 34.7 %, vyšlo 29.0 %
  40–50 %: n=339, předpověď 44.7 %, vyšlo 34.5 %
  50–60 %: n=165, předpověď 54.3 %, vyšlo 37.6 %
  60–70 %: n=77, předpověď 64.0 %, vyšlo 53.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1618, n=11933, četnost 27 %; 647 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1618, n=11933, četnost 27 %; 649 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1618, n=11933, četnost 27 %; 663 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1627, n=11933, četnost 27 %; 625 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1632, n=11933, četnost 27 %; 652 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1647, n=11933, četnost 27 %; 767 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1652, n=11933, četnost 27 %; 447 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1750, n=11933, četnost 27 %; 1107 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2969, předpověď 4.6 %, vyšlo 6.7 %
  10–20 %: n=2225, předpověď 15.1 %, vyšlo 16.2 %
  20–30 %: n=1905, předpověď 25.0 %, vyšlo 22.4 %
  30–40 %: n=1319, předpověď 34.8 %, vyšlo 30.6 %
  40–50 %: n=1111, předpověď 44.9 %, vyšlo 41.5 %
  50–60 %: n=999, předpověď 54.9 %, vyšlo 51.0 %
  60–70 %: n=753, předpověď 64.9 %, vyšlo 59.8 %
  70–80 %: n=459, předpověď 74.6 %, vyšlo 65.8 %
  80–90 %: n=193, předpověď 83.7 %, vyšlo 73.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3722, předpověď 3.0 %, vyšlo 7.9 %
  10–20 %: n=2103, předpověď 14.9 %, vyšlo 17.6 %
  20–30 %: n=1618, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1230, předpověď 34.8 %, vyšlo 33.3 %
  40–50 %: n=1010, předpověď 45.0 %, vyšlo 43.3 %
  50–60 %: n=883, předpověď 54.8 %, vyšlo 53.0 %
  60–70 %: n=720, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=442, předpověď 74.5 %, vyšlo 66.5 %
  80–90 %: n=169, předpověď 83.6 %, vyšlo 75.7 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3722, předpověď 3.0 %, vyšlo 7.9 %
  10–20 %: n=2103, předpověď 14.9 %, vyšlo 17.6 %
  20–30 %: n=1618, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1230, předpověď 34.8 %, vyšlo 33.3 %
  40–50 %: n=1010, předpověď 45.0 %, vyšlo 43.3 %
  50–60 %: n=883, předpověď 54.8 %, vyšlo 53.0 %
  60–70 %: n=720, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=442, předpověď 74.5 %, vyšlo 66.5 %
  80–90 %: n=169, předpověď 83.6 %, vyšlo 75.7 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0653, n=11933, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0653, n=11933, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0654, n=11933, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0654, n=11933, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0673, n=11933, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0682, n=11933, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0683, n=11933, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0761, n=11933, četnost 8 %; 72 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7850, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=2001, předpověď 14.5 %, vyšlo 11.0 %
  20–30 %: n=1043, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=574, předpověď 34.6 %, vyšlo 25.4 %
  40–50 %: n=306, předpověď 44.2 %, vyšlo 33.0 %
  50–60 %: n=96, předpověď 54.6 %, vyšlo 39.6 %
  60–70 %: n=40, předpověď 64.2 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8795, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1443, předpověď 14.4 %, vyšlo 16.2 %
  20–30 %: n=867, předpověď 24.6 %, vyšlo 22.1 %
  30–40 %: n=426, předpověď 34.7 %, vyšlo 27.7 %
  40–50 %: n=235, předpověď 44.5 %, vyšlo 34.9 %
  50–60 %: n=103, předpověď 53.6 %, vyšlo 43.7 %
  60–70 %: n=40, předpověď 64.4 %, vyšlo 40.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8795, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1443, předpověď 14.4 %, vyšlo 16.2 %
  20–30 %: n=867, předpověď 24.6 %, vyšlo 22.1 %
  30–40 %: n=426, předpověď 34.7 %, vyšlo 27.7 %
  40–50 %: n=235, předpověď 44.5 %, vyšlo 34.9 %
  50–60 %: n=103, předpověď 53.6 %, vyšlo 43.7 %
  60–70 %: n=40, předpověď 64.4 %, vyšlo 40.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.0999, n=11933, četnost 15 %; 238 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1000, n=11933, četnost 15 %; 232 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1001, n=11933, četnost 15 %; 239 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1011, n=11933, četnost 15 %; 195 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1030, n=11933, četnost 15 %; 199 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1047, n=11933, četnost 15 %; 249 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1049, n=11933, četnost 15 %; 136 tipů ≥70 %: vyšlo 69 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1142, n=11933, četnost 15 %; 414 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6156, předpověď 4.8 %, vyšlo 3.7 %
  10–20 %: n=2136, předpověď 14.5 %, vyšlo 11.4 %
  20–30 %: n=1147, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=848, předpověď 35.0 %, vyšlo 34.4 %
  40–50 %: n=704, předpověď 44.8 %, vyšlo 38.8 %
  50–60 %: n=470, předpověď 54.6 %, vyšlo 45.7 %
  60–70 %: n=273, předpověď 64.4 %, vyšlo 55.7 %
  70–80 %: n=125, předpověď 74.4 %, vyšlo 57.6 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7267, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1482, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=944, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=770, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=557, předpověď 44.7 %, vyšlo 41.7 %
  50–60 %: n=426, předpověď 54.7 %, vyšlo 50.7 %
  60–70 %: n=249, předpověď 64.2 %, vyšlo 56.6 %
  70–80 %: n=158, předpověď 74.5 %, vyšlo 62.7 %
  80–90 %: n=68, předpověď 84.5 %, vyšlo 82.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7267, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1482, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=944, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=770, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=557, předpověď 44.7 %, vyšlo 41.7 %
  50–60 %: n=426, předpověď 54.7 %, vyšlo 50.7 %
  60–70 %: n=249, předpověď 64.2 %, vyšlo 56.6 %
  70–80 %: n=158, předpověď 74.5 %, vyšlo 62.7 %
  80–90 %: n=68, předpověď 84.5 %, vyšlo 82.4 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1752, n=11933, četnost 54 %; 4277 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1753, n=11933, četnost 54 %; 4286 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1753, n=11933, četnost 54 %; 4275 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1761, n=11933, četnost 54 %; 4342 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1771, n=11933, četnost 54 %; 4079 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1795, n=11933, četnost 54 %; 4112 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1835, n=11933, četnost 54 %; 3091 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1901, n=11933, četnost 54 %; 4557 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1515, předpověď 4.0 %, vyšlo 1.8 %
  10–20 %: n=432, předpověď 15.3 %, vyšlo 27.1 %
  20–30 %: n=749, předpověď 25.7 %, vyšlo 36.6 %
  30–40 %: n=1106, předpověď 35.3 %, vyšlo 41.1 %
  40–50 %: n=1289, předpověď 45.2 %, vyšlo 47.2 %
  50–60 %: n=1416, předpověď 55.0 %, vyšlo 53.8 %
  60–70 %: n=1347, předpověď 65.1 %, vyšlo 62.6 %
  70–80 %: n=1359, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1490, předpověď 84.8 %, vyšlo 83.2 %
  90–100 %: n=1230, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1625, předpověď 1.7 %, vyšlo 3.1 %
  10–20 %: n=484, předpověď 15.3 %, vyšlo 32.0 %
  20–30 %: n=781, předpověď 25.3 %, vyšlo 35.5 %
  30–40 %: n=1043, předpověď 35.2 %, vyšlo 41.2 %
  40–50 %: n=1236, předpověď 45.0 %, vyšlo 47.4 %
  50–60 %: n=1222, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1265, předpověď 65.0 %, vyšlo 60.3 %
  70–80 %: n=1273, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1563, předpověď 85.2 %, vyšlo 82.9 %
  90–100 %: n=1441, předpověď 94.3 %, vyšlo 93.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1625, předpověď 1.7 %, vyšlo 3.1 %
  10–20 %: n=484, předpověď 15.3 %, vyšlo 32.0 %
  20–30 %: n=781, předpověď 25.3 %, vyšlo 35.5 %
  30–40 %: n=1043, předpověď 35.2 %, vyšlo 41.2 %
  40–50 %: n=1236, předpověď 45.0 %, vyšlo 47.4 %
  50–60 %: n=1222, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1265, předpověď 65.0 %, vyšlo 60.3 %
  70–80 %: n=1273, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1563, předpověď 85.2 %, vyšlo 82.9 %
  90–100 %: n=1441, předpověď 94.3 %, vyšlo 93.5 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1532, n=11933, četnost 29 %; 1216 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1534, n=11933, četnost 29 %; 1230 tipů ≥70 %: vyšlo 75 % (čekáno 80 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1534, n=11933, četnost 29 %; 1252 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1540, n=11933, četnost 29 %; 1259 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1555, n=11933, četnost 29 %; 1150 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1576, n=11933, četnost 29 %; 1225 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1588, n=11933, četnost 29 %; 789 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1685, n=11933, četnost 29 %; 1526 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3359, předpověď 5.1 %, vyšlo 5.6 %
  10–20 %: n=2082, předpověď 14.9 %, vyšlo 15.6 %
  20–30 %: n=1442, předpověď 24.9 %, vyšlo 23.1 %
  30–40 %: n=1188, předpověď 35.0 %, vyšlo 33.2 %
  40–50 %: n=948, předpověď 44.9 %, vyšlo 41.9 %
  50–60 %: n=870, předpověď 55.0 %, vyšlo 53.1 %
  60–70 %: n=894, předpověď 64.9 %, vyšlo 61.7 %
  70–80 %: n=671, předpověď 74.7 %, vyšlo 70.0 %
  80–90 %: n=347, předpověď 84.2 %, vyšlo 75.5 %
  90–100 %: n=132, předpověď 92.6 %, vyšlo 84.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=4086, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1815, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1350, předpověď 24.9 %, vyšlo 25.4 %
  30–40 %: n=1009, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=865, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=804, předpověď 54.9 %, vyšlo 51.5 %
  60–70 %: n=788, předpověď 64.9 %, vyšlo 61.9 %
  70–80 %: n=638, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=421, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=4086, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1815, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1350, předpověď 24.9 %, vyšlo 25.4 %
  30–40 %: n=1009, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=865, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=804, předpověď 54.9 %, vyšlo 51.5 %
  60–70 %: n=788, předpověď 64.9 %, vyšlo 61.9 %
  70–80 %: n=638, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=421, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %

## 1+ faul
- Poisson sezóna: Brier 0.2097, n=11933, četnost 53 %; 3138 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2134, n=11933, četnost 53 %; 3344 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2176, n=11933, četnost 53 %; 1988 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1462, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=244, předpověď 15.4 %, vyšlo 33.2 %
  20–30 %: n=401, předpověď 25.1 %, vyšlo 41.1 %
  30–40 %: n=968, předpověď 35.9 %, vyšlo 47.7 %
  40–50 %: n=1224, předpověď 45.8 %, vyšlo 54.2 %
  50–60 %: n=2225, předpověď 55.6 %, vyšlo 57.7 %
  60–70 %: n=2271, předpověď 65.2 %, vyšlo 61.9 %
  70–80 %: n=2042, předpověď 74.7 %, vyšlo 68.8 %
  80–90 %: n=1001, předpověď 83.9 %, vyšlo 77.1 %
  90–100 %: n=95, předpověď 92.4 %, vyšlo 78.9 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1679, n=11933, četnost 23 %; 64 tipů ≥70 %: vyšlo 53 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1704, n=11933, četnost 23 %; 125 tipů ≥70 %: vyšlo 46 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1711, n=11933, četnost 23 %; 46 tipů ≥70 %: vyšlo 41 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=3094, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2452, předpověď 15.3 %, vyšlo 21.8 %
  20–30 %: n=2355, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=2028, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1141, předpověď 44.7 %, vyšlo 36.3 %
  50–60 %: n=612, předpověď 54.9 %, vyšlo 43.8 %
  60–70 %: n=187, předpověď 64.3 %, vyšlo 46.0 %
  70–80 %: n=50, předpověď 73.2 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1299, n=11933, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1310, n=11933, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1313, n=11933, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5246, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3913, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1883, předpověď 24.3 %, vyšlo 19.2 %
  30–40 %: n=818, předpověď 33.8 %, vyšlo 20.9 %
  40–50 %: n=67, předpověď 44.3 %, vyšlo 19.4 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3444, vyšlo 63.9 % (model čekal 67.7 %)
- 1+ faul | Poisson ≥ 75 %: n=1965, vyšlo 74.0 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1788, vyšlo 71.5 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2181, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3396, vyšlo 85.2 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3327, vyšlo 85.1 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=476, vyšlo 59.5 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=467, vyšlo 67.2 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=275, vyšlo 69.1 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=405, vyšlo 69.1 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=397, vyšlo 69.3 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=300, vyšlo 60.3 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=206, vyšlo 67.5 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=225, vyšlo 47.6 % (model čekal 65.6 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=450, vyšlo 75.3 % (model čekal 84.7 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=790, vyšlo 73.7 % (model čekal 82.9 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=763, vyšlo 73.5 % (model čekal 83.1 %)
- 2+ střely | safe filtr a model 62–70 %: n=308, vyšlo 55.8 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=277, vyšlo 70.4 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=82, vyšlo 68.3 % (model čekal 78.3 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=129, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=127, vyšlo 70.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=108, vyšlo 53.7 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=56, vyšlo 57.1 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=74, vyšlo 47.3 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=459, vyšlo 72.5 %, model 68.9 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=2118, vyšlo 53.1 %, model 51.8 % → +1.3 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=2010, vyšlo 50.3 %, model 45.0 % → +5.3 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 44.0 %, model 44.3 % → -0.3 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 53.8 %, model 53.2 % → +0.6 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1943, vyšlo 84.8 %, model 86.9 % → -2.1 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1365, vyšlo 85.6 %, model 87.2 % → -1.6 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3197, vyšlo 57.8 %, model 54.1 % → +3.7 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3646, vyšlo 50.8 %, model 53.0 % → -2.2 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=722, vyšlo 45.8 %, model 50.0 % → -4.2 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 60.7 %, model 58.3 % → +2.5 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 64.3 %, model 61.1 % → +3.2 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 53.7 %, model 53.0 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 54.4 %, model 53.7 % → +0.7 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=459, vyšlo 36.2 %, model 38.9 % → -2.7 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2730, vyšlo 28.3 %, model 32.3 % → -4.0 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2837, vyšlo 26.8 %, model 25.6 % → +1.2 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 20.2 %, model 22.9 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 26.8 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=263, vyšlo 70.7 %, model 80.8 % → -10.1 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3240, vyšlo 30.9 %, model 29.5 % → +1.4 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=4041, vyšlo 24.2 %, model 28.4 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=722, vyšlo 20.8 %, model 26.6 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 33.0 %, model 32.9 % → +0.2 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 32.6 %, model 32.8 % → -0.2 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 26.7 %, model 28.4 % → -1.6 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 27.1 %, model 29.5 % → -2.4 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=459, vyšlo 41.0 %, model 41.6 % → -0.7 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=2118, vyšlo 24.5 %, model 26.1 % → -1.6 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=2010, vyšlo 23.3 %, model 20.6 % → +2.7 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 20.9 %, model 23.7 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 28.7 %, model 30.1 % → -1.3 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=531, vyšlo 75.0 %, model 83.6 % → -8.6 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=328, vyšlo 76.2 %, model 83.2 % → -7.0 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3197, vyšlo 31.6 %, model 31.1 % → +0.5 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3646, vyšlo 25.9 %, model 30.4 % → -4.5 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=722, vyšlo 20.8 %, model 27.0 % → -6.2 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 36.4 %, model 36.3 % → +0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 37.1 %, model 34.7 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 28.2 %, model 29.7 % → -1.6 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 29.0 %, model 31.9 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=459, vyšlo 11.1 %, model 14.3 % → -3.2 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2730, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2837, vyšlo 7.3 %, model 9.1 % → -1.8 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 5.1 %, model 9.1 % → -4.0 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 7.7 %, model 11.0 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3240, vyšlo 9.8 %, model 11.7 % → -1.9 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=4041, vyšlo 6.9 %, model 11.0 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=722, vyšlo 6.5 %, model 10.3 % → -3.8 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 11.2 %, model 13.5 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 10.3 %, model 12.1 % → -1.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 7.4 %, model 11.0 % → -3.6 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 8.5 %, model 12.0 % → -3.5 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=459, vyšlo 20.7 %, model 22.6 % → -1.9 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=2118, vyšlo 10.3 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=2010, vyšlo 9.5 %, model 10.8 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 9.9 %, model 13.4 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 14.6 %, model 17.0 % → -2.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3197, vyšlo 17.1 %, model 17.8 % → -0.6 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3646, vyšlo 12.3 %, model 17.3 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=722, vyšlo 11.5 %, model 15.0 % → -3.5 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 19.9 %, model 21.3 % → -1.4 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 18.5 %, model 19.3 % → -0.7 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 14.3 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 14.7 %, model 18.6 % → -4.0 b.
- Gól | bývá střídán (⌀ < 70 min): n=459, vyšlo 14.8 %, model 17.2 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2154, vyšlo 14.9 %, model 22.5 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2607, vyšlo 14.0 %, model 16.8 % → -2.8 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6838, vyšlo 7.4 %, model 11.4 % → -4.0 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7934, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3240, vyšlo 12.7 %, model 14.4 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=4041, vyšlo 8.9 %, model 13.8 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=722, vyšlo 7.8 %, model 12.7 % → -5.0 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1159, vyšlo 14.2 %, model 16.4 % → -2.2 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1284, vyšlo 14.0 %, model 15.3 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5380, vyšlo 10.6 %, model 13.8 % → -3.1 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1581, vyšlo 11.9 %, model 14.6 % → -2.7 b.
