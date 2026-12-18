# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0884, n=9916, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0885, n=9916, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0885, n=9916, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0885, n=9916, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0899, n=9916, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0907, n=9916, četnost 11 %; 28 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0912, n=9916, četnost 11 %; 64 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0983, n=9916, četnost 11 %; 109 tipů ≥70 %: vyšlo 40 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5134, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2259, předpověď 14.6 %, vyšlo 10.8 %
  20–30 %: n=1235, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=671, předpověď 34.5 %, vyšlo 25.5 %
  40–50 %: n=325, předpověď 44.5 %, vyšlo 30.2 %
  50–60 %: n=172, předpověď 54.3 %, vyšlo 43.6 %
  60–70 %: n=120, předpověď 63.8 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6079, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1768, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1040, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=521, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=276, předpověď 44.9 %, vyšlo 33.7 %
  50–60 %: n=145, předpověď 54.3 %, vyšlo 37.9 %
  60–70 %: n=64, předpověď 64.0 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6079, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1768, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1040, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=521, předpověď 34.9 %, vyšlo 29.6 %
  40–50 %: n=276, předpověď 44.9 %, vyšlo 33.7 %
  50–60 %: n=145, předpověď 54.3 %, vyšlo 37.9 %
  60–70 %: n=64, předpověď 64.0 %, vyšlo 50.0 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1628, n=9916, četnost 27 %; 557 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1628, n=9916, četnost 27 %; 556 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1629, n=9916, četnost 27 %; 575 tipů ≥70 %: vyšlo 67 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1639, n=9916, četnost 27 %; 545 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- dnešní model: Brier 0.1641, n=9916, četnost 27 %; 561 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1657, n=9916, četnost 27 %; 657 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=9916, četnost 27 %; 366 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1751, n=9916, četnost 27 %; 923 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2470, předpověď 4.5 %, vyšlo 6.7 %
  10–20 %: n=1801, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1599, předpověď 25.0 %, vyšlo 22.7 %
  30–40 %: n=1109, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=936, předpověď 44.9 %, vyšlo 40.7 %
  50–60 %: n=827, předpověď 54.9 %, vyšlo 50.3 %
  60–70 %: n=613, předpověď 64.9 %, vyšlo 59.1 %
  70–80 %: n=397, předpověď 74.6 %, vyšlo 65.7 %
  80–90 %: n=164, předpověď 83.8 %, vyšlo 73.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3096, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1710, předpověď 14.9 %, vyšlo 18.1 %
  20–30 %: n=1354, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1030, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 42.4 %
  50–60 %: n=732, předpověď 54.8 %, vyšlo 52.7 %
  60–70 %: n=593, předpověď 64.6 %, vyšlo 59.9 %
  70–80 %: n=381, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=143, předpověď 83.4 %, vyšlo 76.2 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3096, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1710, předpověď 14.9 %, vyšlo 18.1 %
  20–30 %: n=1354, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1030, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=844, předpověď 44.9 %, vyšlo 42.4 %
  50–60 %: n=732, předpověď 54.8 %, vyšlo 52.7 %
  60–70 %: n=593, předpověď 64.6 %, vyšlo 59.9 %
  70–80 %: n=381, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=143, předpověď 83.4 %, vyšlo 76.2 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0657, n=9916, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0657, n=9916, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=9916, četnost 8 %; 21 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0659, n=9916, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=9916, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=9916, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0686, n=9916, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0764, n=9916, četnost 8 %; 60 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6498, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1657, předpověď 14.5 %, vyšlo 10.4 %
  20–30 %: n=875, předpověď 24.8 %, vyšlo 20.9 %
  30–40 %: n=482, předpověď 34.7 %, vyšlo 23.9 %
  40–50 %: n=265, předpověď 44.3 %, vyšlo 32.8 %
  50–60 %: n=85, předpověď 54.4 %, vyšlo 37.6 %
  60–70 %: n=35, předpověď 64.4 %, vyšlo 45.7 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7197, předpověď 2.5 %, vyšlo 2.9 %
  10–20 %: n=1262, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=706, předpověď 24.5 %, vyšlo 21.2 %
  30–40 %: n=422, předpověď 34.3 %, vyšlo 30.6 %
  40–50 %: n=218, předpověď 44.3 %, vyšlo 28.4 %
  50–60 %: n=69, předpověď 54.6 %, vyšlo 44.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7290, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1208, předpověď 14.4 %, vyšlo 15.2 %
  20–30 %: n=703, předpověď 24.7 %, vyšlo 23.3 %
  30–40 %: n=367, předpověď 34.7 %, vyšlo 25.1 %
  40–50 %: n=209, předpověď 44.6 %, vyšlo 33.0 %
  50–60 %: n=84, předpověď 53.8 %, vyšlo 44.0 %
  60–70 %: n=32, předpověď 64.1 %, vyšlo 43.8 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1014, n=9916, četnost 15 %; 206 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1015, n=9916, četnost 15 %; 200 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1017, n=9916, četnost 15 %; 209 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1021, n=9916, četnost 15 %; 171 tipů ≥70 %: vyšlo 74 % (čekáno 78 %)
