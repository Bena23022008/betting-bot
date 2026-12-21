# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0879, n=10927, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0880, n=10927, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0880, n=10927, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0881, n=10927, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0895, n=10927, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0904, n=10927, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0906, n=10927, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0977, n=10927, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5685, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2481, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1348, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=734, předpověď 34.5 %, vyšlo 25.6 %
  40–50 %: n=360, předpověď 44.5 %, vyšlo 30.8 %
  50–60 %: n=190, předpověď 54.4 %, vyšlo 44.2 %
  60–70 %: n=129, předpověď 63.8 %, vyšlo 46.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6703, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1960, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1119, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=579, předpověď 34.8 %, vyšlo 29.5 %
  40–50 %: n=315, předpověď 44.9 %, vyšlo 34.3 %
  50–60 %: n=157, předpověď 54.4 %, vyšlo 38.9 %
  60–70 %: n=70, předpověď 64.0 %, vyšlo 52.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6703, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=1960, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1119, předpověď 24.5 %, vyšlo 19.8 %
  30–40 %: n=579, předpověď 34.8 %, vyšlo 29.5 %
  40–50 %: n=315, předpověď 44.9 %, vyšlo 34.3 %
  50–60 %: n=157, předpověď 54.4 %, vyšlo 38.9 %
  60–70 %: n=70, předpověď 64.0 %, vyšlo 52.9 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1626, n=10927, četnost 27 %; 613 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1627, n=10927, četnost 27 %; 632 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1627, n=10927, četnost 27 %; 613 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1636, n=10927, četnost 27 %; 599 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1640, n=10927, četnost 27 %; 612 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1655, n=10927, četnost 27 %; 713 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1660, n=10927, četnost 27 %; 412 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1756, n=10927, četnost 27 %; 1015 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2724, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=1997, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1741, předpověď 25.0 %, vyšlo 22.3 %
  30–40 %: n=1233, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1028, předpověď 44.9 %, vyšlo 41.0 %
  50–60 %: n=913, předpověď 54.9 %, vyšlo 50.7 %
  60–70 %: n=679, předpověď 64.9 %, vyšlo 60.5 %
  70–80 %: n=426, předpověď 74.6 %, vyšlo 65.0 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3414, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1885, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1482, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1138, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=942, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=801, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=652, předpověď 64.6 %, vyšlo 59.4 %
  70–80 %: n=417, předpověď 74.6 %, vyšlo 65.5 %
  80–90 %: n=160, předpověď 83.6 %, vyšlo 75.6 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3414, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1885, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1482, předpověď 24.7 %, vyšlo 24.2 %
  30–40 %: n=1138, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=942, předpověď 44.9 %, vyšlo 43.2 %
  50–60 %: n=801, předpověď 54.9 %, vyšlo 53.3 %
  60–70 %: n=652, předpověď 64.6 %, vyšlo 59.4 %
  70–80 %: n=417, předpověď 74.6 %, vyšlo 65.5 %
  80–90 %: n=160, předpověď 83.6 %, vyšlo 75.6 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0658, n=10927, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0659, n=10927, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0659, n=10927, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=10927, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0677, n=10927, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0686, n=10927, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0688, n=10927, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0765, n=10927, četnost 8 %; 69 tipů ≥70 %: vyšlo 48 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7177, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1822, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=957, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=532, předpověď 34.6 %, vyšlo 24.6 %
  40–50 %: n=284, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=94, předpověď 54.5 %, vyšlo 38.3 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8031, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1330, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=782, předpověď 24.6 %, vyšlo 22.6 %
  30–40 %: n=401, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=222, předpověď 44.6 %, vyšlo 35.1 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8031, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1330, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=782, předpověď 24.6 %, vyšlo 22.6 %
  30–40 %: n=401, předpověď 34.7 %, vyšlo 25.4 %
  40–50 %: n=222, předpověď 44.6 %, vyšlo 35.1 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.2 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1011, n=10927, četnost 15 %; 229 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1012, n=10927, četnost 15 %; 225 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1013, n=10927, četnost 15 %; 230 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1021, n=10927, četnost 15 %; 189 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1038, n=10927, četnost 15 %; 195 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1056, n=10927, četnost 15 %; 130 tipů ≥70 %: vyšlo 71 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1057, n=10927, četnost 15 %; 238 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1146, n=10927, četnost 15 %; 398 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5625, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1955, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1058, předpověď 24.7 %, vyšlo 22.7 %
  30–40 %: n=782, předpověď 34.9 %, vyšlo 34.1 %
  40–50 %: n=630, předpověď 44.7 %, vyšlo 38.3 %
  50–60 %: n=421, předpověď 54.5 %, vyšlo 45.4 %
  60–70 %: n=261, předpověď 64.4 %, vyšlo 55.6 %
  70–80 %: n=121, předpověď 74.5 %, vyšlo 57.9 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6628, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1382, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=860, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=712, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=501, předpověď 44.6 %, vyšlo 43.1 %
  50–60 %: n=383, předpověď 54.7 %, vyšlo 47.8 %
  60–70 %: n=232, předpověď 64.3 %, vyšlo 55.6 %
  70–80 %: n=149, předpověď 74.4 %, vyšlo 63.1 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6628, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1382, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=860, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=712, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=501, předpověď 44.6 %, vyšlo 43.1 %
  50–60 %: n=383, předpověď 54.7 %, vyšlo 47.8 %
  60–70 %: n=232, předpověď 64.3 %, vyšlo 55.6 %
  70–80 %: n=149, předpověď 74.4 %, vyšlo 63.1 %
  80–90 %: n=69, předpověď 84.5 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=10927, četnost 54 %; 3946 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1757, n=10927, četnost 54 %; 3945 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=10927, četnost 54 %; 3933 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=10927, četnost 54 %; 3983 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=10927, četnost 54 %; 3749 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1800, n=10927, četnost 54 %; 3772 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1840, n=10927, četnost 54 %; 2795 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1906, n=10927, četnost 54 %; 4167 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1398, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=407, předpověď 15.3 %, vyšlo 28.0 %
  20–30 %: n=684, předpověď 25.7 %, vyšlo 36.7 %
  30–40 %: n=991, předpověď 35.3 %, vyšlo 41.4 %
  40–50 %: n=1166, předpověď 45.2 %, vyšlo 47.9 %
  50–60 %: n=1304, předpověď 55.0 %, vyšlo 53.3 %
  60–70 %: n=1228, předpověď 65.0 %, vyšlo 63.2 %
  70–80 %: n=1270, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1357, předpověď 84.8 %, vyšlo 83.1 %
  90–100 %: n=1122, předpověď 93.4 %, vyšlo 92.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1505, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=445, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=702, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=947, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1127, předpověď 45.1 %, vyšlo 47.0 %
  50–60 %: n=1109, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1146, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1189, předpověď 74.9 %, vyšlo 71.5 %
  80–90 %: n=1436, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1321, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1505, předpověď 1.7 %, vyšlo 3.5 %
  10–20 %: n=445, předpověď 15.2 %, vyšlo 32.8 %
  20–30 %: n=702, předpověď 25.3 %, vyšlo 35.2 %
  30–40 %: n=947, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1127, předpověď 45.1 %, vyšlo 47.0 %
  50–60 %: n=1109, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1146, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1189, předpověď 74.9 %, vyšlo 71.5 %
  80–90 %: n=1436, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1321, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1543, n=10927, četnost 29 %; 1108 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1545, n=10927, četnost 29 %; 1157 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=10927, četnost 29 %; 1125 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1549, n=10927, četnost 29 %; 1157 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- dnešní model: Brier 0.1565, n=10927, četnost 29 %; 1062 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=10927, četnost 29 %; 1128 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1598, n=10927, četnost 29 %; 723 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1690, n=10927, četnost 29 %; 1408 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3078, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1902, předpověď 15.0 %, vyšlo 16.0 %
  20–30 %: n=1303, předpověď 24.9 %, vyšlo 23.5 %
  30–40 %: n=1085, předpověď 35.0 %, vyšlo 33.4 %
  40–50 %: n=882, předpověď 44.9 %, vyšlo 41.3 %
  50–60 %: n=797, předpověď 55.0 %, vyšlo 52.2 %
  60–70 %: n=818, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=612, předpověď 74.6 %, vyšlo 69.6 %
  80–90 %: n=324, předpověď 84.3 %, vyšlo 75.0 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3738, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1652, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1224, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=941, předpověď 34.9 %, vyšlo 34.6 %
  40–50 %: n=796, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=739, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=729, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=559, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=396, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=153, předpověď 93.2 %, vyšlo 86.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3738, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1652, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=1224, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=941, předpověď 34.9 %, vyšlo 34.6 %
  40–50 %: n=796, předpověď 44.9 %, vyšlo 45.1 %
  50–60 %: n=739, předpověď 54.9 %, vyšlo 51.3 %
  60–70 %: n=729, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=559, předpověď 74.9 %, vyšlo 69.9 %
  80–90 %: n=396, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=153, předpověď 93.2 %, vyšlo 86.9 %

