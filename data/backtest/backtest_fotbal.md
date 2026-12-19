# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0883, n=10022, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0884, n=10022, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0884, n=10022, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0884, n=10022, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- dnešní model: Brier 0.0898, n=10022, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0906, n=10022, četnost 11 %; 28 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0910, n=10022, četnost 11 %; 64 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0982, n=10022, četnost 11 %; 110 tipů ≥70 %: vyšlo 40 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5193, předpověď 4.5 %, vyšlo 3.9 %
  10–20 %: n=2278, předpověď 14.6 %, vyšlo 10.8 %
  20–30 %: n=1250, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=677, předpověď 34.5 %, vyšlo 25.4 %
  40–50 %: n=329, předpověď 44.5 %, vyšlo 30.4 %
  50–60 %: n=174, předpověď 54.4 %, vyšlo 43.1 %
  60–70 %: n=121, předpověď 63.8 %, vyšlo 44.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6145, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1788, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1050, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=524, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=279, předpověď 44.9 %, vyšlo 34.1 %
  50–60 %: n=148, předpověď 54.3 %, vyšlo 37.2 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6145, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1788, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1050, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=524, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=279, předpověď 44.9 %, vyšlo 34.1 %
  50–60 %: n=148, předpověď 54.3 %, vyšlo 37.2 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1628, n=10022, četnost 27 %; 564 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1628, n=10022, četnost 27 %; 563 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1629, n=10022, četnost 27 %; 582 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1638, n=10022, četnost 27 %; 551 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1640, n=10022, četnost 27 %; 567 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=10022, četnost 27 %; 663 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1660, n=10022, četnost 27 %; 369 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1750, n=10022, četnost 27 %; 931 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2499, předpověď 4.5 %, vyšlo 6.8 %
  10–20 %: n=1820, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1615, předpověď 25.0 %, vyšlo 22.6 %
  30–40 %: n=1121, předpověď 34.9 %, vyšlo 31.0 %
  40–50 %: n=950, předpověď 44.9 %, vyšlo 40.6 %
  50–60 %: n=833, předpověď 54.9 %, vyšlo 50.1 %
  60–70 %: n=617, předpověď 64.9 %, vyšlo 59.2 %
  70–80 %: n=400, předpověď 74.6 %, vyšlo 65.5 %
  80–90 %: n=167, předpověď 83.8 %, vyšlo 73.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3130, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1732, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1362, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1043, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=859, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=737, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=595, předpověď 64.6 %, vyšlo 59.8 %
  70–80 %: n=384, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=147, předpověď 83.4 %, vyšlo 76.2 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3130, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1732, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1362, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1043, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=859, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=737, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=595, předpověď 64.6 %, vyšlo 59.8 %
  70–80 %: n=384, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=147, předpověď 83.4 %, vyšlo 76.2 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0656, n=10022, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0656, n=10022, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0657, n=10022, četnost 8 %; 21 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0658, n=10022, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0675, n=10022, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0684, n=10022, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0685, n=10022, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0763, n=10022, četnost 8 %; 61 tipů ≥70 %: vyšlo 49 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6573, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1676, předpověď 14.5 %, vyšlo 10.4 %
  20–30 %: n=881, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=484, předpověď 34.7 %, vyšlo 24.0 %
  40–50 %: n=266, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=87, předpověď 54.4 %, vyšlo 36.8 %
  60–70 %: n=36, předpověď 64.3 %, vyšlo 44.4 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7274, předpověď 2.5 %, vyšlo 2.9 %
  10–20 %: n=1282, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=709, předpověď 24.5 %, vyšlo 21.3 %
  30–40 %: n=423, předpověď 34.3 %, vyšlo 30.5 %
  40–50 %: n=220, předpověď 44.3 %, vyšlo 29.1 %
  50–60 %: n=72, předpověď 54.8 %, vyšlo 43.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7369, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1224, předpověď 14.4 %, vyšlo 15.2 %
  20–30 %: n=707, předpověď 24.6 %, vyšlo 23.3 %
  30–40 %: n=369, předpověď 34.7 %, vyšlo 24.9 %
  40–50 %: n=210, předpověď 44.6 %, vyšlo 33.3 %
  50–60 %: n=87, předpověď 53.7 %, vyšlo 43.7 %
  60–70 %: n=33, předpověď 64.0 %, vyšlo 42.4 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1014, n=10022, četnost 15 %; 210 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1014, n=10022, četnost 15 %; 204 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1017, n=10022, četnost 15 %; 213 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1021, n=10022, četnost 15 %; 174 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1040, n=10022, četnost 15 %; 178 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1058, n=10022, četnost 15 %; 118 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1059, n=10022, četnost 15 %; 221 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1145, n=10022, četnost 15 %; 357 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5162, předpověď 4.9 %, vyšlo 3.9 %
  10–20 %: n=1794, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=969, předpověď 24.7 %, vyšlo 23.2 %
  30–40 %: n=724, předpověď 34.9 %, vyšlo 33.3 %
  40–50 %: n=567, předpověď 44.7 %, vyšlo 37.6 %
  50–60 %: n=386, předpověď 54.5 %, vyšlo 44.6 %
  60–70 %: n=242, předpověď 64.4 %, vyšlo 55.4 %
  70–80 %: n=111, předpověď 74.5 %, vyšlo 60.4 %
  80–90 %: n=67, předpověď 80.0 %, vyšlo 80.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6101, předpověď 2.8 %, vyšlo 4.3 %
  10–20 %: n=1256, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=786, předpověď 24.7 %, vyšlo 25.4 %
  30–40 %: n=658, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=454, předpověď 44.6 %, vyšlo 42.7 %
  50–60 %: n=345, předpověď 54.7 %, vyšlo 47.0 %
  60–70 %: n=212, předpověď 64.2 %, vyšlo 56.1 %
  70–80 %: n=138, předpověď 74.4 %, vyšlo 63.8 %
  80–90 %: n=62, předpověď 84.5 %, vyšlo 79.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6101, předpověď 2.8 %, vyšlo 4.3 %
  10–20 %: n=1256, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=786, předpověď 24.7 %, vyšlo 25.4 %
  30–40 %: n=658, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=454, předpověď 44.6 %, vyšlo 42.7 %
  50–60 %: n=345, předpověď 54.7 %, vyšlo 47.0 %
  60–70 %: n=212, předpověď 64.2 %, vyšlo 56.1 %
  70–80 %: n=138, předpověď 74.4 %, vyšlo 63.8 %
  80–90 %: n=62, předpověď 84.5 %, vyšlo 79.0 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1760, n=10022, četnost 54 %; 3600 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1761, n=10022, četnost 54 %; 3598 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1761, n=10022, četnost 54 %; 3585 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1768, n=10022, četnost 54 %; 3652 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1779, n=10022, četnost 54 %; 3434 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1803, n=10022, četnost 54 %; 3465 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1845, n=10022, četnost 54 %; 2532 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1908, n=10022, četnost 54 %; 3804 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1294, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=390, předpověď 15.3 %, vyšlo 27.9 %
  20–30 %: n=621, předpověď 25.7 %, vyšlo 36.4 %
  30–40 %: n=901, předpověď 35.4 %, vyšlo 41.4 %
  40–50 %: n=1060, předpověď 45.2 %, vyšlo 48.7 %
  50–60 %: n=1188, předpověď 55.0 %, vyšlo 54.2 %
  60–70 %: n=1134, předpověď 65.0 %, vyšlo 62.5 %
  70–80 %: n=1164, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1241, předpověď 84.7 %, vyšlo 82.6 %
  90–100 %: n=1029, předpověď 93.4 %, vyšlo 91.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1401, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=421, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=625, předpověď 25.2 %, vyšlo 35.0 %
  30–40 %: n=869, předpověď 35.2 %, vyšlo 42.0 %
  40–50 %: n=1030, předpověď 45.1 %, vyšlo 48.1 %
  50–60 %: n=1019, předpověď 55.1 %, vyšlo 53.9 %
  60–70 %: n=1057, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1081, předpověď 74.9 %, vyšlo 71.3 %
  80–90 %: n=1320, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1199, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1401, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=421, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=625, předpověď 25.2 %, vyšlo 35.0 %
  30–40 %: n=869, předpověď 35.2 %, vyšlo 42.0 %
  40–50 %: n=1030, předpověď 45.1 %, vyšlo 48.1 %
  50–60 %: n=1019, předpověď 55.1 %, vyšlo 53.9 %
  60–70 %: n=1057, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=1081, předpověď 74.9 %, vyšlo 71.3 %
  80–90 %: n=1320, předpověď 85.2 %, vyšlo 82.5 %
  90–100 %: n=1199, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1554, n=10022, četnost 29 %; 1005 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1555, n=10022, četnost 29 %; 1018 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1556, n=10022, četnost 29 %; 1052 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1557, n=10022, četnost 29 %; 1056 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1573, n=10022, četnost 29 %; 974 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1597, n=10022, četnost 29 %; 1038 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1603, n=10022, četnost 29 %; 655 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1694, n=10022, četnost 29 %; 1291 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2837, předpověď 5.0 %, vyšlo 5.8 %
  10–20 %: n=1735, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1181, předpověď 24.9 %, vyšlo 23.2 %
  30–40 %: n=1006, předpověď 35.0 %, vyšlo 33.4 %
  40–50 %: n=806, předpověď 44.8 %, vyšlo 41.2 %
  50–60 %: n=735, předpověď 55.1 %, vyšlo 51.8 %
  60–70 %: n=748, předpověď 64.8 %, vyšlo 61.4 %
  70–80 %: n=555, předpověď 74.5 %, vyšlo 69.9 %
  80–90 %: n=301, předpověď 84.2 %, vyšlo 74.1 %
  90–100 %: n=118, předpověď 92.7 %, vyšlo 83.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3438, předpověď 3.4 %, vyšlo 7.2 %
  10–20 %: n=1522, předpověď 14.6 %, vyšlo 17.8 %
  20–30 %: n=1123, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=859, předpověď 34.9 %, vyšlo 35.3 %
  40–50 %: n=727, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=672, předpověď 54.9 %, vyšlo 51.6 %
  60–70 %: n=676, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=501, předpověď 74.9 %, vyšlo 68.9 %
  80–90 %: n=363, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=141, předpověď 93.2 %, vyšlo 85.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3438, předpověď 3.4 %, vyšlo 7.2 %
  10–20 %: n=1522, předpověď 14.6 %, vyšlo 17.8 %
  20–30 %: n=1123, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=859, předpověď 34.9 %, vyšlo 35.3 %
  40–50 %: n=727, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=672, předpověď 54.9 %, vyšlo 51.6 %
  60–70 %: n=676, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=501, předpověď 74.9 %, vyšlo 68.9 %
  80–90 %: n=363, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=141, předpověď 93.2 %, vyšlo 85.8 %

