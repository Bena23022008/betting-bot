# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0882, n=9655, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0884, n=9655, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0884, n=9655, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0884, n=9655, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0898, n=9655, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0907, n=9655, četnost 11 %; 26 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0910, n=9655, četnost 11 %; 62 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0983, n=9655, četnost 11 %; 103 tipů ≥70 %: vyšlo 40 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=4999, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2203, předpověď 14.6 %, vyšlo 10.8 %
  20–30 %: n=1196, předpověď 24.8 %, vyšlo 18.7 %
  30–40 %: n=657, předpověď 34.5 %, vyšlo 25.0 %
  40–50 %: n=315, předpověď 44.4 %, vyšlo 30.2 %
  50–60 %: n=168, předpověď 54.3 %, vyšlo 43.5 %
  60–70 %: n=117, předpověď 63.8 %, vyšlo 45.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5924, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1716, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1011, předpověď 24.5 %, vyšlo 19.2 %
  30–40 %: n=511, předpověď 34.9 %, vyšlo 29.5 %
  40–50 %: n=266, předpověď 44.8 %, vyšlo 33.8 %
  50–60 %: n=140, předpověď 54.3 %, vyšlo 37.9 %
  60–70 %: n=64, předpověď 63.9 %, vyšlo 48.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5924, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1716, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1011, předpověď 24.5 %, vyšlo 19.2 %
  30–40 %: n=511, předpověď 34.9 %, vyšlo 29.5 %
  40–50 %: n=266, předpověď 44.8 %, vyšlo 33.8 %
  50–60 %: n=140, předpověď 54.3 %, vyšlo 37.9 %
  60–70 %: n=64, předpověď 63.9 %, vyšlo 48.4 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1621, n=9655, četnost 27 %; 542 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1622, n=9655, četnost 27 %; 542 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1622, n=9655, četnost 27 %; 559 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1633, n=9655, četnost 27 %; 529 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- dnešní model: Brier 0.1636, n=9655, četnost 27 %; 540 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1652, n=9655, četnost 27 %; 636 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1656, n=9655, četnost 27 %; 347 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1748, n=9655, četnost 27 %; 894 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2407, předpověď 4.5 %, vyšlo 6.5 %
  10–20 %: n=1756, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1547, předpověď 25.0 %, vyšlo 22.6 %
  30–40 %: n=1084, předpověď 34.9 %, vyšlo 30.6 %
  40–50 %: n=919, předpověď 44.9 %, vyšlo 40.3 %
  50–60 %: n=807, předpověď 54.9 %, vyšlo 50.7 %
  60–70 %: n=595, předpověď 64.9 %, vyšlo 58.7 %
  70–80 %: n=383, předpověď 74.6 %, vyšlo 65.8 %
  80–90 %: n=157, předpověď 83.8 %, vyšlo 72.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3023, předpověď 3.0 %, vyšlo 7.8 %
  10–20 %: n=1649, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1317, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1009, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=829, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=715, předpověď 54.8 %, vyšlo 52.7 %
  60–70 %: n=571, předpověď 64.6 %, vyšlo 60.2 %
  70–80 %: n=367, předpověď 74.6 %, vyšlo 62.7 %
  80–90 %: n=142, předpověď 83.4 %, vyšlo 76.1 %
  90–100 %: n=33, předpověď 92.7 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3023, předpověď 3.0 %, vyšlo 7.8 %
  10–20 %: n=1649, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1317, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1009, předpověď 34.9 %, vyšlo 33.0 %
  40–50 %: n=829, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=715, předpověď 54.8 %, vyšlo 52.7 %
  60–70 %: n=571, předpověď 64.6 %, vyšlo 60.2 %
  70–80 %: n=367, předpověď 74.6 %, vyšlo 62.7 %
  80–90 %: n=142, předpověď 83.4 %, vyšlo 76.1 %
  90–100 %: n=33, předpověď 92.7 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0651, n=9655, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0651, n=9655, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0652, n=9655, četnost 8 %; 21 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0653, n=9655, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0670, n=9655, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0680, n=9655, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0680, n=9655, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0760, n=9655, četnost 8 %; 57 tipů ≥70 %: vyšlo 49 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6326, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1622, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=846, předpověď 24.8 %, vyšlo 20.3 %
  30–40 %: n=470, předpověď 34.7 %, vyšlo 24.5 %
  40–50 %: n=255, předpověď 44.3 %, vyšlo 32.9 %
  50–60 %: n=85, předpověď 54.5 %, vyšlo 37.6 %
  60–70 %: n=32, předpověď 64.4 %, vyšlo 43.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7097, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1183, předpověď 14.4 %, vyšlo 15.3 %
  20–30 %: n=680, předpověď 24.6 %, vyšlo 22.9 %
  30–40 %: n=353, předpověď 34.7 %, vyšlo 25.2 %
  40–50 %: n=204, předpověď 44.6 %, vyšlo 32.4 %
  50–60 %: n=83, předpověď 53.8 %, vyšlo 44.6 %
  60–70 %: n=32, předpověď 64.1 %, vyšlo 43.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7097, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1183, předpověď 14.4 %, vyšlo 15.3 %
  20–30 %: n=680, předpověď 24.6 %, vyšlo 22.9 %
  30–40 %: n=353, předpověď 34.7 %, vyšlo 25.2 %
  40–50 %: n=204, předpověď 44.6 %, vyšlo 32.4 %
  50–60 %: n=83, předpověď 53.8 %, vyšlo 44.6 %
  60–70 %: n=32, předpověď 64.1 %, vyšlo 43.8 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1008, n=9655, četnost 15 %; 201 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1009, n=9655, četnost 15 %; 194 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1011, n=9655, četnost 15 %; 203 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1015, n=9655, četnost 15 %; 167 tipů ≥70 %: vyšlo 73 % (čekáno 78 %)
