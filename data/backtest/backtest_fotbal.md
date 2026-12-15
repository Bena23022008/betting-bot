# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0882, n=9761, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0884, n=9761, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0884, n=9761, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0884, n=9761, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- dnešní model: Brier 0.0898, n=9761, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0906, n=9761, četnost 11 %; 27 tipů ≥70 %: vyšlo 56 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0910, n=9761, četnost 11 %; 64 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0982, n=9761, četnost 11 %; 107 tipů ≥70 %: vyšlo 41 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5054, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2224, předpověď 14.6 %, vyšlo 10.7 %
  20–30 %: n=1211, předpověď 24.8 %, vyšlo 18.8 %
  30–40 %: n=662, předpověď 34.5 %, vyšlo 24.9 %
  40–50 %: n=321, předpověď 44.4 %, vyšlo 30.5 %
  50–60 %: n=169, předpověď 54.3 %, vyšlo 43.8 %
  60–70 %: n=120, předpověď 63.8 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5986, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1736, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1025, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=513, předpověď 34.9 %, vyšlo 29.4 %
  40–50 %: n=272, předpověď 44.9 %, vyšlo 33.8 %
  50–60 %: n=141, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5986, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1736, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1025, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=513, předpověď 34.9 %, vyšlo 29.4 %
  40–50 %: n=272, předpověď 44.9 %, vyšlo 33.8 %
  50–60 %: n=141, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1623, n=9761, četnost 27 %; 549 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1624, n=9761, četnost 27 %; 565 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1624, n=9761, četnost 27 %; 549 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1634, n=9761, četnost 27 %; 535 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1637, n=9761, četnost 27 %; 547 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1653, n=9761, četnost 27 %; 644 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1658, n=9761, četnost 27 %; 353 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1748, n=9761, četnost 27 %; 907 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2435, předpověď 4.5 %, vyšlo 6.7 %
  10–20 %: n=1775, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1566, předpověď 25.0 %, vyšlo 22.6 %
  30–40 %: n=1092, předpověď 34.9 %, vyšlo 30.8 %
  40–50 %: n=928, předpověď 44.9 %, vyšlo 40.5 %
  50–60 %: n=815, předpověď 54.9 %, vyšlo 50.6 %
  60–70 %: n=603, předpověď 64.9 %, vyšlo 58.9 %
  70–80 %: n=387, předpověď 74.6 %, vyšlo 65.9 %
  80–90 %: n=160, předpověď 83.8 %, vyšlo 73.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3054, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1675, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1329, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1022, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=833, předpověď 45.0 %, vyšlo 42.4 %
  50–60 %: n=720, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=579, předpověď 64.6 %, vyšlo 60.3 %
  70–80 %: n=372, předpověď 74.5 %, vyšlo 62.6 %
  80–90 %: n=144, předpověď 83.4 %, vyšlo 76.4 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3054, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1675, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1329, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1022, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=833, předpověď 45.0 %, vyšlo 42.4 %
  50–60 %: n=720, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=579, předpověď 64.6 %, vyšlo 60.3 %
  70–80 %: n=372, předpověď 74.5 %, vyšlo 62.6 %
  80–90 %: n=144, předpověď 83.4 %, vyšlo 76.4 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0652, n=9761, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0652, n=9761, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0653, n=9761, četnost 8 %; 21 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0654, n=9761, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0671, n=9761, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0680, n=9761, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0681, n=9761, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0760, n=9761, četnost 8 %; 59 tipů ≥70 %: vyšlo 51 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6397, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1635, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=859, předpověď 24.8 %, vyšlo 20.7 %
  30–40 %: n=474, předpověď 34.7 %, vyšlo 24.3 %
  40–50 %: n=258, předpověď 44.3 %, vyšlo 32.9 %
  50–60 %: n=85, předpověď 54.4 %, vyšlo 37.6 %
  60–70 %: n=34, předpověď 64.5 %, vyšlo 47.1 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7086, předpověď 2.5 %, vyšlo 2.9 %
  10–20 %: n=1245, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=693, předpověď 24.5 %, vyšlo 21.2 %
  30–40 %: n=414, předpověď 34.3 %, vyšlo 31.2 %
  40–50 %: n=214, předpověď 44.3 %, vyšlo 28.0 %
  50–60 %: n=67, předpověď 54.7 %, vyšlo 46.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7177, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1191, předpověď 14.4 %, vyšlo 15.4 %
  20–30 %: n=692, předpověď 24.7 %, vyšlo 23.3 %
  30–40 %: n=356, předpověď 34.7 %, vyšlo 25.0 %
  40–50 %: n=205, předpověď 44.6 %, vyšlo 32.7 %
  50–60 %: n=85, předpověď 53.8 %, vyšlo 45.9 %
  60–70 %: n=32, předpověď 64.1 %, vyšlo 43.8 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1013, n=9761, četnost 15 %; 202 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1014, n=9761, četnost 15 %; 195 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1016, n=9761, četnost 15 %; 204 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1020, n=9761, četnost 15 %; 169 tipů ≥70 %: vyšlo 73 % (čekáno 78 %)
