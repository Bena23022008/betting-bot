# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6449, n=43723, četnost 39 %; 1469 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6476, n=43723, četnost 39 %; 1603 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2314, log-loss 0.7325, n=43723, četnost 39 %; 2063 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1085, předpověď 6.7 %, vyšlo 21.6 %
  10–20 %: n=4887, předpověď 16.1 %, vyšlo 22.5 %
  20–30 %: n=8584, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10301, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7590, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6148, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3659, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1206, předpověď 73.4 %, vyšlo 68.7 %
  80–90 %: n=249, předpověď 82.5 %, vyšlo 79.1 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4315, n=43723, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4328, n=43723, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4890, n=43723, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4925, n=43723, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6842, n=43723, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14486, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13767, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9108, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4252, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1830, předpověď 43.7 %, vyšlo 37.0 %
  50–60 %: n=252, předpověď 53.8 %, vyšlo 39.7 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12851, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15105, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10833, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4291, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=603, předpověď 42.9 %, vyšlo 41.0 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=43723, četnost 47 %; 4512 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6360, n=43723, četnost 47 %; 4481 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6363, n=43723, četnost 47 %; 6808 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6363, n=43723, četnost 47 %; 4934 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6365, n=43723, četnost 47 %; 5097 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=43723, četnost 47 %; 5091 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6375, n=43723, četnost 47 %; 6815 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6385, n=43723, četnost 47 %; 7234 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=43723, četnost 47 %; 7435 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=43723, četnost 47 %; 7444 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6526, n=43723, četnost 47 %; 5733 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6572, n=43723, četnost 47 %; 7655 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6808, n=43723, četnost 47 %; 10993 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6896, n=43723, četnost 47 %; 6188 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6987, n=43723, četnost 47 %; 8078 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=284, předpověď 7.0 %, vyšlo 19.4 %
  10–20 %: n=2951, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6179, předpověď 25.4 %, vyšlo 28.8 %
  30–40 %: n=7565, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=7149, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6269, předpověď 55.0 %, vyšlo 52.4 %
  60–70 %: n=6511, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4236, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2240, předpověď 84.4 %, vyšlo 80.1 %
  90–100 %: n=339, předpověď 92.3 %, vyšlo 89.4 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=266, předpověď 7.1 %, vyšlo 17.7 %
  10–20 %: n=2941, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6592, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8213, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7637, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7223, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6339, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3266, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1216, předpověď 83.5 %, vyšlo 84.9 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1669, log-loss 0.5078, n=43723, četnost 25 %; 285 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1673, log-loss 0.5089, n=43723, četnost 25 %; 285 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5098, n=43723, četnost 25 %; 753 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5096, n=43723, četnost 25 %; 365 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5100, n=43723, četnost 25 %; 381 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5109, n=43723, četnost 25 %; 727 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5105, n=43723, četnost 25 %; 383 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5121, n=43723, četnost 25 %; 844 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5127, n=43723, četnost 25 %; 900 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5132, n=43723, četnost 25 %; 904 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5241, n=43723, četnost 25 %; 442 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5290, n=43723, četnost 25 %; 879 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5468, n=43723, četnost 25 %; 2142 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5534, n=43723, četnost 25 %; 942 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5632, n=43723, četnost 25 %; 1345 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9598, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11419, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7450, předpověď 24.7 %, vyšlo 25.4 %
  30–40 %: n=6439, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4360, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2394, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1336, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=595, předpověď 73.9 %, vyšlo 63.4 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8227, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11951, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8359, předpověď 24.7 %, vyšlo 24.9 %
  30–40 %: n=6998, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4565, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2201, předpověď 54.4 %, vyšlo 52.2 %
  60–70 %: n=1137, předpověď 64.2 %, vyšlo 63.6 %
  70–80 %: n=280, předpověď 73.7 %, vyšlo 69.3 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3243, n=43723, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3257, n=43723, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3251, n=43723, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3265, n=43723, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3259, n=43723, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3275, n=43723, četnost 12 %; 42 tipů ≥70 %: vyšlo 48 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3267, n=43723, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0967, log-loss 0.3270, n=43723, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3282, n=43723, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3286, n=43723, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3371, n=43723, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3402, n=43723, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1024, log-loss 0.3503, n=43723, četnost 12 %; 219 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3567, n=43723, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1039, log-loss 0.3631, n=43723, četnost 12 %; 200 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25476, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9597, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4856, předpověď 24.4 %, vyšlo 22.8 %
  30–40 %: n=2036, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1121, předpověď 44.7 %, vyšlo 39.8 %
  50–60 %: n=454, předpověď 53.9 %, vyšlo 43.0 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23240, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10556, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5924, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2386, předpověď 34.2 %, vyšlo 30.2 %
  40–50 %: n=1170, předpověď 44.3 %, vyšlo 40.0 %
  50–60 %: n=374, předpověď 53.8 %, vyšlo 47.6 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14397, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=21856, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6779, vyšlo 47.0 %, model čekal 48.6 % → rozdíl -1.6 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8230, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8202, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15326, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15817, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13475, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12141, vyšlo 44.7 %, model čekal 43.6 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21867, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=28397, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=14397, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21856, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6779, vyšlo 24.7 %, model čekal 25.9 % → rozdíl -1.2 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8230, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8202, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15326, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15817, vyšlo 39.0 %, model čekal 39.9 % → rozdíl -0.8 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13475, vyšlo 27.3 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12141, vyšlo 23.0 %, model čekal 21.6 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21867, vyšlo 24.6 %, model čekal 25.6 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=28397, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14397, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21856, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=6779, vyšlo 11.7 %, model čekal 12.4 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8230, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.8 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8202, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=15326, vyšlo 7.2 %, model čekal 7.2 % → rozdíl +0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15817, vyšlo 21.0 %, model čekal 21.6 % → rozdíl -0.6 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13475, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12141, vyšlo 10.5 %, model čekal 9.5 % → rozdíl +1.0 b.
- SOG 4+ | venku: n=21867, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=28397, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
