# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0884, n=9845, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0885, n=9845, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0886, n=9845, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0886, n=9845, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0900, n=9845, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0908, n=9845, četnost 11 %; 27 tipů ≥70 %: vyšlo 56 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0912, n=9845, četnost 11 %; 64 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0983, n=9845, četnost 11 %; 108 tipů ≥70 %: vyšlo 41 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5100, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2240, předpověď 14.6 %, vyšlo 10.8 %
  20–30 %: n=1227, předpověď 24.8 %, vyšlo 18.7 %
  30–40 %: n=667, předpověď 34.5 %, vyšlo 25.2 %
  40–50 %: n=321, předpověď 44.5 %, vyšlo 30.5 %
  50–60 %: n=170, předpověď 54.3 %, vyšlo 43.5 %
  60–70 %: n=120, předpověď 63.8 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6036, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1757, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1033, předpověď 24.5 %, vyšlo 19.5 %
  30–40 %: n=516, předpověď 34.9 %, vyšlo 29.5 %
  40–50 %: n=273, předpověď 44.8 %, vyšlo 33.7 %
  50–60 %: n=143, předpověď 54.3 %, vyšlo 37.8 %
  60–70 %: n=64, předpověď 64.0 %, vyšlo 50.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6036, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1757, předpověď 14.4 %, vyšlo 13.3 %
  20–30 %: n=1033, předpověď 24.5 %, vyšlo 19.5 %
  30–40 %: n=516, předpověď 34.9 %, vyšlo 29.5 %
  40–50 %: n=273, předpověď 44.8 %, vyšlo 33.7 %
  50–60 %: n=143, předpověď 54.3 %, vyšlo 37.8 %
  60–70 %: n=64, předpověď 64.0 %, vyšlo 50.0 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1626, n=9845, četnost 27 %; 551 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1627, n=9845, četnost 27 %; 551 tipů ≥70 %: vyšlo 69 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1627, n=9845, četnost 27 %; 568 tipů ≥70 %: vyšlo 68 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1638, n=9845, četnost 27 %; 540 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- dnešní model: Brier 0.1639, n=9845, četnost 27 %; 553 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1656, n=9845, četnost 27 %; 650 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1660, n=9845, četnost 27 %; 358 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1749, n=9845, četnost 27 %; 916 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2456, předpověď 4.5 %, vyšlo 6.7 %
  10–20 %: n=1784, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=1584, předpověď 25.0 %, vyšlo 22.7 %
  30–40 %: n=1103, předpověď 34.9 %, vyšlo 30.9 %
  40–50 %: n=932, předpověď 44.9 %, vyšlo 40.6 %
  50–60 %: n=822, předpověď 54.9 %, vyšlo 50.4 %
  60–70 %: n=611, předpověď 64.9 %, vyšlo 59.1 %
  70–80 %: n=392, předpověď 74.6 %, vyšlo 65.8 %
  80–90 %: n=161, předpověď 83.8 %, vyšlo 73.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3079, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1694, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1337, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1027, předpověď 34.9 %, vyšlo 33.4 %
  40–50 %: n=841, předpověď 45.0 %, vyšlo 42.4 %
  50–60 %: n=728, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=588, předpověď 64.6 %, vyšlo 60.0 %
  70–80 %: n=375, předpověď 74.5 %, vyšlo 62.9 %
  80–90 %: n=143, předpověď 83.4 %, vyšlo 76.9 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3079, předpověď 3.0 %, vyšlo 8.0 %
  10–20 %: n=1694, předpověď 14.9 %, vyšlo 18.0 %
  20–30 %: n=1337, předpověď 24.7 %, vyšlo 24.0 %
  30–40 %: n=1027, předpověď 34.9 %, vyšlo 33.4 %
  40–50 %: n=841, předpověď 45.0 %, vyšlo 42.4 %
  50–60 %: n=728, předpověď 54.8 %, vyšlo 52.6 %
  60–70 %: n=588, předpověď 64.6 %, vyšlo 60.0 %
  70–80 %: n=375, předpověď 74.5 %, vyšlo 62.9 %
  80–90 %: n=143, předpověď 83.4 %, vyšlo 76.9 %
  90–100 %: n=33, předpověď 92.6 %, vyšlo 90.9 %

