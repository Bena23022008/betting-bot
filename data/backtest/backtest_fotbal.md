# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0880, n=10832, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0882, n=10832, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0882, n=10832, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0883, n=10832, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0896, n=10832, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0906, n=10832, četnost 11 %; 30 tipů ≥70 %: vyšlo 57 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0908, n=10832, četnost 11 %; 67 tipů ≥70 %: vyšlo 49 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0979, n=10832, četnost 11 %; 118 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5635, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2465, předpověď 14.6 %, vyšlo 10.7 %
  20–30 %: n=1334, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=726, předpověď 34.5 %, vyšlo 25.6 %
  40–50 %: n=359, předpověď 44.5 %, vyšlo 30.9 %
  50–60 %: n=186, předpověď 54.4 %, vyšlo 44.1 %
  60–70 %: n=127, předpověď 63.8 %, vyšlo 45.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6647, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1945, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1109, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=573, předpověď 34.8 %, vyšlo 29.5 %
  40–50 %: n=312, předpověď 44.9 %, vyšlo 34.6 %
  50–60 %: n=154, předpověď 54.5 %, vyšlo 38.3 %
  60–70 %: n=68, předpověď 64.0 %, vyšlo 51.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6647, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1945, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1109, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=573, předpověď 34.8 %, vyšlo 29.5 %
  40–50 %: n=312, předpověď 44.9 %, vyšlo 34.6 %
  50–60 %: n=154, předpověď 54.5 %, vyšlo 38.3 %
  60–70 %: n=68, předpověď 64.0 %, vyšlo 51.5 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1627, n=10832, četnost 27 %; 607 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1628, n=10832, četnost 27 %; 624 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1628, n=10832, četnost 27 %; 606 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1637, n=10832, četnost 27 %; 593 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1641, n=10832, četnost 27 %; 610 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=10832, četnost 27 %; 708 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=10832, četnost 27 %; 407 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1757, n=10832, četnost 27 %; 1012 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2696, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=1985, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1732, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1219, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1019, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=902, předpověď 54.9 %, vyšlo 50.7 %
  60–70 %: n=669, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=426, předpověď 74.6 %, vyšlo 65.0 %
  80–90 %: n=184, předpověď 83.7 %, vyšlo 74.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3381, předpověď 3.0 %, vyšlo 8.2 %
  10–20 %: n=1877, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1472, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1125, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=934, předpověď 44.9 %, vyšlo 43.3 %
  50–60 %: n=792, předpověď 54.9 %, vyšlo 53.0 %
  60–70 %: n=644, předpověď 64.6 %, vyšlo 59.8 %
  70–80 %: n=414, předpověď 74.6 %, vyšlo 65.2 %
  80–90 %: n=158, předpověď 83.6 %, vyšlo 75.3 %
  90–100 %: n=35, předpověď 92.5 %, vyšlo 91.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3381, předpověď 3.0 %, vyšlo 8.2 %
  10–20 %: n=1877, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1472, předpověď 24.7 %, vyšlo 24.3 %
  30–40 %: n=1125, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=934, předpověď 44.9 %, vyšlo 43.3 %
  50–60 %: n=792, předpověď 54.9 %, vyšlo 53.0 %
  60–70 %: n=644, předpověď 64.6 %, vyšlo 59.8 %
  70–80 %: n=414, předpověď 74.6 %, vyšlo 65.2 %
  80–90 %: n=158, předpověď 83.6 %, vyšlo 75.3 %
  90–100 %: n=35, předpověď 92.5 %, vyšlo 91.4 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0658, n=10832, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0658, n=10832, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=10832, četnost 8 %; 21 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=10832, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=10832, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=10832, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0687, n=10832, četnost 8 %; 11 tipů ≥70 %: vyšlo 82 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0764, n=10832, četnost 8 %; 67 tipů ≥70 %: vyšlo 48 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7120, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1804, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=949, předpověď 24.8 %, vyšlo 21.1 %
  30–40 %: n=522, předpověď 34.7 %, vyšlo 24.7 %
  40–50 %: n=284, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=94, předpověď 54.5 %, vyšlo 38.3 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7967, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1317, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=771, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=398, předpověď 34.7 %, vyšlo 25.9 %
  40–50 %: n=221, předpověď 44.6 %, vyšlo 35.3 %
  50–60 %: n=96, předpověď 53.7 %, vyšlo 43.8 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7967, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1317, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=771, předpověď 24.6 %, vyšlo 22.4 %
  30–40 %: n=398, předpověď 34.7 %, vyšlo 25.9 %
  40–50 %: n=221, předpověď 44.6 %, vyšlo 35.3 %
  50–60 %: n=96, předpověď 53.7 %, vyšlo 43.8 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1010, n=10832, četnost 15 %; 225 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1011, n=10832, četnost 15 %; 221 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1012, n=10832, četnost 15 %; 226 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1019, n=10832, četnost 15 %; 186 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=10832, četnost 15 %; 192 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1055, n=10832, četnost 15 %; 126 tipů ≥70 %: vyšlo 71 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1055, n=10832, četnost 15 %; 234 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1144, n=10832, četnost 15 %; 394 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5574, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1944, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1046, předpověď 24.7 %, vyšlo 22.7 %
  30–40 %: n=774, předpověď 35.0 %, vyšlo 34.2 %
  40–50 %: n=625, předpověď 44.8 %, vyšlo 38.1 %
  50–60 %: n=417, předpověď 54.5 %, vyšlo 45.1 %
  60–70 %: n=260, předpověď 64.4 %, vyšlo 55.8 %
  70–80 %: n=120, předpověď 74.4 %, vyšlo 57.5 %
  80–90 %: n=72, předpověď 80.0 %, vyšlo 80.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6572, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1371, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=850, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=707, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=495, předpověď 44.6 %, vyšlo 43.0 %
  50–60 %: n=379, předpověď 54.7 %, vyšlo 47.5 %
  60–70 %: n=233, předpověď 64.3 %, vyšlo 55.8 %
  70–80 %: n=146, předpověď 74.4 %, vyšlo 63.0 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6572, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1371, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=850, předpověď 24.8 %, vyšlo 25.6 %
  30–40 %: n=707, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=495, předpověď 44.6 %, vyšlo 43.0 %
  50–60 %: n=379, předpověď 54.7 %, vyšlo 47.5 %
  60–70 %: n=233, předpověď 64.3 %, vyšlo 55.8 %
  70–80 %: n=146, předpověď 74.4 %, vyšlo 63.0 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1759, n=10832, četnost 54 %; 3907 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1759, n=10832, četnost 54 %; 3906 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1760, n=10832, četnost 54 %; 3894 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1768, n=10832, četnost 54 %; 3945 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1778, n=10832, četnost 54 %; 3714 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1802, n=10832, četnost 54 %; 3738 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1842, n=10832, četnost 54 %; 2763 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1906, n=10832, četnost 54 %; 4131 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1387, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=403, předpověď 15.4 %, vyšlo 27.8 %
  20–30 %: n=679, předpověď 25.7 %, vyšlo 36.7 %
  30–40 %: n=983, předpověď 35.3 %, vyšlo 41.2 %
  40–50 %: n=1153, předpověď 45.2 %, vyšlo 47.7 %
  50–60 %: n=1293, předpověď 55.0 %, vyšlo 53.4 %
  60–70 %: n=1220, předpověď 65.0 %, vyšlo 63.0 %
  70–80 %: n=1257, předpověď 75.0 %, vyšlo 74.1 %
  80–90 %: n=1344, předpověď 84.8 %, vyšlo 82.9 %
  90–100 %: n=1113, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1493, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=440, předpověď 15.2 %, vyšlo 32.5 %
  20–30 %: n=698, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=941, předpověď 35.2 %, vyšlo 41.8 %
  40–50 %: n=1116, předpověď 45.1 %, vyšlo 47.2 %
  50–60 %: n=1101, předpověď 55.1 %, vyšlo 53.1 %
  60–70 %: n=1136, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1177, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1420, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1310, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1493, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=440, předpověď 15.2 %, vyšlo 32.5 %
  20–30 %: n=698, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=941, předpověď 35.2 %, vyšlo 41.8 %
  40–50 %: n=1116, předpověď 45.1 %, vyšlo 47.2 %
  50–60 %: n=1101, předpověď 55.1 %, vyšlo 53.1 %
  60–70 %: n=1136, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1177, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1420, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1310, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1541, n=10832, četnost 29 %; 1097 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1543, n=10832, četnost 29 %; 1146 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1543, n=10832, četnost 29 %; 1113 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1547, n=10832, četnost 29 %; 1147 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1564, n=10832, četnost 29 %; 1054 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1588, n=10832, četnost 29 %; 1120 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1597, n=10832, četnost 29 %; 715 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1689, n=10832, četnost 29 %; 1396 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3052, předpověď 5.0 %, vyšlo 5.6 %
  10–20 %: n=1887, předpověď 15.0 %, vyšlo 15.8 %
  20–30 %: n=1290, předpověď 24.9 %, vyšlo 23.5 %
  30–40 %: n=1079, předpověď 35.0 %, vyšlo 33.3 %
  40–50 %: n=872, předpověď 44.9 %, vyšlo 41.1 %
  50–60 %: n=790, předpověď 55.0 %, vyšlo 52.3 %
  60–70 %: n=808, předpověď 64.9 %, vyšlo 61.9 %
  70–80 %: n=608, předpověď 74.6 %, vyšlo 69.6 %
  80–90 %: n=321, předpověď 84.2 %, vyšlo 74.8 %
  90–100 %: n=125, předpověď 92.7 %, vyšlo 84.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3708, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1638, předpověď 14.6 %, vyšlo 17.4 %
  20–30 %: n=1211, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=937, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=787, předpověď 44.9 %, vyšlo 44.6 %
  50–60 %: n=730, předpověď 54.9 %, vyšlo 51.4 %
  60–70 %: n=724, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=553, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=395, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=149, předpověď 93.3 %, vyšlo 86.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3708, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1638, předpověď 14.6 %, vyšlo 17.4 %
  20–30 %: n=1211, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=937, předpověď 34.9 %, vyšlo 34.7 %
  40–50 %: n=787, předpověď 44.9 %, vyšlo 44.6 %
  50–60 %: n=730, předpověď 54.9 %, vyšlo 51.4 %
  60–70 %: n=724, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=553, předpověď 74.9 %, vyšlo 69.6 %
  80–90 %: n=395, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=149, předpověď 93.3 %, vyšlo 86.6 %

