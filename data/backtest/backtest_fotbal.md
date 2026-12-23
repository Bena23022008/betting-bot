# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0879, n=11023, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0880, n=11023, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0881, n=11023, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0881, n=11023, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0895, n=11023, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0904, n=11023, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0907, n=11023, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0978, n=11023, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5735, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2498, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1361, předpověď 24.8 %, vyšlo 18.7 %
  30–40 %: n=746, předpověď 34.5 %, vyšlo 25.6 %
  40–50 %: n=362, předpověď 44.5 %, vyšlo 30.7 %
  50–60 %: n=191, předpověď 54.4 %, vyšlo 44.0 %
  60–70 %: n=130, předpověď 63.8 %, vyšlo 46.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6767, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1972, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1129, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=585, předpověď 34.8 %, vyšlo 29.4 %
  40–50 %: n=317, předpověď 44.8 %, vyšlo 34.1 %
  50–60 %: n=158, předpověď 54.5 %, vyšlo 38.6 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6767, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1972, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1129, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=585, předpověď 34.8 %, vyšlo 29.4 %
  40–50 %: n=317, předpověď 44.8 %, vyšlo 34.1 %
  50–60 %: n=158, předpověď 54.5 %, vyšlo 38.6 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1625, n=11023, četnost 27 %; 616 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1626, n=11023, četnost 27 %; 635 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1626, n=11023, četnost 27 %; 616 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1635, n=11023, četnost 27 %; 604 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1639, n=11023, četnost 27 %; 620 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1654, n=11023, četnost 27 %; 724 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1659, n=11023, četnost 27 %; 418 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1756, n=11023, četnost 27 %; 1030 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2744, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2018, předpověď 15.0 %, vyšlo 16.4 %
  20–30 %: n=1758, předpověď 25.0 %, vyšlo 22.2 %
  30–40 %: n=1244, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1034, předpověď 44.9 %, vyšlo 41.2 %
  50–60 %: n=919, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=686, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=434, předpověď 74.6 %, vyšlo 65.0 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3441, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1904, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1499, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1145, předpověď 34.8 %, vyšlo 33.2 %
  40–50 %: n=951, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=808, předpověď 54.9 %, vyšlo 53.5 %
  60–70 %: n=659, předpověď 64.5 %, vyšlo 59.3 %
  70–80 %: n=419, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3441, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1904, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1499, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1145, předpověď 34.8 %, vyšlo 33.2 %
  40–50 %: n=951, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=808, předpověď 54.9 %, vyšlo 53.5 %
  60–70 %: n=659, předpověď 64.5 %, vyšlo 59.3 %
  70–80 %: n=419, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0658, n=11023, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0658, n=11023, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=11023, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=11023, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0677, n=11023, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0686, n=11023, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0688, n=11023, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0764, n=11023, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7237, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1838, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=969, předpověď 24.8 %, vyšlo 21.2 %
  30–40 %: n=538, předpověď 34.6 %, vyšlo 24.5 %
  40–50 %: n=285, předpověď 44.3 %, vyšlo 33.0 %
  50–60 %: n=95, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8105, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1340, předpověď 14.4 %, vyšlo 15.9 %
  20–30 %: n=790, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=404, předpověď 34.7 %, vyšlo 25.7 %
  40–50 %: n=223, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8105, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1340, předpověď 14.4 %, vyšlo 15.9 %
  20–30 %: n=790, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=404, předpověď 34.7 %, vyšlo 25.7 %
  40–50 %: n=223, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1010, n=11023, četnost 15 %; 231 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1010, n=11023, četnost 15 %; 226 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1012, n=11023, četnost 15 %; 231 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1020, n=11023, četnost 15 %; 189 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=11023, četnost 15 %; 196 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1055, n=11023, četnost 15 %; 131 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1056, n=11023, četnost 15 %; 238 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1146, n=11023, četnost 15 %; 401 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5672, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1974, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1067, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=788, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=636, předpověď 44.7 %, vyšlo 37.9 %
  50–60 %: n=426, předpověď 54.5 %, vyšlo 45.5 %
  60–70 %: n=264, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=122, předpověď 74.4 %, vyšlo 57.4 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6685, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1397, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=866, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=719, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=505, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=385, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=235, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6685, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1397, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=866, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=719, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=505, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=385, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=235, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1756, n=11023, četnost 54 %; 3979 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1756, n=11023, četnost 54 %; 3980 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1757, n=11023, četnost 54 %; 3967 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=11023, četnost 54 %; 4021 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=11023, četnost 54 %; 3782 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1799, n=11023, četnost 54 %; 3805 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1839, n=11023, četnost 54 %; 2819 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1906, n=11023, četnost 54 %; 4204 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1409, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=410, předpověď 15.3 %, vyšlo 27.8 %
  20–30 %: n=688, předpověď 25.7 %, vyšlo 36.6 %
  30–40 %: n=1005, předpověď 35.3 %, vyšlo 41.1 %
  40–50 %: n=1177, předpověď 45.2 %, vyšlo 47.6 %
  50–60 %: n=1311, předpověď 55.0 %, vyšlo 53.5 %
  60–70 %: n=1241, předpověď 65.0 %, vyšlo 63.1 %
  70–80 %: n=1279, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1368, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1135, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1515, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=713, předpověď 25.3 %, vyšlo 34.8 %
  30–40 %: n=954, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1136, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1120, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1158, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1200, předpověď 74.9 %, vyšlo 71.7 %
  80–90 %: n=1445, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1334, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1515, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=713, předpověď 25.3 %, vyšlo 34.8 %
  30–40 %: n=954, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1136, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1120, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1158, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1200, předpověď 74.9 %, vyšlo 71.7 %
  80–90 %: n=1445, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1334, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1542, n=11023, četnost 29 %; 1116 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1544, n=11023, četnost 29 %; 1132 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1544, n=11023, četnost 29 %; 1166 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1549, n=11023, četnost 29 %; 1167 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1565, n=11023, četnost 29 %; 1073 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=11023, četnost 29 %; 1140 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1598, n=11023, četnost 29 %; 732 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1691, n=11023, četnost 29 %; 1422 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3101, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1920, předpověď 15.0 %, vyšlo 15.8 %
  20–30 %: n=1316, předpověď 24.9 %, vyšlo 23.6 %
  30–40 %: n=1099, předpověď 35.0 %, vyšlo 33.6 %
  40–50 %: n=886, předpověď 44.9 %, vyšlo 41.2 %
  50–60 %: n=804, předpověď 55.0 %, vyšlo 51.9 %
  60–70 %: n=824, předpověď 64.9 %, vyšlo 61.9 %
  70–80 %: n=619, předpověď 74.6 %, vyšlo 69.5 %
  80–90 %: n=328, předpověď 84.3 %, vyšlo 75.0 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3769, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1668, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1233, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=951, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=805, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=744, předpověď 54.9 %, vyšlo 51.2 %
  60–70 %: n=737, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=564, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=397, předpověď 84.3 %, vyšlo 77.8 %
  90–100 %: n=155, předpověď 93.2 %, vyšlo 87.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3769, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1668, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1233, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=951, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=805, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=744, předpověď 54.9 %, vyšlo 51.2 %
  60–70 %: n=737, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=564, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=397, předpověď 84.3 %, vyšlo 77.8 %
  90–100 %: n=155, předpověď 93.2 %, vyšlo 87.1 %

