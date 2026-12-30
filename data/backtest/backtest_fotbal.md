# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0873, n=11600, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0875, n=11600, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0875, n=11600, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0876, n=11600, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0890, n=11600, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0899, n=11600, četnost 11 %; 32 tipů ≥70 %: vyšlo 59 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0902, n=11600, četnost 11 %; 73 tipů ≥70 %: vyšlo 52 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0974, n=11600, četnost 11 %; 124 tipů ≥70 %: vyšlo 43 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6073, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2607, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=1430, předpověď 24.8 %, vyšlo 18.2 %
  30–40 %: n=774, předpověď 34.6 %, vyšlo 25.6 %
  40–50 %: n=386, předpověď 44.5 %, vyšlo 30.6 %
  50–60 %: n=196, předpověď 54.4 %, vyšlo 43.4 %
  60–70 %: n=134, předpověď 63.9 %, vyšlo 47.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7157, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2050, předpověď 14.4 %, vyšlo 12.8 %
  20–30 %: n=1181, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=615, předpověď 34.8 %, vyšlo 28.8 %
  40–50 %: n=331, předpověď 44.7 %, vyšlo 34.7 %
  50–60 %: n=165, předpověď 54.3 %, vyšlo 37.6 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7157, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=2050, předpověď 14.4 %, vyšlo 12.8 %
  20–30 %: n=1181, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=615, předpověď 34.8 %, vyšlo 28.8 %
  40–50 %: n=331, předpověď 44.7 %, vyšlo 34.7 %
  50–60 %: n=165, předpověď 54.3 %, vyšlo 37.6 %
  60–70 %: n=78, předpověď 64.0 %, vyšlo 52.6 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1619, n=11600, četnost 27 %; 645 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1620, n=11600, četnost 27 %; 661 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1620, n=11600, četnost 27 %; 646 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1630, n=11600, četnost 27 %; 620 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- dnešní model: Brier 0.1634, n=11600, četnost 27 %; 643 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1648, n=11600, četnost 27 %; 756 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1653, n=11600, četnost 27 %; 438 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1752, n=11600, četnost 27 %; 1075 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2894, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2147, předpověď 15.1 %, vyšlo 16.2 %
  20–30 %: n=1847, předpověď 25.0 %, vyšlo 22.2 %
  30–40 %: n=1293, předpověď 34.8 %, vyšlo 30.6 %
  40–50 %: n=1084, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=966, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=726, předpověď 64.9 %, vyšlo 59.6 %
  70–80 %: n=451, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=192, předpověď 83.7 %, vyšlo 74.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3625, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=2020, předpověď 14.9 %, vyšlo 17.5 %
  20–30 %: n=1583, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1201, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=977, předpověď 45.0 %, vyšlo 42.8 %
  50–60 %: n=856, předpověď 54.8 %, vyšlo 53.4 %
  60–70 %: n=693, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=438, předpověď 74.5 %, vyšlo 66.2 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3625, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=2020, předpověď 14.9 %, vyšlo 17.5 %
  20–30 %: n=1583, předpověď 24.7 %, vyšlo 24.4 %
  30–40 %: n=1201, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=977, předpověď 45.0 %, vyšlo 42.8 %
  50–60 %: n=856, předpověď 54.8 %, vyšlo 53.4 %
  60–70 %: n=693, předpověď 64.5 %, vyšlo 58.4 %
  70–80 %: n=438, předpověď 74.5 %, vyšlo 66.2 %
  80–90 %: n=171, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0649, n=11600, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0650, n=11600, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0650, n=11600, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0651, n=11600, četnost 8 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní model: Brier 0.0669, n=11600, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0678, n=11600, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0680, n=11600, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0758, n=11600, četnost 8 %; 72 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7628, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1935, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=1016, předpověď 24.8 %, vyšlo 20.7 %
  30–40 %: n=560, předpověď 34.6 %, vyšlo 25.0 %
  40–50 %: n=302, předpověď 44.2 %, vyšlo 33.1 %
  50–60 %: n=96, předpověď 54.6 %, vyšlo 39.6 %
  60–70 %: n=40, předpověď 64.2 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8544, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1399, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=835, předpověď 24.6 %, vyšlo 21.8 %
  30–40 %: n=422, předpověď 34.7 %, vyšlo 27.3 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8544, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1399, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=835, předpověď 24.6 %, vyšlo 21.8 %
  30–40 %: n=422, předpověď 34.7 %, vyšlo 27.3 %
  40–50 %: n=231, předpověď 44.5 %, vyšlo 34.2 %
  50–60 %: n=105, předpověď 53.6 %, vyšlo 44.8 %
  60–70 %: n=40, předpověď 64.5 %, vyšlo 40.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1000, n=11600, četnost 15 %; 237 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1001, n=11600, četnost 15 %; 230 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1002, n=11600, četnost 15 %; 237 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1010, n=11600, četnost 15 %; 195 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1029, n=11600, četnost 15 %; 199 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1046, n=11600, četnost 15 %; 247 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.1047, n=11600, četnost 15 %; 134 tipů ≥70 %: vyšlo 69 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1142, n=11600, četnost 15 %; 409 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5983, předpověď 4.8 %, vyšlo 3.7 %
  10–20 %: n=2071, předpověď 14.5 %, vyšlo 11.4 %
  20–30 %: n=1125, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=821, předpověď 34.9 %, vyšlo 33.7 %
  40–50 %: n=677, předpověď 44.7 %, vyšlo 38.0 %
  50–60 %: n=454, předpověď 54.5 %, vyšlo 45.2 %
  60–70 %: n=270, předpověď 64.4 %, vyšlo 55.9 %
  70–80 %: n=125, předpověď 74.4 %, vyšlo 57.6 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7062, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1444, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=922, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=750, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=534, předpověď 44.6 %, vyšlo 41.9 %
  50–60 %: n=407, předpověď 54.7 %, vyšlo 48.9 %
  60–70 %: n=244, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.5 %, vyšlo 62.8 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7062, předpověď 2.8 %, vyšlo 4.1 %
  10–20 %: n=1444, předpověď 14.6 %, vyšlo 16.3 %
  20–30 %: n=922, předpověď 24.8 %, vyšlo 26.0 %
  30–40 %: n=750, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=534, předpověď 44.6 %, vyšlo 41.9 %
  50–60 %: n=407, předpověď 54.7 %, vyšlo 48.9 %
  60–70 %: n=244, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=156, předpověď 74.5 %, vyšlo 62.8 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 82.6 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1755, n=11600, četnost 54 %; 4162 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1755, n=11600, četnost 54 %; 4166 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1756, n=11600, četnost 54 %; 4158 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1763, n=11600, četnost 54 %; 4228 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1773, n=11600, četnost 54 %; 3971 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1796, n=11600, četnost 54 %; 4008 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1836, n=11600, četnost 54 %; 2996 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1902, n=11600, četnost 54 %; 4437 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1476, předpověď 4.0 %, vyšlo 1.9 %
  10–20 %: n=430, předpověď 15.3 %, vyšlo 27.0 %
  20–30 %: n=730, předpověď 25.7 %, vyšlo 36.7 %
  30–40 %: n=1061, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1248, předpověď 45.2 %, vyšlo 47.2 %
  50–60 %: n=1372, předpověď 55.0 %, vyšlo 53.9 %
  60–70 %: n=1312, předpověď 65.1 %, vyšlo 62.8 %
  70–80 %: n=1327, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1448, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1196, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1586, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=477, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=762, předpověď 25.3 %, vyšlo 35.7 %
  30–40 %: n=1008, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1195, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1184, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1226, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1243, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1525, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1394, předpověď 94.3 %, vyšlo 93.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1586, předpověď 1.7 %, vyšlo 3.2 %
  10–20 %: n=477, předpověď 15.3 %, vyšlo 32.1 %
  20–30 %: n=762, předpověď 25.3 %, vyšlo 35.7 %
  30–40 %: n=1008, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1195, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1184, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1226, předpověď 65.0 %, vyšlo 60.5 %
  70–80 %: n=1243, předpověď 75.0 %, vyšlo 71.9 %
  80–90 %: n=1525, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1394, předpověď 94.3 %, vyšlo 93.4 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1540, n=11600, četnost 29 %; 1176 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1542, n=11600, četnost 29 %; 1189 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1542, n=11600, četnost 29 %; 1218 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1546, n=11600, četnost 29 %; 1224 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1562, n=11600, četnost 29 %; 1119 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1583, n=11600, četnost 29 %; 1192 tipů ≥70 %: vyšlo 70 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1596, n=11600, četnost 29 %; 767 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1690, n=11600, četnost 29 %; 1486 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3273, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=2014, předpověď 14.9 %, vyšlo 15.7 %
  20–30 %: n=1401, předpověď 24.8 %, vyšlo 23.3 %
  30–40 %: n=1146, předpověď 35.0 %, vyšlo 33.2 %
  40–50 %: n=932, předpověď 44.9 %, vyšlo 41.7 %
  50–60 %: n=846, předpověď 55.0 %, vyšlo 52.6 %
  60–70 %: n=869, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=647, předpověď 74.6 %, vyšlo 69.9 %
  80–90 %: n=340, předpověď 84.2 %, vyšlo 75.0 %
  90–100 %: n=132, předpověď 92.6 %, vyšlo 84.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3980, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1754, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1302, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=991, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=788, předpověď 55.0 %, vyšlo 51.3 %
  60–70 %: n=765, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=607, předpověď 74.9 %, vyšlo 69.4 %
  80–90 %: n=412, předpověď 84.4 %, vyšlo 77.9 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3980, předpověď 3.4 %, vyšlo 6.8 %
  10–20 %: n=1754, předpověď 14.6 %, vyšlo 17.6 %
  20–30 %: n=1302, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=991, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 44.9 %
  50–60 %: n=788, předpověď 55.0 %, vyšlo 51.3 %
  60–70 %: n=765, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=607, předpověď 74.9 %, vyšlo 69.4 %
  80–90 %: n=412, předpověď 84.4 %, vyšlo 77.9 %
  90–100 %: n=157, předpověď 93.2 %, vyšlo 87.3 %

