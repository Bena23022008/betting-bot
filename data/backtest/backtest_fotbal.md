# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0879, n=11058, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0880, n=11058, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0880, n=11058, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0881, n=11058, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0895, n=11058, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0904, n=11058, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0907, n=11058, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0978, n=11058, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5752, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2505, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1367, předpověď 24.8 %, vyšlo 18.7 %
  30–40 %: n=748, předpověď 34.6 %, vyšlo 25.8 %
  40–50 %: n=364, předpověď 44.5 %, vyšlo 30.8 %
  50–60 %: n=192, předpověď 54.4 %, vyšlo 44.3 %
  60–70 %: n=130, předpověď 63.8 %, vyšlo 46.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6786, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1981, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1131, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=588, předpověď 34.8 %, vyšlo 29.6 %
  40–50 %: n=318, předpověď 44.8 %, vyšlo 34.3 %
  50–60 %: n=159, předpověď 54.4 %, vyšlo 39.0 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6786, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1981, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1131, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=588, předpověď 34.8 %, vyšlo 29.6 %
  40–50 %: n=318, předpověď 44.8 %, vyšlo 34.3 %
  50–60 %: n=159, předpověď 54.4 %, vyšlo 39.0 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1625, n=11058, četnost 27 %; 618 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1625, n=11058, četnost 27 %; 637 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1626, n=11058, četnost 27 %; 618 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1635, n=11058, četnost 27 %; 607 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1638, n=11058, četnost 27 %; 623 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1653, n=11058, četnost 27 %; 728 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1658, n=11058, četnost 27 %; 420 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1754, n=11058, četnost 27 %; 1034 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2749, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2024, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1766, předpověď 25.0 %, vyšlo 22.2 %
  30–40 %: n=1247, předpověď 34.9 %, vyšlo 31.0 %
  40–50 %: n=1038, předpověď 44.9 %, vyšlo 41.1 %
  50–60 %: n=921, předpověď 54.9 %, vyšlo 50.5 %
  60–70 %: n=690, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=437, předpověď 74.6 %, vyšlo 65.2 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3449, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1911, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1503, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1149, předpověď 34.8 %, vyšlo 33.2 %
  40–50 %: n=954, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=810, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=664, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=421, předpověď 74.6 %, vyšlo 65.8 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3449, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1911, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1503, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1149, předpověď 34.8 %, vyšlo 33.2 %
  40–50 %: n=954, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=810, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=664, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=421, předpověď 74.6 %, vyšlo 65.8 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0659, n=11058, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0659, n=11058, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0659, n=11058, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0660, n=11058, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0678, n=11058, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0687, n=11058, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0689, n=11058, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0766, n=11058, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7258, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1843, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=972, předpověď 24.8 %, vyšlo 21.2 %
  30–40 %: n=542, předpověď 34.6 %, vyšlo 24.5 %
  40–50 %: n=287, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=95, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8128, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1346, předpověď 14.4 %, vyšlo 15.9 %
  20–30 %: n=794, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=405, předpověď 34.7 %, vyšlo 25.9 %
  40–50 %: n=224, předpověď 44.6 %, vyšlo 35.7 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8128, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1346, předpověď 14.4 %, vyšlo 15.9 %
  20–30 %: n=794, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=405, předpověď 34.7 %, vyšlo 25.9 %
  40–50 %: n=224, předpověď 44.6 %, vyšlo 35.7 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1010, n=11058, četnost 15 %; 231 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1011, n=11058, četnost 15 %; 226 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1012, n=11058, četnost 15 %; 232 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1020, n=11058, četnost 15 %; 190 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=11058, četnost 15 %; 196 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1055, n=11058, četnost 15 %; 131 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1056, n=11058, četnost 15 %; 239 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1146, n=11058, četnost 15 %; 403 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5688, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1981, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1069, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=790, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=640, předpověď 44.7 %, vyšlo 38.0 %
  50–60 %: n=428, předpověď 54.5 %, vyšlo 45.6 %
  60–70 %: n=266, předpověď 64.3 %, vyšlo 55.3 %
  70–80 %: n=122, předpověď 74.4 %, vyšlo 58.2 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6706, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1399, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=868, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=720, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=512, předpověď 44.6 %, vyšlo 42.6 %
  50–60 %: n=385, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=237, předpověď 64.3 %, vyšlo 56.1 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6706, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1399, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=868, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=720, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=512, předpověď 44.6 %, vyšlo 42.6 %
  50–60 %: n=385, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=237, předpověď 64.3 %, vyšlo 56.1 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1754, n=11058, četnost 54 %; 3993 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1755, n=11058, četnost 54 %; 3994 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1755, n=11058, četnost 54 %; 3980 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1763, n=11058, četnost 54 %; 4036 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1774, n=11058, četnost 54 %; 3797 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1798, n=11058, četnost 54 %; 3820 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1838, n=11058, četnost 54 %; 2833 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1903, n=11058, četnost 54 %; 4223 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1413, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=410, předpověď 15.3 %, vyšlo 27.8 %
  20–30 %: n=689, předpověď 25.7 %, vyšlo 36.6 %
  30–40 %: n=1006, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1182, předpověď 45.2 %, vyšlo 47.5 %
  50–60 %: n=1315, předpověď 55.0 %, vyšlo 53.5 %
  60–70 %: n=1246, předpověď 65.0 %, vyšlo 63.2 %
  70–80 %: n=1281, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1376, předpověď 84.8 %, vyšlo 83.1 %
  90–100 %: n=1140, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1519, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=714, předpověď 25.3 %, vyšlo 34.7 %
  30–40 %: n=957, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1140, předpověď 45.1 %, vyšlo 46.8 %
  50–60 %: n=1127, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1160, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1204, předpověď 75.0 %, vyšlo 71.6 %
  80–90 %: n=1448, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1341, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1519, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=714, předpověď 25.3 %, vyšlo 34.7 %
  30–40 %: n=957, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1140, předpověď 45.1 %, vyšlo 46.8 %
  50–60 %: n=1127, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1160, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1204, předpověď 75.0 %, vyšlo 71.6 %
  80–90 %: n=1448, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1341, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1542, n=11058, četnost 29 %; 1119 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1544, n=11058, četnost 29 %; 1170 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1544, n=11058, četnost 29 %; 1137 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1550, n=11058, četnost 29 %; 1172 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1566, n=11058, četnost 29 %; 1077 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=11058, četnost 29 %; 1144 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1599, n=11058, četnost 29 %; 735 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1691, n=11058, četnost 29 %; 1426 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3108, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1926, předpověď 15.0 %, vyšlo 15.8 %
  20–30 %: n=1321, předpověď 24.9 %, vyšlo 23.6 %
  30–40 %: n=1103, předpověď 35.0 %, vyšlo 33.6 %
  40–50 %: n=889, předpověď 44.9 %, vyšlo 41.3 %
  50–60 %: n=807, předpověď 55.0 %, vyšlo 51.9 %
  60–70 %: n=827, předpověď 64.9 %, vyšlo 61.8 %
  70–80 %: n=622, předpověď 74.6 %, vyšlo 69.5 %
  80–90 %: n=329, předpověď 84.3 %, vyšlo 75.1 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3779, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1674, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1238, předpověď 24.8 %, vyšlo 26.2 %
  30–40 %: n=953, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=806, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=746, předpověď 54.9 %, vyšlo 51.2 %
  60–70 %: n=743, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=565, předpověď 74.9 %, vyšlo 70.1 %
  80–90 %: n=400, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=154, předpověď 93.2 %, vyšlo 87.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3779, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1674, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1238, předpověď 24.8 %, vyšlo 26.2 %
  30–40 %: n=953, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=806, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=746, předpověď 54.9 %, vyšlo 51.2 %
  60–70 %: n=743, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=565, předpověď 74.9 %, vyšlo 70.1 %
  80–90 %: n=400, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=154, předpověď 93.2 %, vyšlo 87.0 %