## 1+ faul
- Poisson sezóna: Brier 0.2087, n=10832, četnost 53 %; 2828 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=10832, četnost 53 %; 3014 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2167, n=10832, četnost 53 %; 1740 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1340, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=225, předpověď 15.5 %, vyšlo 33.8 %
  20–30 %: n=376, předpověď 25.2 %, vyšlo 40.4 %
  30–40 %: n=889, předpověď 35.9 %, vyšlo 47.8 %
  40–50 %: n=1111, předpověď 45.9 %, vyšlo 54.3 %
  50–60 %: n=2029, předpověď 55.6 %, vyšlo 57.7 %
  60–70 %: n=2034, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1838, předpověď 74.6 %, vyšlo 69.2 %
  80–90 %: n=895, předpověď 83.9 %, vyšlo 77.1 %
  90–100 %: n=95, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1679, n=10832, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1701, n=10832, četnost 23 %; 122 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1707, n=10832, četnost 23 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2843, předpověď 3.4 %, vyšlo 7.4 %
  10–20 %: n=2234, předpověď 15.3 %, vyšlo 22.1 %
  20–30 %: n=2107, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1858, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1012, předpověď 44.7 %, vyšlo 36.8 %
  50–60 %: n=546, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=168, předpověď 64.5 %, vyšlo 45.2 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1297, n=10832, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1308, n=10832, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1309, n=10832, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4802, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3551, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1697, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=721, předpověď 33.7 %, vyšlo 20.0 %
  40–50 %: n=56, předpověď 44.6 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3106, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1756, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1610, vyšlo 71.2 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1977, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3084, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3024, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=421, vyšlo 59.4 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=427, vyšlo 65.8 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=258, vyšlo 69.8 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=381, vyšlo 69.3 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=373, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=267, vyšlo 60.7 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=190, vyšlo 66.8 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=206, vyšlo 48.1 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=412, vyšlo 75.0 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=725, vyšlo 73.9 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=702, vyšlo 73.9 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=276, vyšlo 55.4 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=254, vyšlo 68.9 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=78, vyšlo 69.2 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=125, vyšlo 70.4 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=123, vyšlo 70.7 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=104, vyšlo 52.9 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=53, vyšlo 58.5 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=69, vyšlo 44.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=409, vyšlo 72.6 %, model 69.0 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1893, vyšlo 53.6 %, model 51.7 % → +1.9 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1821, vyšlo 50.9 %, model 45.0 % → +5.8 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 44.1 %, model 44.4 % → -0.2 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2879, vyšlo 57.6 %, model 54.0 % → +3.5 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3286, vyšlo 51.1 %, model 53.2 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=626, vyšlo 47.0 %, model 50.2 % → -3.2 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 60.7 %, model 58.1 % → +2.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 53.8 %, model 52.9 % → +0.8 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=409, vyšlo 36.4 %, model 38.7 % → -2.3 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2444, vyšlo 28.5 %, model 32.4 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2563, vyšlo 26.8 %, model 25.9 % → +1.0 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2916, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3599, vyšlo 24.3 %, model 28.5 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=626, vyšlo 20.9 %, model 26.8 % → -5.9 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 33.6 %, model 32.9 % → +0.7 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=409, vyšlo 39.6 %, model 41.3 % → -1.7 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1893, vyšlo 24.8 %, model 26.1 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1821, vyšlo 23.7 %, model 20.8 % → +2.9 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 21.0 %, model 23.8 % → -2.7 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2879, vyšlo 31.4 %, model 31.2 % → +0.2 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3286, vyšlo 25.9 %, model 30.6 % → -4.7 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=626, vyšlo 21.2 %, model 27.1 % → -5.8 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 36.4 %, model 36.5 % → -0.1 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 28.3 %, model 29.7 % → -1.4 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=409, vyšlo 10.8 %, model 14.4 % → -3.6 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2444, vyšlo 7.0 %, model 11.5 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2563, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2916, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3599, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=626, vyšlo 6.5 %, model 10.5 % → -3.9 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 11.2 %, model 13.6 % → -2.4 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 7.5 %, model 11.1 % → -3.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=409, vyšlo 20.3 %, model 22.7 % → -2.4 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1893, vyšlo 10.5 %, model 14.0 % → -3.5 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1821, vyšlo 9.6 %, model 10.9 % → -1.4 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2879, vyšlo 17.1 %, model 17.8 % → -0.7 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3286, vyšlo 12.6 %, model 17.5 % → -4.9 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=626, vyšlo 11.8 %, model 15.0 % → -3.2 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 20.2 %, model 21.5 % → -1.2 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 14.4 %, model 16.9 % → -2.5 b.
- Gól | bývá střídán (⌀ < 70 min): n=409, vyšlo 14.9 %, model 17.0 % → -2.1 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1937, vyšlo 15.1 %, model 22.6 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2348, vyšlo 14.0 %, model 17.0 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6235, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | soupeř pouští hodně (f>1,1): n=2916, vyšlo 13.0 %, model 14.5 % → -1.6 b.
- Gól | soupeř pouští málo (f<0,9): n=3599, vyšlo 9.0 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=626, vyšlo 8.3 %, model 13.0 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1044, vyšlo 13.9 %, model 16.4 % → -2.6 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4901, vyšlo 10.6 %, model 13.9 % → -3.3 b.
