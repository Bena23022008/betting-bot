# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6449, n=44132, četnost 39 %; 1482 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6477, n=44132, četnost 39 %; 1614 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7325, n=44132, četnost 39 %; 2083 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1099, předpověď 6.7 %, vyšlo 21.6 %
  10–20 %: n=4918, předpověď 16.1 %, vyšlo 22.5 %
  20–30 %: n=8676, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10389, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7663, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6206, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3699, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1217, předpověď 73.4 %, vyšlo 68.9 %
  80–90 %: n=251, předpověď 82.5 %, vyšlo 79.3 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4316, n=44132, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4330, n=44132, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1375, log-loss 0.4890, n=44132, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4926, n=44132, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6849, n=44132, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14614, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13897, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9210, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4282, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1848, předpověď 43.7 %, vyšlo 37.0 %
  50–60 %: n=253, předpověď 53.8 %, vyšlo 39.9 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12972, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15246, předpověď 15.1 %, vyšlo 16.1 %
  20–30 %: n=10945, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4322, předpověď 33.9 %, vyšlo 32.1 %
  40–50 %: n=607, předpověď 42.9 %, vyšlo 41.2 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=44132, četnost 47 %; 4535 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6362, n=44132, četnost 47 %; 6857 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6359, n=44132, četnost 47 %; 4515 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6362, n=44132, četnost 47 %; 4967 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6365, n=44132, četnost 47 %; 5124 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6368, n=44132, četnost 47 %; 5126 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6375, n=44132, četnost 47 %; 6868 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6384, n=44132, četnost 47 %; 7284 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=44132, četnost 47 %; 7485 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6393, n=44132, četnost 47 %; 7493 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6526, n=44132, četnost 47 %; 5781 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6572, n=44132, četnost 47 %; 7720 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6809, n=44132, četnost 47 %; 11088 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6896, n=44132, četnost 47 %; 6239 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6986, n=44132, četnost 47 %; 8146 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=287, předpověď 7.0 %, vyšlo 19.2 %
  10–20 %: n=2980, předpověď 16.0 %, vyšlo 22.8 %
  20–30 %: n=6244, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7629, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7224, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6333, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6567, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4267, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2260, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=341, předpověď 92.3 %, vyšlo 89.4 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=269, předpověď 7.1 %, vyšlo 17.5 %
  10–20 %: n=2972, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6661, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8289, předpověď 35.1 %, vyšlo 37.2 %
  40–50 %: n=7721, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7287, předpověď 55.1 %, vyšlo 55.9 %
  60–70 %: n=6398, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3282, předpověď 74.3 %, vyšlo 74.1 %
  80–90 %: n=1223, předpověď 83.5 %, vyšlo 85.0 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1670, log-loss 0.5080, n=44132, četnost 25 %; 283 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1673, log-loss 0.5091, n=44132, četnost 25 %; 287 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1675, log-loss 0.5099, n=44132, četnost 25 %; 756 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1677, log-loss 0.5098, n=44132, četnost 25 %; 363 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1679, log-loss 0.5102, n=44132, četnost 25 %; 381 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna: Brier 0.1679, log-loss 0.5111, n=44132, četnost 25 %; 730 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5106, n=44132, četnost 25 %; 385 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5123, n=44132, četnost 25 %; 847 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5128, n=44132, četnost 25 %; 904 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5134, n=44132, četnost 25 %; 907 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1721, log-loss 0.5243, n=44132, četnost 25 %; 444 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1735, log-loss 0.5292, n=44132, četnost 25 %; 884 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5470, n=44132, četnost 25 %; 2159 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5533, n=44132, četnost 25 %; 952 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5631, n=44132, četnost 25 %; 1362 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9696, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11521, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7533, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6490, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4401, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2411, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1350, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=598, předpověď 73.9 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8320, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12055, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8458, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7047, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4605, předpověď 44.5 %, vyšlo 43.9 %
  50–60 %: n=2215, předpověď 54.4 %, vyšlo 52.2 %
  60–70 %: n=1149, předpověď 64.2 %, vyšlo 63.4 %
  70–80 %: n=278, předpověď 73.7 %, vyšlo 69.4 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3244, n=44132, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3258, n=44132, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3252, n=44132, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3266, n=44132, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3260, n=44132, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0967, log-loss 0.3276, n=44132, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3268, n=44132, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3270, n=44132, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3283, n=44132, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3287, n=44132, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3372, n=44132, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3403, n=44132, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=44132, četnost 12 %; 221 tipů ≥70 %: vyšlo 43 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3565, n=44132, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1039, log-loss 0.3629, n=44132, četnost 12 %; 200 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25727, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9681, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4901, předpověď 24.4 %, vyšlo 22.9 %
  30–40 %: n=2051, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1133, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=456, předpověď 53.9 %, vyšlo 43.0 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23477, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10648, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5977, předpověď 24.3 %, vyšlo 22.0 %
  30–40 %: n=2405, předpověď 34.2 %, vyšlo 30.3 %
  40–50 %: n=1177, předpověď 44.3 %, vyšlo 39.7 %
  50–60 %: n=375, předpověď 53.8 %, vyšlo 48.0 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14526, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22050, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6888, vyšlo 47.0 %, model čekal 48.5 % → rozdíl -1.5 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8309, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8285, vyšlo 45.0 %, model čekal 45.4 % → rozdíl -0.5 b.
- SOG 2+ | obránce: n=15465, vyšlo 38.0 %, model čekal 38.2 % → rozdíl -0.2 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15968, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13467, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12403, vyšlo 44.8 %, model čekal 43.6 % → rozdíl +1.2 b.
- SOG 2+ | venku: n=22082, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.4 b.
- SOG 2+ | útočník: n=28667, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14526, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22050, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6888, vyšlo 24.7 %, model čekal 25.9 % → rozdíl -1.2 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8309, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8285, vyšlo 22.4 %, model čekal 23.0 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15465, vyšlo 17.4 %, model čekal 17.5 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15968, vyšlo 39.0 %, model čekal 39.8 % → rozdíl -0.8 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13467, vyšlo 27.3 %, model čekal 29.3 % → rozdíl -2.0 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12403, vyšlo 23.1 %, model čekal 21.6 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=22082, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=28667, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14526, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22050, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=6888, vyšlo 11.6 %, model čekal 12.4 % → rozdíl -0.8 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8309, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8285, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15465, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15968, vyšlo 21.0 %, model čekal 21.6 % → rozdíl -0.6 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13467, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12403, vyšlo 10.5 %, model čekal 9.5 % → rozdíl +1.0 b.
- SOG 4+ | venku: n=22082, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=28667, vyšlo 14.6 %, model čekal 14.7 % → rozdíl -0.2 b.
