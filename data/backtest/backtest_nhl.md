# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6450, n=43980, četnost 39 %; 1479 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6478, n=43980, četnost 39 %; 1612 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7326, n=43980, četnost 39 %; 2080 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1094, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=4907, předpověď 16.1 %, vyšlo 22.5 %
  20–30 %: n=8640, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10361, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7632, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6181, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3686, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1214, předpověď 73.4 %, vyšlo 68.8 %
  80–90 %: n=251, předpověď 82.5 %, vyšlo 79.3 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4315, n=43980, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4329, n=43980, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4891, n=43980, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4926, n=43980, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6847, n=43980, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14571, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13842, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9169, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4274, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1843, předpověď 43.7 %, vyšlo 37.0 %
  50–60 %: n=253, předpověď 53.8 %, vyšlo 39.9 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12931, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15193, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10896, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4313, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=607, předpověď 42.9 %, vyšlo 41.0 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2217, log-loss 0.6348, n=43980, četnost 47 %; 4533 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2222, log-loss 0.6361, n=43980, četnost 47 %; 6840 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6358, n=43980, četnost 47 %; 4504 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2223, log-loss 0.6362, n=43980, četnost 47 %; 4957 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2224, log-loss 0.6364, n=43980, četnost 47 %; 5121 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6367, n=43980, četnost 47 %; 5120 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2227, log-loss 0.6374, n=43980, četnost 47 %; 6852 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6383, n=43980, četnost 47 %; 7268 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6389, n=43980, četnost 47 %; 7469 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2234, log-loss 0.6392, n=43980, četnost 47 %; 7479 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6525, n=43980, četnost 47 %; 5771 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2299, log-loss 0.6570, n=43980, četnost 47 %; 7704 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6808, n=43980, četnost 47 %; 11058 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6895, n=43980, četnost 47 %; 6229 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6986, n=43980, četnost 47 %; 8130 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=285, předpověď 7.0 %, vyšlo 19.3 %
  10–20 %: n=2974, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6219, předpověď 25.4 %, vyšlo 28.8 %
  30–40 %: n=7608, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=7192, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6309, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6541, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4254, předpověď 74.4 %, vyšlo 69.9 %
  80–90 %: n=2257, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=341, předpověď 92.3 %, vyšlo 89.4 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=267, předpověď 7.1 %, vyšlo 17.6 %
  10–20 %: n=2965, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6636, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8262, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7683, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7264, předpověď 55.1 %, vyšlo 55.9 %
  60–70 %: n=6370, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3281, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1222, předpověď 83.5 %, vyšlo 84.9 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1670, log-loss 0.5081, n=43980, četnost 25 %; 284 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1674, log-loss 0.5092, n=43980, četnost 25 %; 287 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1675, log-loss 0.5100, n=43980, četnost 25 %; 757 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1677, log-loss 0.5099, n=43980, četnost 25 %; 364 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1679, log-loss 0.5103, n=43980, četnost 25 %; 382 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna: Brier 0.1679, log-loss 0.5112, n=43980, četnost 25 %; 730 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- + pokusy o střelu [NB]: Brier 0.1681, log-loss 0.5107, n=43980, četnost 25 %; 385 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1685, log-loss 0.5124, n=43980, četnost 25 %; 847 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5129, n=43980, četnost 25 %; 904 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1690, log-loss 0.5134, n=43980, četnost 25 %; 909 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1721, log-loss 0.5243, n=43980, četnost 25 %; 444 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1735, log-loss 0.5292, n=43980, četnost 25 %; 884 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5470, n=43980, četnost 25 %; 2157 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5534, n=43980, četnost 25 %; 952 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5632, n=43980, četnost 25 %; 1360 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9662, předpověď 6.2 %, vyšlo 9.2 %
  10–20 %: n=11484, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7499, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6472, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4383, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2403, předpověď 54.4 %, vyšlo 48.6 %
  60–70 %: n=1347, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=598, předpověď 73.9 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8291, předpověď 6.4 %, vyšlo 8.5 %
  10–20 %: n=12015, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8418, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7027, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4588, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2209, předpověď 54.4 %, vyšlo 52.2 %
  60–70 %: n=1148, předpověď 64.2 %, vyšlo 63.4 %
  70–80 %: n=279, předpověď 73.7 %, vyšlo 69.5 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0960, log-loss 0.3245, n=43980, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0962, log-loss 0.3260, n=43980, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3253, n=43980, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0964, log-loss 0.3268, n=43980, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0965, log-loss 0.3262, n=43980, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0967, log-loss 0.3278, n=43980, četnost 12 %; 42 tipů ≥70 %: vyšlo 48 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3269, n=43980, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3272, n=43980, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0970, log-loss 0.3285, n=43980, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3289, n=43980, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3373, n=43980, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0993, log-loss 0.3405, n=43980, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3504, n=43980, četnost 12 %; 221 tipů ≥70 %: vyšlo 43 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3567, n=43980, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3631, n=43980, četnost 12 %; 200 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25635, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9649, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4881, předpověď 24.4 %, vyšlo 22.9 %
  30–40 %: n=2045, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1131, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=456, předpověď 53.9 %, vyšlo 43.0 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23392, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10611, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5952, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2401, předpověď 34.2 %, vyšlo 30.3 %
  40–50 %: n=1175, předpověď 44.3 %, vyšlo 39.7 %
  50–60 %: n=376, předpověď 53.8 %, vyšlo 47.9 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14479, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=21981, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6873, vyšlo 47.0 %, model čekal 48.5 % → rozdíl -1.5 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8276, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8261, vyšlo 45.0 %, model čekal 45.5 % → rozdíl -0.5 b.
- SOG 2+ | obránce: n=15414, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.2 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15913, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13423, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12255, vyšlo 44.7 %, model čekal 43.6 % → rozdíl +1.1 b.
- SOG 2+ | venku: n=21999, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.4 b.
- SOG 2+ | útočník: n=28566, vyšlo 52.6 %, model čekal 53.3 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14479, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21981, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=6873, vyšlo 24.7 %, model čekal 25.9 % → rozdíl -1.2 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8276, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8261, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15414, vyšlo 17.4 %, model čekal 17.5 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15913, vyšlo 39.1 %, model čekal 39.9 % → rozdíl -0.8 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13423, vyšlo 27.3 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12255, vyšlo 23.0 %, model čekal 21.6 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21999, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=28566, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14479, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21981, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=6873, vyšlo 11.6 %, model čekal 12.4 % → rozdíl -0.8 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8276, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8261, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15414, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15913, vyšlo 21.0 %, model čekal 21.6 % → rozdíl -0.6 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13423, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12255, vyšlo 10.5 %, model čekal 9.5 % → rozdíl +1.0 b.
- SOG 4+ | venku: n=21999, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=28566, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