## 1+ faul
- Poisson sezóna: Brier 0.2089, n=11058, četnost 53 %; 2894 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=11058, četnost 53 %; 3082 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=11058, četnost 53 %; 1784 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1365, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=230, předpověď 15.5 %, vyšlo 33.5 %
  20–30 %: n=383, předpověď 25.2 %, vyšlo 40.2 %
  30–40 %: n=907, předpověď 36.0 %, vyšlo 48.1 %
  40–50 %: n=1136, předpověď 45.9 %, vyšlo 54.1 %
  50–60 %: n=2078, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2065, předpověď 65.2 %, vyšlo 62.1 %
  70–80 %: n=1882, předpověď 74.6 %, vyšlo 69.0 %
  80–90 %: n=915, předpověď 83.9 %, vyšlo 77.3 %
  90–100 %: n=97, předpověď 92.4 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1675, n=11058, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1697, n=11058, četnost 23 %; 124 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1705, n=11058, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2899, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2291, předpověď 15.3 %, vyšlo 21.9 %
  20–30 %: n=2146, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1886, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1037, předpověď 44.7 %, vyšlo 36.6 %
  50–60 %: n=562, předpověď 54.9 %, vyšlo 43.8 %
  60–70 %: n=173, předpověď 64.5 %, vyšlo 45.7 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1301, n=11058, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1311, n=11058, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1312, n=11058, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4898, předpověď 3.9 %, vyšlo 11.6 %
  10–20 %: n=3625, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1738, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=733, předpověď 33.8 %, vyšlo 19.8 %
  40–50 %: n=58, předpověď 44.6 %, vyšlo 20.7 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3158, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1801, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1646, vyšlo 71.3 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2023, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3153, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3091, vyšlo 85.1 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=432, vyšlo 60.0 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=437, vyšlo 65.9 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=263, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=389, vyšlo 69.7 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=381, vyšlo 69.8 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=272, vyšlo 61.4 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=195, vyšlo 66.7 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=211, vyšlo 48.3 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=424, vyšlo 75.2 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=740, vyšlo 73.9 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=717, vyšlo 73.9 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=283, vyšlo 55.5 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=259, vyšlo 68.7 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=107, vyšlo 52.3 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=55, vyšlo 58.2 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=417, vyšlo 72.4 %, model 68.9 % → +3.5 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1941, vyšlo 53.6 %, model 51.9 % → +1.7 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1858, vyšlo 50.9 %, model 45.0 % → +5.9 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 44.2 %, model 44.4 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 53.7 %, model 53.2 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1805, vyšlo 84.6 %, model 86.8 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1197, vyšlo 85.7 %, model 87.2 % → -1.5 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2946, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3365, vyšlo 51.1 %, model 53.2 % → -2.0 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=654, vyšlo 46.6 %, model 50.1 % → -3.5 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 60.6 %, model 58.1 % → +2.5 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 65.1 %, model 61.5 % → +3.6 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 53.9 %, model 53.0 % → +0.9 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.6 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=417, vyšlo 36.5 %, model 38.8 % → -2.3 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2500, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2618, vyšlo 26.7 %, model 25.9 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 27.0 %, model 28.6 % → -1.6 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=253, vyšlo 70.8 %, model 80.8 % → -10.0 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3694, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.1 %, model 26.9 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 33.7 %, model 33.0 % → +0.7 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 32.9 %, model 33.0 % → -0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=417, vyšlo 39.8 %, model 41.4 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1941, vyšlo 24.9 %, model 26.2 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1858, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 28.7 %, model 30.1 % → -1.5 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=495, vyšlo 75.4 %, model 83.7 % → -8.3 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=290, vyšlo 77.6 %, model 83.5 % → -5.9 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2946, vyšlo 31.7 %, model 31.2 % → +0.6 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3365, vyšlo 26.0 %, model 30.6 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.3 %, model 27.1 % → -5.9 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 36.4 %, model 36.4 % → +0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 37.5 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=417, vyšlo 10.8 %, model 14.4 % → -3.6 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2500, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2618, vyšlo 7.3 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 5.1 %, model 9.2 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3694, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 6.7 %, model 10.5 % → -3.8 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 11.5 %, model 13.6 % → -2.1 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 10.3 %, model 12.3 % → -2.0 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 7.5 %, model 11.1 % → -3.6 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=417, vyšlo 20.1 %, model 22.7 % → -2.5 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1941, vyšlo 10.5 %, model 14.1 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1858, vyšlo 9.6 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 10.0 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 14.7 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2946, vyšlo 17.3 %, model 17.8 % → -0.5 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3365, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 11.9 %, model 15.1 % → -3.2 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 20.2 %, model 21.4 % → -1.2 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 18.8 %, model 19.6 % → -0.7 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 14.3 %, model 17.0 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=417, vyšlo 14.9 %, model 17.0 % → -2.1 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1975, vyšlo 15.0 %, model 22.6 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2396, vyšlo 14.1 %, model 17.1 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6360, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7318, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2952, vyšlo 12.8 %, model 14.5 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=3694, vyšlo 9.0 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=654, vyšlo 8.3 %, model 12.9 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 14.1 %, model 16.5 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1195, vyšlo 14.1 %, model 15.5 % → -1.4 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4985, vyšlo 10.7 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