## 1+ faul
- Poisson sezóna: Brier 0.2088, n=11023, četnost 53 %; 2884 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=11023, četnost 53 %; 3071 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=11023, četnost 53 %; 1774 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1361, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=228, předpověď 15.4 %, vyšlo 33.3 %
  20–30 %: n=381, předpověď 25.2 %, vyšlo 40.2 %
  30–40 %: n=903, předpověď 35.9 %, vyšlo 48.1 %
  40–50 %: n=1133, předpověď 45.9 %, vyšlo 54.0 %
  50–60 %: n=2072, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2061, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1875, předpověď 74.6 %, vyšlo 69.1 %
  80–90 %: n=912, předpověď 83.9 %, vyšlo 77.2 %
  90–100 %: n=97, předpověď 92.4 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1675, n=11023, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1697, n=11023, četnost 23 %; 124 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1705, n=11023, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2886, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2285, předpověď 15.3 %, vyšlo 21.9 %
  20–30 %: n=2140, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1884, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1032, předpověď 44.7 %, vyšlo 36.6 %
  50–60 %: n=559, předpověď 54.9 %, vyšlo 43.8 %
  60–70 %: n=173, předpověď 64.5 %, vyšlo 45.7 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1300, n=11023, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1310, n=11023, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1311, n=11023, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4883, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3614, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1732, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=730, předpověď 33.8 %, vyšlo 19.7 %
  40–50 %: n=58, předpověď 44.6 %, vyšlo 20.7 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3151, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1794, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1640, vyšlo 71.3 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2014, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3140, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3078, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=428, vyšlo 59.8 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=436, vyšlo 65.8 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=263, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=388, vyšlo 69.6 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=380, vyšlo 69.7 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=271, vyšlo 61.3 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=193, vyšlo 66.3 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=211, vyšlo 48.3 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=422, vyšlo 75.4 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=738, vyšlo 74.0 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=715, vyšlo 74.0 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=282, vyšlo 55.7 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=258, vyšlo 68.6 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=106, vyšlo 52.8 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=54, vyšlo 57.4 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=415, vyšlo 72.5 %, model 68.9 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1936, vyšlo 53.6 %, model 51.9 % → +1.7 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1853, vyšlo 50.8 %, model 45.0 % → +5.8 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 44.1 %, model 44.4 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 53.7 %, model 53.1 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1796, vyšlo 84.5 %, model 86.8 % → -2.3 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1186, vyšlo 85.6 %, model 87.2 % → -1.6 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2936, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3347, vyšlo 51.1 %, model 53.1 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=654, vyšlo 46.6 %, model 50.1 % → -3.5 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 60.6 %, model 58.1 % → +2.5 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 65.1 %, model 61.5 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 53.8 %, model 53.0 % → +0.9 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.6 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=415, vyšlo 36.4 %, model 38.7 % → -2.4 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2493, vyšlo 28.5 %, model 32.4 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2607, vyšlo 26.8 %, model 25.9 % → +0.9 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 27.0 %, model 28.6 % → -1.6 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=252, vyšlo 70.6 %, model 80.8 % → -10.2 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3669, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.1 %, model 26.9 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 33.7 %, model 33.0 % → +0.7 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 32.9 %, model 33.0 % → -0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=415, vyšlo 39.8 %, model 41.4 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1936, vyšlo 24.9 %, model 26.2 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1853, vyšlo 23.9 %, model 20.8 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 28.7 %, model 30.1 % → -1.5 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=493, vyšlo 75.5 %, model 83.7 % → -8.2 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=288, vyšlo 77.8 %, model 83.5 % → -5.7 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2936, vyšlo 31.6 %, model 31.2 % → +0.5 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3347, vyšlo 26.0 %, model 30.6 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.3 %, model 27.1 % → -5.9 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 36.4 %, model 36.4 % → +0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 37.6 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=415, vyšlo 10.6 %, model 14.4 % → -3.8 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2493, vyšlo 7.1 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2607, vyšlo 7.4 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 5.0 %, model 9.2 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3669, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 6.7 %, model 10.5 % → -3.8 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 11.5 %, model 13.6 % → -2.1 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 10.3 %, model 12.3 % → -2.1 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 7.5 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=415, vyšlo 20.0 %, model 22.7 % → -2.7 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1936, vyšlo 10.5 %, model 14.1 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1853, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 10.0 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 14.7 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2936, vyšlo 17.3 %, model 17.8 % → -0.5 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3347, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 11.9 %, model 15.1 % → -3.2 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 20.2 %, model 21.4 % → -1.2 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 18.8 %, model 19.6 % → -0.8 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 14.3 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=415, vyšlo 14.9 %, model 17.0 % → -2.1 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1971, vyšlo 15.1 %, model 22.6 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2385, vyšlo 14.0 %, model 17.1 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6340, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7283, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2952, vyšlo 12.8 %, model 14.5 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=3669, vyšlo 8.9 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=654, vyšlo 8.3 %, model 12.9 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 14.1 %, model 16.5 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1190, vyšlo 14.2 %, model 15.5 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
