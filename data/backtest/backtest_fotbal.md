# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0874, n=11507, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0875, n=11507, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0875, n=11507, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0876, n=11507, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0891, n=11507, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0899, n=11507, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0902, n=11507, četnost 11 %; 71 tipů ≥70 %: vyšlo 52 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0975, n=11507, četnost 11 %; 121 tipů ≥70 %: vyšlo 43 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6022, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2586, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1420, předpověď 24.8 %, vyšlo 18.3 %
  30–40 %: n=770, předpověď 34.6 %, vyšlo 25.3 %
  40–50 %: n=382, předpověď 44.5 %, vyšlo 30.4 %
  50–60 %: n=195, předpověď 54.4 %, vyšlo 43.6 %
  60–70 %: n=132, předpověď 63.8 %, vyšlo 47.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7094, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2034, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1178, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=609, předpověď 34.8 %, vyšlo 28.9 %
  40–50 %: n=330, předpověď 44.7 %, vyšlo 34.2 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 37.7 %
  60–70 %: n=77, předpověď 64.0 %, vyšlo 53.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7094, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2034, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1178, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=609, předpověď 34.8 %, vyšlo 28.9 %
  40–50 %: n=330, předpověď 44.7 %, vyšlo 34.2 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 37.7 %
  60–70 %: n=77, předpověď 64.0 %, vyšlo 53.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1623, n=11507, četnost 27 %; 637 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1623, n=11507, četnost 27 %; 654 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1624, n=11507, četnost 27 %; 640 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1633, n=11507, četnost 27 %; 615 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- dnešní model: Brier 0.1637, n=11507, četnost 27 %; 638 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1651, n=11507, četnost 27 %; 749 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1656, n=11507, četnost 27 %; 434 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1754, n=11507, četnost 27 %; 1067 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2876, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2123, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1832, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1282, předpověď 34.9 %, vyšlo 30.7 %
  40–50 %: n=1077, předpověď 44.9 %, vyšlo 40.9 %
  50–60 %: n=959, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=720, předpověď 64.9 %, vyšlo 59.7 %
  70–80 %: n=448, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=190, předpověď 83.7 %, vyšlo 74.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3598, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1995, předpověď 14.8 %, vyšlo 17.6 %
  20–30 %: n=1571, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1191, předpověď 34.8 %, vyšlo 32.9 %
  40–50 %: n=974, předpověď 45.0 %, vyšlo 42.9 %
  50–60 %: n=849, předpověď 54.8 %, vyšlo 53.1 %
  60–70 %: n=692, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=431, předpověď 74.5 %, vyšlo 66.4 %
  80–90 %: n=170, předpověď 83.5 %, vyšlo 75.9 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3598, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1995, předpověď 14.8 %, vyšlo 17.6 %
  20–30 %: n=1571, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1191, předpověď 34.8 %, vyšlo 32.9 %
  40–50 %: n=974, předpověď 45.0 %, vyšlo 42.9 %
  50–60 %: n=849, předpověď 54.8 %, vyšlo 53.1 %
  60–70 %: n=692, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=431, předpověď 74.5 %, vyšlo 66.4 %
  80–90 %: n=170, předpověď 83.5 %, vyšlo 75.9 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0651, n=11507, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0652, n=11507, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0652, n=11507, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0652, n=11507, četnost 8 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní model: Brier 0.0671, n=11507, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0680, n=11507, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0682, n=11507, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0759, n=11507, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7565, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1919, předpověď 14.5 %, vyšlo 10.7 %
  20–30 %: n=1010, předpověď 24.8 %, vyšlo 20.7 %
  30–40 %: n=555, předpověď 34.6 %, vyšlo 24.9 %
  40–50 %: n=301, předpověď 44.2 %, vyšlo 33.2 %
  50–60 %: n=96, předpověď 54.6 %, vyšlo 39.6 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8472, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1388, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=831, předpověď 24.6 %, vyšlo 21.9 %
  30–40 %: n=418, předpověď 34.7 %, vyšlo 27.0 %
  40–50 %: n=230, předpověď 44.5 %, vyšlo 34.3 %
  50–60 %: n=104, předpověď 53.6 %, vyšlo 45.2 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8472, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1388, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=831, předpověď 24.6 %, vyšlo 21.9 %
  30–40 %: n=418, předpověď 34.7 %, vyšlo 27.0 %
  40–50 %: n=230, předpověď 44.5 %, vyšlo 34.3 %
  50–60 %: n=104, předpověď 53.6 %, vyšlo 45.2 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1000, n=11507, četnost 15 %; 236 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1001, n=11507, četnost 15 %; 229 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1002, n=11507, četnost 15 %; 236 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1011, n=11507, četnost 15 %; 194 tipů ≥70 %: vyšlo 73 % (čekáno 78 %)