## 2+ střely na bránu
- Poisson sezóna: Brier 0.0657, n=9845, četnost 8 %; 17 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- Poisson sezóna + soupeř: Brier 0.0657, n=9845, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0658, n=9845, četnost 8 %; 21 tipů ≥70 %: vyšlo 71 % (čekáno 76 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0658, n=9845, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0676, n=9845, četnost 8 %; 19 tipů ≥70 %: vyšlo 68 % (čekáno 73 %)
- hit rate sezóna: Brier 0.0685, n=9845, četnost 8 %; 21 tipů ≥70 %: vyšlo 62 % (čekáno 76 %)
- hit rate posl. 10: Brier 0.0686, n=9845, četnost 8 %; 10 tipů ≥70 %: vyšlo 90 % (čekáno 77 %)
- hit rate posl. 5: Brier 0.0764, n=9845, četnost 8 %; 59 tipů ≥70 %: vyšlo 51 % (čekáno 77 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
  0–10 %: n=6450, předpověď 4.8 %, vyšlo 2.8 %
  10–20 %: n=1648, předpověď 14.5 %, vyšlo 10.5 %
  20–30 %: n=869, předpověď 24.8 %, vyšlo 20.8 %
  30–40 %: n=478, předpověď 34.7 %, vyšlo 24.1 %
  40–50 %: n=262, předpověď 44.3 %, vyšlo 32.8 %
  50–60 %: n=85, předpověď 54.4 %, vyšlo 37.6 %
  60–70 %: n=34, předpověď 64.5 %, vyšlo 47.1 %
Kalibrace – Poisson sezóna:
  0–10 %: n=7144, předpověď 2.5 %, vyšlo 2.9 %
  10–20 %: n=1255, předpověď 14.5 %, vyšlo 15.1 %
  20–30 %: n=702, předpověď 24.5 %, vyšlo 21.2 %
  30–40 %: n=419, předpověď 34.3 %, vyšlo 30.8 %
  40–50 %: n=216, předpověď 44.3 %, vyšlo 28.2 %
  50–60 %: n=67, předpověď 54.7 %, vyšlo 46.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=7237, předpověď 2.5 %, vyšlo 3.1 %
  10–20 %: n=1201, předpověď 14.4 %, vyšlo 15.3 %
  20–30 %: n=700, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=361, předpověď 34.7 %, vyšlo 25.2 %
  40–50 %: n=207, předpověď 44.6 %, vyšlo 32.9 %
  50–60 %: n=84, předpověď 53.8 %, vyšlo 45.2 %
  60–70 %: n=32, předpověď 64.1 %, vyšlo 43.8 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1016, n=9845, četnost 15 %; 205 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1016, n=9845, četnost 15 %; 198 tipů ≥70 %: vyšlo 71 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1018, n=9845, četnost 15 %; 207 tipů ≥70 %: vyšlo 68 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1022, n=9845, četnost 15 %; 169 tipů ≥70 %: vyšlo 73 % (čekáno 78 %)
- dnešní model: Brier 0.1041, n=9845, četnost 15 %; 173 tipů ≥70 %: vyšlo 69 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1059, n=9845, četnost 15 %; 113 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1061, n=9845, četnost 15 %; 217 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1147, n=9845, četnost 15 %; 351 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5070, předpověď 4.9 %, vyšlo 3.9 %
  10–20 %: n=1759, předpověď 14.5 %, vyšlo 11.9 %
  20–30 %: n=957, předpověď 24.7 %, vyšlo 23.1 %
  30–40 %: n=709, předpověď 34.9 %, vyšlo 33.3 %
  40–50 %: n=558, předpověď 44.7 %, vyšlo 37.3 %
  50–60 %: n=381, předpověď 54.5 %, vyšlo 44.9 %
  60–70 %: n=238, předpověď 64.3 %, vyšlo 55.5 %
  70–80 %: n=107, předpověď 74.5 %, vyšlo 61.7 %
  80–90 %: n=66, předpověď 80.0 %, vyšlo 80.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5990, předpověď 2.7 %, vyšlo 4.4 %
  10–20 %: n=1241, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=772, předpověď 24.7 %, vyšlo 25.6 %
  30–40 %: n=651, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=442, předpověď 44.6 %, vyšlo 42.5 %
  50–60 %: n=340, předpověď 54.8 %, vyšlo 47.4 %
  60–70 %: n=204, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=135, předpověď 74.4 %, vyšlo 63.7 %
  80–90 %: n=60, předpověď 84.4 %, vyšlo 81.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5990, předpověď 2.7 %, vyšlo 4.4 %
  10–20 %: n=1241, předpověď 14.6 %, vyšlo 17.2 %
  20–30 %: n=772, předpověď 24.7 %, vyšlo 25.6 %
  30–40 %: n=651, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=442, předpověď 44.6 %, vyšlo 42.5 %
  50–60 %: n=340, předpověď 54.8 %, vyšlo 47.4 %
  60–70 %: n=204, předpověď 64.2 %, vyšlo 56.4 %
  70–80 %: n=135, předpověď 74.4 %, vyšlo 63.7 %
  80–90 %: n=60, předpověď 84.4 %, vyšlo 81.7 %

## 1+ střela
- Poisson sezóna + soupeř: Brier 0.1757, n=9845, četnost 54 %; 3536 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1758, n=9845, četnost 54 %; 3534 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1758, n=9845, četnost 54 %; 3522 tipů ≥70 %: vyšlo 83 % (čekáno 85 %)
- Poisson sezóna: Brier 0.1766, n=9845, četnost 54 %; 3593 tipů ≥70 %: vyšlo 82 % (čekáno 85 %)
- dnešní model: Brier 0.1777, n=9845, četnost 54 %; 3373 tipů ≥70 %: vyšlo 83 % (čekáno 84 %)
- hit rate sezóna: Brier 0.1801, n=9845, četnost 54 %; 3407 tipů ≥70 %: vyšlo 82 % (čekáno 84 %)
- hit rate posl. 10: Brier 0.1844, n=9845, četnost 54 %; 2480 tipů ≥70 %: vyšlo 84 % (čekáno 85 %)
- hit rate posl. 5: Brier 0.1907, n=9845, četnost 54 %; 3736 tipů ≥70 %: vyšlo 78 % (čekáno 83 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=1278, předpověď 4.1 %, vyšlo 2.1 %
  10–20 %: n=382, předpověď 15.3 %, vyšlo 27.7 %
  20–30 %: n=606, předpověď 25.8 %, vyšlo 36.6 %
  30–40 %: n=886, předpověď 35.4 %, vyšlo 41.4 %
  40–50 %: n=1036, předpověď 45.1 %, vyšlo 49.1 %
  50–60 %: n=1165, předpověď 55.0 %, vyšlo 54.3 %
  60–70 %: n=1119, předpověď 65.0 %, vyšlo 62.8 %
  70–80 %: n=1144, předpověď 75.0 %, vyšlo 74.4 %
  80–90 %: n=1224, předpověď 84.7 %, vyšlo 82.8 %
  90–100 %: n=1005, předpověď 93.4 %, vyšlo 91.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1383, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=413, předpověď 15.2 %, vyšlo 32.0 %
  20–30 %: n=614, předpověď 25.2 %, vyšlo 35.2 %
  30–40 %: n=855, předpověď 35.2 %, vyšlo 42.3 %
  40–50 %: n=1008, předpověď 45.1 %, vyšlo 48.0 %
  50–60 %: n=999, předpověď 55.1 %, vyšlo 54.6 %
  60–70 %: n=1037, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1067, předpověď 74.9 %, vyšlo 71.3 %
  80–90 %: n=1298, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1171, předpověď 94.3 %, vyšlo 93.5 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=1383, předpověď 1.7 %, vyšlo 3.7 %
  10–20 %: n=413, předpověď 15.2 %, vyšlo 32.0 %
  20–30 %: n=614, předpověď 25.2 %, vyšlo 35.2 %
  30–40 %: n=855, předpověď 35.2 %, vyšlo 42.3 %
  40–50 %: n=1008, předpověď 45.1 %, vyšlo 48.0 %
  50–60 %: n=999, předpověď 55.1 %, vyšlo 54.6 %
  60–70 %: n=1037, předpověď 65.0 %, vyšlo 60.9 %
  70–80 %: n=1067, předpověď 74.9 %, vyšlo 71.3 %
  80–90 %: n=1298, předpověď 85.2 %, vyšlo 82.8 %
  90–100 %: n=1171, předpověď 94.3 %, vyšlo 93.5 %

## 2+ střely
- Poisson sezóna + soupeř: Brier 0.1557, n=9845, četnost 29 %; 976 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1557, n=9845, četnost 29 %; 991 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1559, n=9845, četnost 29 %; 1025 tipů ≥70 %: vyšlo 74 % (čekáno 81 %)
- Poisson sezóna: Brier 0.1560, n=9845, četnost 29 %; 1040 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- dnešní model: Brier 0.1575, n=9845, četnost 29 %; 957 tipů ≥70 %: vyšlo 73 % (čekáno 80 %)
- hit rate sezóna: Brier 0.1599, n=9845, četnost 29 %; 1021 tipů ≥70 %: vyšlo 69 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.1605, n=9845, četnost 29 %; 641 tipů ≥70 %: vyšlo 73 % (čekáno 82 %)
- hit rate posl. 5: Brier 0.1695, n=9845, četnost 29 %; 1269 tipů ≥70 %: vyšlo 66 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2795, předpověď 5.0 %, vyšlo 5.8 %
  10–20 %: n=1697, předpověď 15.0 %, vyšlo 16.4 %
  20–30 %: n=1158, předpověď 24.9 %, vyšlo 23.4 %
  30–40 %: n=989, předpověď 35.1 %, vyšlo 33.6 %
  40–50 %: n=790, předpověď 44.8 %, vyšlo 41.0 %
  50–60 %: n=724, předpověď 55.1 %, vyšlo 51.9 %
  60–70 %: n=735, předpověď 64.9 %, vyšlo 61.1 %
  70–80 %: n=549, předpověď 74.5 %, vyšlo 69.6 %
  80–90 %: n=291, předpověď 84.3 %, vyšlo 75.3 %
  90–100 %: n=117, předpověď 92.7 %, vyšlo 83.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3386, předpověď 3.4 %, vyšlo 7.1 %
  10–20 %: n=1487, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1099, předpověď 24.8 %, vyšlo 26.3 %
  30–40 %: n=850, předpověď 34.9 %, vyšlo 35.4 %
  40–50 %: n=719, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=661, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=667, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=486, předpověď 74.9 %, vyšlo 68.3 %
  80–90 %: n=354, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=136, předpověď 93.2 %, vyšlo 86.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=3386, předpověď 3.4 %, vyšlo 7.1 %
  10–20 %: n=1487, předpověď 14.6 %, vyšlo 17.9 %
  20–30 %: n=1099, předpověď 24.8 %, vyšlo 26.3 %
  30–40 %: n=850, předpověď 34.9 %, vyšlo 35.4 %
  40–50 %: n=719, předpověď 44.9 %, vyšlo 43.7 %
  50–60 %: n=661, předpověď 54.9 %, vyšlo 51.9 %
  60–70 %: n=667, předpověď 64.9 %, vyšlo 61.2 %
  70–80 %: n=486, předpověď 74.9 %, vyšlo 68.3 %
  80–90 %: n=354, předpověď 84.3 %, vyšlo 78.2 %
  90–100 %: n=136, předpověď 93.2 %, vyšlo 86.8 %

## 1+ faul
- Poisson sezóna: Brier 0.2087, n=9845, četnost 53 %; 2557 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- hit rate sezóna: Brier 0.2128, n=9845, četnost 53 %; 2722 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2167, n=9845, četnost 53 %; 1549 tipů ≥70 %: vyšlo 70 % (čekáno 81 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=1236, předpověď 1.7 %, vyšlo 2.6 %
  10–20 %: n=209, předpověď 15.4 %, vyšlo 34.0 %
  20–30 %: n=346, předpověď 25.1 %, vyšlo 41.0 %
  30–40 %: n=815, předpověď 35.9 %, vyšlo 47.9 %
  40–50 %: n=996, předpověď 45.9 %, vyšlo 54.6 %
  50–60 %: n=1864, předpověď 55.6 %, vyšlo 57.8 %
  60–70 %: n=1822, předpověď 65.3 %, vyšlo 61.4 %
  70–80 %: n=1652, předpověď 74.6 %, vyšlo 69.3 %
  80–90 %: n=817, předpověď 83.9 %, vyšlo 76.6 %
  90–100 %: n=88, předpověď 92.5 %, vyšlo 81.8 %
Kalibrace – Poisson sezóna + soupeř:

## 2+ fauly
- Poisson sezóna: Brier 0.1677, n=9845, četnost 23 %; 58 tipů ≥70 %: vyšlo 55 % (čekáno 76 %)
- hit rate sezóna: Brier 0.1698, n=9845, četnost 23 %; 111 tipů ≥70 %: vyšlo 50 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1703, n=9845, četnost 23 %; 35 tipů ≥70 %: vyšlo 43 % (čekáno 78 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=2616, předpověď 3.4 %, vyšlo 7.5 %
  10–20 %: n=2027, předpověď 15.3 %, vyšlo 22.2 %
  20–30 %: n=1906, předpověď 24.6 %, vyšlo 24.0 %
  30–40 %: n=1677, předpověď 34.7 %, vyšlo 31.6 %
  40–50 %: n=911, předpověď 44.8 %, vyšlo 35.9 %
  50–60 %: n=502, předpověď 54.9 %, vyšlo 44.0 %
  60–70 %: n=148, předpověď 64.5 %, vyšlo 43.9 %
  70–80 %: n=44, předpověď 73.4 %, vyšlo 52.3 %
Kalibrace – Poisson sezóna + soupeř:

## Žlutá karta
- Poisson sezóna: Brier 0.1299, n=9845, četnost 15 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.1308, n=9845, četnost 15 %; 2 tipů ≥70 %: vyšlo 50 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1309, n=9845, četnost 15 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
Nejlepší: **Poisson sezóna**.
Kalibrace – dnešní model:
Kalibrace – Poisson sezóna:
  0–10 %: n=4389, předpověď 3.8 %, vyšlo 11.6 %
  10–20 %: n=3230, předpověď 14.5 %, vyšlo 15.6 %
  20–30 %: n=1520, předpověď 24.3 %, vyšlo 19.8 %
  30–40 %: n=651, předpověď 33.7 %, vyšlo 19.8 %
  40–50 %: n=51, předpověď 44.5 %, vyšlo 19.6 %
Kalibrace – Poisson sezóna + soupeř:

## Naše pravidla v praxi
- 1+ faul | Poisson 60–75 %: n=2787, vyšlo 63.9 % (model čekal 67.8 %)
- 1+ faul | Poisson ≥ 75 %: n=1592, vyšlo 74.1 % (model čekal 81.6 %)
- 1+ faul | hit rate sezóna ≥ 80 % a 8+ startů: n=1477, vyšlo 71.1 % (model čekal 78.5 %)
- 1+ střela | forma 5/5 a model ≥ 70 %: n=1784, vyšlo 85.9 % (model čekal 89.2 %)
- 1+ střela | model ≥ 75 % bez filtru formy: n=2804, vyšlo 85.0 % (model čekal 86.3 %)
- 1+ střela | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=2747, vyšlo 84.9 % (model čekal 86.5 %)
- 1+ střela | safe filtr a model 62–70 %: n=385, vyšlo 59.0 % (model čekal 66.5 %)
- 1+ střela | safe filtr a model 70–75 %: n=377, vyšlo 65.0 % (model čekal 72.5 %)
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=230, vyšlo 70.9 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=343, vyšlo 69.4 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=336, vyšlo 69.3 % (model čekal 80.5 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=241, vyšlo 59.3 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=173, vyšlo 67.1 % (model čekal 72.3 %)
- 2+ fauly | Poisson 60–75 %: n=181, vyšlo 46.4 % (model čekal 65.9 %)
- 2+ střely | forma 5/5 a model ≥ 70 %: n=378, vyšlo 74.9 % (model čekal 84.9 %)
- 2+ střely | model ≥ 75 % bez filtru formy: n=655, vyšlo 73.9 % (model čekal 83.1 %)
- 2+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=639, vyšlo 73.7 % (model čekal 83.3 %)
- 2+ střely | safe filtr a model 62–70 %: n=250, vyšlo 54.4 % (model čekal 66.5 %)
- 2+ střely | safe filtr a model 70–75 %: n=233, vyšlo 69.1 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=72, vyšlo 70.8 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=115, vyšlo 72.2 % (model čekal 78.7 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=114, vyšlo 71.9 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=90, vyšlo 53.3 % (model čekal 66.1 %)
- 3+ střely | safe filtr a model 70–75 %: n=48, vyšlo 58.3 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=63, vyšlo 42.9 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela | bývá střídán (⌀ < 70 min): n=372, vyšlo 72.6 %, model 69.0 % → +3.5 b.
- 1+ střela | forma posl. 5 nad sezónou o 30 %: n=1715, vyšlo 54.0 %, model 51.2 % → +2.8 b.
- 1+ střela | forma posl. 5 pod sezónou o 30 %: n=1634, vyšlo 51.3 %, model 44.9 % → +6.4 b.
- 1+ střela | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 44.2 %, model 44.2 % → +0.1 b.
- 1+ střela | soupeř pouští hodně (f>1,1): n=2559, vyšlo 57.6 %, model 54.0 % → +3.7 b.
- 1+ střela | soupeř pouští málo (f<0,9): n=3093, vyšlo 51.2 %, model 53.2 % → -2.0 b.
- 1+ střela | tým je outsider (poměr střel < 0,7): n=548, vyšlo 47.4 %, model 49.2 % → -1.7 b.
- 1+ střela | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 60.8 %, model 57.9 % → +2.8 b.
- 1+ střela | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 54.0 %, model 52.9 % → +1.1 b.
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=372, vyšlo 36.8 %, model 38.8 % → -2.0 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2197, vyšlo 28.7 %, model 32.3 % → -3.7 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2300, vyšlo 26.5 %, model 26.2 % → +0.3 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 20.3 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2621, vyšlo 31.3 %, model 29.7 % → +1.7 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3350, vyšlo 24.2 %, model 28.6 % → -4.5 b.
- 1+ střela na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 21.2 %, model 26.4 % → -5.2 b.
- 1+ střela na bránu | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 32.9 %, model 32.9 % → -0.0 b.
- 1+ střela na bránu | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 26.6 %, model 28.6 % → -2.0 b.
- 2+ střely | bývá střídán (⌀ < 70 min): n=372, vyšlo 40.1 %, model 41.4 % → -1.4 b.
- 2+ střely | forma posl. 5 nad sezónou o 30 %: n=1715, vyšlo 25.2 %, model 25.7 % → -0.5 b.
- 2+ střely | forma posl. 5 pod sezónou o 30 %: n=1634, vyšlo 23.9 %, model 20.9 % → +3.0 b.
- 2+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 21.2 %, model 23.7 % → -2.5 b.
- 2+ střely | soupeř pouští hodně (f>1,1): n=2559, vyšlo 31.1 %, model 31.2 % → -0.1 b.
- 2+ střely | soupeř pouští málo (f<0,9): n=3093, vyšlo 26.3 %, model 30.7 % → -4.4 b.
- 2+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 22.3 %, model 26.3 % → -4.1 b.
- 2+ střely | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 35.1 %, model 36.5 % → -1.4 b.
- 2+ střely | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 28.4 %, model 29.8 % → -1.5 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=372, vyšlo 11.0 %, model 14.4 % → -3.4 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2197, vyšlo 7.1 %, model 11.4 % → -4.4 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2300, vyšlo 7.4 %, model 9.4 % → -2.0 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2621, vyšlo 9.8 %, model 11.8 % → -2.1 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3350, vyšlo 7.0 %, model 11.3 % → -4.3 b.
- 2+ střely na bránu | tým je outsider (poměr střel < 0,7): n=548, vyšlo 6.2 %, model 10.4 % → -4.2 b.
- 2+ střely na bránu | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 10.9 %, model 13.7 % → -2.8 b.
- 2+ střely na bránu | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 7.5 %, model 11.2 % → -3.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=372, vyšlo 20.4 %, model 22.6 % → -2.2 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1715, vyšlo 10.6 %, model 13.8 % → -3.2 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1634, vyšlo 9.9 %, model 11.0 % → -1.1 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 10.1 %, model 13.4 % → -3.3 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2559, vyšlo 16.8 %, model 17.9 % → -1.0 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=3093, vyšlo 12.8 %, model 17.5 % → -4.7 b.
- 3+ střely | tým je outsider (poměr střel < 0,7): n=548, vyšlo 11.9 %, model 14.6 % → -2.7 b.
- 3+ střely | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 19.3 %, model 21.6 % → -2.3 b.
- 3+ střely | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 14.6 %, model 16.9 % → -2.4 b.
- Gól | bývá střídán (⌀ < 70 min): n=372, vyšlo 14.8 %, model 17.2 % → -2.4 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1771, vyšlo 15.1 %, model 22.7 % → -7.5 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=2108, vyšlo 14.1 %, model 17.2 % → -3.1 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5695, vyšlo 7.4 %, model 11.5 % → -4.1 b.
- Gól | soupeř pouští hodně (f>1,1): n=2621, vyšlo 12.5 %, model 14.5 % → -2.0 b.
- Gól | soupeř pouští málo (f<0,9): n=3350, vyšlo 9.3 %, model 14.1 % → -4.9 b.
- Gól | tým je outsider (poměr střel < 0,7): n=548, vyšlo 8.8 %, model 13.0 % → -4.2 b.
- Gól | tým je výrazný favorit (poměr střel > 1,4): n=938, vyšlo 13.8 %, model 16.5 % → -2.7 b.
- Gól | vyrovnaný zápas (0,85–1,15): n=4426, vyšlo 10.6 %, model 14.0 % → -3.4 b.