- dnešní model: Brier 0.1034, n=9655, četnost 15 %; 172 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1052, n=9655, četnost 15 %; 111 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1054, n=9655, četnost 15 %; 216 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1139, n=9655, četnost 15 %; 343 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=4974, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1722, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=941, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=697, předpověď 34.9 %, vyšlo 33.1 %
  40–50 %: n=546, předpověď 44.7 %, vyšlo 37.4 %
  50–60 %: n=371, předpověď 54.5 %, vyšlo 45.3 %
  60–70 %: n=232, předpověď 64.3 %, vyšlo 56.0 %
  70–80 %: n=107, předpověď 74.5 %, vyšlo 60.7 %
  80–90 %: n=65, předpověď 80.0 %, vyšlo 80.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5873, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1215, předpověď 14.6 %, vyšlo 17.1 %
  20–30 %: n=760, předpověď 24.7 %, vyšlo 25.7 %
  30–40 %: n=636, předpověď 34.9 %, vyšlo 32.5 %
  40–50 %: n=435, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=333, předpověď 54.8 %, vyšlo 47.7 %
  60–70 %: n=202, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=132, předpověď 74.4 %, vyšlo 63.6 %
  80–90 %: n=59, předpověď 84.5 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5873, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1215, předpověď 14.6 %, vyšlo 17.1 %
  20–30 %: n=760, předpověď 24.7 %, vyšlo 25.7 %
  30–40 %: n=636, předpověď 34.9 %, vyšlo 32.5 %
  40–50 %: n=435, předpověď 44.6 %, vyšlo 42.8 %
  50–60 %: n=333, předpověď 54.8 %, vyšlo 47.7 %
  60–70 %: n=202, předpověď 64.2 %, vyšlo 55.9 %
  70–80 %: n=132, předpověď 74.4 %, vyšlo 63.6 %
  80–90 %: n=59, předpověď 84.5 %, vyšlo 81.4 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=9655, četnost 54 %; 3468 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1758, n=9655, četnost 54 %; 3467 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=9655, četnost 54 %; 3455 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1767, n=9655, četnost 54 %; 3519 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1777, n=9655, četnost 54 %; 3305 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1801, n=9655, četnost 54 %; 3337 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1843, n=9655, četnost 54 %; 2420 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1907, n=9655, četnost 54 %; 3662 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1258, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=375, předpověď 15.4 %, vyšlo 27.7 %
  20–30 %: n=598, předpověď 25.8 %, vyšlo 36.6 %
  30–40 %: n=867, předpověď 35.4 %, vyšlo 41.2 %
  40–50 %: n=1012, předpověď 45.1 %, vyšlo 49.1 %
  50–60 %: n=1143, předpověď 55.1 %, vyšlo 54.0 %
  60–70 %: n=1097, předpověď 65.0 %, vyšlo 62.7 %
  70–80 %: n=1122, předpověď 75.0 %, vyšlo 74.3 %
  80–90 %: n=1204, předpověď 84.7 %, vyšlo 82.7 %
  90–100 %: n=979, předpověď 93.4 %, vyšlo 91.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1360, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=406, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=602, předpověď 25.2 %, vyšlo 35.4 %
  30–40 %: n=834, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=989, předpověď 45.1 %, vyšlo 47.7 %
  50–60 %: n=979, předpověď 55.1 %, vyšlo 54.2 %
  60–70 %: n=1017, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1042, předpověď 74.9 %, vyšlo 71.0 %
  80–90 %: n=1274, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1152, předpověď 94.3 %, vyšlo 93.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1360, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=406, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=602, předpověď 25.2 %, vyšlo 35.4 %
  30–40 %: n=834, předpověď 35.2 %, vyšlo 42.1 %
  40–50 %: n=989, předpověď 45.1 %, vyšlo 47.7 %
  50–60 %: n=979, předpověď 55.1 %, vyšlo 54.2 %
  60–70 %: n=1017, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1042, předpověď 74.9 %, vyšlo 71.0 %
  80–90 %: n=1274, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1152, předpověď 94.3 %, vyšlo 93.8 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1548, n=9655, četnost 29 %; 959 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1549, n=9655, četnost 29 %; 973 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1551, n=9655, četnost 29 %; 1009 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1552, n=9655, četnost 29 %; 1015 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1569, n=9655, četnost 29 %; 934 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1594, n=9655, četnost 29 %; 998 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1599, n=9655, četnost 29 %; 625 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1689, n=9655, četnost 29 %; 1244 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2746, předpověď 5.0 %, vyšlo 5.8 %
  10–20 %: n=1661, předpověď 15.0 %, vyšlo 16.1 %
  20–30 %: n=1133, předpověď 24.9 %, vyšlo 23.0 %
  30–40 %: n=970, předpověď 35.1 %, vyšlo 33.3 %
  40–50 %: n=773, předpověď 44.8 %, vyšlo 41.0 %
  50–60 %: n=716, předpověď 55.0 %, vyšlo 52.1 %
  60–70 %: n=722, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=534, předpověď 74.5 %, vyšlo 69.5 %
  80–90 %: n=285, předpověď 84.3 %, vyšlo 75.4 %
  90–100 %: n=115, předpověď 92.8 %, vyšlo 83.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3322, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1455, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1081, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=829, předpověď 34.9 %, vyšlo 35.1 %
  40–50 %: n=707, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=647, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=655, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=476, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=350, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=133, předpověď 93.2 %, vyšlo 87.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3322, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1455, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1081, předpověď 24.8 %, vyšlo 25.9 %
  30–40 %: n=829, předpověď 34.9 %, vyšlo 35.1 %
  40–50 %: n=707, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=647, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=655, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=476, předpověď 74.9 %, vyšlo 68.5 %
  80–90 %: n=350, předpověď 84.3 %, vyšlo 78.0 %
  90–100 %: n=133, předpověď 93.2 %, vyšlo 87.2 %

