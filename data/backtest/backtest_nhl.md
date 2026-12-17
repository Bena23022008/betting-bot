# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6449, n=42878, četnost 39 %; 1440 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6476, n=42878, četnost 39 %; 1574 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2314, log-loss 0.7323, n=42878, četnost 39 %; 2023 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1063, předpověď 6.7 %, vyšlo 21.6 %
  10–20 %: n=4812, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8415, předpověď 25.3 %, vyšlo 28.2 %
  30–40 %: n=10094, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7440, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6027, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3587, předpověď 64.5 %, vyšlo 61.9 %
  70–80 %: n=1181, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=245, předpověď 82.5 %, vyšlo 78.8 %

## Gól
- xG sezóna: Brier 0.1351, log-loss 0.4317, n=42878, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4330, n=42878, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4897, n=42878, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4932, n=42878, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6847, n=42878, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14210, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13504, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=8912, předpověď 24.5 %, vyšlo 23.1 %
  30–40 %: n=4169, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1806, předpověď 43.7 %, vyšlo 36.7 %
  50–60 %: n=247, předpověď 53.8 %, vyšlo 39.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12600, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=14795, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10628, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4215, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=600, předpověď 42.9 %, vyšlo 40.7 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=42878, četnost 47 %; 4450 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6360, n=42878, četnost 47 %; 4412 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6364, n=42878, četnost 47 %; 6703 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6363, n=42878, četnost 47 %; 4883 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6366, n=42878, četnost 47 %; 5041 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=42878, četnost 47 %; 5033 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6376, n=42878, četnost 47 %; 6702 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6386, n=42878, četnost 47 %; 7121 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6392, n=42878, četnost 47 %; 7332 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2236, log-loss 0.6396, n=42878, četnost 47 %; 7340 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6526, n=42878, četnost 47 %; 5638 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6572, n=42878, četnost 47 %; 7519 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6807, n=42878, četnost 47 %; 10790 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6897, n=42878, četnost 47 %; 6066 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6989, n=42878, četnost 47 %; 7926 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=276, předpověď 7.0 %, vyšlo 19.6 %
  10–20 %: n=2906, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6040, předpověď 25.4 %, vyšlo 28.8 %
  30–40 %: n=7438, předpověď 35.0 %, vyšlo 36.0 %
  40–50 %: n=6996, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6129, předpověď 55.0 %, vyšlo 52.4 %
  60–70 %: n=6391, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4164, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2202, předpověď 84.4 %, vyšlo 79.9 %
  90–100 %: n=336, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=259, předpověď 7.1 %, vyšlo 17.8 %
  10–20 %: n=2883, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6449, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8068, předpověď 35.1 %, vyšlo 37.0 %
  40–50 %: n=7469, předpověď 44.8 %, vyšlo 44.9 %
  50–60 %: n=7082, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6218, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3215, předpověď 74.3 %, vyšlo 73.8 %
  80–90 %: n=1204, předpověď 83.5 %, vyšlo 84.6 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1667, log-loss 0.5072, n=42878, četnost 25 %; 286 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1671, log-loss 0.5083, n=42878, četnost 25 %; 282 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5092, n=42878, četnost 25 %; 747 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5091, n=42878, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5103, n=42878, četnost 25 %; 719 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1677, log-loss 0.5096, n=42878, četnost 25 %; 381 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5100, n=42878, četnost 25 %; 383 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1682, log-loss 0.5117, n=42878, četnost 25 %; 847 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1685, log-loss 0.5123, n=42878, četnost 25 %; 897 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5128, n=42878, četnost 25 %; 905 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5236, n=42878, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5285, n=42878, četnost 25 %; 870 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5466, n=42878, četnost 25 %; 2114 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5530, n=42878, četnost 25 %; 929 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5628, n=42878, četnost 25 %; 1325 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9404, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11217, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7267, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=6336, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4266, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2356, předpověď 54.4 %, vyšlo 48.5 %
  60–70 %: n=1313, předpověď 64.9 %, vyšlo 60.3 %
  70–80 %: n=587, předpověď 74.0 %, vyšlo 63.4 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8043, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11731, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8164, předpověď 24.7 %, vyšlo 24.8 %
  30–40 %: n=6893, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4470, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2170, předpověď 54.4 %, vyšlo 51.9 %
  60–70 %: n=1121, předpověď 64.2 %, vyšlo 63.4 %
  70–80 %: n=281, předpověď 73.7 %, vyšlo 69.4 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3243, n=42878, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3257, n=42878, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3251, n=42878, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3265, n=42878, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3260, n=42878, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3275, n=42878, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3268, n=42878, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3271, n=42878, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3283, n=42878, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3287, n=42878, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3373, n=42878, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3404, n=42878, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=42878, četnost 12 %; 217 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3567, n=42878, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3631, n=42878, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=24974, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9412, předpověď 14.7 %, vyšlo 15.2 %
  20–30 %: n=4759, předpověď 24.4 %, vyšlo 22.8 %
  30–40 %: n=2002, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1100, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=448, předpověď 53.9 %, vyšlo 43.1 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22768, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10349, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5809, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2356, předpověď 34.2 %, vyšlo 30.1 %
  40–50 %: n=1152, předpověď 44.3 %, vyšlo 39.8 %
  50–60 %: n=371, předpověď 53.9 %, vyšlo 47.7 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14123, vyšlo 31.7 %, model čekal 31.4 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21446, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6666, vyšlo 46.9 %, model čekal 48.6 % → rozdíl -1.7 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8080, vyšlo 41.2 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8048, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15030, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15510, vyšlo 63.0 %, model čekal 64.2 % → rozdíl -1.2 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13246, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11622, vyšlo 44.6 %, model čekal 43.6 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21432, vyšlo 46.6 %, model čekal 48.2 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=27848, vyšlo 52.5 %, model čekal 53.4 % → rozdíl -0.9 b.
- SOG 3+ | bez přesilovky: n=14123, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21446, vyšlo 25.9 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6666, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8080, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8048, vyšlo 22.2 %, model čekal 23.1 % → rozdíl -0.9 b.
- SOG 3+ | obránce: n=15030, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15510, vyšlo 39.0 %, model čekal 40.0 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13246, vyšlo 27.2 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11622, vyšlo 23.0 %, model čekal 21.7 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21432, vyšlo 24.6 %, model čekal 25.6 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=27848, vyšlo 29.6 %, model čekal 29.9 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=14123, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21446, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6666, vyšlo 11.6 %, model čekal 12.5 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8080, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.8 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8048, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=15030, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15510, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13246, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11622, vyšlo 10.5 %, model čekal 9.6 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21432, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=27848, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