- dnešní model: Brier 0.1040, n=9916, četnost 15 %; 175 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1058, n=9916, četnost 15 %; 115 tipů ≥70 %: vyšlo 74 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1060, n=9916, četnost 15 %; 219 tipů ≥70 %: vyšlo 66 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1146, n=9916, četnost 15 %; 354 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5108, předpověď 4.9 %, vyšlo 3.9 %
  10–20 %: n=1774, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=960, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=711, předpověď 34.9 %, vyšlo 33.3 %
  40–50 %: n=565, předpověď 44.7 %, vyšlo 37.3 %
  50–60 %: n=384, předpověď 54.5 %, vyšlo 44.8 %
  60–70 %: n=239, předpověď 64.4 %, vyšlo 55.6 %
  70–80 %: n=108, předpověď 74.5 %, vyšlo 62.0 %
  80–90 %: n=67, předpověď 80.0 %, vyšlo 80.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6034, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1248, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=777, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=654, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=445, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=341, předpověď 54.7 %, vyšlo 47.2 %
  60–70 %: n=211, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=136, předpověď 74.4 %, vyšlo 64.0 %
  80–90 %: n=60, předpověď 84.4 %, vyšlo 81.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6034, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1248, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=777, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=654, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=445, předpověď 44.6 %, vyšlo 42.9 %
  50–60 %: n=341, předpověď 54.7 %, vyšlo 47.2 %
  60–70 %: n=211, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=136, předpověď 74.4 %, vyšlo 64.0 %
  80–90 %: n=60, předpověď 84.4 %, vyšlo 81.7 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=9916, četnost 54 %; 3562 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1758, n=9916, četnost 54 %; 3558 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=9916, četnost 54 %; 3545 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=9916, četnost 54 %; 3616 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=9916, četnost 54 %; 3396 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1800, n=9916, četnost 54 %; 3431 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1843, n=9916, četnost 54 %; 2502 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1905, n=9916, četnost 54 %; 3763 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1285, předpověď 4.1 %, vyšlo 2.2 %
  10–20 %: n=384, předpověď 15.3 %, vyšlo 27.6 %
  20–30 %: n=611, předpověď 25.8 %, vyšlo 36.5 %
  30–40 %: n=893, předpověď 35.4 %, vyšlo 41.3 %
  40–50 %: n=1047, předpověď 45.2 %, vyšlo 48.9 %
  50–60 %: n=1172, předpověď 55.0 %, vyšlo 54.4 %
  60–70 %: n=1128, předpověď 65.0 %, vyšlo 62.9 %
  70–80 %: n=1150, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1230, předpověď 84.7 %, vyšlo 82.8 %
  90–100 %: n=1016, předpověď 93.4 %, vyšlo 91.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1389, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=416, předpověď 15.2 %, vyšlo 32.2 %
  20–30 %: n=618, předpověď 25.2 %, vyšlo 35.1 %
  30–40 %: n=865, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=1013, předpověď 45.1 %, vyšlo 48.1 %
  50–60 %: n=1006, předpověď 55.1 %, vyšlo 54.3 %
  60–70 %: n=1047, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=1073, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1307, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1182, předpověď 94.3 %, vyšlo 93.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1389, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=416, předpověď 15.2 %, vyšlo 32.2 %
  20–30 %: n=618, předpověď 25.2 %, vyšlo 35.1 %
  30–40 %: n=865, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=1013, předpověď 45.1 %, vyšlo 48.1 %
  50–60 %: n=1006, předpověď 55.1 %, vyšlo 54.3 %
  60–70 %: n=1047, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=1073, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1307, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1182, předpověď 94.3 %, vyšlo 93.6 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1555, n=9916, četnost 29 %; 986 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1556, n=9916, četnost 29 %; 1001 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1557, n=9916, četnost 29 %; 1036 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1558, n=9916, četnost 29 %; 1050 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1574, n=9916, četnost 29 %; 967 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1598, n=9916, četnost 29 %; 1030 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1604, n=9916, četnost 29 %; 650 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1695, n=9916, četnost 29 %; 1282 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2813, předpověď 5.0 %, vyšlo 5.8 %
  10–20 %: n=1708, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1166, předpověď 24.9 %, vyšlo 23.4 %
  30–40 %: n=1000, předpověď 35.0 %, vyšlo 33.5 %
  40–50 %: n=796, předpověď 44.8 %, vyšlo 41.0 %
  50–60 %: n=727, předpověď 55.1 %, vyšlo 51.9 %
  60–70 %: n=739, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=553, předpověď 74.5 %, vyšlo 69.8 %
  80–90 %: n=297, předpověď 84.3 %, vyšlo 75.1 %
  90–100 %: n=117, předpověď 92.7 %, vyšlo 83.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3407, předpověď 3.4 %, vyšlo 7.2 %
  10–20 %: n=1499, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1111, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=854, předpověď 34.9 %, vyšlo 35.4 %
  40–50 %: n=724, předpověď 44.9 %, vyšlo 43.6 %
  50–60 %: n=664, předpověď 54.9 %, vyšlo 52.0 %
  60–70 %: n=671, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=489, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=360, předpověď 84.3 %, vyšlo 78.3 %
  90–100 %: n=137, předpověď 93.2 %, vyšlo 86.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3407, předpověď 3.4 %, vyšlo 7.2 %
  10–20 %: n=1499, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1111, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=854, předpověď 34.9 %, vyšlo 35.4 %
  40–50 %: n=724, předpověď 44.9 %, vyšlo 43.6 %
  50–60 %: n=664, předpověď 54.9 %, vyšlo 52.0 %
  60–70 %: n=671, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=489, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=360, předpověď 84.3 %, vyšlo 78.3 %
  90–100 %: n=137, předpověď 93.2 %, vyšlo 86.9 %

