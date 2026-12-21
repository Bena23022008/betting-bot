# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0878, n=10993, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0879, n=10993, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0880, n=10993, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0880, n=10993, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0894, n=10993, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0903, n=10993, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0906, n=10993, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0978, n=10993, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5719, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2493, předpověď 14.6 %, vyšlo 10.7 %
  20–30 %: n=1356, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=743, předpověď 34.6 %, vyšlo 25.4 %
  40–50 %: n=362, předpověď 44.5 %, vyšlo 30.7 %
  50–60 %: n=190, předpověď 54.4 %, vyšlo 44.2 %
  60–70 %: n=130, předpověď 63.8 %, vyšlo 46.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6747, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1967, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1127, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=583, předpověď 34.8 %, vyšlo 29.3 %
  40–50 %: n=317, předpověď 44.8 %, vyšlo 34.1 %
  50–60 %: n=157, předpověď 54.4 %, vyšlo 38.9 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6747, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1967, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1127, předpověď 24.5 %, vyšlo 19.9 %
  30–40 %: n=583, předpověď 34.8 %, vyšlo 29.3 %
  40–50 %: n=317, předpověď 44.8 %, vyšlo 34.1 %
  50–60 %: n=157, předpověď 54.4 %, vyšlo 38.9 %
  60–70 %: n=71, předpověď 64.1 %, vyšlo 53.5 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1626, n=10993, četnost 27 %; 615 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1627, n=10993, četnost 27 %; 634 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1627, n=10993, četnost 27 %; 615 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1637, n=10993, četnost 27 %; 602 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1641, n=10993, četnost 27 %; 619 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1655, n=10993, četnost 27 %; 721 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=10993, četnost 27 %; 416 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1757, n=10993, četnost 27 %; 1025 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2739, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=2012, předpověď 15.0 %, vyšlo 16.4 %
  20–30 %: n=1753, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1238, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1033, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=917, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=682, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=433, předpověď 74.6 %, vyšlo 64.9 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3433, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1900, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1492, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1143, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=947, předpověď 44.9 %, vyšlo 43.1 %
  50–60 %: n=806, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=657, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=418, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3433, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1900, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1492, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1143, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=947, předpověď 44.9 %, vyšlo 43.1 %
  50–60 %: n=806, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=657, předpověď 64.5 %, vyšlo 59.2 %
  70–80 %: n=418, předpověď 74.6 %, vyšlo 65.6 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0657, n=10993, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0657, n=10993, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0657, n=10993, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0658, n=10993, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0675, n=10993, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=10993, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0686, n=10993, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0763, n=10993, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7220, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1831, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=965, předpověď 24.8 %, vyšlo 20.9 %
  30–40 %: n=537, předpověď 34.6 %, vyšlo 24.4 %
  40–50 %: n=284, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=95, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8082, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1334, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=791, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=402, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=223, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8082, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1334, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=791, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=402, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=223, předpověď 44.6 %, vyšlo 35.4 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1009, n=10993, četnost 15 %; 230 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1010, n=10993, četnost 15 %; 225 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1011, n=10993, četnost 15 %; 231 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1019, n=10993, četnost 15 %; 189 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1036, n=10993, četnost 15 %; 196 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1054, n=10993, četnost 15 %; 130 tipů ≥70 %: vyšlo 71 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1055, n=10993, četnost 15 %; 238 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1145, n=10993, četnost 15 %; 399 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5660, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1966, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1064, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=786, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=634, předpověď 44.7 %, vyšlo 38.0 %
  50–60 %: n=425, předpověď 54.5 %, vyšlo 45.4 %
  60–70 %: n=262, předpověď 64.4 %, vyšlo 55.7 %
  70–80 %: n=122, předpověď 74.4 %, vyšlo 57.4 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6669, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1389, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=865, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=717, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=504, předpověď 44.6 %, vyšlo 42.7 %
  50–60 %: n=384, předpověď 54.7 %, vyšlo 48.2 %
  60–70 %: n=235, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=150, předpověď 74.4 %, vyšlo 62.7 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6669, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1389, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=865, předpověď 24.8 %, vyšlo 25.5 %
  30–40 %: n=717, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=504, předpověď 44.6 %, vyšlo 42.7 %
  50–60 %: n=384, předpověď 54.7 %, vyšlo 48.2 %
  60–70 %: n=235, předpověď 64.3 %, vyšlo 55.7 %
  70–80 %: n=150, předpověď 74.4 %, vyšlo 62.7 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=10993, četnost 54 %; 3968 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1757, n=10993, četnost 54 %; 3969 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=10993, četnost 54 %; 3956 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=10993, četnost 54 %; 4008 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=10993, četnost 54 %; 3770 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1800, n=10993, četnost 54 %; 3793 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1840, n=10993, četnost 54 %; 2811 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1907, n=10993, četnost 54 %; 4190 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1406, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=409, předpověď 15.3 %, vyšlo 27.9 %
  20–30 %: n=688, předpověď 25.7 %, vyšlo 36.6 %
  30–40 %: n=1001, předpověď 35.3 %, vyšlo 41.3 %
  40–50 %: n=1174, předpověď 45.2 %, vyšlo 47.7 %
  50–60 %: n=1307, předpověď 55.0 %, vyšlo 53.4 %
  60–70 %: n=1238, předpověď 65.0 %, vyšlo 63.1 %
  70–80 %: n=1275, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1364, předpověď 84.8 %, vyšlo 83.0 %
  90–100 %: n=1131, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1512, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=710, předpověď 25.3 %, vyšlo 34.9 %
  30–40 %: n=952, předpověď 35.2 %, vyšlo 41.7 %
  40–50 %: n=1134, předpověď 45.1 %, vyšlo 47.0 %
  50–60 %: n=1115, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1154, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1195, předpověď 74.9 %, vyšlo 71.7 %
  80–90 %: n=1442, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1331, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1512, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=448, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=710, předpověď 25.3 %, vyšlo 34.9 %
  30–40 %: n=952, předpověď 35.2 %, vyšlo 41.7 %
  40–50 %: n=1134, předpověď 45.1 %, vyšlo 47.0 %
  50–60 %: n=1115, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1154, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1195, předpověď 74.9 %, vyšlo 71.7 %
  80–90 %: n=1442, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1331, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1543, n=10993, četnost 29 %; 1114 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=10993, četnost 29 %; 1130 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1545, n=10993, četnost 29 %; 1164 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1550, n=10993, četnost 29 %; 1164 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1565, n=10993, četnost 29 %; 1069 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=10993, četnost 29 %; 1136 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1598, n=10993, četnost 29 %; 729 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1691, n=10993, četnost 29 %; 1417 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3097, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1913, předpověď 15.0 %, vyšlo 15.9 %
  20–30 %: n=1311, předpověď 24.9 %, vyšlo 23.6 %
  30–40 %: n=1094, předpověď 35.0 %, vyšlo 33.4 %
  40–50 %: n=885, předpověď 44.9 %, vyšlo 41.2 %
  50–60 %: n=801, předpověď 55.0 %, vyšlo 51.9 %
  60–70 %: n=823, předpověď 64.9 %, vyšlo 61.8 %
  70–80 %: n=616, předpověď 74.6 %, vyšlo 69.5 %
  80–90 %: n=327, předpověď 84.3 %, vyšlo 74.9 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3760, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1662, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1232, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=947, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=801, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=743, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=734, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=563, předpověď 74.9 %, vyšlo 69.8 %
  80–90 %: n=397, předpověď 84.3 %, vyšlo 77.8 %
  90–100 %: n=154, předpověď 93.2 %, vyšlo 87.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3760, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1662, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1232, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=947, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=801, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=743, předpověď 55.0 %, vyšlo 51.1 %
  60–70 %: n=734, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=563, předpověď 74.9 %, vyšlo 69.8 %
  80–90 %: n=397, předpověď 84.3 %, vyšlo 77.8 %
  90–100 %: n=154, předpověď 93.2 %, vyšlo 87.0 %

