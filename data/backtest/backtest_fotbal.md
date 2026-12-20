# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0877, n=10430, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0878, n=10430, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0879, n=10430, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0879, n=10430, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0893, n=10430, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0902, n=10430, četnost 11 %; 28 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0905, n=10430, četnost 11 %; 66 tipů ≥70 %: vyšlo 48 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0976, n=10430, četnost 11 %; 113 tipů ≥70 %: vyšlo 41 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5416, předpověď 4.5 %, vyšlo 3.9 %
  10–20 %: n=2378, předpověď 14.6 %, vyšlo 10.7 %
  20–30 %: n=1281, předpověď 24.8 %, vyšlo 18.3 %
  30–40 %: n=701, předpověď 34.5 %, vyšlo 25.5 %
  40–50 %: n=348, předpověď 44.5 %, vyšlo 31.0 %
  50–60 %: n=182, předpověď 54.3 %, vyšlo 43.4 %
  60–70 %: n=124, předpověď 63.8 %, vyšlo 45.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6401, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1868, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1076, předpověď 24.5 %, vyšlo 19.4 %
  30–40 %: n=547, předpověď 34.9 %, vyšlo 29.3 %
  40–50 %: n=299, předpověď 44.9 %, vyšlo 34.8 %
  50–60 %: n=149, předpověď 54.4 %, vyšlo 38.3 %
  60–70 %: n=66, předpověď 64.0 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6401, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1868, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1076, předpověď 24.5 %, vyšlo 19.4 %
  30–40 %: n=547, předpověď 34.9 %, vyšlo 29.3 %
  40–50 %: n=299, předpověď 44.9 %, vyšlo 34.8 %
  50–60 %: n=149, předpověď 54.4 %, vyšlo 38.3 %
  60–70 %: n=66, předpověď 64.0 %, vyšlo 50.0 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1629, n=10430, četnost 27 %; 587 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1630, n=10430, četnost 27 %; 585 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1630, n=10430, četnost 27 %; 605 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1639, n=10430, četnost 27 %; 574 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1641, n=10430, četnost 27 %; 592 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1657, n=10430, četnost 27 %; 689 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=10430, četnost 27 %; 388 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1753, n=10430, četnost 27 %; 978 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2598, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=1906, předpověď 15.0 %, vyšlo 16.4 %
  20–30 %: n=1673, předpověď 25.0 %, vyšlo 22.4 %
  30–40 %: n=1167, předpověď 34.9 %, vyšlo 31.1 %
  40–50 %: n=983, předpověď 44.9 %, vyšlo 40.7 %
  50–60 %: n=870, předpověď 54.9 %, vyšlo 50.2 %
  60–70 %: n=641, předpověď 64.9 %, vyšlo 60.1 %
  70–80 %: n=415, předpověď 74.6 %, vyšlo 65.3 %
  80–90 %: n=177, předpověď 83.7 %, vyšlo 74.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3260, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1806, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1413, předpověď 24.6 %, vyšlo 24.1 %
  30–40 %: n=1089, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=899, předpověď 45.0 %, vyšlo 42.9 %
  50–60 %: n=759, předpověď 54.9 %, vyšlo 53.1 %
  60–70 %: n=617, předpověď 64.6 %, vyšlo 59.0 %
  70–80 %: n=403, předpověď 74.6 %, vyšlo 64.5 %
  80–90 %: n=150, předpověď 83.6 %, vyšlo 76.0 %
  90–100 %: n=34, předpověď 92.6 %, vyšlo 91.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3260, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1806, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1413, předpověď 24.6 %, vyšlo 24.1 %
  30–40 %: n=1089, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=899, předpověď 45.0 %, vyšlo 42.9 %
  50–60 %: n=759, předpověď 54.9 %, vyšlo 53.1 %
  60–70 %: n=617, předpověď 64.6 %, vyšlo 59.0 %
  70–80 %: n=403, předpověď 74.6 %, vyšlo 64.5 %
  80–90 %: n=150, předpověď 83.6 %, vyšlo 76.0 %
  90–100 %: n=34, předpověď 92.6 %, vyšlo 91.2 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0656, n=10430, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0656, n=10430, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0657, n=10430, četnost 8 %; 20 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0658, n=10430, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0675, n=10430, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0684, n=10430, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0685, n=10430, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0764, n=10430, četnost 8 %; 64 tipů ≥70 %: vyšlo 48 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6856, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1725, předpověď 14.5 %, vyšlo 10.4 %
  20–30 %: n=915, předpověď 24.8 %, vyšlo 21.1 %
  30–40 %: n=511, předpověď 34.7 %, vyšlo 24.1 %
  40–50 %: n=275, předpověď 44.3 %, vyšlo 32.4 %
  50–60 %: n=91, předpověď 54.5 %, vyšlo 38.5 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7580, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1315, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=749, předpověď 24.5 %, vyšlo 21.4 %
  30–40 %: n=442, předpověď 34.4 %, vyšlo 30.3 %
  40–50 %: n=225, předpověď 44.3 %, vyšlo 28.9 %
  50–60 %: n=77, předpověď 54.9 %, vyšlo 44.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7678, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1262, předpověď 14.4 %, vyšlo 15.5 %
  20–30 %: n=738, předpověď 24.6 %, vyšlo 22.9 %
  30–40 %: n=386, předpověď 34.7 %, vyšlo 24.6 %
  40–50 %: n=217, předpověď 44.6 %, vyšlo 34.6 %
  50–60 %: n=89, předpověď 53.7 %, vyšlo 43.8 %
  60–70 %: n=37, předpověď 64.2 %, vyšlo 43.2 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1012, n=10430, četnost 15 %; 219 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1013, n=10430, četnost 15 %; 213 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1015, n=10430, četnost 15 %; 219 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1020, n=10430, četnost 15 %; 179 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1038, n=10430, četnost 15 %; 183 tipů ≥70 %: vyšlo 67 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1057, n=10430, četnost 15 %; 120 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1058, n=10430, četnost 15 %; 228 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1143, n=10430, četnost 15 %; 377 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5375, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1862, předpověď 14.5 %, vyšlo 11.7 %
  20–30 %: n=1002, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=755, předpověď 34.9 %, vyšlo 33.8 %
  40–50 %: n=600, předpověď 44.8 %, vyšlo 37.8 %
  50–60 %: n=400, předpověď 54.5 %, vyšlo 45.0 %
  60–70 %: n=253, předpověď 64.4 %, vyšlo 55.7 %
  70–80 %: n=114, předpověď 74.5 %, vyšlo 58.8 %
  80–90 %: n=69, předpověď 80.0 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6345, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1306, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=821, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=686, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=473, předpověď 44.6 %, vyšlo 43.1 %
  50–60 %: n=358, předpověď 54.7 %, vyšlo 46.9 %
  60–70 %: n=222, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=144, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=65, předpověď 84.5 %, vyšlo 80.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6345, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1306, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=821, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=686, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=473, předpověď 44.6 %, vyšlo 43.1 %
  50–60 %: n=358, předpověď 54.7 %, vyšlo 46.9 %
  60–70 %: n=222, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=144, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=65, předpověď 84.5 %, vyšlo 80.0 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1758, n=10430, četnost 54 %; 3757 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1759, n=10430, četnost 54 %; 3754 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1759, n=10430, četnost 54 %; 3742 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1767, n=10430, četnost 54 %; 3802 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1777, n=10430, četnost 54 %; 3578 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1802, n=10430, četnost 54 %; 3605 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1843, n=10430, četnost 54 %; 2650 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1904, n=10430, četnost 54 %; 3969 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1338, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=396, předpověď 15.3 %, vyšlo 27.8 %
  20–30 %: n=655, předpověď 25.7 %, vyšlo 36.3 %
  30–40 %: n=942, předpověď 35.3 %, vyšlo 41.1 %
  40–50 %: n=1115, předpověď 45.2 %, vyšlo 48.2 %
  50–60 %: n=1231, předpověď 55.0 %, vyšlo 53.7 %
  60–70 %: n=1175, předpověď 65.0 %, vyšlo 63.0 %
  70–80 %: n=1211, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1297, předpověď 84.7 %, vyšlo 82.9 %
  90–100 %: n=1070, předpověď 93.4 %, vyšlo 91.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1445, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=431, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=666, předpověď 25.2 %, vyšlo 35.4 %
  30–40 %: n=908, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1075, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1061, předpověď 55.1 %, vyšlo 53.4 %
  60–70 %: n=1087, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1128, předpověď 74.9 %, vyšlo 71.5 %
  80–90 %: n=1380, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1249, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1445, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=431, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=666, předpověď 25.2 %, vyšlo 35.4 %
  30–40 %: n=908, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1075, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1061, předpověď 55.1 %, vyšlo 53.4 %
  60–70 %: n=1087, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1128, předpověď 74.9 %, vyšlo 71.5 %
  80–90 %: n=1380, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1249, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1544, n=10430, četnost 29 %; 1048 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=10430, četnost 29 %; 1061 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1546, n=10430, četnost 29 %; 1098 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1548, n=10430, četnost 29 %; 1103 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1565, n=10430, četnost 29 %; 1014 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=10430, četnost 29 %; 1079 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1598, n=10430, četnost 29 %; 685 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1690, n=10430, četnost 29 %; 1348 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2951, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1812, předpověď 15.0 %, vyšlo 16.0 %
  20–30 %: n=1229, předpověď 24.8 %, vyšlo 23.2 %
  30–40 %: n=1038, předpověď 35.0 %, vyšlo 33.2 %
  40–50 %: n=840, předpověď 44.8 %, vyšlo 41.1 %
  50–60 %: n=762, předpověď 55.1 %, vyšlo 52.0 %
  60–70 %: n=784, předpověď 64.9 %, vyšlo 61.6 %
  70–80 %: n=585, předpověď 74.6 %, vyšlo 70.1 %
  80–90 %: n=307, předpověď 84.2 %, vyšlo 74.6 %
  90–100 %: n=122, předpověď 92.7 %, vyšlo 84.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3579, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1583, předpověď 14.6 %, vyšlo 17.5 %
  20–30 %: n=1164, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=891, předpověď 34.9 %, vyšlo 35.0 %
  40–50 %: n=753, předpověď 44.8 %, vyšlo 44.4 %
  50–60 %: n=711, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=701, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=523, předpověď 74.8 %, vyšlo 69.4 %
  80–90 %: n=380, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=145, předpověď 93.2 %, vyšlo 86.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3579, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1583, předpověď 14.6 %, vyšlo 17.5 %
  20–30 %: n=1164, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=891, předpověď 34.9 %, vyšlo 35.0 %
  40–50 %: n=753, předpověď 44.8 %, vyšlo 44.4 %
  50–60 %: n=711, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=701, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=523, předpověď 74.8 %, vyšlo 69.4 %
  80–90 %: n=380, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=145, předpověď 93.2 %, vyšlo 86.2 %