- dnešní model: Brier 0.1039, n=9761, četnost 15 %; 172 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1057, n=9761, četnost 15 %; 112 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1059, n=9761, četnost 15 %; 217 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1144, n=9761, četnost 15 %; 348 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5027, předpověď 4.9 %, vyšlo 3.9 %
  10–20 %: n=1743, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=951, předpověď 24.7 %, vyšlo 23.2 %
  30–40 %: n=704, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=553, předpověď 44.7 %, vyšlo 37.4 %
  50–60 %: n=375, předpověď 54.5 %, vyšlo 45.1 %
  60–70 %: n=236, předpověď 64.4 %, vyšlo 55.5 %
  70–80 %: n=106, předpověď 74.6 %, vyšlo 61.3 %
  80–90 %: n=66, předpověď 80.0 %, vyšlo 80.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5937, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1233, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=768, předpověď 24.7 %, vyšlo 25.7 %
  30–40 %: n=641, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=437, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=339, předpověď 54.7 %, vyšlo 47.5 %
  60–70 %: n=204, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=133, předpověď 74.4 %, vyšlo 63.9 %
  80–90 %: n=59, předpověď 84.4 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5937, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1233, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=768, předpověď 24.7 %, vyšlo 25.7 %
  30–40 %: n=641, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=437, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=339, předpověď 54.7 %, vyšlo 47.5 %
  60–70 %: n=204, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=133, předpověď 74.4 %, vyšlo 63.9 %
  80–90 %: n=59, předpověď 84.4 %, vyšlo 81.4 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1756, n=9761, četnost 54 %; 3506 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1757, n=9761, četnost 54 %; 3504 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1757, n=9761, četnost 54 %; 3494 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1766, n=9761, četnost 54 %; 3557 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1777, n=9761, četnost 54 %; 3342 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1801, n=9761, četnost 54 %; 3375 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1844, n=9761, četnost 54 %; 2454 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1908, n=9761, četnost 54 %; 3702 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1268, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=381, předpověď 15.3 %, vyšlo 27.8 %
  20–30 %: n=606, předpověď 25.8 %, vyšlo 36.6 %
  30–40 %: n=874, předpověď 35.4 %, vyšlo 41.3 %
  40–50 %: n=1026, předpověď 45.2 %, vyšlo 49.1 %
  50–60 %: n=1156, předpověď 55.1 %, vyšlo 54.2 %
  60–70 %: n=1108, předpověď 65.0 %, vyšlo 62.6 %
  70–80 %: n=1135, předpověď 75.0 %, vyšlo 74.5 %
  80–90 %: n=1215, předpověď 84.7 %, vyšlo 82.7 %
  90–100 %: n=992, předpověď 93.4 %, vyšlo 91.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1373, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=413, předpověď 15.2 %, vyšlo 32.0 %
  20–30 %: n=608, předpověď 25.2 %, vyšlo 35.2 %
  30–40 %: n=841, předpověď 35.2 %, vyšlo 42.3 %
  40–50 %: n=1004, předpověď 45.1 %, vyšlo 47.8 %
  50–60 %: n=992, předpověď 55.1 %, vyšlo 54.3 %
  60–70 %: n=1024, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1057, předpověď 74.9 %, vyšlo 71.1 %
  80–90 %: n=1288, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1161, předpověď 94.3 %, vyšlo 93.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1373, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=413, předpověď 15.2 %, vyšlo 32.0 %
  20–30 %: n=608, předpověď 25.2 %, vyšlo 35.2 %
  30–40 %: n=841, předpověď 35.2 %, vyšlo 42.3 %
  40–50 %: n=1004, předpověď 45.1 %, vyšlo 47.8 %
  50–60 %: n=992, předpověď 55.1 %, vyšlo 54.3 %
  60–70 %: n=1024, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1057, předpověď 74.9 %, vyšlo 71.1 %
  80–90 %: n=1288, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1161, předpověď 94.3 %, vyšlo 93.7 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1551, n=9761, četnost 29 %; 969 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1552, n=9761, četnost 29 %; 984 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1554, n=9761, četnost 29 %; 1017 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1555, n=9761, četnost 29 %; 1027 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1571, n=9761, četnost 29 %; 945 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1596, n=9761, četnost 29 %; 1009 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1601, n=9761, četnost 29 %; 633 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1692, n=9761, četnost 29 %; 1256 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2773, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1681, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1148, předpověď 24.9 %, vyšlo 23.3 %
  30–40 %: n=981, předpověď 35.1 %, vyšlo 33.3 %
  40–50 %: n=785, předpověď 44.8 %, vyšlo 41.3 %
  50–60 %: n=719, předpověď 55.1 %, vyšlo 52.3 %
  60–70 %: n=729, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=542, předpověď 74.5 %, vyšlo 69.4 %
  80–90 %: n=287, předpověď 84.3 %, vyšlo 75.6 %
  90–100 %: n=116, předpověď 92.7 %, vyšlo 83.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3357, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1475, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1091, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=838, předpověď 34.9 %, vyšlo 35.2 %
  40–50 %: n=715, předpověď 44.9 %, vyšlo 43.8 %
  50–60 %: n=655, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=661, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=482, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=353, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=134, předpověď 93.2 %, vyšlo 87.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3357, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1475, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1091, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=838, předpověď 34.9 %, vyšlo 35.2 %
  40–50 %: n=715, předpověď 44.9 %, vyšlo 43.8 %
  50–60 %: n=655, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=661, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=482, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=353, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=134, předpověď 93.2 %, vyšlo 87.3 %

