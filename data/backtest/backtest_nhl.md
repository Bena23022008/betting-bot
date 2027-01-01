# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2217, log-loss 0.6450, n=45861, četnost 39 %; 1536 tipů ≥70 %: vyšlo 72 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2227, log-loss 0.6476, n=45861, četnost 39 %; 1670 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7331, n=45861, četnost 39 %; 2160 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1133, předpověď 6.8 %, vyšlo 21.7 %
  10–20 %: n=5083, předpověď 16.1 %, vyšlo 22.7 %
  20–30 %: n=9022, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10826, předpověď 34.9 %, vyšlo 34.5 %
  40–50 %: n=7963, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6431, předpověď 54.7 %, vyšlo 53.2 %
  60–70 %: n=3867, předpověď 64.5 %, vyšlo 62.1 %
  70–80 %: n=1265, předpověď 73.4 %, vyšlo 69.6 %
  80–90 %: n=257, předpověď 82.6 %, vyšlo 79.8 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4314, n=45861, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4328, n=45861, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4875, n=45861, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4912, n=45861, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6832, n=45861, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=15181, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=14424, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9612, předpověď 24.5 %, vyšlo 23.1 %
  30–40 %: n=4464, předpověď 34.4 %, vyšlo 29.5 %
  40–50 %: n=1887, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=265, předpověď 53.8 %, vyšlo 39.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13475, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=15830, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11404, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4481, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=631, předpověď 42.9 %, vyšlo 41.0 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2217, log-loss 0.6346, n=45861, četnost 47 %; 4693 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2221, log-loss 0.6356, n=45861, četnost 47 %; 4660 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2222, log-loss 0.6360, n=45861, četnost 47 %; 7092 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6362, n=45861, četnost 47 %; 5134 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6365, n=45861, četnost 47 %; 5299 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6368, n=45861, četnost 47 %; 5296 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2227, log-loss 0.6371, n=45861, četnost 47 %; 7105 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6384, n=45861, četnost 47 %; 7547 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=45861, četnost 47 %; 7748 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=45861, četnost 47 %; 7762 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6527, n=45861, četnost 47 %; 5997 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6574, n=45861, četnost 47 %; 8029 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6808, n=45861, četnost 47 %; 11509 tipů ≥70 %: vyšlo 66 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6897, n=45861, četnost 47 %; 6490 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6988, n=45861, četnost 47 %; 8464 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=309, předpověď 7.1 %, vyšlo 18.8 %
  10–20 %: n=3080, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6518, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7906, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7523, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6602, předpověď 55.0 %, vyšlo 52.6 %
  60–70 %: n=6818, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4418, předpověď 74.4 %, vyšlo 69.9 %
  80–90 %: n=2339, předpověď 84.4 %, vyšlo 80.1 %
  90–100 %: n=348, předpověď 92.3 %, vyšlo 89.7 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=290, předpověď 7.2 %, vyšlo 17.2 %
  10–20 %: n=3080, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6939, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8601, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=8037, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7604, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6617, předpověď 64.6 %, vyšlo 65.7 %
  70–80 %: n=3397, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1266, předpověď 83.5 %, vyšlo 85.0 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5075, n=45861, četnost 25 %; 288 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1671, log-loss 0.5085, n=45861, četnost 25 %; 293 tipů ≥70 %: vyšlo 70 % (čekáno 73 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5094, n=45861, četnost 25 %; 778 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5094, n=45861, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5105, n=45861, četnost 25 %; 747 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1677, log-loss 0.5099, n=45861, četnost 25 %; 388 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5103, n=45861, četnost 25 %; 396 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5118, n=45861, četnost 25 %; 871 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1685, log-loss 0.5125, n=45861, četnost 25 %; 930 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1687, log-loss 0.5130, n=45861, četnost 25 %; 935 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5240, n=45861, četnost 25 %; 455 tipů ≥70 %: vyšlo 64 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5289, n=45861, četnost 25 %; 910 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1785, log-loss 0.5464, n=45861, četnost 25 %; 2239 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1790, log-loss 0.5530, n=45861, četnost 25 %; 993 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1816, log-loss 0.5628, n=45861, četnost 25 %; 1421 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=10094, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11961, předpověď 14.8 %, vyšlo 15.9 %
  20–30 %: n=7866, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6727, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4577, předpověď 44.7 %, vyšlo 42.4 %
  50–60 %: n=2485, předpověď 54.4 %, vyšlo 48.9 %
  60–70 %: n=1404, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=615, předpověď 73.9 %, vyšlo 63.4 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8666, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12512, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8814, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7332, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4767, předpověď 44.5 %, vyšlo 44.0 %
  50–60 %: n=2292, předpověď 54.4 %, vyšlo 52.6 %
  60–70 %: n=1190, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=283, předpověď 73.7 %, vyšlo 70.0 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0957, log-loss 0.3238, n=45861, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0959, log-loss 0.3252, n=45861, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0959, log-loss 0.3246, n=45861, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0961, log-loss 0.3259, n=45861, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0963, log-loss 0.3255, n=45861, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0965, log-loss 0.3270, n=45861, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0965, log-loss 0.3262, n=45861, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0966, log-loss 0.3265, n=45861, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0967, log-loss 0.3277, n=45861, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0968, log-loss 0.3281, n=45861, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0987, log-loss 0.3366, n=45861, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0990, log-loss 0.3396, n=45861, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1022, log-loss 0.3493, n=45861, četnost 12 %; 230 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1028, log-loss 0.3558, n=45861, četnost 12 %; 65 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1037, log-loss 0.3621, n=45861, četnost 12 %; 207 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26766, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=10057, předpověď 14.7 %, vyšlo 15.0 %
  20–30 %: n=5082, předpověď 24.4 %, vyšlo 23.1 %
  30–40 %: n=2127, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1178, předpověď 44.7 %, vyšlo 40.2 %
  50–60 %: n=468, předpověď 53.9 %, vyšlo 43.4 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=24395, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=11115, předpověď 14.6 %, vyšlo 13.7 %
  20–30 %: n=6182, předpověď 24.3 %, vyšlo 22.1 %
  30–40 %: n=2494, předpověď 34.2 %, vyšlo 30.4 %
  40–50 %: n=1217, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=385, předpověď 53.8 %, vyšlo 48.8 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=15087, vyšlo 31.5 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22919, vyšlo 48.2 %, model čekal 47.9 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7161, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.4 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8648, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8650, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=16078, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.4 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16544, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=14036, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12872, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22942, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29783, vyšlo 52.5 %, model čekal 53.2 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=15087, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22919, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7161, vyšlo 24.8 %, model čekal 25.8 % → rozdíl -1.0 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8648, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8650, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=16078, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16544, vyšlo 39.2 %, model čekal 39.8 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=14036, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12872, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=22942, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29783, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=15087, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22919, vyšlo 12.6 %, model čekal 12.0 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7161, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8648, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8650, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=16078, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16544, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=14036, vyšlo 12.9 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12872, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22942, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=29783, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
