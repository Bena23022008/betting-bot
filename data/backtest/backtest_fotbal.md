# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0876, n=11333, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0877, n=11333, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0878, n=11333, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0879, n=11333, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0893, n=11333, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0901, n=11333, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0904, n=11333, četnost 11 %; 69 tipů ≥70 %: vyšlo 51 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0976, n=11333, četnost 11 %; 121 tipů ≥70 %: vyšlo 43 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5914, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2551, předpověď 14.6 %, vyšlo 10.5 %
  20–30 %: n=1408, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=766, předpověď 34.6 %, vyšlo 25.5 %
  40–50 %: n=370, předpověď 44.5 %, vyšlo 30.8 %
  50–60 %: n=193, předpověď 54.4 %, vyšlo 44.0 %
  60–70 %: n=131, předpověď 63.8 %, vyšlo 47.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6964, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2022, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1161, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=607, předpověď 34.8 %, vyšlo 29.3 %
  40–50 %: n=319, předpověď 44.8 %, vyšlo 34.2 %
  50–60 %: n=163, předpověď 54.3 %, vyšlo 38.0 %
  60–70 %: n=73, předpověď 64.0 %, vyšlo 53.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6964, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2022, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1161, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=607, předpověď 34.8 %, vyšlo 29.3 %
  40–50 %: n=319, předpověď 44.8 %, vyšlo 34.2 %
  50–60 %: n=163, předpověď 54.3 %, vyšlo 38.0 %
  60–70 %: n=73, předpověď 64.0 %, vyšlo 53.4 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1623, n=11333, četnost 27 %; 630 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1623, n=11333, četnost 27 %; 632 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1623, n=11333, četnost 27 %; 649 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1634, n=11333, četnost 27 %; 611 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1637, n=11333, četnost 27 %; 629 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1651, n=11333, četnost 27 %; 738 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1656, n=11333, četnost 27 %; 427 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1752, n=11333, četnost 27 %; 1056 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2829, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=2077, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1807, předpověď 25.0 %, vyšlo 22.1 %
  30–40 %: n=1266, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1062, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=948, předpověď 54.9 %, vyšlo 50.4 %
  60–70 %: n=715, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=442, předpověď 74.6 %, vyšlo 64.9 %
  80–90 %: n=187, předpověď 83.8 %, vyšlo 74.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3542, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1959, předpověď 14.9 %, vyšlo 17.7 %
  20–30 %: n=1540, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1170, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=970, předpověď 44.9 %, vyšlo 42.8 %
  50–60 %: n=840, předpověď 54.9 %, vyšlo 53.2 %
  60–70 %: n=682, předpověď 64.5 %, vyšlo 58.9 %
  70–80 %: n=429, předpověď 74.5 %, vyšlo 66.2 %
  80–90 %: n=165, předpověď 83.5 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3542, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1959, předpověď 14.9 %, vyšlo 17.7 %
  20–30 %: n=1540, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1170, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=970, předpověď 44.9 %, vyšlo 42.8 %
  50–60 %: n=840, předpověď 54.9 %, vyšlo 53.2 %
  60–70 %: n=682, předpověď 64.5 %, vyšlo 58.9 %
  70–80 %: n=429, předpověď 74.5 %, vyšlo 66.2 %
  80–90 %: n=165, předpověď 83.5 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0655, n=11333, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0656, n=11333, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0656, n=11333, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0656, n=11333, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0675, n=11333, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0684, n=11333, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0686, n=11333, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0763, n=11333, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7444, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1888, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=999, předpověď 24.8 %, vyšlo 21.1 %
  30–40 %: n=552, předpověď 34.6 %, vyšlo 24.6 %
  40–50 %: n=293, předpověď 44.2 %, vyšlo 33.1 %
  50–60 %: n=96, předpověď 54.5 %, vyšlo 39.6 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8329, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1376, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=824, předpověď 24.6 %, vyšlo 22.5 %
  30–40 %: n=414, předpověď 34.7 %, vyšlo 26.8 %
  40–50 %: n=227, předpověď 44.6 %, vyšlo 35.2 %
  50–60 %: n=100, předpověď 53.7 %, vyšlo 43.0 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8329, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1376, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=824, předpověď 24.6 %, vyšlo 22.5 %
  30–40 %: n=414, předpověď 34.7 %, vyšlo 26.8 %
  40–50 %: n=227, předpověď 44.6 %, vyšlo 35.2 %
  50–60 %: n=100, předpověď 53.7 %, vyšlo 43.0 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1006, n=11333, četnost 15 %; 232 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1007, n=11333, četnost 15 %; 227 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1009, n=11333, četnost 15 %; 234 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1017, n=11333, četnost 15 %; 191 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1035, n=11333, četnost 15 %; 197 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1053, n=11333, četnost 15 %; 241 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1053, n=11333, četnost 15 %; 132 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1147, n=11333, četnost 15 %; 406 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5835, předpověď 4.8 %, vyšlo 3.8 %
  10–20 %: n=2026, předpověď 14.5 %, vyšlo 11.6 %
  20–30 %: n=1093, předpověď 24.7 %, vyšlo 23.0 %
  30–40 %: n=805, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=668, předpověď 44.7 %, vyšlo 37.4 %
  50–60 %: n=441, předpověď 54.5 %, vyšlo 46.0 %
  60–70 %: n=268, předpověď 64.3 %, vyšlo 56.0 %
  70–80 %: n=123, předpověď 74.4 %, vyšlo 57.7 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6879, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1421, předpověď 14.6 %, vyšlo 16.7 %
  20–30 %: n=895, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=738, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=527, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=399, předpověď 54.7 %, vyšlo 48.4 %
  60–70 %: n=242, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=152, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6879, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1421, předpověď 14.6 %, vyšlo 16.7 %
  20–30 %: n=895, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=738, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=527, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=399, předpověď 54.7 %, vyšlo 48.4 %
  60–70 %: n=242, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=152, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1753, n=11333, četnost 54 %; 4089 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1753, n=11333, četnost 54 %; 4089 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1754, n=11333, četnost 54 %; 4079 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1763, n=11333, četnost 54 %; 4138 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1773, n=11333, četnost 54 %; 3890 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1797, n=11333, četnost 54 %; 3913 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1836, n=11333, četnost 54 %; 2917 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1903, n=11333, četnost 54 %; 4335 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1446, předpověď 4.0 %, vyšlo 1.9 %
  10–20 %: n=419, předpověď 15.3 %, vyšlo 27.2 %
  20–30 %: n=705, předpověď 25.7 %, vyšlo 36.7 %
  30–40 %: n=1035, předpověď 35.3 %, vyšlo 40.9 %
  40–50 %: n=1217, předpověď 45.2 %, vyšlo 47.4 %
  50–60 %: n=1345, předpověď 55.0 %, vyšlo 53.5 %
  60–70 %: n=1276, předpověď 65.0 %, vyšlo 63.0 %
  70–80 %: n=1308, předpověď 75.0 %, vyšlo 74.1 %
  80–90 %: n=1412, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1170, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1553, předpověď 1.7 %, vyšlo 3.3 %
  10–20 %: n=458, předpověď 15.2 %, vyšlo 32.1 %
  20–30 %: n=737, předpověď 25.3 %, vyšlo 34.9 %
  30–40 %: n=982, předpověď 35.2 %, vyšlo 41.4 %
  40–50 %: n=1169, předpověď 45.1 %, vyšlo 46.8 %
  50–60 %: n=1153, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1192, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1224, předpověď 75.0 %, vyšlo 71.8 %
  80–90 %: n=1490, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1375, předpověď 94.3 %, vyšlo 93.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1553, předpověď 1.7 %, vyšlo 3.3 %
  10–20 %: n=458, předpověď 15.2 %, vyšlo 32.1 %
  20–30 %: n=737, předpověď 25.3 %, vyšlo 34.9 %
  30–40 %: n=982, předpověď 35.2 %, vyšlo 41.4 %
  40–50 %: n=1169, předpověď 45.1 %, vyšlo 46.8 %
  50–60 %: n=1153, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1192, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1224, předpověď 75.0 %, vyšlo 71.8 %
  80–90 %: n=1490, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1375, předpověď 94.3 %, vyšlo 93.5 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1543, n=11333, četnost 29 %; 1152 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1545, n=11333, četnost 29 %; 1197 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=11333, četnost 29 %; 1167 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1551, n=11333, četnost 29 %; 1199 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1566, n=11333, četnost 29 %; 1100 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1588, n=11333, četnost 29 %; 1168 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1600, n=11333, četnost 29 %; 753 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1694, n=11333, četnost 29 %; 1460 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3190, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1968, předpověď 15.0 %, vyšlo 15.9 %
  20–30 %: n=1359, předpověď 24.9 %, vyšlo 23.3 %
  30–40 %: n=1127, předpověď 35.0 %, vyšlo 33.6 %
  40–50 %: n=910, předpověď 44.9 %, vyšlo 41.3 %
  50–60 %: n=829, předpověď 55.0 %, vyšlo 52.0 %
  60–70 %: n=850, předpověď 64.9 %, vyšlo 61.6 %
  70–80 %: n=638, předpověď 74.7 %, vyšlo 69.4 %
  80–90 %: n=336, předpověď 84.3 %, vyšlo 75.0 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3873, předpověď 3.4 %, vyšlo 6.9 %
  10–20 %: n=1718, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1271, předpověď 24.9 %, vyšlo 26.1 %
  30–40 %: n=966, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=829, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=767, předpověď 55.0 %, vyšlo 51.0 %
  60–70 %: n=757, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=590, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=406, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=156, předpověď 93.2 %, vyšlo 87.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3873, předpověď 3.4 %, vyšlo 6.9 %
  10–20 %: n=1718, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1271, předpověď 24.9 %, vyšlo 26.1 %
  30–40 %: n=966, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=829, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=767, předpověď 55.0 %, vyšlo 51.0 %
  60–70 %: n=757, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=590, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=406, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=156, předpověď 93.2 %, vyšlo 87.2 %