## 1+ faul
- Poisson sezóna: Brier 0.2085, n=10022, četnost 53 %; 2615 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=10022, četnost 53 %; 2781 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2167, n=10022, četnost 53 %; 1588 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1253, předpověď 1.7 %, vyšlo 2.6 %
  10–20 %: n=214, předpověď 15.5 %, vyšlo 33.6 %
  20–30 %: n=351, předpověď 25.1 %, vyšlo 41.0 %
  30–40 %: n=826, předpověď 35.9 %, vyšlo 47.7 %
  40–50 %: n=1011, předpověď 45.9 %, vyšlo 54.2 %
  50–60 %: n=1891, předpověď 55.6 %, vyšlo 58.0 %
  60–70 %: n=1861, předpověď 65.3 %, vyšlo 61.7 %
  70–80 %: n=1693, předpověď 74.6 %, vyšlo 69.3 %
  80–90 %: n=832, předpověď 83.9 %, vyšlo 76.8 %
  90–100 %: n=90, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1678, n=10022, četnost 23 %; 59 tipů ≥70 %: vyšlo 54 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1699, n=10022, četnost 23 %; 112 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1704, n=10022, četnost 23 %; 36 tipů ≥70 %: vyšlo 44 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2654, předpověď 3.4 %, vyšlo 7.5 %
  10–20 %: n=2063, předpověď 15.4 %, vyšlo 22.2 %
  20–30 %: n=1934, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1716, předpověď 34.7 %, vyšlo 31.6 %
  40–50 %: n=934, předpověď 44.8 %, vyšlo 36.0 %
  50–60 %: n=509, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=153, předpověď 64.5 %, vyšlo 44.4 %
  70–80 %: n=45, předpověď 73.4 %, vyšlo 51.1 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1293, n=10022, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1303, n=10022, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1304, n=10022, četnost 15 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4455, předpověď 3.8 %, vyšlo 11.5 %
  10–20 %: n=3290, předpověď 14.5 %, vyšlo 15.5 %
  20–30 %: n=1554, předpověď 24.3 %, vyšlo 19.6 %
  30–40 %: n=667, předpověď 33.7 %, vyšlo 19.8 %
  40–50 %: n=52, předpověď 44.6 %, vyšlo 19.2 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2849, vyšlo 64.1 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1627, vyšlo 74.2 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1510, vyšlo 71.1 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1819, vyšlo 85.9 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2853, vyšlo 84.9 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2796, vyšlo 84.8 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=390, vyšlo 59.0 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=387, vyšlo 65.4 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=236, vyšlo 70.8 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=353, vyšlo 69.1 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=345, vyšlo 69.3 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=242, vyšlo 59.5 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=176, vyšlo 67.6 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=186, vyšlo 46.8 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=30, vyšlo 43.3 % (model čekal 76.8 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=385, vyšlo 74.3 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=669, vyšlo 73.5 % (model čekal 83.1 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=652, vyšlo 73.5 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=253, vyšlo 54.9 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=235, vyšlo 69.4 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=74, vyšlo 70.3 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=118, vyšlo 71.2 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=116, vyšlo 71.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=93, vyšlo 53.8 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=49, vyšlo 59.2 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=64, vyšlo 42.2 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=375, vyšlo 72.5 %, model 68.9 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1751, vyšlo 53.7 %, model 51.2 % → +2.5 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1667, vyšlo 51.2 %, model 44.9 % → +6.3 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 44.2 %, model 44.2 % → -0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2662, vyšlo 57.5 %, model 53.9 % → +3.5 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3135, vyšlo 51.4 %, model 53.2 % → -1.9 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=548, vyšlo 47.4 %, model 49.2 % → -1.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 60.7 %, model 57.8 % → +2.9 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 53.8 %, model 52.9 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 36.8 %, model 38.7 % → -1.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2237, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2344, vyšlo 26.6 %, model 26.2 % → +0.4 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 20.3 %, model 23.1 % → -2.8 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2680, vyšlo 31.0 %, model 29.6 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3370, vyšlo 24.2 %, model 28.6 % → -4.4 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 21.2 %, model 26.4 % → -5.2 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 32.9 %, model 32.9 % → +0.1 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 26.6 %, model 28.6 % → -2.0 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 39.7 %, model 41.3 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1751, vyšlo 25.1 %, model 25.8 % → -0.7 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1667, vyšlo 23.9 %, model 20.8 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 21.1 %, model 23.7 % → -2.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2662, vyšlo 31.1 %, model 31.1 % → +0.0 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3135, vyšlo 26.3 %, model 30.7 % → -4.5 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 22.3 %, model 26.3 % → -4.1 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 35.2 %, model 36.4 % → -1.2 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 10.9 %, model 14.4 % → -3.4 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2237, vyšlo 7.0 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2344, vyšlo 7.4 %, model 9.4 % → -2.0 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2680, vyšlo 9.7 %, model 11.8 % → -2.1 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3370, vyšlo 7.0 %, model 11.3 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 6.2 %, model 10.4 % → -4.2 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 10.9 %, model 13.6 % → -2.7 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 7.5 %, model 11.2 % → -3.7 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 20.3 %, model 22.5 % → -2.2 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1751, vyšlo 10.6 %, model 13.8 % → -3.3 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1667, vyšlo 9.8 %, model 11.0 % → -1.1 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2662, vyšlo 16.8 %, model 17.8 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3135, vyšlo 12.8 %, model 17.5 % → -4.8 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 11.9 %, model 14.6 % → -2.7 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 19.3 %, model 21.5 % → -2.2 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 14.5 %, model 16.9 % → -2.4 b.
- Gól | bývá střídán (⌀ < 70 min): n=375, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1806, vyšlo 15.2 %, model 22.6 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2143, vyšlo 14.1 %, model 17.2 % → -3.1 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5807, vyšlo 7.3 %, model 11.6 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2680, vyšlo 12.4 %, model 14.5 % → -2.1 b.
- Gól | soupeř pouští málo (f<0,9): n=3370, vyšlo 9.2 %, model 14.1 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=548, vyšlo 8.8 %, model 13.0 % → -4.2 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=954, vyšlo 13.8 %, model 16.5 % → -2.6 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4500, vyšlo 10.5 %, model 14.0 % → -3.4 b.
