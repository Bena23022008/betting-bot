# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0881, n=10546, četnost 11 %; 24 tipů ≥70 %: vyšlo 75 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0882, n=10546, četnost 11 %; 23 tipů ≥70 %: vyšlo 78 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0882, n=10546, četnost 11 %; 28 tipů ≥70 %: vyšlo 68 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0883, n=10546, četnost 11 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní model: Brier 0.0896, n=10546, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0905, n=10546, četnost 11 %; 29 tipů ≥70 %: vyšlo 55 % (čekáno 79 %)
- hit rate sezóna: Brier 0.0908, n=10546, četnost 11 %; 66 tipů ≥70 %: vyšlo 48 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0980, n=10546, četnost 11 %; 115 tipů ≥70 %: vyšlo 41 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5476, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2402, předpověď 14.6 %, vyšlo 10.7 %
  20–30 %: n=1297, předpověď 24.8 %, vyšlo 18.5 %
  30–40 %: n=711, předpověď 34.5 %, vyšlo 25.5 %
  40–50 %: n=352, předpověď 44.5 %, vyšlo 31.2 %
  50–60 %: n=183, předpověď 54.4 %, vyšlo 43.2 %
  60–70 %: n=125, předpověď 63.8 %, vyšlo 45.6 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6470, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1888, předpověď 14.4 %, vyšlo 13.2 %
  20–30 %: n=1087, předpověď 24.5 %, vyšlo 19.7 %
  30–40 %: n=556, předpověď 34.8 %, vyšlo 29.1 %
  40–50 %: n=304, předpověď 44.9 %, vyšlo 34.9 %
  50–60 %: n=151, předpověď 54.5 %, vyšlo 38.4 %
  60–70 %: n=66, předpověď 64.0 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6470, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1888, předpověď 14.4 %, vyšlo 13.2 %
  20–30 %: n=1087, předpověď 24.5 %, vyšlo 19.7 %
  30–40 %: n=556, předpověď 34.8 %, vyšlo 29.1 %
  40–50 %: n=304, předpověď 44.9 %, vyšlo 34.9 %
  50–60 %: n=151, předpověď 54.5 %, vyšlo 38.4 %
  60–70 %: n=66, předpověď 64.0 %, vyšlo 50.0 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1628, n=10546, četnost 27 %; 595 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1629, n=10546, četnost 27 %; 594 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1629, n=10546, četnost 27 %; 613 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1637, n=10546, četnost 27 %; 580 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1640, n=10546, četnost 27 %; 597 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1655, n=10546, četnost 27 %; 695 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1661, n=10546, četnost 27 %; 397 tipů ≥70 %: vyšlo 67 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1754, n=10546, četnost 27 %; 993 tipů ≥70 %: vyšlo 62 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2625, předpověď 4.6 %, vyšlo 6.9 %
  10–20 %: n=1922, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=1697, předpověď 25.0 %, vyšlo 22.4 %
  30–40 %: n=1182, předpověď 34.9 %, vyšlo 31.0 %
  40–50 %: n=990, předpověď 44.9 %, vyšlo 40.6 %
  50–60 %: n=882, předpověď 54.9 %, vyšlo 50.3 %
  60–70 %: n=651, předpověď 64.9 %, vyšlo 60.2 %
  70–80 %: n=418, předpověď 74.6 %, vyšlo 65.3 %
  80–90 %: n=179, předpověď 83.7 %, vyšlo 74.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3295, předpověď 3.0 %, vyšlo 8.2 %
  10–20 %: n=1818, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1434, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1102, předpověď 34.9 %, vyšlo 33.4 %
  40–50 %: n=908, předpověď 44.9 %, vyšlo 42.8 %
  50–60 %: n=768, předpověď 54.9 %, vyšlo 53.0 %
  60–70 %: n=626, předpověď 64.6 %, vyšlo 59.3 %
  70–80 %: n=409, předpověď 74.6 %, vyšlo 65.0 %
  80–90 %: n=151, předpověď 83.6 %, vyšlo 75.5 %
  90–100 %: n=35, předpověď 92.5 %, vyšlo 91.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3295, předpověď 3.0 %, vyšlo 8.2 %
  10–20 %: n=1818, předpověď 14.9 %, vyšlo 17.9 %
  20–30 %: n=1434, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1102, předpověď 34.9 %, vyšlo 33.4 %
  40–50 %: n=908, předpověď 44.9 %, vyšlo 42.8 %
  50–60 %: n=768, předpověď 54.9 %, vyšlo 53.0 %
  60–70 %: n=626, předpověď 64.6 %, vyšlo 59.3 %
  70–80 %: n=409, předpověď 74.6 %, vyšlo 65.0 %
  80–90 %: n=151, předpověď 83.6 %, vyšlo 75.5 %
  90–100 %: n=35, předpověď 92.5 %, vyšlo 91.4 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0660, n=10546, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0660, n=10546, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0660, n=10546, četnost 8 %; 21 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0661, n=10546, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0679, n=10546, četnost 8 %; 20 tipů ≥70 %: vyšlo 65 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0688, n=10546, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0689, n=10546, četnost 8 %; 11 tipů ≥70 %: vyšlo 82 % (čekáno 78 %)