## 1+ faul
- Poisson sezóna: Brier 0.2090, n=10430, četnost 53 %; 2722 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2131, n=10430, četnost 53 %; 2903 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2171, n=10430, četnost 53 %; 1664 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1296, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=220, předpověď 15.4 %, vyšlo 34.1 %
  20–30 %: n=363, předpověď 25.2 %, vyšlo 41.0 %
  30–40 %: n=864, předpověď 35.9 %, vyšlo 48.3 %
  40–50 %: n=1066, předpověď 45.9 %, vyšlo 54.7 %
  50–60 %: n=1954, předpověď 55.6 %, vyšlo 57.6 %
  60–70 %: n=1945, předpověď 65.2 %, vyšlo 62.1 %
  70–80 %: n=1758, předpověď 74.6 %, vyšlo 69.2 %
  80–90 %: n=874, předpověď 83.9 %, vyšlo 76.9 %
  90–100 %: n=90, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1681, n=10430, četnost 23 %; 59 tipů ≥70 %: vyšlo 54 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1702, n=10430, četnost 23 %; 115 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1707, n=10430, četnost 23 %; 38 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2756, předpověď 3.4 %, vyšlo 7.4 %
  10–20 %: n=2151, předpověď 15.3 %, vyšlo 22.4 %
  20–30 %: n=2015, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1778, předpověď 34.7 %, vyšlo 31.7 %
  40–50 %: n=974, předpověď 44.8 %, vyšlo 35.9 %
  50–60 %: n=535, předpověď 54.8 %, vyšlo 43.6 %
  60–70 %: n=162, předpověď 64.5 %, vyšlo 46.3 %
  70–80 %: n=45, předpověď 73.4 %, vyšlo 51.1 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1292, n=10430, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1302, n=10430, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1303, n=10430, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4632, předpověď 3.8 %, vyšlo 11.4 %
  10–20 %: n=3419, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1627, předpověď 24.3 %, vyšlo 19.7 %
  30–40 %: n=693, předpověď 33.7 %, vyšlo 19.6 %
  40–50 %: n=54, předpověď 44.6 %, vyšlo 18.5 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2968, vyšlo 64.4 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1699, vyšlo 74.1 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1560, vyšlo 71.2 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1897, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2976, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2918, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=404, vyšlo 59.4 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=406, vyšlo 65.8 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=250, vyšlo 70.0 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=369, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=361, vyšlo 69.5 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=257, vyšlo 60.7 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=185, vyšlo 67.0 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=195, vyšlo 48.2 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=395, vyšlo 74.9 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=696, vyšlo 73.9 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=675, vyšlo 73.8 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=270, vyšlo 55.6 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=245, vyšlo 69.4 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=74, vyšlo 70.3 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=121, vyšlo 71.1 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=119, vyšlo 71.4 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=97, vyšlo 53.6 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=50, vyšlo 58.0 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=66, vyšlo 43.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=388, vyšlo 72.2 %, model 68.9 % → +3.3 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1814, vyšlo 53.7 %, model 51.4 % → +2.4 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1739, vyšlo 50.8 %, model 44.8 % → +6.0 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 44.3 %, model 44.3 % → -0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2766, vyšlo 57.5 %, model 54.0 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3238, vyšlo 51.3 %, model 53.2 % → -1.9 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=591, vyšlo 47.0 %, model 49.8 % → -2.8 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 60.6 %, model 57.9 % → +2.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 53.9 %, model 52.9 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=388, vyšlo 36.6 %, model 38.8 % → -2.2 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2337, vyšlo 28.7 %, model 32.3 % → -3.7 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2457, vyšlo 26.8 %, model 26.0 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2763, vyšlo 31.3 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3532, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=591, vyšlo 21.0 %, model 26.7 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 33.2 %, model 33.0 % → +0.3 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 26.9 %, model 28.5 % → -1.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=388, vyšlo 39.2 %, model 41.3 % → -2.2 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1814, vyšlo 24.8 %, model 25.9 % → -1.1 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1739, vyšlo 23.9 %, model 20.7 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2766, vyšlo 31.2 %, model 31.1 % → +0.0 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3238, vyšlo 26.1 %, model 30.7 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=591, vyšlo 21.7 %, model 26.8 % → -5.1 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 35.8 %, model 36.3 % → -0.5 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 28.2 %, model 29.8 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=388, vyšlo 10.8 %, model 14.5 % → -3.7 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2337, vyšlo 7.0 %, model 11.5 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2457, vyšlo 7.4 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2763, vyšlo 9.8 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3532, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=591, vyšlo 6.4 %, model 10.4 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 10.8 %, model 13.6 % → -2.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 7.5 %, model 11.1 % → -3.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=388, vyšlo 20.1 %, model 22.6 % → -2.5 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1814, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1739, vyšlo 9.5 %, model 10.9 % → -1.4 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 10.1 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2766, vyšlo 16.8 %, model 17.8 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3238, vyšlo 12.7 %, model 17.5 % → -4.8 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=591, vyšlo 12.0 %, model 14.9 % → -2.9 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 19.9 %, model 21.5 % → -1.6 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 14.5 %, model 16.9 % → -2.5 b.
- Gól | bývá střídán (⌀ < 70 min): n=388, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1872, vyšlo 15.2 %, model 22.6 % → -7.4 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2238, vyšlo 13.9 %, model 17.1 % → -3.3 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6020, vyšlo 7.3 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2763, vyšlo 12.6 %, model 14.5 % → -1.9 b.
- Gól | soupeř pouští málo (f<0,9): n=3532, vyšlo 9.0 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=591, vyšlo 8.3 %, model 13.0 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1002, vyšlo 13.6 %, model 16.5 % → -2.9 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4692, vyšlo 10.6 %, model 13.9 % → -3.3 b.