## 1+ faul
- Poisson sezóna: Brier 0.2095, n=11600, četnost 53 %; 3065 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2132, n=11600, četnost 53 %; 3258 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2174, n=11600, četnost 53 %; 1915 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1425, předpověď 1.7 %, vyšlo 2.9 %
  10–20 %: n=242, předpověď 15.4 %, vyšlo 33.5 %
  20–30 %: n=396, předpověď 25.2 %, vyšlo 41.2 %
  30–40 %: n=944, předpověď 35.9 %, vyšlo 47.9 %
  40–50 %: n=1183, předpověď 45.8 %, vyšlo 54.1 %
  50–60 %: n=2152, předpověď 55.6 %, vyšlo 57.6 %
  60–70 %: n=2193, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1994, předpověď 74.7 %, vyšlo 69.0 %
  80–90 %: n=976, předpověď 83.9 %, vyšlo 76.9 %
  90–100 %: n=95, předpověď 92.4 %, vyšlo 78.9 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1680, n=11600, četnost 23 %; 64 tipů ≥70 %: vyšlo 53 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1704, n=11600, četnost 23 %; 123 tipů ≥70 %: vyšlo 46 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1712, n=11600, četnost 23 %; 44 tipů ≥70 %: vyšlo 43 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=3021, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2374, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2272, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1976, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1115, předpověď 44.7 %, vyšlo 36.4 %
  50–60 %: n=596, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=182, předpověď 64.4 %, vyšlo 46.2 %
  70–80 %: n=50, předpověď 73.2 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1298, n=11600, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1309, n=11600, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1312, n=11600, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=5117, předpověď 3.9 %, vyšlo 11.5 %
  10–20 %: n=3807, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1817, předpověď 24.3 %, vyšlo 19.2 %
  30–40 %: n=789, předpověď 33.8 %, vyšlo 20.8 %
  40–50 %: n=64, předpověď 44.3 %, vyšlo 20.3 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3340, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1918, vyšlo 73.9 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1748, vyšlo 71.5 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2119, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3303, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3239, vyšlo 84.9 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=463, vyšlo 59.4 % (model čekal 66.4 %)
