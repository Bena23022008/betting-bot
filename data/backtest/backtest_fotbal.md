# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0876, n=11169, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0877, n=11169, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0878, n=11169, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0878, n=11169, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0893, n=11169, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0902, n=11169, četnost 11 %; 31 tipů ≥70 %: vyšlo 58 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0904, n=11169, četnost 11 %; 68 tipů ≥70 %: vyšlo 50 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0976, n=11169, četnost 11 %; 120 tipů ≥70 %: vyšlo 42 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5815, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2528, předpověď 14.6 %, vyšlo 10.5 %
  20–30 %: n=1386, předpověď 24.8 %, vyšlo 18.7 %
  30–40 %: n=751, předpověď 34.6 %, vyšlo 25.7 %
  40–50 %: n=366, předpověď 44.5 %, vyšlo 30.9 %
  50–60 %: n=193, předpověď 54.4 %, vyšlo 44.0 %
  60–70 %: n=130, předpověď 63.8 %, vyšlo 46.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6856, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=2002, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1144, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=591, předpověď 34.8 %, vyšlo 29.6 %
  40–50 %: n=318, předpověď 44.8 %, vyšlo 34.3 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=72, předpověď 64.0 %, vyšlo 52.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6856, předpověď 2.6 %, vyšlo 4.6 %
  10–20 %: n=2002, předpověď 14.4 %, vyšlo 12.9 %
  20–30 %: n=1144, předpověď 24.5 %, vyšlo 20.0 %
  30–40 %: n=591, předpověď 34.8 %, vyšlo 29.6 %
  40–50 %: n=318, předpověď 44.8 %, vyšlo 34.3 %
  50–60 %: n=162, předpověď 54.3 %, vyšlo 38.3 %
  60–70 %: n=72, předpověď 64.0 %, vyšlo 52.8 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1624, n=11169, četnost 27 %; 621 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1624, n=11169, četnost 27 %; 641 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1625, n=11169, četnost 27 %; 621 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1634, n=11169, četnost 27 %; 609 tipů ≥70 %: vyšlo 70 % (čekáno 77 %)