## Naše pravidla v praxi
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1764, vyšlo 85.9 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2776, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2720, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=382, vyšlo 58.6 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=374, vyšlo 65.2 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=227, vyšlo 70.9 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=341, vyšlo 69.5 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=334, vyšlo 69.5 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=239, vyšlo 59.0 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=169, vyšlo 66.9 % (model čekal 72.3 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=374, vyšlo 74.9 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=647, vyšlo 74.0 % (model čekal 83.2 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=631, vyšlo 73.9 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=249, vyšlo 54.2 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=230, vyšlo 68.7 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=72, vyšlo 70.8 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=115, vyšlo 72.2 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=114, vyšlo 71.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=89, vyšlo 52.8 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=47, vyšlo 57.4 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=63, vyšlo 42.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=364, vyšlo 72.3 %, model 69.2 % → +3.1 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1702, vyšlo 53.8 %, model 51.2 % → +2.6 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1617, vyšlo 51.3 %, model 44.8 % → +6.4 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 44.3 %, model 44.2 % → +0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2551, vyšlo 57.9 %, model 54.0 % → +3.9 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3050, vyšlo 51.0 %, model 53.1 % → -2.1 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=364, vyšlo 36.5 %, model 38.7 % → -2.2 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2174, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2277, vyšlo 26.5 %, model 26.3 % → +0.2 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 20.2 %, model 23.0 % → -2.8 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2596, vyšlo 31.4 %, model 29.6 % → +1.7 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3316, vyšlo 24.1 %, model 28.6 % → -4.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=364, vyšlo 39.8 %, model 41.5 % → -1.7 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1702, vyšlo 25.0 %, model 25.7 % → -0.7 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1617, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 21.2 %, model 23.7 % → -2.5 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2551, vyšlo 31.2 %, model 31.2 % → -0.0 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3050, vyšlo 26.0 %, model 30.7 % → -4.7 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=364, vyšlo 11.3 %, model 14.5 % → -3.2 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2174, vyšlo 6.9 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2277, vyšlo 7.4 %, model 9.4 % → -2.0 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 4.9 %, model 9.2 % → -4.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2596, vyšlo 9.8 %, model 11.8 % → -2.1 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3316, vyšlo 6.9 %, model 11.3 % → -4.3 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=364, vyšlo 20.6 %, model 22.7 % → -2.1 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1702, vyšlo 10.5 %, model 13.8 % → -3.3 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1617, vyšlo 10.0 %, model 11.0 % → -1.0 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2551, vyšlo 16.9 %, model 17.9 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3050, vyšlo 12.6 %, model 17.5 % → -4.9 b.
- Gól | bývá střídán (⌀ < 70 min): n=364, vyšlo 14.8 %, model 17.1 % → -2.3 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1760, vyšlo 15.0 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2084, vyšlo 14.2 %, model 17.2 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5656, vyšlo 7.3 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2596, vyšlo 12.4 %, model 14.5 % → -2.1 b.
- Gól | soupeř pouští málo (f<0,9): n=3316, vyšlo 9.3 %, model 14.2 % → -4.9 b.