## Naše pravidla v praxi
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1741, vyšlo 85.9 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2745, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2690, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=381, vyšlo 58.8 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=370, vyšlo 64.9 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=224, vyšlo 70.5 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=336, vyšlo 69.3 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=329, vyšlo 69.3 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=236, vyšlo 58.9 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=167, vyšlo 66.5 % (model čekal 72.3 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=372, vyšlo 74.7 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=640, vyšlo 74.1 % (model čekal 83.2 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=625, vyšlo 73.9 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=248, vyšlo 54.4 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=226, vyšlo 68.6 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=71, vyšlo 70.4 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=114, vyšlo 71.9 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=113, vyšlo 71.7 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=86, vyšlo 53.5 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=47, vyšlo 57.4 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=61, vyšlo 42.6 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=358, vyšlo 72.1 %, model 69.2 % → +2.9 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1683, vyšlo 53.8 %, model 51.2 % → +2.6 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1595, vyšlo 51.2 %, model 44.9 % → +6.3 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 44.3 %, model 44.2 % → +0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2528, vyšlo 57.7 %, model 53.9 % → +3.8 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=2978, vyšlo 50.9 %, model 53.1 % → -2.2 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=358, vyšlo 36.9 %, model 38.6 % → -1.8 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2152, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2249, vyšlo 26.6 %, model 26.3 % → +0.3 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 20.2 %, model 23.1 % → -2.8 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2565, vyšlo 31.4 %, model 29.6 % → +1.8 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3279, vyšlo 23.9 %, model 28.6 % → -4.7 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=358, vyšlo 39.9 %, model 41.5 % → -1.5 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1683, vyšlo 25.0 %, model 25.7 % → -0.7 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1595, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 21.1 %, model 23.7 % → -2.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2528, vyšlo 31.0 %, model 31.2 % → -0.1 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=2978, vyšlo 26.0 %, model 30.7 % → -4.7 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=358, vyšlo 11.5 %, model 14.4 % → -3.0 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2152, vyšlo 6.9 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2249, vyšlo 7.4 %, model 9.5 % → -2.1 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 4.9 %, model 9.2 % → -4.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2565, vyšlo 9.7 %, model 11.8 % → -2.1 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3279, vyšlo 6.9 %, model 11.3 % → -4.4 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=358, vyšlo 20.9 %, model 22.6 % → -1.6 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1683, vyšlo 10.6 %, model 13.8 % → -3.2 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1595, vyšlo 9.8 %, model 11.0 % → -1.1 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2528, vyšlo 16.8 %, model 17.8 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=2978, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- Gól | bývá střídán (⌀ < 70 min): n=358, vyšlo 15.1 %, model 17.1 % → -2.0 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1740, vyšlo 15.0 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2061, vyšlo 14.3 %, model 17.3 % → -3.0 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5613, vyšlo 7.3 %, model 11.5 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2565, vyšlo 12.5 %, model 14.5 % → -2.0 b.
- Gól | soupeř pouští málo (f<0,9): n=3279, vyšlo 9.2 %, model 14.1 % → -5.0 b.
