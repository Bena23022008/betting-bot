# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2216, log-loss 0.6448, n=46010, četnost 39 %; 1541 tipů ≥70 %: vyšlo 72 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2226, log-loss 0.6475, n=46010, četnost 39 %; 1673 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7327, n=46010, četnost 39 %; 2162 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1136, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=5096, předpověď 16.1 %, vyšlo 22.6 %
  20–30 %: n=9052, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10867, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=7984, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=6453, předpověď 54.7 %, vyšlo 53.2 %
  60–70 %: n=3881, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1270, předpověď 73.4 %, vyšlo 69.7 %
  80–90 %: n=257, předpověď 82.6 %, vyšlo 79.8 %

## Gól
- xG sezóna: Brier 0.1349, log-loss 0.4313, n=46010, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1351, log-loss 0.4327, n=46010, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4873, n=46010, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4909, n=46010, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1437, log-loss 0.6829, n=46010, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=15229, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14471, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9646, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4482, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1888, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=266, předpověď 53.8 %, vyšlo 39.5 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13521, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=15880, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11444, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4493, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=632, předpověď 42.9 %, vyšlo 41.0 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2217, log-loss 0.6347, n=46010, četnost 47 %; 4705 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2221, log-loss 0.6356, n=46010, četnost 47 %; 4673 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2222, log-loss 0.6360, n=46010, četnost 47 %; 7109 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6362, n=46010, četnost 47 %; 5143 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6366, n=46010, četnost 47 %; 5312 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=46010, četnost 47 %; 5310 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2227, log-loss 0.6371, n=46010, četnost 47 %; 7124 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6384, n=46010, četnost 47 %; 7567 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6390, n=46010, četnost 47 %; 7773 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=46010, četnost 47 %; 7786 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6528, n=46010, četnost 47 %; 6017 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6575, n=46010, četnost 47 %; 8061 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6810, n=46010, četnost 47 %; 11544 tipů ≥70 %: vyšlo 66 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6899, n=46010, četnost 47 %; 6514 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6991, n=46010, četnost 47 %; 8496 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=311, předpověď 7.1 %, vyšlo 19.0 %
  10–20 %: n=3088, předpověď 16.0 %, vyšlo 22.6 %
  20–30 %: n=6543, předpověď 25.4 %, vyšlo 28.6 %
  30–40 %: n=7934, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7545, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6630, předpověď 55.0 %, vyšlo 52.6 %
  60–70 %: n=6835, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4428, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2347, předpověď 84.4 %, vyšlo 80.1 %
  90–100 %: n=349, předpověď 92.3 %, vyšlo 89.4 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=292, předpověď 7.2 %, vyšlo 17.5 %
  10–20 %: n=3088, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6969, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8625, předpověď 35.1 %, vyšlo 37.0 %
  40–50 %: n=8064, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7632, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6635, předpověď 64.6 %, vyšlo 65.7 %
  70–80 %: n=3406, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1269, předpověď 83.5 %, vyšlo 84.9 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5075, n=46010, četnost 25 %; 289 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1671, log-loss 0.5086, n=46010, četnost 25 %; 294 tipů ≥70 %: vyšlo 69 % (čekáno 73 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5094, n=46010, četnost 25 %; 780 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5095, n=46010, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5105, n=46010, četnost 25 %; 750 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1677, log-loss 0.5099, n=46010, četnost 25 %; 389 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5103, n=46010, četnost 25 %; 397 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5119, n=46010, četnost 25 %; 872 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1685, log-loss 0.5125, n=46010, četnost 25 %; 930 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5131, n=46010, četnost 25 %; 936 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5242, n=46010, četnost 25 %; 456 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5291, n=46010, četnost 25 %; 913 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1785, log-loss 0.5465, n=46010, četnost 25 %; 2247 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1790, log-loss 0.5531, n=46010, četnost 25 %; 997 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1816, log-loss 0.5629, n=46010, četnost 25 %; 1427 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=10130, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11998, předpověď 14.8 %, vyšlo 15.9 %
  20–30 %: n=7897, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6746, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4590, předpověď 44.7 %, vyšlo 42.4 %
  50–60 %: n=2491, předpověď 54.4 %, vyšlo 48.8 %
  60–70 %: n=1408, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=618, předpověď 73.9 %, vyšlo 63.3 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8696, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12555, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8847, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7351, předpověď 34.8 %, vyšlo 34.2 %
  40–50 %: n=4780, předpověď 44.5 %, vyšlo 44.0 %
  50–60 %: n=2300, předpověď 54.4 %, vyšlo 52.7 %
  60–70 %: n=1192, předpověď 64.2 %, vyšlo 63.2 %
  70–80 %: n=284, předpověď 73.7 %, vyšlo 69.7 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0958, log-loss 0.3239, n=46010, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0959, log-loss 0.3253, n=46010, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0960, log-loss 0.3247, n=46010, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0961, log-loss 0.3260, n=46010, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0963, log-loss 0.3257, n=46010, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0965, log-loss 0.3272, n=46010, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0965, log-loss 0.3264, n=46010, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0966, log-loss 0.3267, n=46010, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0967, log-loss 0.3279, n=46010, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0968, log-loss 0.3283, n=46010, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0987, log-loss 0.3368, n=46010, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0991, log-loss 0.3398, n=46010, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1022, log-loss 0.3493, n=46010, četnost 12 %; 230 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1028, log-loss 0.3560, n=46010, četnost 12 %; 65 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1037, log-loss 0.3623, n=46010, četnost 12 %; 207 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26856, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=10090, předpověď 14.7 %, vyšlo 15.0 %
  20–30 %: n=5096, předpověď 24.4 %, vyšlo 23.1 %
  30–40 %: n=2133, předpověď 34.2 %, vyšlo 29.8 %
  40–50 %: n=1183, předpověď 44.7 %, vyšlo 40.3 %
  50–60 %: n=469, předpověď 53.9 %, vyšlo 43.3 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=24478, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=11152, předpověď 14.6 %, vyšlo 13.7 %
  20–30 %: n=6200, předpověď 24.3 %, vyšlo 22.1 %
  30–40 %: n=2500, předpověď 34.2 %, vyšlo 30.5 %
  40–50 %: n=1221, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=386, předpověď 53.8 %, vyšlo 48.7 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=15134, vyšlo 31.5 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22996, vyšlo 48.2 %, model čekal 47.9 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7176, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.4 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8676, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8683, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=16130, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.4 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16597, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=14069, vyšlo 49.9 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12916, vyšlo 44.8 %, model čekal 43.6 % → rozdíl +1.2 b.
- SOG 2+ | venku: n=23014, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29880, vyšlo 52.5 %, model čekal 53.2 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=15134, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22996, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7176, vyšlo 24.8 %, model čekal 25.8 % → rozdíl -1.0 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8676, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8683, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=16130, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16597, vyšlo 39.2 %, model čekal 39.8 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=14069, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12916, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=23014, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29880, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=15134, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22996, vyšlo 12.6 %, model čekal 12.0 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7176, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.6 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8676, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8683, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=16130, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16597, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=14069, vyšlo 12.9 %, model čekal 14.7 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12916, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=23014, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.7 b.
- SOG 4+ | útočník: n=29880, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
