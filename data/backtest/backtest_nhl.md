# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6450, n=43464, četnost 39 %; 1455 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6478, n=43464, četnost 39 %; 1589 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7326, n=43464, četnost 39 %; 2046 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1078, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=4860, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8537, předpověď 25.3 %, vyšlo 28.2 %
  30–40 %: n=10234, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7551, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6106, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3643, předpověď 64.5 %, vyšlo 61.9 %
  70–80 %: n=1194, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=247, předpověď 82.5 %, vyšlo 78.9 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4315, n=43464, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4329, n=43464, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4894, n=43464, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4928, n=43464, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6839, n=43464, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14393, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13696, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9044, předpověď 24.5 %, vyšlo 23.1 %
  30–40 %: n=4230, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1821, předpověď 43.7 %, vyšlo 36.9 %
  50–60 %: n=252, předpověď 53.8 %, vyšlo 39.7 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12768, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15011, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10773, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4273, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=599, předpověď 42.9 %, vyšlo 40.7 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=43464, četnost 47 %; 4490 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6360, n=43464, četnost 47 %; 4455 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6363, n=43464, četnost 47 %; 6777 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6362, n=43464, četnost 47 %; 4917 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2224, log-loss 0.6364, n=43464, četnost 47 %; 5079 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6368, n=43464, četnost 47 %; 5071 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6375, n=43464, četnost 47 %; 6777 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6385, n=43464, četnost 47 %; 7202 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=43464, četnost 47 %; 7408 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=43464, četnost 47 %; 7418 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6524, n=43464, četnost 47 %; 5703 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2299, log-loss 0.6570, n=43464, četnost 47 %; 7608 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6806, n=43464, četnost 47 %; 10930 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6895, n=43464, četnost 47 %; 6147 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6986, n=43464, četnost 47 %; 8034 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=281, předpověď 7.0 %, vyšlo 19.6 %
  10–20 %: n=2937, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6136, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7531, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=7100, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6227, předpověď 55.0 %, vyšlo 52.4 %
  60–70 %: n=6475, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4216, předpověď 74.4 %, vyšlo 69.9 %
  80–90 %: n=2223, předpověď 84.4 %, vyšlo 80.0 %
  90–100 %: n=338, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=264, předpověď 7.1 %, vyšlo 17.8 %
  10–20 %: n=2922, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6545, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8179, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7586, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7176, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6302, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3251, předpověď 74.3 %, vyšlo 73.9 %
  80–90 %: n=1208, předpověď 83.5 %, vyšlo 84.8 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1669, log-loss 0.5077, n=43464, četnost 25 %; 285 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5088, n=43464, četnost 25 %; 284 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5097, n=43464, četnost 25 %; 750 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5096, n=43464, četnost 25 %; 367 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5099, n=43464, četnost 25 %; 383 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5108, n=43464, četnost 25 %; 724 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5104, n=43464, četnost 25 %; 382 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5121, n=43464, četnost 25 %; 846 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5126, n=43464, četnost 25 %; 899 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5132, n=43464, četnost 25 %; 905 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5240, n=43464, četnost 25 %; 441 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5289, n=43464, četnost 25 %; 876 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5467, n=43464, četnost 25 %; 2133 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5533, n=43464, četnost 25 %; 939 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5631, n=43464, četnost 25 %; 1341 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9537, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11363, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7391, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=6412, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4330, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2380, předpověď 54.4 %, vyšlo 48.6 %
  60–70 %: n=1327, předpověď 64.9 %, vyšlo 60.3 %
  70–80 %: n=592, předpověď 73.9 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8166, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11889, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8298, předpověď 24.7 %, vyšlo 24.9 %
  30–40 %: n=6969, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4537, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2188, předpověď 54.4 %, vyšlo 52.1 %
  60–70 %: n=1132, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=280, předpověď 73.7 %, vyšlo 69.3 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3243, n=43464, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3257, n=43464, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3251, n=43464, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3265, n=43464, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3260, n=43464, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3275, n=43464, četnost 12 %; 42 tipů ≥70 %: vyšlo 48 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3267, n=43464, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0967, log-loss 0.3270, n=43464, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3283, n=43464, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3287, n=43464, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3372, n=43464, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3403, n=43464, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=43464, četnost 12 %; 219 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3567, n=43464, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3632, n=43464, četnost 12 %; 200 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25326, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9543, předpověď 14.7 %, vyšlo 15.2 %
  20–30 %: n=4822, předpověď 24.4 %, vyšlo 22.8 %
  30–40 %: n=2026, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1112, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=452, předpověď 53.9 %, vyšlo 42.9 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23089, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10494, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5898, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2374, předpověď 34.2 %, vyšlo 30.1 %
  40–50 %: n=1163, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=373, předpověď 53.9 %, vyšlo 47.5 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14315, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=21733, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6751, vyšlo 47.0 %, model čekal 48.6 % → rozdíl -1.6 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8183, vyšlo 41.2 %, model čekal 40.7 % → rozdíl +0.5 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8153, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.5 b.
- SOG 2+ | obránce: n=15235, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15723, vyšlo 63.1 %, model čekal 64.2 % → rozdíl -1.1 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13405, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12034, vyšlo 44.6 %, model čekal 43.6 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21731, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=28229, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=14315, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21733, vyšlo 26.0 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6751, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.2 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8183, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8153, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.8 b.
- SOG 3+ | obránce: n=15235, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15723, vyšlo 39.0 %, model čekal 39.9 % → rozdíl -0.9 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13405, vyšlo 27.3 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12034, vyšlo 23.0 %, model čekal 21.6 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21731, vyšlo 24.6 %, model čekal 25.6 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=28229, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14315, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21733, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6751, vyšlo 11.6 %, model čekal 12.4 % → rozdíl -0.8 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8183, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.8 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8153, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=15235, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15723, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.6 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13405, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12034, vyšlo 10.5 %, model čekal 9.5 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21731, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=28229, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
