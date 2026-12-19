# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0880, n=10310, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0881, n=10310, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0882, n=10310, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0882, n=10310, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0896, n=10310, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0904, n=10310, četnost 11 %; 28 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0908, n=10310, četnost 11 %; 65 tipů ≥70 %: vyšlo 48 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0979, n=10310, četnost 11 %; 112 tipů ≥70 %: vyšlo 40 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5356, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2342, předpověď 14.6 %, vyšlo 10.6 %
  20–30 %: n=1275, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=695, předpověď 34.5 %, vyšlo 25.6 %
  40–50 %: n=341, předpověď 44.5 %, vyšlo 31.1 %
  50–60 %: n=178, předpověď 54.3 %, vyšlo 43.8 %
  60–70 %: n=123, předpověď 63.8 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6326, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1843, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1070, předpověď 24.5 %, vyšlo 19.4 %
  30–40 %: n=541, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=290, předpověď 44.9 %, vyšlo 34.8 %
  50–60 %: n=150, předpověď 54.3 %, vyšlo 38.0 %
  60–70 %: n=67, předpověď 63.9 %, vyšlo 49.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6326, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1843, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=1070, předpověď 24.5 %, vyšlo 19.4 %
  30–40 %: n=541, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=290, předpověď 44.9 %, vyšlo 34.8 %
  50–60 %: n=150, předpověď 54.3 %, vyšlo 38.0 %
  60–70 %: n=67, předpověď 63.9 %, vyšlo 49.3 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1629, n=10310, četnost 27 %; 580 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1629, n=10310, četnost 27 %; 577 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1629, n=10310, četnost 27 %; 597 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1638, n=10310, četnost 27 %; 568 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1640, n=10310, četnost 27 %; 583 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=10310, četnost 27 %; 681 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=10310, četnost 27 %; 381 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1750, n=10310, četnost 27 %; 961 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2570, předpověď 4.6 %, vyšlo 6.8 %
  10–20 %: n=1877, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1657, předpověď 25.0 %, vyšlo 22.5 %
  30–40 %: n=1155, předpověď 34.9 %, vyšlo 31.1 %
  40–50 %: n=978, předpověď 44.9 %, vyšlo 40.6 %
  50–60 %: n=856, předpověď 54.9 %, vyšlo 50.2 %
  60–70 %: n=634, předpověď 64.9 %, vyšlo 59.8 %
  70–80 %: n=408, předpověď 74.6 %, vyšlo 65.2 %
  80–90 %: n=175, předpověď 83.8 %, vyšlo 73.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3219, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1784, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1399, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1080, předpověď 34.9 %, vyšlo 33.6 %
  40–50 %: n=880, předpověď 44.9 %, vyšlo 42.6 %
  50–60 %: n=754, předpověď 54.8 %, vyšlo 52.9 %
  60–70 %: n=614, předpověď 64.6 %, vyšlo 59.1 %
  70–80 %: n=397, předpověď 74.6 %, vyšlo 64.0 %
  80–90 %: n=149, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=34, předpověď 92.6 %, vyšlo 91.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3219, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1784, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1399, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1080, předpověď 34.9 %, vyšlo 33.6 %
  40–50 %: n=880, předpověď 44.9 %, vyšlo 42.6 %
  50–60 %: n=754, předpověď 54.8 %, vyšlo 52.9 %
  60–70 %: n=614, předpověď 64.6 %, vyšlo 59.1 %
  70–80 %: n=397, předpověď 74.6 %, vyšlo 64.0 %
  80–90 %: n=149, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=34, předpověď 92.6 %, vyšlo 91.2 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0657, n=10310, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0657, n=10310, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=10310, četnost 8 %; 20 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=10310, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=10310, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=10310, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0686, n=10310, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0764, n=10310, četnost 8 %; 63 tipů ≥70 %: vyšlo 49 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6775, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1711, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=905, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=500, předpověď 34.7 %, vyšlo 24.4 %
  40–50 %: n=273, předpověď 44.3 %, vyšlo 32.6 %
  50–60 %: n=89, předpověď 54.5 %, vyšlo 38.2 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7493, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1304, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=735, předpověď 24.5 %, vyšlo 21.4 %
  30–40 %: n=437, předpověď 34.4 %, vyšlo 30.7 %
  40–50 %: n=224, předpověď 44.3 %, vyšlo 29.0 %
  50–60 %: n=75, předpověď 54.9 %, vyšlo 44.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7589, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1247, předpověď 14.4 %, vyšlo 15.4 %
  20–30 %: n=731, předpověď 24.6 %, vyšlo 23.0 %
  30–40 %: n=381, předpověď 34.7 %, vyšlo 24.9 %
  40–50 %: n=214, předpověď 44.6 %, vyšlo 35.0 %
  50–60 %: n=88, předpověď 53.7 %, vyšlo 43.2 %
  60–70 %: n=37, předpověď 64.2 %, vyšlo 43.2 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1014, n=10310, četnost 15 %; 218 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1015, n=10310, četnost 15 %; 212 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1017, n=10310, četnost 15 %; 218 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1021, n=10310, četnost 15 %; 178 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1039, n=10310, četnost 15 %; 182 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1058, n=10310, četnost 15 %; 119 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1059, n=10310, četnost 15 %; 227 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1143, n=10310, četnost 15 %; 371 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5310, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1844, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=995, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=746, předpověď 34.9 %, vyšlo 33.8 %
  40–50 %: n=587, předpověď 44.8 %, vyšlo 38.0 %
  50–60 %: n=396, předpověď 54.5 %, vyšlo 44.7 %
  60–70 %: n=250, předpověď 64.4 %, vyšlo 56.0 %
  70–80 %: n=113, předpověď 74.5 %, vyšlo 59.3 %
  80–90 %: n=69, předpověď 80.0 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6264, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1300, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=810, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=681, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=464, předpověď 44.6 %, vyšlo 43.3 %
  50–60 %: n=356, předpověď 54.7 %, vyšlo 46.6 %
  60–70 %: n=217, předpověď 64.2 %, vyšlo 55.8 %
  70–80 %: n=143, předpověď 74.4 %, vyšlo 63.6 %
  80–90 %: n=65, předpověď 84.5 %, vyšlo 80.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6264, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1300, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=810, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=681, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=464, předpověď 44.6 %, vyšlo 43.3 %
  50–60 %: n=356, předpověď 54.7 %, vyšlo 46.6 %
  60–70 %: n=217, předpověď 64.2 %, vyšlo 55.8 %
  70–80 %: n=143, předpověď 74.4 %, vyšlo 63.6 %
  80–90 %: n=65, předpověď 84.5 %, vyšlo 80.0 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1760, n=10310, četnost 54 %; 3712 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1760, n=10310, četnost 54 %; 3709 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1761, n=10310, četnost 54 %; 3699 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1768, n=10310, četnost 54 %; 3759 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1779, n=10310, četnost 54 %; 3536 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1804, n=10310, četnost 54 %; 3562 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1845, n=10310, četnost 54 %; 2612 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1905, n=10310, četnost 54 %; 3920 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1323, předpověď 4.1 %, vyšlo 2.0 %
  10–20 %: n=393, předpověď 15.3 %, vyšlo 27.7 %
  20–30 %: n=645, předpověď 25.7 %, vyšlo 36.6 %
  30–40 %: n=930, předpověď 35.4 %, vyšlo 41.2 %
  40–50 %: n=1101, předpověď 45.2 %, vyšlo 48.2 %
  50–60 %: n=1222, předpověď 55.0 %, vyšlo 53.8 %
  60–70 %: n=1160, předpověď 65.0 %, vyšlo 62.8 %
  70–80 %: n=1199, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1280, předpověď 84.7 %, vyšlo 82.8 %
  90–100 %: n=1057, předpověď 93.4 %, vyšlo 91.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1430, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=428, předpověď 15.2 %, vyšlo 32.2 %
  20–30 %: n=650, předpověď 25.2 %, vyšlo 35.7 %
  30–40 %: n=895, předpověď 35.2 %, vyšlo 41.8 %
  40–50 %: n=1067, předpověď 45.1 %, vyšlo 47.2 %
  50–60 %: n=1050, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1078, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1115, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1364, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1233, předpověď 94.4 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1430, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=428, předpověď 15.2 %, vyšlo 32.2 %
  20–30 %: n=650, předpověď 25.2 %, vyšlo 35.7 %
  30–40 %: n=895, předpověď 35.2 %, vyšlo 41.8 %
  40–50 %: n=1067, předpověď 45.1 %, vyšlo 47.2 %
  50–60 %: n=1050, předpověď 55.1 %, vyšlo 53.6 %
  60–70 %: n=1078, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1115, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1364, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1233, předpověď 94.4 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1544, n=10310, četnost 29 %; 1036 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1545, n=10310, četnost 29 %; 1049 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1546, n=10310, četnost 29 %; 1084 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1547, n=10310, četnost 29 %; 1090 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1564, n=10310, četnost 29 %; 1001 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1589, n=10310, četnost 29 %; 1066 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1596, n=10310, četnost 29 %; 672 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1688, n=10310, četnost 29 %; 1327 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2914, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1795, předpověď 15.0 %, vyšlo 15.9 %
  20–30 %: n=1212, předpověď 24.8 %, vyšlo 23.3 %
  30–40 %: n=1030, předpověď 35.0 %, vyšlo 33.2 %
  40–50 %: n=832, předpověď 44.8 %, vyšlo 40.9 %
  50–60 %: n=756, předpověď 55.1 %, vyšlo 51.9 %
  60–70 %: n=770, předpověď 64.9 %, vyšlo 61.9 %
  70–80 %: n=574, předpověď 74.6 %, vyšlo 70.2 %
  80–90 %: n=306, předpověď 84.2 %, vyšlo 74.5 %
  90–100 %: n=121, předpověď 92.7 %, vyšlo 84.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3534, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1568, předpověď 14.6 %, vyšlo 17.4 %
  20–30 %: n=1149, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=881, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=749, předpověď 44.8 %, vyšlo 44.2 %
  50–60 %: n=701, předpověď 54.9 %, vyšlo 51.5 %
  60–70 %: n=692, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=516, předpověď 74.8 %, vyšlo 69.2 %
  80–90 %: n=375, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=145, předpověď 93.2 %, vyšlo 86.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3534, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1568, předpověď 14.6 %, vyšlo 17.4 %
  20–30 %: n=1149, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=881, předpověď 34.9 %, vyšlo 34.8 %
  40–50 %: n=749, předpověď 44.8 %, vyšlo 44.2 %
  50–60 %: n=701, předpověď 54.9 %, vyšlo 51.5 %
  60–70 %: n=692, předpověď 64.9 %, vyšlo 61.4 %
  70–80 %: n=516, předpověď 74.8 %, vyšlo 69.2 %
  80–90 %: n=375, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=145, předpověď 93.2 %, vyšlo 86.2 %

