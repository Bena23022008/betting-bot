# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0878, n=10945, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0879, n=10945, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0879, n=10945, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0880, n=10945, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0894, n=10945, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0903, n=10945, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0905, n=10945, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0977, n=10945, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5695, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2484, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1350, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=736, předpověď 34.6 %, vyšlo 25.5 %
  40–50 %: n=361, předpověď 44.5 %, vyšlo 30.7 %
  50–60 %: n=190, předpověď 54.4 %, vyšlo 44.2 %
  60–70 %: n=129, předpověď 63.8 %, vyšlo 46.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6716, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1962, předpověď 14.4 %, vyšlo 13.0 %
  20–30 %: n=1119, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=581, předpověď 34.8 %, vyšlo 29.4 %
  40–50 %: n=316, předpověď 44.9 %, vyšlo 34.2 %
  50–60 %: n=157, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=70, předpověď 64.0 %, vyšlo 52.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6716, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1962, předpověď 14.4 %, vyšlo 13.0 %
  20–30 %: n=1119, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=581, předpověď 34.8 %, vyšlo 29.4 %
  40–50 %: n=316, předpověď 44.9 %, vyšlo 34.2 %
  50–60 %: n=157, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=70, předpověď 64.0 %, vyšlo 52.9 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1627, n=10945, četnost 27 %; 613 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1628, n=10945, četnost 27 %; 632 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1628, n=10945, četnost 27 %; 613 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1637, n=10945, četnost 27 %; 600 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1642, n=10945, četnost 27 %; 613 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=10945, četnost 27 %; 714 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1662, n=10945, četnost 27 %; 413 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1758, n=10945, četnost 27 %; 1018 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2727, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=1999, předpověď 15.0 %, vyšlo 16.4 %
  20–30 %: n=1746, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1237, předpověď 34.9 %, vyšlo 31.0 %
  40–50 %: n=1028, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=915, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=680, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=427, předpověď 74.6 %, vyšlo 64.9 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3418, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1889, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1485, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1142, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=943, předpověď 45.0 %, vyšlo 43.2 %
  50–60 %: n=802, předpověď 54.9 %, vyšlo 53.4 %
  60–70 %: n=653, předpověď 64.6 %, vyšlo 59.3 %
  70–80 %: n=417, předpověď 74.6 %, vyšlo 65.5 %
  80–90 %: n=160, předpověď 83.6 %, vyšlo 75.6 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3418, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1889, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1485, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1142, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=943, předpověď 45.0 %, vyšlo 43.2 %
  50–60 %: n=802, předpověď 54.9 %, vyšlo 53.4 %
  60–70 %: n=653, předpověď 64.6 %, vyšlo 59.3 %
  70–80 %: n=417, předpověď 74.6 %, vyšlo 65.5 %
  80–90 %: n=160, předpověď 83.6 %, vyšlo 75.6 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0657, n=10945, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0658, n=10945, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=10945, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=10945, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=10945, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=10945, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0687, n=10945, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0764, n=10945, četnost 8 %; 69 tipů ≥70 %: vyšlo 48 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7190, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1824, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=959, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=533, předpověď 34.6 %, vyšlo 24.6 %
  40–50 %: n=284, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=94, předpověď 54.5 %, vyšlo 38.3 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8046, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1331, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=784, předpověď 24.6 %, vyšlo 22.6 %
  30–40 %: n=401, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=222, předpověď 44.6 %, vyšlo 35.1 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8046, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1331, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=784, předpověď 24.6 %, vyšlo 22.6 %
  30–40 %: n=401, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=222, předpověď 44.6 %, vyšlo 35.1 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1010, n=10945, četnost 15 %; 229 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1011, n=10945, četnost 15 %; 225 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1012, n=10945, četnost 15 %; 230 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1019, n=10945, četnost 15 %; 189 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=10945, četnost 15 %; 195 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1055, n=10945, četnost 15 %; 130 tipů ≥70 %: vyšlo 71 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1056, n=10945, četnost 15 %; 238 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1145, n=10945, četnost 15 %; 398 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5632, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1960, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1062, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=783, předpověď 34.9 %, vyšlo 34.1 %
  40–50 %: n=631, předpověď 44.7 %, vyšlo 38.2 %
  50–60 %: n=421, předpověď 54.5 %, vyšlo 45.4 %
  60–70 %: n=261, předpověď 64.4 %, vyšlo 55.6 %
  70–80 %: n=121, předpověď 74.5 %, vyšlo 57.9 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6637, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1385, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=863, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=714, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=501, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=383, předpověď 54.7 %, vyšlo 48.0 %
  60–70 %: n=233, předpověď 64.3 %, vyšlo 55.4 %
  70–80 %: n=149, předpověď 74.4 %, vyšlo 63.1 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6637, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1385, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=863, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=714, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=501, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=383, předpověď 54.7 %, vyšlo 48.0 %
  60–70 %: n=233, předpověď 64.3 %, vyšlo 55.4 %
  70–80 %: n=149, předpověď 74.4 %, vyšlo 63.1 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=10945, četnost 54 %; 3953 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1758, n=10945, četnost 54 %; 3953 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=10945, četnost 54 %; 3941 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=10945, četnost 54 %; 3990 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=10945, četnost 54 %; 3755 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1800, n=10945, četnost 54 %; 3777 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1840, n=10945, četnost 54 %; 2797 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1906, n=10945, četnost 54 %; 4174 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1400, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=408, předpověď 15.3 %, vyšlo 27.9 %
  20–30 %: n=685, předpověď 25.7 %, vyšlo 36.8 %
  30–40 %: n=994, předpověď 35.3 %, vyšlo 41.3 %
  40–50 %: n=1166, předpověď 45.2 %, vyšlo 47.9 %
  50–60 %: n=1305, předpověď 55.0 %, vyšlo 53.3 %
  60–70 %: n=1232, předpověď 65.0 %, vyšlo 63.1 %
  70–80 %: n=1272, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1361, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1122, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1507, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=446, předpověď 15.2 %, vyšlo 32.7 %
  20–30 %: n=704, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=948, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1128, předpověď 45.1 %, vyšlo 47.1 %
  50–60 %: n=1110, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1149, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1193, předpověď 74.9 %, vyšlo 71.6 %
  80–90 %: n=1435, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1325, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1507, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=446, předpověď 15.2 %, vyšlo 32.7 %
  20–30 %: n=704, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=948, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1128, předpověď 45.1 %, vyšlo 47.1 %
  50–60 %: n=1110, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1149, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1193, předpověď 74.9 %, vyšlo 71.6 %
  80–90 %: n=1435, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1325, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1542, n=10945, četnost 29 %; 1108 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1544, n=10945, četnost 29 %; 1159 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1544, n=10945, četnost 29 %; 1125 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1549, n=10945, četnost 29 %; 1158 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1565, n=10945, četnost 29 %; 1062 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1588, n=10945, četnost 29 %; 1129 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1597, n=10945, četnost 29 %; 724 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1690, n=10945, četnost 29 %; 1410 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3083, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1904, předpověď 15.0 %, vyšlo 16.0 %
  20–30 %: n=1305, předpověď 24.9 %, vyšlo 23.4 %
  30–40 %: n=1090, předpověď 35.0 %, vyšlo 33.2 %
  40–50 %: n=883, předpověď 44.9 %, vyšlo 41.2 %
  50–60 %: n=797, předpověď 55.0 %, vyšlo 52.2 %
  60–70 %: n=821, předpověď 64.9 %, vyšlo 62.0 %
  70–80 %: n=612, předpověď 74.6 %, vyšlo 69.6 %
  80–90 %: n=324, předpověď 84.3 %, vyšlo 75.0 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3744, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1651, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1228, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=945, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=798, předpověď 44.9 %, vyšlo 45.0 %
  50–60 %: n=739, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=732, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=559, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=396, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=153, předpověď 93.2 %, vyšlo 86.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3744, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1651, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1228, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=945, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=798, předpověď 44.9 %, vyšlo 45.0 %
  50–60 %: n=739, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=732, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=559, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=396, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=153, předpověď 93.2 %, vyšlo 86.9 %