- dnešní model: Brier 0.1029, n=11507, četnost 15 %; 199 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1046, n=11507, četnost 15 %; 246 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1047, n=11507, četnost 15 %; 134 tipů ≥70 %: vyšlo 69 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1142, n=11507, četnost 15 %; 408 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5930, předpověď 4.8 %, vyšlo 3.7 %
  10–20 %: n=2058, předpověď 14.5 %, vyšlo 11.5 %
  20–30 %: n=1118, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=814, předpověď 34.9 %, vyšlo 34.0 %
  40–50 %: n=671, předpověď 44.7 %, vyšlo 37.9 %
  50–60 %: n=449, předpověď 54.5 %, vyšlo 45.4 %
  60–70 %: n=268, předpověď 64.4 %, vyšlo 56.0 %
  70–80 %: n=125, předpověď 74.4 %, vyšlo 57.6 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7001, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1431, předpověď 14.6 %, vyšlo 16.2 %
  20–30 %: n=915, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=746, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=532, předpověď 44.6 %, vyšlo 42.1 %
  50–60 %: n=402, předpověď 54.7 %, vyšlo 49.0 %
  60–70 %: n=244, předpověď 64.2 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.4 %, vyšlo 63.5 %
  80–90 %: n=68, předpověď 84.5 %, vyšlo 82.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7001, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1431, předpověď 14.6 %, vyšlo 16.2 %
  20–30 %: n=915, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=746, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=532, předpověď 44.6 %, vyšlo 42.1 %
  50–60 %: n=402, předpověď 54.7 %, vyšlo 49.0 %
  60–70 %: n=244, předpověď 64.2 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.4 %, vyšlo 63.5 %
  80–90 %: n=68, předpověď 84.5 %, vyšlo 82.4 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1754, n=11507, četnost 54 %; 4135 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1754, n=11507, četnost 54 %; 4139 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1755, n=11507, četnost 54 %; 4129 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1762, n=11507, četnost 54 %; 4195 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1773, n=11507, četnost 54 %; 3940 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1797, n=11507, četnost 54 %; 3976 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1836, n=11507, četnost 54 %; 2969 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1902, n=11507, četnost 54 %; 4396 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1467, předpověď 4.0 %, vyšlo 1.9 %
  10–20 %: n=427, předpověď 15.3 %, vyšlo 27.2 %
  20–30 %: n=723, předpověď 25.7 %, vyšlo 36.9 %
  30–40 %: n=1054, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1236, předpověď 45.2 %, vyšlo 47.1 %
  50–60 %: n=1359, předpověď 55.0 %, vyšlo 53.9 %
  60–70 %: n=1301, předpověď 65.0 %, vyšlo 62.9 %
  70–80 %: n=1317, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1438, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1185, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1576, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=474, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=754, předpověď 25.3 %, vyšlo 35.8 %
  30–40 %: n=997, předpověď 35.2 %, vyšlo 41.0 %
  40–50 %: n=1185, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1171, předpověď 55.1 %, vyšlo 53.7 %
  60–70 %: n=1215, předpověď 65.0 %, vyšlo 60.3 %
  70–80 %: n=1235, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1515, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1385, předpověď 94.3 %, vyšlo 93.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1576, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=474, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=754, předpověď 25.3 %, vyšlo 35.8 %
  30–40 %: n=997, předpověď 35.2 %, vyšlo 41.0 %
  40–50 %: n=1185, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1171, předpověď 55.1 %, vyšlo 53.7 %
  60–70 %: n=1215, předpověď 65.0 %, vyšlo 60.3 %
  70–80 %: n=1235, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1515, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1385, předpověď 94.3 %, vyšlo 93.4 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1540, n=11507, četnost 29 %; 1166 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1542, n=11507, četnost 29 %; 1179 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1542, n=11507, četnost 29 %; 1211 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1547, n=11507, četnost 29 %; 1214 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1563, n=11507, četnost 29 %; 1111 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1585, n=11507, četnost 29 %; 1182 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1596, n=11507, četnost 29 %; 761 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1691, n=11507, četnost 29 %; 1475 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3252, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1993, předpověď 14.9 %, vyšlo 15.9 %
  20–30 %: n=1386, předpověď 24.9 %, vyšlo 23.3 %
  30–40 %: n=1138, předpověď 35.0 %, vyšlo 33.3 %
  40–50 %: n=924, předpověď 44.9 %, vyšlo 41.6 %
  50–60 %: n=840, předpověď 55.0 %, vyšlo 52.6 %
  60–70 %: n=863, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=644, předpověď 74.6 %, vyšlo 69.7 %
  80–90 %: n=335, předpověď 84.2 %, vyšlo 75.2 %
  90–100 %: n=132, předpověď 92.6 %, vyšlo 84.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3945, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1739, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1299, předpověď 24.9 %, vyšlo 25.9 %
  30–40 %: n=975, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=839, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=784, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=760, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=598, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=413, předpověď 84.4 %, vyšlo 78.0 %
  90–100 %: n=155, předpověď 93.3 %, vyšlo 87.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3945, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1739, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1299, předpověď 24.9 %, vyšlo 25.9 %
  30–40 %: n=975, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=839, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=784, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=760, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=598, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=413, předpověď 84.4 %, vyšlo 78.0 %
  90–100 %: n=155, předpověď 93.3 %, vyšlo 87.1 %

