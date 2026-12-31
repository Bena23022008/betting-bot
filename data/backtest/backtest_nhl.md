# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2216, log-loss 0.6448, n=45622, četnost 39 %; 1531 tipů ≥70 %: vyšlo 72 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2226, log-loss 0.6475, n=45622, četnost 39 %; 1667 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7331, n=45622, četnost 39 %; 2152 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1129, předpověď 6.8 %, vyšlo 21.6 %
  10–20 %: n=5062, předpověď 16.1 %, vyšlo 22.7 %
  20–30 %: n=8978, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10759, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7918, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=6400, předpověď 54.7 %, vyšlo 53.2 %
  60–70 %: n=3845, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1260, předpověď 73.4 %, vyšlo 69.6 %
  80–90 %: n=257, předpověď 82.6 %, vyšlo 79.8 %

## Gól
- xG sezóna: Brier 0.1349, log-loss 0.4312, n=45622, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1351, log-loss 0.4326, n=45622, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4873, n=45622, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4909, n=45622, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1437, log-loss 0.6828, n=45622, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=15106, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14342, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9556, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4445, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1881, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=264, předpověď 53.8 %, vyšlo 39.8 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13411, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=15745, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11337, předpověď 24.4 %, vyšlo 24.3 %
  30–40 %: n=4460, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=629, předpověď 42.9 %, vyšlo 41.0 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=45622, četnost 47 %; 4676 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6359, n=45622, četnost 47 %; 4645 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6362, n=45622, četnost 47 %; 7064 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2225, log-loss 0.6365, n=45622, četnost 47 %; 5112 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2226, log-loss 0.6368, n=45622, četnost 47 %; 5281 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2227, log-loss 0.6371, n=45622, četnost 47 %; 5278 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6374, n=45622, četnost 47 %; 7074 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6386, n=45622, četnost 47 %; 7513 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2235, log-loss 0.6392, n=45622, četnost 47 %; 7716 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2236, log-loss 0.6396, n=45622, četnost 47 %; 7725 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2286, log-loss 0.6530, n=45622, četnost 47 %; 5971 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2302, log-loss 0.6576, n=45622, četnost 47 %; 7995 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2375, log-loss 0.6812, n=45622, četnost 47 %; 11459 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6901, n=45622, četnost 47 %; 6458 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6993, n=45622, četnost 47 %; 8421 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=307, předpověď 7.1 %, vyšlo 18.9 %
  10–20 %: n=3066, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6481, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7870, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7476, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6567, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6781, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4393, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2334, předpověď 84.4 %, vyšlo 80.1 %
  90–100 %: n=347, předpověď 92.3 %, vyšlo 89.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=288, předpověď 7.2 %, vyšlo 17.4 %
  10–20 %: n=3068, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6902, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8560, předpověď 35.1 %, vyšlo 37.0 %
  40–50 %: n=7988, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7558, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6582, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3384, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1262, předpověď 83.5 %, vyšlo 84.9 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5077, n=45622, četnost 25 %; 287 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5088, n=45622, četnost 25 %; 293 tipů ≥70 %: vyšlo 70 % (čekáno 73 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5096, n=45622, četnost 25 %; 777 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5096, n=45622, četnost 25 %; 367 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5107, n=45622, četnost 25 %; 745 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5101, n=45622, četnost 25 %; 387 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5105, n=45622, četnost 25 %; 394 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5121, n=45622, četnost 25 %; 868 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5127, n=45622, četnost 25 %; 927 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5132, n=45622, četnost 25 %; 931 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5242, n=45622, četnost 25 %; 453 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5291, n=45622, četnost 25 %; 906 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5466, n=45622, četnost 25 %; 2229 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1790, log-loss 0.5533, n=45622, četnost 25 %; 991 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1817, log-loss 0.5631, n=45622, četnost 25 %; 1417 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=10041, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11902, předpověď 14.8 %, vyšlo 15.9 %
  20–30 %: n=7818, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6687, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4553, předpověď 44.7 %, vyšlo 42.3 %
  50–60 %: n=2475, předpověď 54.4 %, vyšlo 48.8 %
  60–70 %: n=1401, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=613, předpověď 73.9 %, vyšlo 63.5 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8622, předpověď 6.4 %, vyšlo 8.5 %
  10–20 %: n=12450, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8766, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7282, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4743, předpověď 44.5 %, vyšlo 44.0 %
  50–60 %: n=2287, předpověď 54.4 %, vyšlo 52.6 %
  60–70 %: n=1185, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=282, předpověď 73.7 %, vyšlo 69.9 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0957, log-loss 0.3239, n=45622, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0959, log-loss 0.3253, n=45622, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0960, log-loss 0.3247, n=45622, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0961, log-loss 0.3260, n=45622, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0963, log-loss 0.3256, n=45622, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 70 %)
- dnešní (sezóna+15, soupeř): Brier 0.0965, log-loss 0.3272, n=45622, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0965, log-loss 0.3264, n=45622, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0966, log-loss 0.3266, n=45622, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0967, log-loss 0.3279, n=45622, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0968, log-loss 0.3282, n=45622, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0987, log-loss 0.3367, n=45622, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0990, log-loss 0.3398, n=45622, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1022, log-loss 0.3495, n=45622, četnost 12 %; 230 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1028, log-loss 0.3559, n=45622, četnost 12 %; 65 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1037, log-loss 0.3622, n=45622, četnost 12 %; 207 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26625, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9997, předpověď 14.7 %, vyšlo 15.0 %
  20–30 %: n=5057, předpověď 24.4 %, vyšlo 23.1 %
  30–40 %: n=2119, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1175, předpověď 44.7 %, vyšlo 40.3 %
  50–60 %: n=466, předpověď 53.9 %, vyšlo 43.3 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=24267, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=11048, předpověď 14.6 %, vyšlo 13.7 %
  20–30 %: n=6152, předpověď 24.3 %, vyšlo 22.1 %
  30–40 %: n=2485, předpověď 34.2 %, vyšlo 30.4 %
  40–50 %: n=1214, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=383, předpověď 53.8 %, vyšlo 48.8 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=15006, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22804, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7144, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.4 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8598, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8597, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15992, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16461, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13962, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12803, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22818, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29630, vyšlo 52.5 %, model čekal 53.2 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=15006, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22804, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7144, vyšlo 24.7 %, model čekal 25.8 % → rozdíl -1.1 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8598, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8597, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15992, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16461, vyšlo 39.2 %, model čekal 39.9 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13962, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12803, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=22818, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29630, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=15006, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22804, vyšlo 12.6 %, model čekal 12.0 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7144, vyšlo 11.6 %, model čekal 12.3 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8598, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8597, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15992, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16461, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13962, vyšlo 12.9 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12803, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22818, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=29630, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
