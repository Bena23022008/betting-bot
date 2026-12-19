# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0884, n=9964, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0885, n=9964, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0885, n=9964, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0885, n=9964, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0899, n=9964, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0907, n=9964, četnost 11 %; 28 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0912, n=9964, četnost 11 %; 64 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0983, n=9964, četnost 11 %; 109 tipů ≥70 %: vyšlo 40 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5157, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2271, předpověď 14.6 %, vyšlo 10.8 %
  20–30 %: n=1241, předpověď 24.8 %, vyšlo 18.6 %
  30–40 %: n=674, předpověď 34.5 %, vyšlo 25.5 %
  40–50 %: n=327, předpověď 44.5 %, vyšlo 30.3 %
  50–60 %: n=174, předpověď 54.4 %, vyšlo 43.1 %
  60–70 %: n=120, předpověď 63.8 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6106, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1778, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1044, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=523, předpověď 34.9 %, vyšlo 29.4 %
  40–50 %: n=278, předpověď 44.9 %, vyšlo 34.2 %
  50–60 %: n=147, předpověď 54.3 %, vyšlo 37.4 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6106, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1778, předpověď 14.4 %, vyšlo 13.4 %
  20–30 %: n=1044, předpověď 24.5 %, vyšlo 19.3 %
  30–40 %: n=523, předpověď 34.9 %, vyšlo 29.4 %
  40–50 %: n=278, předpověď 44.9 %, vyšlo 34.2 %
  50–60 %: n=147, předpověď 54.3 %, vyšlo 37.4 %
  60–70 %: n=65, předpověď 63.9 %, vyšlo 49.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1627, n=9964, četnost 27 %; 563 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1628, n=9964, četnost 27 %; 562 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1628, n=9964, četnost 27 %; 581 tipů ≥70 %: vyšlo 67 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1638, n=9964, četnost 27 %; 550 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1640, n=9964, četnost 27 %; 566 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=9964, četnost 27 %; 662 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=9964, četnost 27 %; 369 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1751, n=9964, četnost 27 %; 928 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2481, předpověď 4.5 %, vyšlo 6.7 %
  10–20 %: n=1809, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1606, předpověď 25.0 %, vyšlo 22.7 %
  30–40 %: n=1114, předpověď 34.9 %, vyšlo 31.1 %
  40–50 %: n=943, předpověď 44.9 %, vyšlo 40.7 %
  50–60 %: n=830, předpověď 54.9 %, vyšlo 50.2 %
  60–70 %: n=615, předpověď 64.9 %, vyšlo 59.0 %
  70–80 %: n=399, předpověď 74.6 %, vyšlo 65.4 %
  80–90 %: n=167, předpověď 83.8 %, vyšlo 73.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3111, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1717, předpověď 14.9 %, vyšlo 18.1 %
  20–30 %: n=1356, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1039, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=851, předpověď 44.9 %, vyšlo 42.4 %
  50–60 %: n=734, předpověď 54.8 %, vyšlo 52.9 %
  60–70 %: n=593, předpověď 64.6 %, vyšlo 59.7 %
  70–80 %: n=384, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=146, předpověď 83.4 %, vyšlo 76.0 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3111, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1717, předpověď 14.9 %, vyšlo 18.1 %
  20–30 %: n=1356, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1039, předpověď 34.9 %, vyšlo 33.5 %
  40–50 %: n=851, předpověď 44.9 %, vyšlo 42.4 %
  50–60 %: n=734, předpověď 54.8 %, vyšlo 52.9 %
  60–70 %: n=593, předpověď 64.6 %, vyšlo 59.7 %
  70–80 %: n=384, předpověď 74.6 %, vyšlo 63.3 %
  80–90 %: n=146, předpověď 83.4 %, vyšlo 76.0 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0658, n=9964, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0658, n=9964, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0659, n=9964, četnost 8 %; 20 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0660, n=9964, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0677, n=9964, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0686, n=9964, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0687, n=9964, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0765, n=9964, četnost 8 %; 60 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6529, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1667, předpověď 14.5 %, vyšlo 10.4 %
  20–30 %: n=877, předpověď 24.8 %, vyšlo 21.0 %
  30–40 %: n=484, předpověď 34.7 %, vyšlo 24.0 %
  40–50 %: n=266, předpověď 44.3 %, vyšlo 33.1 %
  50–60 %: n=87, předpověď 54.4 %, vyšlo 36.8 %
  60–70 %: n=35, předpověď 64.4 %, vyšlo 45.7 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7228, předpověď 2.5 %, vyšlo 2.9 %
  10–20 %: n=1273, předpověď 14.5 %, vyšlo 15.2 %
  20–30 %: n=707, předpověď 24.5 %, vyšlo 21.2 %
  30–40 %: n=423, předpověď 34.3 %, vyšlo 30.5 %
  40–50 %: n=220, předpověď 44.3 %, vyšlo 29.1 %
  50–60 %: n=71, předpověď 54.8 %, vyšlo 43.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7324, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1215, předpověď 14.4 %, vyšlo 15.3 %
  20–30 %: n=705, předpověď 24.7 %, vyšlo 23.3 %
  30–40 %: n=368, předpověď 34.7 %, vyšlo 25.0 %
  40–50 %: n=210, předpověď 44.6 %, vyšlo 33.3 %
  50–60 %: n=86, předpověď 53.8 %, vyšlo 44.2 %
  60–70 %: n=33, předpověď 64.0 %, vyšlo 42.4 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1016, n=9964, četnost 15 %; 210 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1016, n=9964, četnost 15 %; 204 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1019, n=9964, četnost 15 %; 213 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1023, n=9964, četnost 15 %; 174 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1041, n=9964, četnost 15 %; 177 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1059, n=9964, četnost 15 %; 117 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1061, n=9964, četnost 15 %; 220 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1146, n=9964, četnost 15 %; 356 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5127, předpověď 4.9 %, vyšlo 3.9 %
  10–20 %: n=1784, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=964, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=720, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=565, předpověď 44.7 %, vyšlo 37.5 %
  50–60 %: n=385, předpověď 54.5 %, vyšlo 44.7 %
  60–70 %: n=242, předpověď 64.4 %, vyšlo 55.4 %
  70–80 %: n=110, předpověď 74.5 %, vyšlo 60.9 %
  80–90 %: n=67, předpověď 80.0 %, vyšlo 80.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6061, předpověď 2.8 %, vyšlo 4.3 %
  10–20 %: n=1251, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=783, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=655, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=451, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=342, předpověď 54.8 %, vyšlo 47.1 %
  60–70 %: n=211, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=138, předpověď 74.4 %, vyšlo 63.8 %
  80–90 %: n=62, předpověď 84.5 %, vyšlo 79.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6061, předpověď 2.8 %, vyšlo 4.3 %
  10–20 %: n=1251, předpověď 14.6 %, vyšlo 17.3 %
  20–30 %: n=783, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=655, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=451, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=342, předpověď 54.8 %, vyšlo 47.1 %
  60–70 %: n=211, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=138, předpověď 74.4 %, vyšlo 63.8 %
  80–90 %: n=62, předpověď 84.5 %, vyšlo 79.0 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=9964, četnost 54 %; 3582 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1758, n=9964, četnost 54 %; 3579 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=9964, četnost 54 %; 3567 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1765, n=9964, četnost 54 %; 3636 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1776, n=9964, četnost 54 %; 3416 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1800, n=9964, četnost 54 %; 3448 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1842, n=9964, četnost 54 %; 2519 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1905, n=9964, četnost 54 %; 3783 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1290, předpověď 4.1 %, vyšlo 2.2 %
  10–20 %: n=386, předpověď 15.4 %, vyšlo 27.7 %
  20–30 %: n=614, předpověď 25.8 %, vyšlo 36.5 %
  30–40 %: n=894, předpověď 35.4 %, vyšlo 41.3 %
  40–50 %: n=1051, předpověď 45.2 %, vyšlo 48.7 %
  50–60 %: n=1180, předpověď 55.0 %, vyšlo 54.3 %
  60–70 %: n=1133, předpověď 65.0 %, vyšlo 62.6 %
  70–80 %: n=1157, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1234, předpověď 84.7 %, vyšlo 82.7 %
  90–100 %: n=1025, předpověď 93.4 %, vyšlo 91.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1394, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=420, předpověď 15.2 %, vyšlo 32.4 %
  20–30 %: n=619, předpověď 25.2 %, vyšlo 35.1 %
  30–40 %: n=865, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=1018, předpověď 45.1 %, vyšlo 47.8 %
  50–60 %: n=1012, předpověď 55.1 %, vyšlo 54.2 %
  60–70 %: n=1054, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=1076, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1313, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1193, předpověď 94.3 %, vyšlo 93.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1394, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=420, předpověď 15.2 %, vyšlo 32.4 %
  20–30 %: n=619, předpověď 25.2 %, vyšlo 35.1 %
  30–40 %: n=865, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=1018, předpověď 45.1 %, vyšlo 47.8 %
  50–60 %: n=1012, předpověď 55.1 %, vyšlo 54.2 %
  60–70 %: n=1054, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=1076, předpověď 74.9 %, vyšlo 71.4 %
  80–90 %: n=1313, předpověď 85.2 %, vyšlo 82.7 %
  90–100 %: n=1193, předpověď 94.3 %, vyšlo 93.6 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1555, n=9964, četnost 29 %; 995 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1555, n=9964, četnost 29 %; 1010 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1557, n=9964, četnost 29 %; 1045 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1558, n=9964, četnost 29 %; 1055 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1573, n=9964, četnost 29 %; 972 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1598, n=9964, četnost 29 %; 1035 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1604, n=9964, četnost 29 %; 654 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1694, n=9964, četnost 29 %; 1288 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2824, předpověď 5.0 %, vyšlo 5.8 %
  10–20 %: n=1716, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1172, předpověď 24.9 %, vyšlo 23.4 %
  30–40 %: n=1003, předpověď 35.0 %, vyšlo 33.4 %
  40–50 %: n=802, předpověď 44.8 %, vyšlo 41.0 %
  50–60 %: n=733, předpověď 55.1 %, vyšlo 51.8 %
  60–70 %: n=742, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=554, předpověď 74.5 %, vyšlo 69.9 %
  80–90 %: n=300, předpověď 84.3 %, vyšlo 74.3 %
  90–100 %: n=118, předpověď 92.7 %, vyšlo 83.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3419, předpověď 3.4 %, vyšlo 7.1 %
  10–20 %: n=1505, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1119, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=858, předpověď 34.9 %, vyšlo 35.3 %
  40–50 %: n=725, předpověď 44.9 %, vyšlo 43.6 %
  50–60 %: n=668, předpověď 54.9 %, vyšlo 51.8 %
  60–70 %: n=675, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=492, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=362, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=141, předpověď 93.2 %, vyšlo 85.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3419, předpověď 3.4 %, vyšlo 7.1 %
  10–20 %: n=1505, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1119, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=858, předpověď 34.9 %, vyšlo 35.3 %
  40–50 %: n=725, předpověď 44.9 %, vyšlo 43.6 %
  50–60 %: n=668, předpověď 54.9 %, vyšlo 51.8 %
  60–70 %: n=675, předpověď 64.9 %, vyšlo 61.3 %
  70–80 %: n=492, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=362, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=141, předpověď 93.2 %, vyšlo 85.8 %