## 1+ faul
- Poisson sezóna: Brier 0.2087, n=10945, četnost 53 %; 2858 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=10945, četnost 53 %; 3046 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=10945, četnost 53 %; 1757 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1352, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=226, předpověď 15.5 %, vyšlo 33.6 %
  20–30 %: n=378, předpověď 25.2 %, vyšlo 40.2 %
  30–40 %: n=898, předpověď 35.9 %, vyšlo 48.0 %
  40–50 %: n=1127, předpověď 45.9 %, vyšlo 54.1 %
  50–60 %: n=2054, předpověď 55.6 %, vyšlo 57.4 %
  60–70 %: n=2052, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1859, předpověď 74.6 %, vyšlo 69.1 %
  80–90 %: n=903, předpověď 83.9 %, vyšlo 77.2 %
  90–100 %: n=96, předpověď 92.5 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1677, n=10945, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1699, n=10945, četnost 23 %; 124 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1706, n=10945, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2867, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2268, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2126, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1874, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1023, předpověď 44.7 %, vyšlo 36.8 %
  50–60 %: n=551, předpověď 54.9 %, vyšlo 44.1 %
  60–70 %: n=172, předpověď 64.5 %, vyšlo 45.9 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1294, n=10945, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1306, n=10945, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1306, n=10945, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4853, předpověď 3.8 %, vyšlo 11.5 %
  10–20 %: n=3584, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1719, předpověď 24.3 %, vyšlo 19.5 %
  30–40 %: n=728, předpověď 33.8 %, vyšlo 19.8 %
  40–50 %: n=56, předpověď 44.6 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3134, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1776, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1626, vyšlo 71.3 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1995, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3116, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3054, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=425, vyšlo 59.5 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=433, vyšlo 66.1 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=260, vyšlo 70.0 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=383, vyšlo 69.5 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=375, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=268, vyšlo 60.8 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=191, vyšlo 66.5 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=210, vyšlo 48.6 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=417, vyšlo 75.3 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=731, vyšlo 74.0 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=708, vyšlo 74.0 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=282, vyšlo 55.7 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=255, vyšlo 69.0 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=104, vyšlo 52.9 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=54, vyšlo 57.4 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=413, vyšlo 72.6 %, model 68.9 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1918, vyšlo 53.6 %, model 51.8 % → +1.8 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1841, vyšlo 51.0 %, model 45.0 % → +6.0 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 44.2 %, model 44.4 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 53.8 %, model 53.1 % → +0.6 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1782, vyšlo 84.5 %, model 86.8 % → -2.3 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1172, vyšlo 85.8 %, model 87.2 % → -1.4 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2920, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3349, vyšlo 51.3 %, model 53.1 % → -1.8 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=635, vyšlo 47.1 %, model 50.1 % → -3.0 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 60.7 %, model 58.1 % → +2.6 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 65.2 %, model 61.4 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 53.9 %, model 53.0 % → +1.0 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.6 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=413, vyšlo 36.6 %, model 38.7 % → -2.1 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2469, vyšlo 28.5 %, model 32.4 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2592, vyšlo 26.7 %, model 25.9 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 27.0 %, model 28.6 % → -1.6 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=249, vyšlo 70.3 %, model 80.9 % → -10.6 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3632, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=635, vyšlo 21.1 %, model 26.8 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 33.5 %, model 33.0 % → +0.5 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 32.8 %, model 33.0 % → -0.2 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=413, vyšlo 40.0 %, model 41.3 % → -1.4 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1918, vyšlo 24.8 %, model 26.2 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1841, vyšlo 24.0 %, model 20.8 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 28.7 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=488, vyšlo 75.4 %, model 83.7 % → -8.3 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=285, vyšlo 77.9 %, model 83.5 % → -5.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 31.6 %, model 31.2 % → +0.4 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3349, vyšlo 26.0 %, model 30.6 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=635, vyšlo 21.4 %, model 27.0 % → -5.6 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 36.3 %, model 36.5 % → -0.2 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 37.5 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 28.3 %, model 29.8 % → -1.4 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=413, vyšlo 10.7 %, model 14.4 % → -3.7 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2469, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2592, vyšlo 7.3 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3632, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=635, vyšlo 6.8 %, model 10.5 % → -3.7 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 11.3 %, model 13.6 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 10.2 %, model 12.3 % → -2.1 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 7.5 %, model 11.1 % → -3.6 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=413, vyšlo 20.1 %, model 22.6 % → -2.5 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1918, vyšlo 10.6 %, model 14.1 % → -3.5 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1841, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 10.0 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 17.3 %, model 17.8 % → -0.6 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3349, vyšlo 12.5 %, model 17.5 % → -4.9 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=635, vyšlo 12.0 %, model 15.0 % → -3.1 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 20.2 %, model 21.4 % → -1.3 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 18.8 %, model 19.6 % → -0.8 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 14.4 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=413, vyšlo 15.0 %, model 17.0 % → -2.0 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1954, vyšlo 15.0 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2367, vyšlo 14.0 %, model 17.1 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6297, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7213, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2952, vyšlo 12.8 %, model 14.5 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=3632, vyšlo 8.9 %, model 14.0 % → -5.1 b.
- Gól | tým je outsider (poměr střel < 0,7): n=635, vyšlo 8.2 %, model 13.0 % → -4.8 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 13.9 %, model 16.5 % → -2.6 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1183, vyšlo 14.2 %, model 15.5 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