## 1+ faul
- Poisson sezóna: Brier 0.2087, n=10927, četnost 53 %; 2856 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=10927, četnost 53 %; 3042 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=10927, četnost 53 %; 1754 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1350, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=225, předpověď 15.5 %, vyšlo 33.8 %
  20–30 %: n=378, předpověď 25.2 %, vyšlo 40.2 %
  30–40 %: n=898, předpověď 35.9 %, vyšlo 48.0 %
  40–50 %: n=1125, předpověď 45.9 %, vyšlo 54.0 %
  50–60 %: n=2048, předpověď 55.6 %, vyšlo 57.4 %
  60–70 %: n=2047, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1858, předpověď 74.6 %, vyšlo 69.2 %
  80–90 %: n=902, předpověď 83.9 %, vyšlo 77.2 %
  90–100 %: n=96, předpověď 92.5 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1676, n=10927, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1698, n=10927, četnost 23 %; 124 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1705, n=10927, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2864, předpověď 3.4 %, vyšlo 7.3 %
  10–20 %: n=2262, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2123, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1869, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=1023, předpověď 44.7 %, vyšlo 36.8 %
  50–60 %: n=550, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=172, předpověď 64.5 %, vyšlo 45.9 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1295, n=10927, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1306, n=10927, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1307, n=10927, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4846, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3579, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1715, předpověď 24.3 %, vyšlo 19.4 %
  30–40 %: n=726, předpověď 33.8 %, vyšlo 19.8 %
  40–50 %: n=56, předpověď 44.6 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3128, vyšlo 64.4 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1775, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1623, vyšlo 71.3 % (model čekal 78.6 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1991, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3111, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3049, vyšlo 85.0 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=424, vyšlo 59.4 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=432, vyšlo 66.0 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=260, vyšlo 70.0 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=383, vyšlo 69.5 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=375, vyšlo 69.6 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=267, vyšlo 60.7 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=190, vyšlo 66.8 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=210, vyšlo 48.6 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=417, vyšlo 75.3 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=731, vyšlo 74.0 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=708, vyšlo 74.0 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=280, vyšlo 56.1 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=255, vyšlo 69.0 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=104, vyšlo 52.9 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=54, vyšlo 57.4 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=413, vyšlo 72.6 %, model 68.9 % → +3.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1912, vyšlo 53.6 %, model 51.8 % → +1.8 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1838, vyšlo 51.0 %, model 45.0 % → +6.0 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 44.2 %, model 44.4 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 53.7 %, model 53.1 % → +0.6 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1781, vyšlo 84.5 %, model 86.8 % → -2.3 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1170, vyšlo 85.7 %, model 87.2 % → -1.4 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2920, vyšlo 57.7 %, model 54.1 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3349, vyšlo 51.3 %, model 53.1 % → -1.8 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=635, vyšlo 47.1 %, model 50.1 % → -3.0 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 60.7 %, model 58.1 % → +2.6 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 65.2 %, model 61.4 % → +3.8 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 53.9 %, model 53.0 % → +1.0 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.6 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=413, vyšlo 36.6 %, model 38.7 % → -2.1 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2464, vyšlo 28.5 %, model 32.4 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2589, vyšlo 26.8 %, model 25.9 % → +0.9 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 26.9 %, model 28.6 % → -1.6 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=249, vyšlo 70.3 %, model 80.8 % → -10.6 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 31.4 %, model 29.8 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3623, vyšlo 24.3 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=635, vyšlo 21.1 %, model 26.8 % → -5.7 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 33.5 %, model 33.0 % → +0.5 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 32.9 %, model 33.0 % → -0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 27.0 %, model 28.5 % → -1.5 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=413, vyšlo 40.0 %, model 41.3 % → -1.4 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1912, vyšlo 24.9 %, model 26.1 % → -1.2 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1838, vyšlo 23.9 %, model 20.8 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 21.1 %, model 23.8 % → -2.7 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 28.7 %, model 30.1 % → -1.4 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=488, vyšlo 75.4 %, model 83.7 % → -8.3 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=285, vyšlo 77.9 %, model 83.5 % → -5.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 31.6 %, model 31.2 % → +0.4 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3349, vyšlo 26.0 %, model 30.6 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=635, vyšlo 21.4 %, model 27.0 % → -5.6 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 36.3 %, model 36.5 % → -0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 37.5 %, model 35.1 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 28.3 %, model 29.8 % → -1.4 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=413, vyšlo 10.7 %, model 14.4 % → -3.7 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2464, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2589, vyšlo 7.3 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2952, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3623, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=635, vyšlo 6.8 %, model 10.5 % → -3.7 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 11.3 %, model 13.6 % → -2.3 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 10.2 %, model 12.3 % → -2.0 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 7.5 %, model 11.1 % → -3.6 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=413, vyšlo 20.1 %, model 22.6 % → -2.5 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1912, vyšlo 10.6 %, model 14.1 % → -3.4 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1838, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 10.1 %, model 13.5 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2920, vyšlo 17.3 %, model 17.8 % → -0.6 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3349, vyšlo 12.5 %, model 17.5 % → -4.9 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=635, vyšlo 12.0 %, model 15.0 % → -3.1 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 20.2 %, model 21.4 % → -1.3 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 18.8 %, model 19.6 % → -0.8 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 14.4 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=413, vyšlo 15.0 %, model 17.0 % → -2.0 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1951, vyšlo 15.0 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2364, vyšlo 14.0 %, model 17.1 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6287, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7199, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2952, vyšlo 12.8 %, model 14.5 % → -1.7 b.
- Gól | soupeř pouští málo (f<0,9): n=3623, vyšlo 8.9 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=635, vyšlo 8.2 %, model 13.0 % → -4.8 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1055, vyšlo 13.9 %, model 16.5 % → -2.6 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1181, vyšlo 14.2 %, model 15.5 % → -1.2 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4940, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