## 1+ faul
- Poisson sezóna: Brier 0.2089, n=11333, četnost 53 %; 2973 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=11333, četnost 53 %; 3174 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2166, n=11333, četnost 53 %; 1849 tipů ≥70 %: vyšlo 71 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1396, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=232, předpověď 15.5 %, vyšlo 33.6 %
  20–30 %: n=392, předpověď 25.1 %, vyšlo 40.1 %
  30–40 %: n=923, předpověď 35.9 %, vyšlo 48.0 %
  40–50 %: n=1168, předpověď 45.9 %, vyšlo 54.5 %
  50–60 %: n=2132, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2117, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1931, předpověď 74.6 %, vyšlo 69.0 %
  80–90 %: n=944, předpověď 84.0 %, vyšlo 77.2 %
  90–100 %: n=98, předpověď 92.4 %, vyšlo 81.6 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1676, n=11333, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1700, n=11333, četnost 23 %; 126 tipů ≥70 %: vyšlo 49 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1709, n=11333, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2957, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2349, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2208, předpověď 24.6 %, vyšlo 23.7 %
  30–40 %: n=1929, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1066, předpověď 44.7 %, vyšlo 36.5 %
  50–60 %: n=580, předpověď 54.9 %, vyšlo 43.4 %
  60–70 %: n=180, předpověď 64.5 %, vyšlo 46.1 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1299, n=11333, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1310, n=11333, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1312, n=11333, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5001, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3722, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1787, předpověď 24.3 %, vyšlo 19.5 %
  30–40 %: n=756, předpověď 33.8 %, vyšlo 20.1 %
  40–50 %: n=60, předpověď 44.5 %, vyšlo 20.0 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3236, vyšlo 64.2 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1854, vyšlo 74.4 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1693, vyšlo 71.5 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2075, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3234, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3172, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=443, vyšlo 59.6 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=449, vyšlo 66.1 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=265, vyšlo 69.8 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=393, vyšlo 69.5 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=385, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=285, vyšlo 61.1 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=197, vyšlo 66.5 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=218, vyšlo 48.6 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=434, vyšlo 74.9 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=757, vyšlo 73.7 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=732, vyšlo 73.6 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=294, vyšlo 54.8 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=263, vyšlo 68.8 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=107, vyšlo 52.3 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=55, vyšlo 58.2 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=72, vyšlo 47.2 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=428, vyšlo 72.7 %, model 69.1 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1992, vyšlo 53.5 %, model 52.0 % → +1.5 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1914, vyšlo 50.6 %, model 45.0 % → +5.6 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 44.1 %, model 44.4 % → -0.3 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 53.6 %, model 53.2 % → +0.4 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1855, vyšlo 84.6 %, model 86.8 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1250, vyšlo 85.5 %, model 87.2 % → -1.7 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3037, vyšlo 57.6 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3443, vyšlo 50.8 %, model 53.2 % → -2.3 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=667, vyšlo 46.3 %, model 50.0 % → -3.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 60.5 %, model 58.2 % → +2.3 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 64.9 %, model 61.4 % → +3.5 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 53.8 %, model 53.0 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.7 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=428, vyšlo 36.0 %, model 38.9 % → -2.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2578, vyšlo 28.5 %, model 32.4 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2686, vyšlo 26.5 %, model 25.7 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 20.3 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 26.8 %, model 28.6 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=254, vyšlo 70.9 %, model 80.8 % → -9.9 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3076, vyšlo 31.1 %, model 29.5 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3789, vyšlo 24.1 %, model 28.5 % → -4.4 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=667, vyšlo 20.8 %, model 26.8 % → -6.0 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 33.5 %, model 33.0 % → +0.5 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 32.7 %, model 32.9 % → -0.2 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 26.8 %, model 28.5 % → -1.6 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=428, vyšlo 40.2 %, model 41.7 % → -1.5 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1992, vyšlo 24.9 %, model 26.3 % → -1.4 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1914, vyšlo 23.7 %, model 20.7 % → +2.9 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 28.7 %, model 30.1 % → -1.5 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=506, vyšlo 74.9 %, model 83.6 % → -8.7 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=302, vyšlo 76.5 %, model 83.4 % → -6.9 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3037, vyšlo 31.6 %, model 31.1 % → +0.5 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3443, vyšlo 25.9 %, model 30.6 % → -4.7 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=667, vyšlo 20.8 %, model 27.1 % → -6.2 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 36.5 %, model 36.4 % → +0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 37.4 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 28.4 %, model 29.8 % → -1.4 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=428, vyšlo 10.7 %, model 14.4 % → -3.7 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2578, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2686, vyšlo 7.2 %, model 9.2 % → -2.0 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 5.1 %, model 9.2 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3076, vyšlo 9.8 %, model 11.7 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3789, vyšlo 6.9 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=667, vyšlo 6.6 %, model 10.5 % → -3.9 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 11.5 %, model 13.6 % → -2.1 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 10.3 %, model 12.2 % → -1.9 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 7.5 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=428, vyšlo 20.6 %, model 22.7 % → -2.1 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1992, vyšlo 10.5 %, model 14.1 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1914, vyšlo 9.6 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 10.0 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3037, vyšlo 17.3 %, model 17.8 % → -0.5 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3443, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=667, vyšlo 11.7 %, model 15.1 % → -3.4 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 20.4 %, model 21.4 % → -1.0 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 18.9 %, model 19.5 % → -0.6 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 14.3 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=428, vyšlo 14.5 %, model 17.0 % → -2.5 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2024, vyšlo 14.9 %, model 22.5 % → -7.7 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2459, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6519, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7593, vyšlo 10.5 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3076, vyšlo 12.6 %, model 14.4 % → -1.9 b.
- Gól | soupeř pouští málo (f<0,9): n=3789, vyšlo 8.9 %, model 13.9 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=667, vyšlo 8.1 %, model 12.9 % → -4.8 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1109, vyšlo 14.0 %, model 16.5 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1223, vyšlo 14.0 %, model 15.4 % → -1.5 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5136, vyšlo 10.5 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