## 1+ faul
- Poisson sezóna: Brier 0.2092, n=11507, četnost 53 %; 3036 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2129, n=11507, četnost 53 %; 3226 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2170, n=11507, četnost 53 %; 1889 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1417, předpověď 1.7 %, vyšlo 3.0 %
  10–20 %: n=242, předpověď 15.4 %, vyšlo 33.5 %
  20–30 %: n=393, předpověď 25.1 %, vyšlo 40.7 %
  30–40 %: n=934, předpověď 35.9 %, vyšlo 47.9 %
  40–50 %: n=1171, předpověď 45.8 %, vyšlo 54.1 %
  50–60 %: n=2142, předpověď 55.6 %, vyšlo 57.6 %
  60–70 %: n=2172, předpověď 65.2 %, vyšlo 62.1 %
  70–80 %: n=1977, předpověď 74.6 %, vyšlo 69.0 %
  80–90 %: n=964, předpověď 83.9 %, vyšlo 77.4 %
  90–100 %: n=95, předpověď 92.4 %, vyšlo 78.9 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1678, n=11507, četnost 23 %; 64 tipů ≥70 %: vyšlo 53 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1702, n=11507, četnost 23 %; 122 tipů ≥70 %: vyšlo 46 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1710, n=11507, četnost 23 %; 43 tipů ≥70 %: vyšlo 44 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=3000, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2354, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2255, předpověď 24.6 %, vyšlo 23.7 %
  30–40 %: n=1966, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1100, předpověď 44.7 %, vyšlo 36.2 %
  50–60 %: n=587, předpověď 54.9 %, vyšlo 44.3 %
  60–70 %: n=181, předpověď 64.4 %, vyšlo 46.4 %
  70–80 %: n=50, předpověď 73.2 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1296, n=11507, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1307, n=11507, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1309, n=11507, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5081, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3775, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1803, předpověď 24.3 %, vyšlo 19.2 %
  30–40 %: n=781, předpověď 33.8 %, vyšlo 20.9 %
  40–50 %: n=61, předpověď 44.3 %, vyšlo 19.7 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3314, vyšlo 64.2 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1894, vyšlo 74.2 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1727, vyšlo 71.6 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2102, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3277, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3213, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=458, vyšlo 59.4 % (model čekal 66.4 %)
