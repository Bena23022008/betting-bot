# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0873, n=11579, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0875, n=11579, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0875, n=11579, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0876, n=11579, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0890, n=11579, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0899, n=11579, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0902, n=11579, četnost 11 %; 72 tipů ≥70 %: vyšlo 51 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0974, n=11579, četnost 11 %; 122 tipů ≥70 %: vyšlo 43 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6065, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2603, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=1426, předpověď 24.8 %, vyšlo 18.2 %
  30–40 %: n=772, předpověď 34.6 %, vyšlo 25.4 %
  40–50 %: n=385, předpověď 44.5 %, vyšlo 30.6 %
  50–60 %: n=195, předpověď 54.4 %, vyšlo 43.6 %
  60–70 %: n=133, předpověď 63.9 %, vyšlo 47.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7146, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2046, předpověď 14.4 %, vyšlo 12.8 %
  20–30 %: n=1178, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=614, předpověď 34.8 %, vyšlo 28.7 %
  40–50 %: n=331, předpověď 44.7 %, vyšlo 34.7 %
  50–60 %: n=163, předpověď 54.3 %, vyšlo 37.4 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7146, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2046, předpověď 14.4 %, vyšlo 12.8 %
  20–30 %: n=1178, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=614, předpověď 34.8 %, vyšlo 28.7 %
  40–50 %: n=331, předpověď 44.7 %, vyšlo 34.7 %
  50–60 %: n=163, předpověď 54.3 %, vyšlo 37.4 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1620, n=11579, četnost 27 %; 643 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1621, n=11579, četnost 27 %; 659 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1621, n=11579, četnost 27 %; 645 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1630, n=11579, četnost 27 %; 617 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- dnešní model: Brier 0.1635, n=11579, četnost 27 %; 640 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1649, n=11579, četnost 27 %; 751 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1654, n=11579, četnost 27 %; 436 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1752, n=11579, četnost 27 %; 1071 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2892, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2144, předpověď 15.1 %, vyšlo 16.2 %
  20–30 %: n=1841, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1292, předpověď 34.9 %, vyšlo 30.7 %
  40–50 %: n=1081, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=965, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=724, předpověď 64.9 %, vyšlo 59.7 %
  70–80 %: n=449, předpověď 74.6 %, vyšlo 65.7 %
  80–90 %: n=191, předpověď 83.7 %, vyšlo 73.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3620, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=2015, předpověď 14.8 %, vyšlo 17.5 %
  20–30 %: n=1581, předpověď 24.7 %, vyšlo 24.5 %
  30–40 %: n=1194, předpověď 34.8 %, vyšlo 32.9 %
  40–50 %: n=980, předpověď 44.9 %, vyšlo 42.9 %
  50–60 %: n=854, předpověď 54.8 %, vyšlo 53.3 %
  60–70 %: n=692, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=436, předpověď 74.5 %, vyšlo 66.3 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3620, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=2015, předpověď 14.8 %, vyšlo 17.5 %
  20–30 %: n=1581, předpověď 24.7 %, vyšlo 24.5 %
  30–40 %: n=1194, předpověď 34.8 %, vyšlo 32.9 %
  40–50 %: n=980, předpověď 44.9 %, vyšlo 42.9 %
  50–60 %: n=854, předpověď 54.8 %, vyšlo 53.3 %
  60–70 %: n=692, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=436, předpověď 74.5 %, vyšlo 66.3 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0649, n=11579, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0650, n=11579, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0650, n=11579, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0650, n=11579, četnost 8 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní model: Brier 0.0669, n=11579, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0678, n=11579, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0680, n=11579, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0758, n=11579, četnost 8 %; 71 tipů ≥70 %: vyšlo 48 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7616, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1931, předpověď 14.5 %, vyšlo 10.7 %
  20–30 %: n=1014, předpověď 24.8 %, vyšlo 20.6 %
  30–40 %: n=558, předpověď 34.6 %, vyšlo 24.9 %
  40–50 %: n=302, předpověď 44.2 %, vyšlo 33.1 %
  50–60 %: n=96, předpověď 54.6 %, vyšlo 39.6 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 43.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8529, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1396, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=834, předpověď 24.6 %, vyšlo 21.7 %
  30–40 %: n=420, předpověď 34.7 %, vyšlo 27.1 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8529, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1396, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=834, předpověď 24.6 %, vyšlo 21.7 %
  30–40 %: n=420, předpověď 34.7 %, vyšlo 27.1 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1000, n=11579, četnost 15 %; 237 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1001, n=11579, četnost 15 %; 230 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1003, n=11579, četnost 15 %; 237 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1010, n=11579, četnost 15 %; 195 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1029, n=11579, četnost 15 %; 199 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1047, n=11579, četnost 15 %; 247 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1047, n=11579, četnost 15 %; 134 tipů ≥70 %: vyšlo 69 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1142, n=11579, četnost 15 %; 408 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5973, předpověď 4.8 %, vyšlo 3.7 %
  10–20 %: n=2067, předpověď 14.5 %, vyšlo 11.4 %
  20–30 %: n=1123, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=820, předpověď 34.9 %, vyšlo 33.8 %
  40–50 %: n=676, předpověď 44.8 %, vyšlo 38.0 %
  50–60 %: n=452, předpověď 54.5 %, vyšlo 45.1 %
  60–70 %: n=269, předpověď 64.4 %, vyšlo 55.8 %
  70–80 %: n=125, předpověď 74.4 %, vyšlo 57.6 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7048, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1440, předpověď 14.6 %, vyšlo 16.2 %
  20–30 %: n=923, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=749, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=533, předpověď 44.6 %, vyšlo 42.0 %
  50–60 %: n=405, předpověď 54.7 %, vyšlo 48.6 %
  60–70 %: n=244, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.5 %, vyšlo 62.8 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7048, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1440, předpověď 14.6 %, vyšlo 16.2 %
  20–30 %: n=923, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=749, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=533, předpověď 44.6 %, vyšlo 42.0 %
  50–60 %: n=405, předpověď 54.7 %, vyšlo 48.6 %
  60–70 %: n=244, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.5 %, vyšlo 62.8 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1754, n=11579, četnost 54 %; 4156 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1755, n=11579, četnost 54 %; 4160 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1756, n=11579, četnost 54 %; 4152 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1763, n=11579, četnost 54 %; 4218 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1773, n=11579, četnost 54 %; 3961 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1796, n=11579, četnost 54 %; 3998 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1836, n=11579, četnost 54 %; 2987 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1902, n=11579, četnost 54 %; 4424 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1474, předpověď 4.0 %, vyšlo 1.9 %
  10–20 %: n=430, předpověď 15.3 %, vyšlo 27.0 %
  20–30 %: n=729, předpověď 25.7 %, vyšlo 36.8 %
  30–40 %: n=1060, předpověď 35.3 %, vyšlo 41.1 %
  40–50 %: n=1245, předpověď 45.2 %, vyšlo 47.1 %
  50–60 %: n=1370, předpověď 55.0 %, vyšlo 53.9 %
  60–70 %: n=1310, předpověď 65.1 %, vyšlo 62.8 %
  70–80 %: n=1322, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1447, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1192, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1584, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=477, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=762, předpověď 25.3 %, vyšlo 35.7 %
  30–40 %: n=1003, předpověď 35.3 %, vyšlo 41.0 %
  40–50 %: n=1193, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1180, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1224, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1242, předpověď 75.0 %, vyšlo 72.0 %
  80–90 %: n=1523, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1391, předpověď 94.3 %, vyšlo 93.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1584, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=477, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=762, předpověď 25.3 %, vyšlo 35.7 %
  30–40 %: n=1003, předpověď 35.3 %, vyšlo 41.0 %
  40–50 %: n=1193, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1180, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1224, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1242, předpověď 75.0 %, vyšlo 72.0 %
  80–90 %: n=1523, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1391, předpověď 94.3 %, vyšlo 93.4 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1541, n=11579, četnost 29 %; 1173 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1543, n=11579, četnost 29 %; 1186 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1544, n=11579, četnost 29 %; 1215 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1547, n=11579, četnost 29 %; 1220 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1563, n=11579, četnost 29 %; 1116 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1585, n=11579, četnost 29 %; 1187 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1597, n=11579, četnost 29 %; 765 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1691, n=11579, četnost 29 %; 1482 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3271, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=2008, předpověď 14.9 %, vyšlo 15.8 %
  20–30 %: n=1398, předpověď 24.8 %, vyšlo 23.3 %
  30–40 %: n=1144, předpověď 35.0 %, vyšlo 33.3 %
  40–50 %: n=930, předpověď 44.9 %, vyšlo 41.7 %
  50–60 %: n=845, předpověď 55.0 %, vyšlo 52.7 %
  60–70 %: n=867, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=646, předpověď 74.6 %, vyšlo 69.8 %
  80–90 %: n=338, předpověď 84.2 %, vyšlo 74.9 %
  90–100 %: n=132, předpověď 92.6 %, vyšlo 84.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3972, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1752, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1298, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=989, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=787, předpověď 55.0 %, vyšlo 51.2 %
  60–70 %: n=764, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=604, předpověď 74.9 %, vyšlo 69.2 %
  80–90 %: n=412, předpověď 84.4 %, vyšlo 77.9 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3972, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1752, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1298, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=989, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=787, předpověď 55.0 %, vyšlo 51.2 %
  60–70 %: n=764, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=604, předpověď 74.9 %, vyšlo 69.2 %
  80–90 %: n=412, předpověď 84.4 %, vyšlo 77.9 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %

## 1+ faul
- Poisson sezóna: Brier 0.2095, n=11579, četnost 53 %; 3059 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2132, n=11579, četnost 53 %; 3252 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2173, n=11579, četnost 53 %; 1911 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1423, předpověď 1.7 %, vyšlo 3.0 %
  10–20 %: n=242, předpověď 15.4 %, vyšlo 33.5 %
  20–30 %: n=395, předpověď 25.2 %, vyšlo 41.0 %
  30–40 %: n=942, předpověď 35.9 %, vyšlo 47.8 %
  40–50 %: n=1182, předpověď 45.8 %, vyšlo 54.1 %
  50–60 %: n=2151, předpověď 55.6 %, vyšlo 57.6 %
  60–70 %: n=2185, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1990, předpověď 74.7 %, vyšlo 68.9 %
  80–90 %: n=974, předpověď 83.9 %, vyšlo 77.0 %
  90–100 %: n=95, předpověď 92.4 %, vyšlo 78.9 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1679, n=11579, četnost 23 %; 64 tipů ≥70 %: vyšlo 53 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1703, n=11579, četnost 23 %; 123 tipů ≥70 %: vyšlo 46 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1710, n=11579, četnost 23 %; 44 tipů ≥70 %: vyšlo 43 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=3016, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2372, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2265, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1974, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1111, předpověď 44.7 %, vyšlo 36.2 %
  50–60 %: n=595, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=182, předpověď 64.4 %, vyšlo 46.2 %
  70–80 %: n=50, předpověď 73.2 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1296, n=11579, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1308, n=11579, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1310, n=11579, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5107, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3798, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1816, předpověď 24.3 %, vyšlo 19.2 %
  30–40 %: n=788, předpověď 33.8 %, vyšlo 20.7 %
  40–50 %: n=64, předpověď 44.3 %, vyšlo 20.3 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3331, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1913, vyšlo 73.9 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1744, vyšlo 71.4 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2115, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3296, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3232, vyšlo 84.9 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=462, vyšlo 59.3 % (model čekal 66.4 %)