- dnešní model: Brier 0.1637, n=11169, četnost 27 %; 624 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1652, n=11169, četnost 27 %; 730 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1657, n=11169, četnost 27 %; 423 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1753, n=11169, četnost 27 %; 1038 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2776, předpověď 4.6 %, vyšlo 7.0 %
  10–20 %: n=2047, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1789, předpověď 25.0 %, vyšlo 22.1 %
  30–40 %: n=1254, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=1050, předpověď 44.9 %, vyšlo 41.1 %
  50–60 %: n=933, předpověď 54.9 %, vyšlo 50.4 %
  60–70 %: n=696, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=438, předpověď 74.6 %, vyšlo 65.3 %
  80–90 %: n=186, předpověď 83.7 %, vyšlo 74.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3484, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1931, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1525, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=1155, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=956, předpověď 44.9 %, vyšlo 43.0 %
  50–60 %: n=825, předpověď 54.8 %, vyšlo 53.1 %
  60–70 %: n=672, předpověď 64.5 %, vyšlo 59.4 %
  70–80 %: n=424, předpověď 74.6 %, vyšlo 66.0 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3484, předpověď 3.0 %, vyšlo 8.1 %
  10–20 %: n=1931, předpověď 14.9 %, vyšlo 17.8 %
  20–30 %: n=1525, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=1155, předpověď 34.9 %, vyšlo 33.2 %
  40–50 %: n=956, předpověď 44.9 %, vyšlo 43.0 %
  50–60 %: n=825, předpověď 54.8 %, vyšlo 53.1 %
  60–70 %: n=672, předpověď 64.5 %, vyšlo 59.4 %
  70–80 %: n=424, předpověď 74.6 %, vyšlo 66.0 %
  80–90 %: n=161, předpověď 83.6 %, vyšlo 75.8 %
  90–100 %: n=36, předpověď 92.6 %, vyšlo 91.7 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0656, n=11169, četnost 8 %; 24 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0657, n=11169, četnost 8 %; 22 tipů ≥70 %: vyšlo 68 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0657, n=11169, četnost 8 %; 18 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0657, n=11169, četnost 8 %; 26 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=11169, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=11169, četnost 8 %; 23 tipů ≥70 %: vyšlo 61 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0687, n=11169, četnost 8 %; 13 tipů ≥70 %: vyšlo 77 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0764, n=11169, četnost 8 %; 70 tipů ≥70 %: vyšlo 49 % (čekáno 78 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=7335, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1863, předpověď 14.5 %, vyšlo 10.6 %
  20–30 %: n=980, předpověď 24.8 %, vyšlo 21.1 %
  30–40 %: n=546, předpověď 34.6 %, vyšlo 24.5 %
  40–50 %: n=289, předpověď 44.3 %, vyšlo 33.2 %
  50–60 %: n=95, předpověď 54.5 %, vyšlo 38.9 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8214, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1355, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=804, předpověď 24.6 %, vyšlo 22.5 %
  30–40 %: n=410, předpověď 34.7 %, vyšlo 26.3 %
  40–50 %: n=225, předpověď 44.6 %, vyšlo 35.6 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=8214, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1355, předpověď 14.4 %, vyšlo 15.7 %
  20–30 %: n=804, předpověď 24.6 %, vyšlo 22.5 %
  30–40 %: n=410, předpověď 34.7 %, vyšlo 26.3 %
  40–50 %: n=225, předpověď 44.6 %, vyšlo 35.6 %
  50–60 %: n=98, předpověď 53.7 %, vyšlo 42.9 %
  60–70 %: n=39, předpověď 64.3 %, vyšlo 41.0 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1008, n=11169, četnost 15 %; 231 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1009, n=11169, četnost 15 %; 226 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1010, n=11169, četnost 15 %; 233 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1019, n=11169, četnost 15 %; 190 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1037, n=11169, četnost 15 %; 197 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1055, n=11169, četnost 15 %; 131 tipů ≥70 %: vyšlo 70 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1055, n=11169, četnost 15 %; 239 tipů ≥70 %: vyšlo 64 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1147, n=11169, četnost 15 %; 404 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5748, předpověď 4.8 %, vyšlo 3.8 %
  10–20 %: n=1997, předpověď 14.5 %, vyšlo 11.7 %
  20–30 %: n=1080, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=796, předpověď 34.9 %, vyšlo 34.0 %
  40–50 %: n=651, předpověď 44.7 %, vyšlo 37.6 %
  50–60 %: n=435, předpověď 54.5 %, vyšlo 45.7 %
  60–70 %: n=265, předpověď 64.3 %, vyšlo 55.5 %
  70–80 %: n=123, předpověď 74.4 %, vyšlo 57.7 %
  80–90 %: n=74, předpověď 80.0 %, vyšlo 79.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6778, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1406, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=880, předpověď 24.8 %, vyšlo 25.3 %
  30–40 %: n=725, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=516, předpověď 44.6 %, vyšlo 42.6 %
  50–60 %: n=393, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=240, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6778, předpověď 2.8 %, vyšlo 4.2 %
  10–20 %: n=1406, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=880, předpověď 24.8 %, vyšlo 25.3 %
  30–40 %: n=725, předpověď 34.9 %, vyšlo 32.7 %
  40–50 %: n=516, předpověď 44.6 %, vyšlo 42.6 %
  50–60 %: n=393, předpověď 54.7 %, vyšlo 48.1 %
  60–70 %: n=240, předpověď 64.3 %, vyšlo 56.2 %
  70–80 %: n=151, předpověď 74.4 %, vyšlo 62.9 %
  80–90 %: n=69, předpověď 84.6 %, vyšlo 81.2 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1754, n=11169, četnost 54 %; 4031 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1755, n=11169, četnost 54 %; 4031 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1755, n=11169, četnost 54 %; 4020 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1764, n=11169, četnost 54 %; 4076 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1774, n=11169, četnost 54 %; 3833 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1798, n=11169, četnost 54 %; 3854 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1839, n=11169, četnost 54 %; 2865 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1903, n=11169, četnost 54 %; 4265 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1426, předpověď 4.0 %, vyšlo 2.0 %
  10–20 %: n=413, předpověď 15.3 %, vyšlo 27.6 %
  20–30 %: n=694, předpověď 25.7 %, vyšlo 36.9 %
  30–40 %: n=1018, předpověď 35.3 %, vyšlo 41.1 %
  40–50 %: n=1197, předpověď 45.2 %, vyšlo 47.5 %
  50–60 %: n=1331, předpověď 55.0 %, vyšlo 53.7 %
  60–70 %: n=1257, předpověď 65.0 %, vyšlo 63.1 %
  70–80 %: n=1290, předpověď 75.0 %, vyšlo 74.2 %
  80–90 %: n=1391, předpověď 84.8 %, vyšlo 83.1 %
  90–100 %: n=1152, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1532, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=450, předpověď 15.2 %, vyšlo 32.7 %
  20–30 %: n=726, předpověď 25.3 %, vyšlo 35.0 %
  30–40 %: n=964, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1152, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1141, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1173, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1211, předpověď 75.0 %, vyšlo 71.8 %
  80–90 %: n=1463, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1357, předpověď 94.3 %, vyšlo 93.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1532, předpověď 1.7 %, vyšlo 3.4 %
  10–20 %: n=450, předpověď 15.2 %, vyšlo 32.7 %
  20–30 %: n=726, předpověď 25.3 %, vyšlo 35.0 %
  30–40 %: n=964, předpověď 35.2 %, vyšlo 41.6 %
  40–50 %: n=1152, předpověď 45.1 %, vyšlo 46.9 %
  50–60 %: n=1141, předpověď 55.1 %, vyšlo 53.5 %
  60–70 %: n=1173, předpověď 65.0 %, vyšlo 60.7 %
  70–80 %: n=1211, předpověď 75.0 %, vyšlo 71.8 %
  80–90 %: n=1463, předpověď 85.2 %, vyšlo 82.6 %
  90–100 %: n=1357, předpověď 94.3 %, vyšlo 93.6 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1545, n=11169, četnost 29 %; 1138 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1546, n=11169, četnost 29 %; 1182 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1547, n=11169, četnost 29 %; 1152 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1552, n=11169, četnost 29 %; 1184 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1568, n=11169, četnost 29 %; 1088 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1591, n=11169, četnost 29 %; 1154 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1602, n=11169, četnost 29 %; 744 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1695, n=11169, četnost 29 %; 1441 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=3140, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1944, předpověď 15.0 %, vyšlo 15.7 %
  20–30 %: n=1337, předpověď 24.9 %, vyšlo 23.5 %
  30–40 %: n=1112, předpověď 35.0 %, vyšlo 33.6 %
  40–50 %: n=900, předpověď 44.9 %, vyšlo 41.2 %
  50–60 %: n=814, předpověď 55.0 %, vyšlo 51.8 %
  60–70 %: n=834, předpověď 64.9 %, vyšlo 61.8 %
  70–80 %: n=630, předpověď 74.6 %, vyšlo 69.4 %
  80–90 %: n=332, předpověď 84.3 %, vyšlo 75.0 %
  90–100 %: n=126, předpověď 92.7 %, vyšlo 84.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3814, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1695, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=1253, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=956, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=816, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=753, předpověď 54.9 %, vyšlo 51.0 %
  60–70 %: n=744, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=581, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=402, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=155, předpověď 93.2 %, vyšlo 87.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3814, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1695, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=1253, předpověď 24.8 %, vyšlo 26.1 %
  30–40 %: n=956, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=816, předpověď 44.9 %, vyšlo 45.2 %
  50–60 %: n=753, předpověď 54.9 %, vyšlo 51.0 %
  60–70 %: n=744, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=581, předpověď 74.9 %, vyšlo 69.7 %
  80–90 %: n=402, předpověď 84.3 %, vyšlo 78.1 %
  90–100 %: n=155, předpověď 93.2 %, vyšlo 87.1 %

## 1+ faul
- Poisson sezóna: Brier 0.2088, n=11169, četnost 53 %; 2929 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2127, n=11169, četnost 53 %; 3128 tipů ≥70 %: vyšlo 70 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2168, n=11169, četnost 53 %; 1813 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1377, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=230, předpověď 15.5 %, vyšlo 33.5 %
  20–30 %: n=387, předpověď 25.2 %, vyšlo 40.3 %
  30–40 %: n=913, předpověď 36.0 %, vyšlo 48.1 %
  40–50 %: n=1147, předpověď 45.9 %, vyšlo 54.3 %
  50–60 %: n=2096, předpověď 55.6 %, vyšlo 57.3 %
  60–70 %: n=2090, předpověď 65.2 %, vyšlo 62.2 %
  70–80 %: n=1899, předpověď 74.6 %, vyšlo 68.9 %
  80–90 %: n=933, předpověď 83.9 %, vyšlo 77.4 %
  90–100 %: n=97, předpověď 92.4 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1678, n=11169, četnost 23 %; 64 tipů ≥70 %: vyšlo 56 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1701, n=11169, četnost 23 %; 126 tipů ≥70 %: vyšlo 49 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1709, n=11169, četnost 23 %; 42 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2921, předpověď 3.4 %, vyšlo 7.4 %
  10–20 %: n=2311, předpověď 15.3 %, vyšlo 22.0 %
  20–30 %: n=2171, předpověď 24.6 %, vyšlo 23.8 %
  30–40 %: n=1899, předpověď 34.7 %, vyšlo 31.9 %
  40–50 %: n=1054, předpověď 44.7 %, vyšlo 36.8 %
  50–60 %: n=574, předpověď 54.9 %, vyšlo 43.7 %
  60–70 %: n=175, předpověď 64.5 %, vyšlo 45.1 %
  70–80 %: n=50, předpověď 73.3 %, vyšlo 54.0 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1302, n=11169, četnost 15 %; žádné ≥70 %
- hit rate sezóna: Brier 0.1312, n=11169, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
- hit rate posl. 10: Brier 0.1313, n=11169, četnost 15 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4935, předpověď 3.9 %, vyšlo 11.6 %
  10–20 %: n=3664, předpověď 14.6 %, vyšlo 15.7 %
  20–30 %: n=1762, předpověď 24.3 %, vyšlo 19.5 %
  30–40 %: n=743, předpověď 33.8 %, vyšlo 19.8 %
  40–50 %: n=58, předpověď 44.6 %, vyšlo 20.7 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3187, vyšlo 64.2 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1832, vyšlo 74.3 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1671, vyšlo 71.3 % (model čekal 78.7 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=2045, vyšlo 86.2 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3184, vyšlo 85.1 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=3122, vyšlo 85.1 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=436, vyšlo 59.6 % (model čekal 66.4 %)
- 1+ střela | safe filtr a model 70–75 %: n=442, vyšlo 66.1 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=264, vyšlo 69.7 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=390, vyšlo 69.7 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=382, vyšlo 69.9 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=275, vyšlo 61.5 % (model čekal 66.5 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=195, vyšlo 66.7 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=213, vyšlo 47.9 % (model čekal 65.9 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=429, vyšlo 74.8 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=749, vyšlo 73.7 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=725, vyšlo 73.7 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=287, vyšlo 55.1 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=260, vyšlo 68.8 % (model čekal 72.5 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=81, vyšlo 69.1 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=128, vyšlo 70.3 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=126, vyšlo 70.6 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=107, vyšlo 52.3 % (model čekal 66.0 %)
- 3+ střely | safe filtr a model 70–75 %: n=55, vyšlo 58.2 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=71, vyšlo 46.5 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=422, vyšlo 72.5 %, model 68.9 % → +3.6 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1964, vyšlo 53.7 %, model 51.9 % → +1.8 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1881, vyšlo 50.9 %, model 45.0 % → +5.9 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 44.2 %, model 44.4 % → -0.2 b.
- 1+ střela | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 53.8 %, model 53.2 % → +0.6 b.
- 1+ střela | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=1824, vyšlo 84.6 %, model 86.8 % → -2.2 b.
- 1+ střela | safe filtr a 12+ startů a model ≥ 75 %: n=1219, vyšlo 85.6 %, model 87.2 % → -1.5 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=3001, vyšlo 57.8 %, model 54.1 % → +3.7 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3389, vyšlo 51.1 %, model 53.2 % → -2.1 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=654, vyšlo 46.6 %, model 50.1 % → -3.5 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 60.6 %, model 58.1 % → +2.5 b.
- 1+ střela | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 65.1 %, model 61.4 % → +3.7 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 53.9 %, model 53.0 % → +0.8 b.
- 1+ střela | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 54.7 %, model 53.7 % → +1.0 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=422, vyšlo 36.0 %, model 38.7 % → -2.6 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2530, vyšlo 28.4 %, model 32.3 % → -3.9 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2643, vyšlo 26.7 %, model 25.8 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 20.4 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 26.9 %, model 28.6 % → -1.7 b.
- 1+ střela na bránu | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=253, vyšlo 70.8 %, model 80.8 % → -10.0 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2998, vyšlo 31.2 %, model 29.7 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3742, vyšlo 24.3 %, model 28.5 % → -4.3 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.1 %, model 26.9 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 33.7 %, model 33.0 % → +0.7 b.
- 1+ střela na bránu | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 32.7 %, model 32.9 % → -0.3 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 26.9 %, model 28.5 % → -1.6 b.
- 1+ střela na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 27.1 %, model 29.7 % → -2.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=422, vyšlo 39.8 %, model 41.4 % → -1.6 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1964, vyšlo 24.9 %, model 26.2 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1881, vyšlo 23.8 %, model 20.8 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 21.1 %, model 23.8 % → -2.6 b.
- 2+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 28.7 %, model 30.1 % → -1.5 b.
- 2+ střely | safe filtr + 70 % startů 75+ min + nestřídán brzy: n=500, vyšlo 75.0 %, model 83.7 % → -8.7 b.
- 2+ střely | safe filtr a 12+ startů a model ≥ 75 %: n=297, vyšlo 76.8 %, model 83.4 % → -6.6 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=3001, vyšlo 31.7 %, model 31.1 % → +0.6 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3389, vyšlo 25.9 %, model 30.6 % → -4.7 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 21.3 %, model 27.1 % → -5.9 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 36.4 %, model 36.4 % → +0.1 b.
- 2+ střely | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 37.4 %, model 35.0 % → +2.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 28.3 %, model 29.8 % → -1.5 b.
- 2+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 29.3 %, model 32.2 % → -2.9 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=422, vyšlo 10.7 %, model 14.3 % → -3.6 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2530, vyšlo 7.0 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2643, vyšlo 7.3 %, model 9.2 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 5.0 %, model 9.1 % → -4.1 b.
- 2+ střely na bránu | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 7.8 %, model 11.1 % → -3.3 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2998, vyšlo 9.8 %, model 11.8 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3742, vyšlo 6.9 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=654, vyšlo 6.7 %, model 10.5 % → -3.8 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 11.5 %, model 13.6 % → -2.1 b.
- 2+ střely na bránu | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 10.3 %, model 12.2 % → -2.0 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 7.4 %, model 11.1 % → -3.7 b.
- 2+ střely na bránu | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 8.3 %, model 12.3 % → -4.0 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=422, vyšlo 20.1 %, model 22.6 % → -2.4 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1964, vyšlo 10.5 %, model 14.0 % → -3.6 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1881, vyšlo 9.6 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 14.6 %, model 17.1 % → -2.5 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=3001, vyšlo 17.3 %, model 17.8 % → -0.5 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3389, vyšlo 12.5 %, model 17.5 % → -5.0 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=654, vyšlo 11.9 %, model 15.1 % → -3.2 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 20.2 %, model 21.4 % → -1.2 b.
- 3+ střely | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 18.8 %, model 19.5 % → -0.7 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 14.3 %, model 16.9 % → -2.6 b.
- 3+ střely | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 14.7 %, model 18.8 % → -4.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=422, vyšlo 14.7 %, model 16.9 % → -2.2 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1998, vyšlo 14.9 %, model 22.6 % → -7.6 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2426, vyšlo 14.1 %, model 17.0 % → -2.9 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6419, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | odpočatý: od minulého startu ≥ 6 dní: n=7429, vyšlo 10.6 %, model 13.9 % → -3.3 b.
- Gól | soupeř pouští hodně (f>1,1): n=2998, vyšlo 12.7 %, model 14.5 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=3742, vyšlo 8.9 %, model 13.9 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=654, vyšlo 8.3 %, model 12.9 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1081, vyšlo 14.1 %, model 16.5 % → -2.5 b.
- Gól | v posl. 3 startech střídán před 60. min: n=1208, vyšlo 14.1 %, model 15.5 % → -1.4 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=5063, vyšlo 10.5 %, model 13.9 % → -3.3 b.
- Gól | únava: od minulého startu ≤ 3 dny: n=1407, vyšlo 11.8 %, model 14.9 % → -3.1 b.