- hit rate posl. 5: Brier 0.0767, n=10546, četnost 8 %; 65 tipů ≥70 %: vyšlo 48 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=6930, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1745, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=927, předpověď 24.8 %, vyšlo 21.1 %
  30–40 %: n=517, předpověď 34.7 %, vyšlo 24.6 %
  40–50 %: n=278, předpověď 44.3 %, vyšlo 32.4 %
  50–60 %: n=91, předpověď 54.5 %, vyšlo 38.5 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 44.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7760, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1276, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=749, předpověď 24.6 %, vyšlo 22.7 %
  30–40 %: n=389, předpověď 34.7 %, vyšlo 25.2 %
  40–50 %: n=221, předpověď 44.6 %, vyšlo 35.3 %
  50–60 %: n=90, předpověď 53.7 %, vyšlo 43.3 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 42.1 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7760, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1276, předpověď 14.4 %, vyšlo 15.8 %
  20–30 %: n=749, předpověď 24.6 %, vyšlo 22.7 %
  30–40 %: n=389, předpověď 34.7 %, vyšlo 25.2 %
  40–50 %: n=221, předpověď 44.6 %, vyšlo 35.3 %
  50–60 %: n=90, předpověď 53.7 %, vyšlo 43.3 %
  60–70 %: n=38, předpověď 64.3 %, vyšlo 42.1 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1013, n=10546, četnost 15 %; 220 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1014, n=10546, četnost 15 %; 216 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1015, n=10546, četnost 15 %; 221 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1020, n=10546, četnost 15 %; 180 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1038, n=10546, četnost 15 %; 186 tipů ≥70 %: vyšlo 67 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1058, n=10546, četnost 15 %; 123 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1058, n=10546, četnost 15 %; 230 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1145, n=10546, četnost 15 %; 381 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5430, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1890, předpověď 14.5 %, vyšlo 11.8 %
  20–30 %: n=1013, předpověď 24.7 %, vyšlo 22.8 %
  30–40 %: n=759, předpověď 34.9 %, vyšlo 34.0 %
  40–50 %: n=609, předpověď 44.7 %, vyšlo 38.1 %
  50–60 %: n=405, předpověď 54.5 %, vyšlo 44.7 %
  60–70 %: n=254, předpověď 64.4 %, vyšlo 55.5 %
  70–80 %: n=116, předpověď 74.4 %, vyšlo 58.6 %
  80–90 %: n=70, předpověď 80.0 %, vyšlo 81.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6403, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1334, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=828, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=692, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=479, předpověď 44.6 %, vyšlo 43.2 %
  50–60 %: n=365, předpověď 54.7 %, vyšlo 47.4 %
  60–70 %: n=225, předpověď 64.2 %, vyšlo 55.6 %
  70–80 %: n=144, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=66, předpověď 84.5 %, vyšlo 80.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6403, předpověď 2.7 %, vyšlo 4.3 %
  10–20 %: n=1334, předpověď 14.6 %, vyšlo 16.9 %
  20–30 %: n=828, předpověď 24.8 %, vyšlo 25.8 %
  30–40 %: n=692, předpověď 34.9 %, vyšlo 32.9 %
  40–50 %: n=479, předpověď 44.6 %, vyšlo 43.2 %
  50–60 %: n=365, předpověď 54.7 %, vyšlo 47.4 %
  60–70 %: n=225, předpověď 64.2 %, vyšlo 55.6 %
  70–80 %: n=144, předpověď 74.4 %, vyšlo 63.2 %
  80–90 %: n=66, předpověď 84.5 %, vyšlo 80.3 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1761, n=10546, četnost 54 %; 3801 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1762, n=10546, četnost 54 %; 3797 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1762, n=10546, četnost 54 %; 3788 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1770, n=10546, četnost 54 %; 3842 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1780, n=10546, četnost 54 %; 3619 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1804, n=10546, četnost 54 %; 3645 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1845, n=10546, četnost 54 %; 2687 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1908, n=10546, četnost 54 %; 4018 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1352, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=399, předpověď 15.3 %, vyšlo 27.8 %
  20–30 %: n=657, předpověď 25.7 %, vyšlo 36.4 %
  30–40 %: n=951, předpověď 35.3 %, vyšlo 41.4 %
  40–50 %: n=1130, předpověď 45.2 %, vyšlo 48.1 %
  50–60 %: n=1250, předpověď 55.0 %, vyšlo 53.6 %
  60–70 %: n=1188, předpověď 65.0 %, vyšlo 62.9 %
  70–80 %: n=1226, předpověď 75.0 %, vyšlo 74.1 %
  80–90 %: n=1310, předpověď 84.7 %, vyšlo 82.7 %
  90–100 %: n=1083, předpověď 93.4 %, vyšlo 92.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1459, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=434, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=671, předpověď 25.2 %, vyšlo 35.5 %
  30–40 %: n=916, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1090, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1067, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1108, předpověď 64.9 %, vyšlo 60.3 %
  70–80 %: n=1143, předpověď 74.9 %, vyšlo 71.6 %
  80–90 %: n=1390, předpověď 85.2 %, vyšlo 82.4 %
  90–100 %: n=1268, předpověď 94.3 %, vyšlo 93.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1459, předpověď 1.7 %, vyšlo 3.6 %
  10–20 %: n=434, předpověď 15.2 %, vyšlo 32.3 %
  20–30 %: n=671, předpověď 25.2 %, vyšlo 35.5 %
  30–40 %: n=916, předpověď 35.2 %, vyšlo 41.9 %
  40–50 %: n=1090, předpověď 45.1 %, vyšlo 47.3 %
  50–60 %: n=1067, předpověď 55.1 %, vyšlo 53.3 %
  60–70 %: n=1108, předpověď 64.9 %, vyšlo 60.3 %
  70–80 %: n=1143, předpověď 74.9 %, vyšlo 71.6 %
  80–90 %: n=1390, předpověď 85.2 %, vyšlo 82.4 %
  90–100 %: n=1268, předpověď 94.3 %, vyšlo 93.8 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1545, n=10546, četnost 29 %; 1062 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1546, n=10546, četnost 29 %; 1077 tipů ≥70 %: vyšlo 75 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1547, n=10546, četnost 29 %; 1114 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1549, n=10546, četnost 29 %; 1115 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1567, n=10546, četnost 29 %; 1026 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1591, n=10546, četnost 29 %; 1091 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1599, n=10546, četnost 29 %; 697 tipů ≥70 %: vyšlo 72 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1692, n=10546, četnost 29 %; 1365 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2976, předpověď 5.0 %, vyšlo 5.7 %
  10–20 %: n=1832, předpověď 15.0 %, vyšlo 16.0 %
  20–30 %: n=1249, předpověď 24.8 %, vyšlo 23.3 %
  30–40 %: n=1053, předpověď 35.0 %, vyšlo 33.1 %
  40–50 %: n=847, předpověď 44.8 %, vyšlo 41.0 %
  50–60 %: n=772, předpověď 55.1 %, vyšlo 51.8 %
  60–70 %: n=791, předpověď 64.9 %, vyšlo 61.7 %
  70–80 %: n=592, předpověď 74.6 %, vyšlo 69.8 %
  80–90 %: n=312, předpověď 84.2 %, vyšlo 74.7 %
  90–100 %: n=122, předpověď 92.7 %, vyšlo 84.4 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3613, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1594, předpověď 14.6 %, vyšlo 17.5 %
  20–30 %: n=1182, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=910, předpověď 34.9 %, vyšlo 35.1 %
  40–50 %: n=761, předpověď 44.8 %, vyšlo 44.3 %
  50–60 %: n=716, předpověď 54.9 %, vyšlo 51.1 %
  60–70 %: n=708, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=531, předpověď 74.8 %, vyšlo 69.5 %
  80–90 %: n=385, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=146, předpověď 93.2 %, vyšlo 86.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3613, předpověď 3.4 %, vyšlo 7.0 %
  10–20 %: n=1594, předpověď 14.6 %, vyšlo 17.5 %
  20–30 %: n=1182, předpověď 24.8 %, vyšlo 25.7 %
  30–40 %: n=910, předpověď 34.9 %, vyšlo 35.1 %
  40–50 %: n=761, předpověď 44.8 %, vyšlo 44.3 %
  50–60 %: n=716, předpověď 54.9 %, vyšlo 51.1 %
  60–70 %: n=708, předpověď 64.9 %, vyšlo 60.9 %
  70–80 %: n=531, předpověď 74.8 %, vyšlo 69.5 %
  80–90 %: n=385, předpověď 84.3 %, vyšlo 78.4 %
  90–100 %: n=146, předpověď 93.2 %, vyšlo 86.3 %