- 1+ střela | safe filtr a model 70–75 %: n=454, vyšlo 67.2 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=270, vyšlo 69.3 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=402, vyšlo 69.2 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=394, vyšlo 69.3 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=285, vyšlo 60.4 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=197, vyšlo 67.5 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=220, vyšlo 47.7 % (model čekal 65.7 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=438, vyšlo 75.1 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=767, vyšlo 73.4 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=742, vyšlo 73.3 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=299, vyšlo 54.8 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=268, vyšlo 70.1 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=82, vyšlo 68.3 % (model čekal 78.3 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=129, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=127, vyšlo 70.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=108, vyšlo 53.7 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=56, vyšlo 57.1 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=73, vyšlo 46.6 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=443, vyšlo 72.9 %, model 69.0 % → +3.9 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=2047, vyšlo 53.0 %, model 51.6 % → +1.3 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1952, vyšlo 50.6 %, model 45.0 % → +5.6 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 44.0 %, model 44.3 % → -0.3 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 53.6 %, model 53.1 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1885, vyšlo 84.7 %, model 86.9 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1291, vyšlo 85.4 %, model 87.2 % → -1.8 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3082, vyšlo 57.6 %, model 54.1 % → +3.5 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3556, vyšlo 50.9 %, model 53.1 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=703, vyšlo 46.2 %, model 49.9 % → -3.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 60.7 %, model 58.2 % → +2.4 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 65.0 %, model 61.4 % → +3.6 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 53.7 %, model 52.9 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 54.6 %, model 53.7 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=443, vyšlo 36.1 %, model 38.9 % → -2.8 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2636, vyšlo 28.0 %, model 32.2 % → -4.2 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2753, vyšlo 26.7 %, model 25.7 % → +1.0 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 20.2 %, model 23.0 % → -2.8 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 26.8 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=261, vyšlo 70.5 %, model 80.8 % → -10.3 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3149, vyšlo 31.0 %, model 29.5 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3926, vyšlo 24.0 %, model 28.4 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=703, vyšlo 20.9 %, model 26.6 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 33.0 %, model 32.9 % → +0.1 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 33.0 %, model 32.9 % → +0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 26.7 %, model 28.4 % → -1.7 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 26.8 %, model 29.7 % → -2.8 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=443, vyšlo 40.9 %, model 41.7 % → -0.9 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=2047, vyšlo 24.5 %, model 26.0 % → -1.5 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1952, vyšlo 23.5 %, model 20.7 % → +2.8 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 21.0 %, model 23.7 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 28.7 %, model 30.0 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=513, vyšlo 74.7 %, model 83.7 % → -9.0 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=311, vyšlo 75.9 %, model 83.3 % → -7.5 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3082, vyšlo 31.4 %, model 31.1 % → +0.3 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3556, vyšlo 26.1 %, model 30.5 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=703, vyšlo 20.9 %, model 26.9 % → -6.0 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 36.3 %, model 36.3 % → +0.0 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 37.5 %, model 35.0 % → +2.5 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 28.2 %, model 29.7 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 29.0 %, model 32.1 % → -3.1 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=443, vyšlo 11.3 %, model 14.4 % → -3.1 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2636, vyšlo 6.8 %, model 11.4 % → -4.6 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2753, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 5.0 %, model 9.1 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 7.7 %, model 11.0 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3149, vyšlo 9.7 %, model 11.7 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3926, vyšlo 6.8 %, model 11.1 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=703, vyšlo 6.4 %, model 10.4 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 11.3 %, model 13.6 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 10.4 %, model 12.2 % → -1.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 7.3 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 8.1 %, model 12.2 % → -4.1 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=443, vyšlo 20.8 %, model 22.7 % → -1.9 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=2047, vyšlo 10.4 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1952, vyšlo 9.5 %, model 10.8 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 9.9 %, model 13.4 % → -3.5 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 14.5 %, model 17.0 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3082, vyšlo 16.9 %, model 17.8 % → -0.9 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3556, vyšlo 12.4 %, model 17.4 % → -4.9 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=703, vyšlo 11.5 %, model 15.0 % → -3.5 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 20.0 %, model 21.3 % → -1.4 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 18.8 %, model 19.4 % → -0.6 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 14.1 %, model 16.9 % → -2.7 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 14.5 %, model 18.8 % → -4.3 b.
- Gól | bývá střídán (⌀ < 70 min): n=443, vyšlo 14.9 %, model 17.2 % → -2.3 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2076, vyšlo 14.6 %, model 22.4 % → -7.8 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2514, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6656, vyšlo 7.3 %, model 11.4 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7779, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3149, vyšlo 12.6 %, model 14.4 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=3926, vyšlo 8.8 %, model 13.8 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=703, vyšlo 7.8 %, model 12.8 % → -5.0 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 13.9 %, model 16.4 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1244, vyšlo 14.1 %, model 15.4 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 11.7 %, model 14.8 % → -3.1 b.