- 1+ střela | safe filtr a model 70–75 %: n=457, vyšlo 67.2 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=272, vyšlo 69.1 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=404, vyšlo 69.3 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=396, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=286, vyšlo 60.5 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=198, vyšlo 67.2 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=220, vyšlo 47.7 % (model čekal 65.7 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=439, vyšlo 75.2 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=770, vyšlo 73.5 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=744, vyšlo 73.4 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=300, vyšlo 55.0 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=268, vyšlo 70.1 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=82, vyšlo 68.3 % (model čekal 78.3 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=129, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=127, vyšlo 70.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=108, vyšlo 53.7 % (model čekal 65.9 %)
- 3+ střely | safe filtr a model 70–75 %: n=56, vyšlo 57.1 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=74, vyšlo 47.3 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=445, vyšlo 73.0 %, model 69.1 % → +3.9 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=2050, vyšlo 52.9 %, model 51.6 % → +1.3 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1953, vyšlo 50.6 %, model 45.0 % → +5.6 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 44.0 %, model 44.3 % → -0.3 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 53.7 %, model 53.2 % → +0.5 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1889, vyšlo 84.6 %, model 86.9 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1295, vyšlo 85.4 %, model 87.2 % → -1.8 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3082, vyšlo 57.6 %, model 54.1 % → +3.5 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3577, vyšlo 51.0 %, model 53.1 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=703, vyšlo 46.2 %, model 49.9 % → -3.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 60.7 %, model 58.2 % → +2.4 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 65.0 %, model 61.4 % → +3.6 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 53.7 %, model 52.9 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 54.6 %, model 53.7 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=445, vyšlo 36.2 %, model 39.0 % → -2.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2643, vyšlo 28.0 %, model 32.2 % → -4.2 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2756, vyšlo 26.7 %, model 25.7 % → +1.0 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 20.2 %, model 23.0 % → -2.8 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 26.8 %, model 28.5 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=263, vyšlo 70.7 %, model 80.8 % → -10.1 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=3149, vyšlo 31.0 %, model 29.5 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3937, vyšlo 24.1 %, model 28.4 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=703, vyšlo 20.9 %, model 26.6 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 33.0 %, model 32.9 % → +0.1 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 32.9 %, model 32.9 % → -0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 26.7 %, model 28.4 % → -1.7 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 26.8 %, model 29.7 % → -2.8 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=445, vyšlo 41.1 %, model 41.8 % → -0.7 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=2050, vyšlo 24.4 %, model 26.0 % → -1.6 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1953, vyšlo 23.5 %, model 20.7 % → +2.8 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 21.0 %, model 23.7 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 28.7 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=515, vyšlo 74.8 %, model 83.7 % → -8.9 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=313, vyšlo 76.0 %, model 83.4 % → -7.3 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3082, vyšlo 31.4 %, model 31.1 % → +0.3 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3577, vyšlo 26.1 %, model 30.5 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=703, vyšlo 20.9 %, model 26.9 % → -6.0 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 36.3 %, model 36.3 % → +0.0 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 37.5 %, model 35.0 % → +2.5 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 28.2 %, model 29.7 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 29.0 %, model 32.1 % → -3.1 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=445, vyšlo 11.5 %, model 14.4 % → -3.0 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2643, vyšlo 6.8 %, model 11.4 % → -4.6 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2756, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 5.0 %, model 9.1 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 7.7 %, model 11.0 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=3149, vyšlo 9.7 %, model 11.7 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3937, vyšlo 6.8 %, model 11.1 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=703, vyšlo 6.4 %, model 10.4 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 11.3 %, model 13.6 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 10.4 %, model 12.2 % → -1.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 7.3 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 8.1 %, model 12.2 % → -4.1 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=445, vyšlo 20.9 %, model 22.7 % → -1.8 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=2050, vyšlo 10.3 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1953, vyšlo 9.5 %, model 10.8 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 9.9 %, model 13.4 % → -3.5 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 14.5 %, model 17.0 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3082, vyšlo 16.9 %, model 17.8 % → -0.9 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3577, vyšlo 12.4 %, model 17.4 % → -4.9 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=703, vyšlo 11.5 %, model 15.0 % → -3.5 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 20.0 %, model 21.3 % → -1.4 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 18.8 %, model 19.4 % → -0.6 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 14.1 %, model 16.9 % → -2.7 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 14.5 %, model 18.8 % → -4.3 b.
- Gól | bývá střídán (⌀ < 70 min): n=445, vyšlo 15.1 %, model 17.3 % → -2.2 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=2084, vyšlo 14.6 %, model 22.5 % → -7.8 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2519, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6667, vyšlo 7.3 %, model 11.4 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7800, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=3149, vyšlo 12.6 %, model 14.4 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=3937, vyšlo 8.8 %, model 13.8 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=703, vyšlo 7.8 %, model 12.8 % → -5.0 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1137, vyšlo 13.9 %, model 16.4 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1245, vyšlo 14.1 %, model 15.4 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5225, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1453, vyšlo 11.7 %, model 14.8 % → -3.1 b.