## 1+ faul
- Poisson sezóna: Brier 0.2086, n=9916, četnost 53 %; 2581 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=9916, četnost 53 %; 2748 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2167, n=9916, četnost 53 %; 1565 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1242, předpověď 1.7 %, vyšlo 2.6 %
  10–20 %: n=210, předpověď 15.4 %, vyšlo 33.8 %
  20–30 %: n=348, předpověď 25.1 %, vyšlo 41.4 %
  30–40 %: n=818, předpověď 35.9 %, vyšlo 47.9 %
  40–50 %: n=1003, předpověď 45.9 %, vyšlo 54.5 %
  50–60 %: n=1875, předpověď 55.6 %, vyšlo 58.0 %
  60–70 %: n=1839, předpověď 65.3 %, vyšlo 61.6 %
  70–80 %: n=1667, předpověď 74.6 %, vyšlo 69.3 %
  80–90 %: n=824, předpověď 83.9 %, vyšlo 76.7 %
  90–100 %: n=90, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1679, n=9916, četnost 23 %; 59 tipů ≥70 %: vyšlo 54 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1699, n=9916, četnost 23 %; 112 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1704, n=9916, četnost 23 %; 36 tipů ≥70 %: vyšlo 44 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2628, předpověď 3.4 %, vyšlo 7.5 %
  10–20 %: n=2042, předpověď 15.3 %, vyšlo 22.2 %
  20–30 %: n=1919, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1693, předpověď 34.7 %, vyšlo 31.5 %
  40–50 %: n=919, předpověď 44.8 %, vyšlo 35.9 %
  50–60 %: n=505, předpověď 54.9 %, vyšlo 43.8 %
  60–70 %: n=151, předpověď 64.5 %, vyšlo 44.4 %
  70–80 %: n=45, předpověď 73.4 %, vyšlo 51.1 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1298, n=9916, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1307, n=9916, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1309, n=9916, četnost 15 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4414, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3254, předpověď 14.5 %, vyšlo 15.5 %
  20–30 %: n=1537, předpověď 24.3 %, vyšlo 19.7 %
  30–40 %: n=656, předpověď 33.7 %, vyšlo 19.8 %
  40–50 %: n=51, předpověď 44.5 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2814, vyšlo 64.0 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1606, vyšlo 74.2 % (model čekal 81.6 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1491, vyšlo 71.2 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1798, vyšlo 85.9 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2822, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2765, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=389, vyšlo 59.1 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=382, vyšlo 65.2 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=233, vyšlo 70.8 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=347, vyšlo 69.2 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=340, vyšlo 69.1 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=241, vyšlo 59.3 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=176, vyšlo 67.6 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=184, vyšlo 46.7 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=30, vyšlo 43.3 % (model čekal 76.8 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=382, vyšlo 74.6 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=663, vyšlo 73.9 % (model čekal 83.1 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=647, vyšlo 73.7 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=252, vyšlo 54.8 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=234, vyšlo 69.2 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=73, vyšlo 71.2 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=116, vyšlo 72.4 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=115, vyšlo 72.2 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=91, vyšlo 53.8 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=49, vyšlo 59.2 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=63, vyšlo 42.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=375, vyšlo 72.5 %, model 68.9 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1728, vyšlo 53.9 %, model 51.2 % → +2.6 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1650, vyšlo 51.2 %, model 44.9 % → +6.3 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 44.2 %, model 44.2 % → +0.0 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2586, vyšlo 57.5 %, model 54.0 % → +3.6 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3112, vyšlo 51.4 %, model 53.2 % → -1.9 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=548, vyšlo 47.4 %, model 49.2 % → -1.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 60.7 %, model 57.9 % → +2.8 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 54.0 %, model 52.9 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 36.8 %, model 38.7 % → -1.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2212, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2318, vyšlo 26.6 %, model 26.2 % → +0.4 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 20.3 %, model 23.0 % → -2.8 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2655, vyšlo 31.2 %, model 29.6 % → +1.6 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3359, vyšlo 24.2 %, model 28.6 % → -4.4 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 21.2 %, model 26.4 % → -5.2 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 33.0 %, model 33.0 % → +0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 26.6 %, model 28.6 % → -2.0 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 39.7 %, model 41.3 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1728, vyšlo 25.2 %, model 25.8 % → -0.5 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1650, vyšlo 23.8 %, model 20.9 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 21.2 %, model 23.7 % → -2.5 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2586, vyšlo 31.1 %, model 31.2 % → -0.1 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3112, vyšlo 26.4 %, model 30.8 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 22.3 %, model 26.3 % → -4.1 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 35.1 %, model 36.5 % → -1.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 28.4 %, model 29.9 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 10.9 %, model 14.4 % → -3.4 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2212, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2318, vyšlo 7.4 %, model 9.4 % → -2.0 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2655, vyšlo 9.8 %, model 11.8 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3359, vyšlo 7.0 %, model 11.3 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 6.2 %, model 10.4 % → -4.2 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 10.9 %, model 13.7 % → -2.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 7.5 %, model 11.2 % → -3.7 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 20.3 %, model 22.5 % → -2.2 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1728, vyšlo 10.6 %, model 13.8 % → -3.2 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1650, vyšlo 9.8 %, model 11.0 % → -1.2 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2586, vyšlo 16.9 %, model 17.8 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3112, vyšlo 12.8 %, model 17.5 % → -4.7 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 11.9 %, model 14.6 % → -2.7 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 19.3 %, model 21.6 % → -2.2 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 14.6 %, model 17.0 % → -2.4 b.
- Gól | bývá střídán (⌀ < 70 min): n=375, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1782, vyšlo 15.1 %, model 22.6 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2125, vyšlo 14.2 %, model 17.2 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5737, vyšlo 7.4 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2655, vyšlo 12.5 %, model 14.5 % → -2.0 b.
- Gól | soupeř pouští málo (f<0,9): n=3359, vyšlo 9.2 %, model 14.1 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=548, vyšlo 8.8 %, model 13.0 % → -4.2 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 13.8 %, model 16.5 % → -2.7 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4460, vyšlo 10.6 %, model 14.0 % → -3.4 b.