## 1+ faul
- Poisson sezóna: Brier 0.2087, n=10993, četnost 53 %; 2872 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=10993, četnost 53 %; 3059 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=10993, četnost 53 %; 1767 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1358, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=226, předpověď 15.5 %, vyšlo 33.6 %
  20–30 %: n=380, předpověď 25.2 %, vyšlo 40.3 %
  30–40 %: n=900, předpověď 35.9 %, vyšlo 48.1 %
  40–50 %: n=1132, předpověď 45.9 %, vyšlo 54.0 %
  50–60 %: n=2067, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2058, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1868, předpověď 74.6 %, vyšlo 69.1 %
  80–90 %: n=908, předpověď 83.9 %, vyšlo 77.2 %
  90–100 %: n=96, předpověď 92.5 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1676, n=10993, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1698, n=10993, četnost 23 %; 124 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1706, n=10993, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2877, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2281, předpověď 15.3 %, vyšlo 21.9 %
  20–30 %: n=2135, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1881, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1028, předpověď 44.7 %, vyšlo 36.7 %
  50–60 %: n=555, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=172, předpověď 64.5 %, vyšlo 45.9 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1297, n=10993, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1308, n=10993, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1309, n=10993, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4872, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3603, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1727, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=729, předpověď 33.8 %, vyšlo 19.8 %
  40–50 %: n=56, předpověď 44.6 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3145, vyšlo 64.4 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1785, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1634, vyšlo 71.4 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2007, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3130, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3068, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=426, vyšlo 59.6 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=434, vyšlo 66.1 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=263, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=387, vyšlo 69.5 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=379, vyšlo 69.7 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=269, vyšlo 61.0 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=193, vyšlo 66.3 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=210, vyšlo 48.6 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=420, vyšlo 75.2 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=736, vyšlo 73.9 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=713, vyšlo 73.9 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=282, vyšlo 55.7 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=256, vyšlo 68.8 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=105, vyšlo 53.3 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=54, vyšlo 57.4 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=415, vyšlo 72.5 %, model 68.9 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1926, vyšlo 53.6 %, model 51.8 % → +1.8 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1852, vyšlo 50.8 %, model 45.0 % → +5.9 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 44.1 %, model 44.3 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 53.7 %, model 53.1 % → +0.6 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1789, vyšlo 84.5 %, model 86.8 % → -2.3 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1180, vyšlo 85.6 %, model 87.2 % → -1.6 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2920, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3333, vyšlo 51.1 %, model 53.1 % → -2.0 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=640, vyšlo 46.9 %, model 50.0 % → -3.1 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 60.7 %, model 58.1 % → +2.5 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 65.1 %, model 61.4 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 53.8 %, model 53.0 % → +0.9 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.6 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=415, vyšlo 36.4 %, model 38.7 % → -2.4 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2481, vyšlo 28.5 %, model 32.3 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2600, vyšlo 26.8 %, model 25.9 % → +0.9 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 20.4 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 27.0 %, model 28.6 % → -1.6 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=252, vyšlo 70.6 %, model 80.8 % → -10.2 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3655, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=640, vyšlo 20.9 %, model 26.7 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 33.6 %, model 33.0 % → +0.6 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 32.9 %, model 33.0 % → -0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=415, vyšlo 39.8 %, model 41.4 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1926, vyšlo 24.8 %, model 26.2 % → -1.4 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1852, vyšlo 23.9 %, model 20.8 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 28.7 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=491, vyšlo 75.4 %, model 83.7 % → -8.3 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=287, vyšlo 77.7 %, model 83.5 % → -5.8 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 31.6 %, model 31.2 % → +0.4 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3333, vyšlo 26.0 %, model 30.6 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=640, vyšlo 21.2 %, model 26.9 % → -5.7 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 36.3 %, model 36.5 % → -0.2 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 37.5 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=415, vyšlo 10.6 %, model 14.4 % → -3.8 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2481, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2600, vyšlo 7.3 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3655, vyšlo 6.9 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=640, vyšlo 6.7 %, model 10.5 % → -3.7 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 11.3 %, model 13.6 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 10.2 %, model 12.3 % → -2.1 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 7.5 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=415, vyšlo 20.0 %, model 22.7 % → -2.7 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1926, vyšlo 10.5 %, model 14.1 % → -3.5 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1852, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 14.6 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 17.3 %, model 17.8 % → -0.6 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3333, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=640, vyšlo 11.9 %, model 15.0 % → -3.1 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 20.1 %, model 21.5 % → -1.4 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 18.7 %, model 19.6 % → -0.9 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 14.3 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=415, vyšlo 14.9 %, model 17.0 % → -2.1 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1965, vyšlo 15.0 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2377, vyšlo 14.1 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6325, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7261, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2952, vyšlo 12.8 %, model 14.5 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=3655, vyšlo 8.9 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=640, vyšlo 8.1 %, model 13.0 % → -4.8 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1065, vyšlo 14.0 %, model 16.5 % → -2.6 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1187, vyšlo 14.2 %, model 15.5 % → -1.3 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4965, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