## 1+ faul
- Poisson sezóna: Brier 0.2085, n=9964, četnost 53 %; 2597 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2126, n=9964, četnost 53 %; 2764 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2166, n=9964, četnost 53 %; 1578 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1247, předpověď 1.7 %, vyšlo 2.6 %
  10–20 %: n=213, předpověď 15.4 %, vyšlo 33.3 %
  20–30 %: n=351, předpověď 25.1 %, vyšlo 41.0 %
  30–40 %: n=823, předpověď 35.9 %, vyšlo 47.8 %
  40–50 %: n=1006, předpověď 45.9 %, vyšlo 54.4 %
  50–60 %: n=1881, předpověď 55.6 %, vyšlo 58.0 %
  60–70 %: n=1846, předpověď 65.3 %, vyšlo 61.5 %
  70–80 %: n=1680, předpověď 74.6 %, vyšlo 69.4 %
  80–90 %: n=827, předpověď 83.9 %, vyšlo 76.8 %
  90–100 %: n=90, předpověď 92.5 %, vyšlo 81.1 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1678, n=9964, četnost 23 %; 59 tipů ≥70 %: vyšlo 54 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1698, n=9964, četnost 23 %; 112 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1703, n=9964, četnost 23 %; 36 tipů ≥70 %: vyšlo 44 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2644, předpověď 3.4 %, vyšlo 7.5 %
  10–20 %: n=2050, předpověď 15.4 %, vyšlo 22.1 %
  20–30 %: n=1923, předpověď 24.6 %, vyšlo 23.9 %
  30–40 %: n=1706, předpověď 34.7 %, vyšlo 31.7 %
  40–50 %: n=923, předpověď 44.8 %, vyšlo 36.0 %
  50–60 %: n=507, předpověď 54.9 %, vyšlo 43.8 %
  60–70 %: n=152, předpověď 64.5 %, vyšlo 44.1 %
  70–80 %: n=45, předpověď 73.4 %, vyšlo 51.1 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1296, n=9964, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1305, n=9964, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1307, n=9964, četnost 15 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4433, předpověď 3.8 %, vyšlo 11.5 %
  10–20 %: n=3272, předpověď 14.5 %, vyšlo 15.5 %
  20–30 %: n=1542, předpověď 24.3 %, vyšlo 19.6 %
  30–40 %: n=661, předpověď 33.7 %, vyšlo 19.8 %
  40–50 %: n=52, předpověď 44.6 %, vyšlo 19.2 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2830, vyšlo 64.1 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1613, vyšlo 74.2 % (model čekal 81.6 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1501, vyšlo 71.2 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1810, vyšlo 86.0 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2839, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2782, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=389, vyšlo 59.1 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=384, vyšlo 65.4 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=235, vyšlo 70.6 % (model čekal 80.6 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=352, vyšlo 69.0 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=344, vyšlo 69.2 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=241, vyšlo 59.3 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=176, vyšlo 67.6 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=185, vyšlo 46.5 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=30, vyšlo 43.3 % (model čekal 76.8 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=384, vyšlo 74.5 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=668, vyšlo 73.7 % (model čekal 83.1 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=651, vyšlo 73.6 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=253, vyšlo 54.9 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=234, vyšlo 69.2 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=73, vyšlo 71.2 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=117, vyšlo 71.8 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=115, vyšlo 72.2 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=93, vyšlo 53.8 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=49, vyšlo 59.2 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=63, vyšlo 42.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=375, vyšlo 72.5 %, model 68.9 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1736, vyšlo 53.8 %, model 51.2 % → +2.6 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1656, vyšlo 51.1 %, model 44.9 % → +6.2 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 44.2 %, model 44.2 % → -0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2612, vyšlo 57.4 %, model 54.0 % → +3.4 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3128, vyšlo 51.3 %, model 53.2 % → -1.9 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=548, vyšlo 47.4 %, model 49.2 % → -1.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 60.7 %, model 57.9 % → +2.8 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 53.9 %, model 52.9 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 36.8 %, model 38.7 % → -1.9 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2227, vyšlo 28.4 %, model 32.3 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2326, vyšlo 26.7 %, model 26.2 % → +0.4 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 20.3 %, model 23.1 % → -2.8 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2664, vyšlo 31.1 %, model 29.6 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3366, vyšlo 24.2 %, model 28.6 % → -4.4 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 21.2 %, model 26.4 % → -5.2 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 33.0 %, model 33.0 % → +0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 26.6 %, model 28.6 % → -2.1 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 39.7 %, model 41.3 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1736, vyšlo 25.2 %, model 25.8 % → -0.5 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1656, vyšlo 23.7 %, model 20.8 % → +2.9 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 21.1 %, model 23.7 % → -2.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2612, vyšlo 31.1 %, model 31.2 % → -0.1 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3128, vyšlo 26.3 %, model 30.7 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 22.3 %, model 26.3 % → -4.1 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 35.1 %, model 36.5 % → -1.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=375, vyšlo 10.9 %, model 14.4 % → -3.4 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2227, vyšlo 7.0 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2326, vyšlo 7.5 %, model 9.4 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2664, vyšlo 9.7 %, model 11.8 % → -2.1 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3366, vyšlo 7.0 %, model 11.3 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 6.2 %, model 10.4 % → -4.2 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 10.9 %, model 13.7 % → -2.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 7.5 %, model 11.2 % → -3.7 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=375, vyšlo 20.3 %, model 22.5 % → -2.2 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1736, vyšlo 10.6 %, model 13.8 % → -3.2 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1656, vyšlo 9.8 %, model 11.0 % → -1.2 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2612, vyšlo 16.8 %, model 17.9 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3128, vyšlo 12.8 %, model 17.5 % → -4.7 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 11.9 %, model 14.6 % → -2.7 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 19.3 %, model 21.6 % → -2.2 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 14.6 %, model 17.0 % → -2.4 b.
- Gól | bývá střídán (⌀ < 70 min): n=375, vyšlo 14.7 %, model 17.1 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1795, vyšlo 15.2 %, model 22.6 % → -7.4 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2133, vyšlo 14.1 %, model 17.2 % → -3.1 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5767, vyšlo 7.4 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2664, vyšlo 12.4 %, model 14.5 % → -2.1 b.
- Gól | soupeř pouští málo (f<0,9): n=3366, vyšlo 9.2 %, model 14.1 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=548, vyšlo 8.8 %, model 13.0 % → -4.2 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=946, vyšlo 13.8 %, model 16.5 % → -2.7 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4485, vyšlo 10.5 %, model 14.0 % → -3.4 b.