- 1+ střela | safe filtr a model 70–75 %: n=452, vyšlo 67.0 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=268, vyšlo 69.4 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=400, vyšlo 69.2 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=392, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=284, vyšlo 60.6 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=197, vyšlo 67.5 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=219, vyšlo 47.9 % (model čekal 65.7 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=436, vyšlo 75.2 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=761, vyšlo 73.5 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=736, vyšlo 73.4 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=297, vyšlo 54.5 % (model čekal 66.4 %)
- 2+ střely | safe filtr a model 70–75 %: n=269, vyšlo 70.3 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=82, vyšlo 68.3 % (model čekal 78.3 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=129, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=127, vyšlo 70.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=108, vyšlo 53.7 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=56, vyšlo 57.1 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=72, vyšlo 47.2 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=439, vyšlo 72.9 %, model 69.0 % → +3.9 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=2033, vyšlo 53.1 %, model 51.7 % → +1.4 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1937, vyšlo 50.7 %, model 45.0 % → +5.7 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 44.1 %, model 44.3 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 53.7 %, model 53.1 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1873, vyšlo 84.7 %, model 86.9 % → -2.1 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1280, vyšlo 85.5 %, model 87.2 % → -1.6 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3045, vyšlo 57.8 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3514, vyšlo 51.0 %, model 53.1 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=687, vyšlo 46.4 %, model 50.0 % → -3.6 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 60.6 %, model 58.2 % → +2.4 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 65.0 %, model 61.3 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 53.8 %, model 52.9 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 54.7 %, model 53.7 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=439, vyšlo 35.8 %, model 38.9 % → -3.2 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2620, vyšlo 28.1 %, model 32.3 % → -4.1 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2737, vyšlo 26.8 %, model 25.7 % → +1.0 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 20.3 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 26.8 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=260, vyšlo 70.8 %, model 80.8 % → -10.0 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3139, vyšlo 30.9 %, model 29.5 % → +1.4 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3884, vyšlo 24.0 %, model 28.4 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=687, vyšlo 21.0 %, model 26.7 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 33.2 %, model 33.0 % → +0.3 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 32.8 %, model 32.9 % → -0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 26.7 %, model 28.4 % → -1.7 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=439, vyšlo 40.5 %, model 41.7 % → -1.2 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=2033, vyšlo 24.5 %, model 26.1 % → -1.5 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1937, vyšlo 23.6 %, model 20.7 % → +2.9 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 21.0 %, model 23.7 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 28.6 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=510, vyšlo 74.7 %, model 83.7 % → -9.0 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=307, vyšlo 75.9 %, model 83.4 % → -7.5 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3045, vyšlo 31.5 %, model 31.2 % → +0.3 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3514, vyšlo 26.0 %, model 30.5 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=687, vyšlo 21.1 %, model 27.0 % → -5.9 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 36.4 %, model 36.4 % → +0.0 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 37.3 %, model 35.0 % → +2.3 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 28.2 %, model 29.7 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 29.2 %, model 32.2 % → -3.0 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=439, vyšlo 10.9 %, model 14.4 % → -3.4 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2620, vyšlo 6.8 %, model 11.4 % → -4.6 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2737, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 5.0 %, model 9.1 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 7.7 %, model 11.0 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3139, vyšlo 9.7 %, model 11.7 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3884, vyšlo 6.8 %, model 11.1 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=687, vyšlo 6.6 %, model 10.4 % → -3.9 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 11.5 %, model 13.6 % → -2.1 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 10.3 %, model 12.2 % → -1.9 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 7.4 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=439, vyšlo 20.7 %, model 22.6 % → -1.9 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=2033, vyšlo 10.4 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1937, vyšlo 9.6 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 9.9 %, model 13.4 % → -3.5 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 14.5 %, model 17.0 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3045, vyšlo 17.1 %, model 17.8 % → -0.7 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3514, vyšlo 12.4 %, model 17.4 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=687, vyšlo 11.5 %, model 15.1 % → -3.6 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 20.3 %, model 21.4 % → -1.0 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 18.8 %, model 19.4 % → -0.7 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 14.1 %, model 16.9 % → -2.7 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=439, vyšlo 14.6 %, model 17.1 % → -2.5 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2066, vyšlo 14.6 %, model 22.4 % → -7.8 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2495, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6617, vyšlo 7.3 %, model 11.4 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7750, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3139, vyšlo 12.6 %, model 14.4 % → -1.9 b.
- Gól | soupeř pouští málo (f<0,9): n=3884, vyšlo 8.8 %, model 13.9 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=687, vyšlo 8.0 %, model 12.9 % → -4.9 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1117, vyšlo 13.9 %, model 16.5 % → -2.6 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1237, vyšlo 14.1 %, model 15.4 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5207, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1410, vyšlo 11.8 %, model 14.9 % → -3.1 b.