## 1+ faul
- Poisson sezóna: Brier 0.2089, n=10546, četnost 53 %; 2761 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2130, n=10546, četnost 53 %; 2938 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2169, n=10546, četnost 53 %; 1688 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1308, předpověď 1.7 %, vyšlo 2.8 %
  10–20 %: n=224, předpověď 15.5 %, vyšlo 33.5 %
  20–30 %: n=364, předpověď 25.2 %, vyšlo 40.9 %
  30–40 %: n=871, předpověď 35.9 %, vyšlo 48.1 %
  40–50 %: n=1074, předpověď 45.8 %, vyšlo 54.6 %
  50–60 %: n=1976, předpověď 55.6 %, vyšlo 57.7 %
  60–70 %: n=1968, předpověď 65.2 %, vyšlo 62.1 %
  70–80 %: n=1789, předpověď 74.6 %, vyšlo 69.1 %
  80–90 %: n=881, předpověď 83.9 %, vyšlo 77.0 %
  90–100 %: n=91, předpověď 92.5 %, vyšlo 81.3 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1682, n=10546, četnost 23 %; 60 tipů ≥70 %: vyšlo 55 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1703, n=10546, četnost 23 %; 116 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1708, n=10546, četnost 23 %; 38 tipů ≥70 %: vyšlo 45 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2780, předpověď 3.4 %, vyšlo 7.4 %
  10–20 %: n=2168, předpověď 15.3 %, vyšlo 22.4 %
  20–30 %: n=2044, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1804, předpověď 34.7 %, vyšlo 31.7 %
  40–50 %: n=987, předpověď 44.8 %, vyšlo 36.3 %
  50–60 %: n=540, předpověď 54.9 %, vyšlo 43.3 %
  60–70 %: n=163, předpověď 64.5 %, vyšlo 46.0 %
  70–80 %: n=46, předpověď 73.5 %, vyšlo 52.2 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1293, n=10546, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1304, n=10546, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1305, n=10546, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 74 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4677, předpověď 3.8 %, vyšlo 11.5 %
  10–20 %: n=3459, předpověď 14.6 %, vyšlo 15.5 %
  20–30 %: n=1647, předpověď 24.3 %, vyšlo 19.6 %
  30–40 %: n=704, předpověď 33.7 %, vyšlo 19.9 %
  40–50 %: n=54, předpověď 44.6 %, vyšlo 18.5 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=3012, vyšlo 64.3 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1717, vyšlo 74.1 % (model čekal 81.5 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1577, vyšlo 71.1 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1925, vyšlo 86.0 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=3007, vyšlo 85.0 % (model čekal 86.4 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2949, vyšlo 84.9 % (model čekal 86.6 %)
- 1+ střela | safe filtr a model 62–70 %: n=410, vyšlo 59.0 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=414, vyšlo 65.5 % (model čekal 72.6 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=252, vyšlo 70.2 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=372, vyšlo 69.4 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=364, vyšlo 69.5 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=263, vyšlo 60.8 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=186, vyšlo 67.2 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=197, vyšlo 48.2 % (model čekal 65.8 %)
- 2+ fauly | hit rate sezóna ≥ 80 % a 8+ startů: n=31, vyšlo 45.2 % (model čekal 76.5 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=401, vyšlo 74.8 % (model čekal 84.8 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=705, vyšlo 73.9 % (model čekal 83.0 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=683, vyšlo 73.8 % (model čekal 83.2 %)
- 2+ střely | safe filtr a model 62–70 %: n=274, vyšlo 55.5 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=247, vyšlo 68.8 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=75, vyšlo 70.7 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=122, vyšlo 71.3 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=120, vyšlo 71.7 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=98, vyšlo 53.1 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=51, vyšlo 58.8 % (model čekal 72.4 %)
- Gól | safe filtr a model 62–70 %: n=67, vyšlo 44.8 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=393, vyšlo 71.5 %, model 68.8 % → +2.7 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1837, vyšlo 53.6 %, model 51.5 % → +2.1 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1758, vyšlo 50.8 %, model 44.8 % → +6.0 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 44.2 %, model 44.4 % → -0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2794, vyšlo 57.5 %, model 54.0 % → +3.5 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3263, vyšlo 51.2 %, model 53.2 % → -2.0 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=604, vyšlo 47.0 %, model 50.0 % → -3.0 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 60.6 %, model 58.0 % → +2.6 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 53.9 %, model 52.9 % → +0.9 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=393, vyšlo 36.1 %, model 38.6 % → -2.5 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2367, vyšlo 28.6 %, model 32.4 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2486, vyšlo 26.7 %, model 25.9 % → +0.8 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 20.4 %, model 23.1 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2815, vyšlo 31.3 %, model 29.8 % → +1.5 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3544, vyšlo 24.4 %, model 28.5 % → -4.2 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=604, vyšlo 20.9 %, model 26.7 % → -5.8 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 33.4 %, model 33.0 % → +0.3 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 26.9 %, model 28.5 % → -1.6 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=393, vyšlo 38.9 %, model 41.1 % → -2.2 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1837, vyšlo 24.7 %, model 26.0 % → -1.3 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1758, vyšlo 23.8 %, model 20.7 % → +3.1 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 21.1 %, model 23.8 % → -2.8 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2794, vyšlo 31.1 %, model 31.1 % → +0.0 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3263, vyšlo 26.1 %, model 30.7 % → -4.6 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=604, vyšlo 21.7 %, model 26.9 % → -5.2 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 35.8 %, model 36.5 % → -0.6 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 28.2 %, model 29.8 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=393, vyšlo 10.7 %, model 14.4 % → -3.7 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2367, vyšlo 7.0 %, model 11.5 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2486, vyšlo 7.4 %, model 9.3 % → -1.9 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2815, vyšlo 9.9 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3544, vyšlo 7.0 %, model 11.2 % → -4.2 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=604, vyšlo 6.5 %, model 10.4 % → -4.0 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 11.0 %, model 13.6 % → -2.6 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 7.6 %, model 11.2 % → -3.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=393, vyšlo 19.8 %, model 22.5 % → -2.6 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1837, vyšlo 10.6 %, model 14.0 % → -3.3 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1758, vyšlo 9.6 %, model 10.9 % → -1.3 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 10.1 %, model 13.5 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2794, vyšlo 16.9 %, model 17.8 % → -0.9 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3263, vyšlo 12.7 %, model 17.5 % → -4.8 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=604, vyšlo 12.1 %, model 14.9 % → -2.8 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 20.1 %, model 21.5 % → -1.4 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 14.4 %, model 16.9 % → -2.5 b.
- Gól | bývá střídán (⌀ < 70 min): n=393, vyšlo 14.5 %, model 17.0 % → -2.5 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1892, vyšlo 15.2 %, model 22.6 % → -7.4 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2267, vyšlo 14.0 %, model 17.1 % → -3.1 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=6089, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | soupeř pouští hodně (f>1,1): n=2815, vyšlo 12.8 %, model 14.6 % → -1.8 b.
- Gól | soupeř pouští málo (f<0,9): n=3544, vyšlo 9.0 %, model 14.0 % → -5.0 b.
- Gól | tým je outsider (poměr střel < 0,7): n=604, vyšlo 8.3 %, model 13.0 % → -4.7 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=1016, vyšlo 13.9 %, model 16.5 % → -2.6 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4738, vyšlo 10.6 %, model 13.9 % → -3.3 b.