## 1+ faul
- Poisson sezóna: Brier 0.2088, n=10310, četnost 53 %; 2690 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2129, n=10310, četnost 53 %; 2868 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2169, n=10310, četnost 53 %; 1640 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1282, předpověď 1.7 %, vyšlo 2.7 %
  10–20 %: n=218, předpověď 15.4 %, vyšlo 33.9 %
  20–30 %: n=361, předpověď 25.2 %, vyšlo 41.0 %
  30–40 %: n=851, předpověď 35.9 %, vyšlo 48.1 %
  40–50 %: n=1048, předpověď 45.9 %, vyšlo 54.6 %
  50–60 %: n=1936, předpověď 55.6 %, vyšlo 57.5 %
  60–70 %: n=1924, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1739, předpověď 74.6 %, vyšlo 69.1 %
  80–90 %: n=861, předpověď 83.9 %, vyšlo 77.0 %
  90–100 %: n=90, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1681, n=10310, četnost 23 %; 59 tipů ≥70 %: vyšlo 54 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1701, n=10310, četnost 23 %; 114 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1706, n=10310, četnost 23 %; 37 tipů ≥70 %: vyšlo 43 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2724, předpověď 3.4 %, vyšlo 7.5 %
  10–20 %: n=2124, předpověď 15.3 %, vyšlo 22.3 %
  20–30 %: n=1994, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1760, předpověď 34.7 %, vyšlo 31.8 %
  40–50 %: n=965, předpověď 44.8 %, vyšlo 35.9 %
  50–60 %: n=526, předpověď 54.9 %, vyšlo 43.5 %
  60–70 %: n=158, předpověď 64.5 %, vyšlo 46.2 %
  70–80 %: n=45, předpověď 73.4 %, vyšlo 51.1 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1297, n=10310, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1306, n=10310, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1308, n=10310, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4569, předpověď 3.8 %, vyšlo 11.5 %
  10–20 %: n=3391, předpověď 14.6 %, vyšlo 15.6 %
  20–30 %: n=1609, předpověď 24.3 %, vyšlo 19.8 %
  30–40 %: n=683, předpověď 33.7 %, vyšlo 19.6 %
  40–50 %: n=53, předpověď 44.6 %, vyšlo 18.9 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2936, vyšlo 64.4 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1678, vyšlo 74.1 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1544, vyšlo 71.2 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1873, vyšlo 86.1 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2940, vyšlo 84.9 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2883, vyšlo 84.8 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=399, vyšlo 59.1 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=400, vyšlo 66.0 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=247, vyšlo 70.0 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=365, vyšlo 69.0 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=357, vyšlo 69.2 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=253, vyšlo 60.1 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=180, vyšlo 67.2 % (model čekal 72.4 %)
- 2+ fauly | Poisson 60–75 %: n=191, vyšlo 48.2 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=30, vyšlo 43.3 % (model čekal 76.8 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=392, vyšlo 74.7 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=686, vyšlo 73.9 % (model čekal 83.1 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=665, vyšlo 73.8 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=263, vyšlo 55.9 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=243, vyšlo 69.5 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=74, vyšlo 70.3 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=120, vyšlo 71.7 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=118, vyšlo 72.0 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=96, vyšlo 53.1 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=50, vyšlo 58.0 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=65, vyšlo 43.1 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=385, vyšlo 72.2 %, model 68.8 % → +3.4 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1799, vyšlo 53.9 %, model 51.3 % → +2.6 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1718, vyšlo 50.8 %, model 44.9 % → +5.9 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 44.3 %, model 44.3 % → -0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2749, vyšlo 57.5 %, model 54.0 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3202, vyšlo 51.3 %, model 53.2 % → -1.9 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=581, vyšlo 47.2 %, model 49.7 % → -2.5 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 60.7 %, model 57.8 % → +2.8 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 53.8 %, model 52.9 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=385, vyšlo 36.6 %, model 38.8 % → -2.2 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2310, vyšlo 28.7 %, model 32.3 % → -3.7 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2420, vyšlo 26.6 %, model 26.1 % → +0.5 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2745, vyšlo 31.2 %, model 29.7 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3465, vyšlo 24.3 %, model 28.5 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=581, vyšlo 21.2 %, model 26.6 % → -5.4 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 33.1 %, model 32.8 % → +0.2 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 26.7 %, model 28.5 % → -1.8 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=385, vyšlo 39.5 %, model 41.3 % → -1.8 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1799, vyšlo 24.8 %, model 25.8 % → -1.0 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1718, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 21.0 %, model 23.7 % → -2.7 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2749, vyšlo 31.1 %, model 31.1 % → +0.0 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3202, vyšlo 26.2 %, model 30.7 % → -4.5 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=581, vyšlo 21.9 %, model 26.6 % → -4.8 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 35.8 %, model 36.2 % → -0.5 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 28.2 %, model 29.8 % → -1.6 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=385, vyšlo 10.9 %, model 14.5 % → -3.6 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2310, vyšlo 6.9 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2420, vyšlo 7.5 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2745, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3465, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=581, vyšlo 6.4 %, model 10.4 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 10.8 %, model 13.5 % → -2.7 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 7.6 %, model 11.1 % → -3.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=385, vyšlo 20.3 %, model 22.5 % → -2.3 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1799, vyšlo 10.7 %, model 13.9 % → -3.2 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1718, vyšlo 9.7 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 10.1 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2749, vyšlo 16.8 %, model 17.8 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3202, vyšlo 12.8 %, model 17.5 % → -4.7 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=581, vyšlo 12.0 %, model 14.8 % → -2.7 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 19.7 %, model 21.4 % → -1.7 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 14.5 %, model 16.9 % → -2.4 b.
- Gól | bývá střídán (⌀ < 70 min): n=385, vyšlo 14.8 %, model 17.2 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1851, vyšlo 15.2 %, model 22.6 % → -7.4 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2207, vyšlo 14.0 %, model 17.2 % → -3.2 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5964, vyšlo 7.3 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2745, vyšlo 12.7 %, model 14.5 % → -1.9 b.
- Gól | soupeř pouští málo (f<0,9): n=3465, vyšlo 9.1 %, model 14.0 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=581, vyšlo 8.4 %, model 12.9 % → -4.5 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=992, vyšlo 13.6 %, model 16.4 % → -2.8 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4607, vyšlo 10.6 %, model 13.9 % → -3.3 b.
