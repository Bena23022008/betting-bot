# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6449, n=44444, četnost 39 %; 1491 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2226, log-loss 0.6477, n=44444, četnost 39 %; 1625 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2316, log-loss 0.7331, n=44444, četnost 39 %; 2099 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1103, předpověď 6.7 %, vyšlo 21.5 %
  10–20 %: n=4949, předpověď 16.1 %, vyšlo 22.6 %
  20–30 %: n=8735, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10473, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7714, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6247, předpověď 54.7 %, vyšlo 53.2 %
  60–70 %: n=3732, předpověď 64.5 %, vyšlo 61.8 %
  70–80 %: n=1226, předpověď 73.4 %, vyšlo 69.1 %
  80–90 %: n=251, předpověď 82.5 %, vyšlo 79.3 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4315, n=44444, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4329, n=44444, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4890, n=44444, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4926, n=44444, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6851, n=44444, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14716, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13986, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9289, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4312, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1859, předpověď 43.7 %, vyšlo 37.0 %
  50–60 %: n=254, předpověď 53.8 %, vyšlo 40.2 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13063, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15356, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11017, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4356, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=612, předpověď 42.9 %, vyšlo 41.5 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=44444, četnost 47 %; 4571 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6359, n=44444, četnost 47 %; 4545 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2222, log-loss 0.6362, n=44444, četnost 47 %; 6905 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6363, n=44444, četnost 47 %; 5000 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6366, n=44444, četnost 47 %; 5162 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=44444, četnost 47 %; 5163 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6374, n=44444, četnost 47 %; 6914 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6384, n=44444, četnost 47 %; 7335 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=44444, četnost 47 %; 7538 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=44444, četnost 47 %; 7550 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6527, n=44444, četnost 47 %; 5818 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6573, n=44444, četnost 47 %; 7776 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6810, n=44444, četnost 47 %; 11161 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6899, n=44444, četnost 47 %; 6286 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6989, n=44444, četnost 47 %; 8199 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=289, předpověď 7.1 %, vyšlo 19.0 %
  10–20 %: n=2997, předpověď 16.0 %, vyšlo 22.8 %
  20–30 %: n=6298, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7684, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7271, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6382, předpověď 55.0 %, vyšlo 52.6 %
  60–70 %: n=6609, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4293, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2278, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=343, předpověď 92.3 %, vyšlo 89.5 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=270, předpověď 7.1 %, vyšlo 17.4 %
  10–20 %: n=2993, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6710, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8351, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7771, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7349, předpověď 55.1 %, vyšlo 55.9 %
  60–70 %: n=6429, předpověď 64.6 %, vyšlo 65.5 %
  70–80 %: n=3307, předpověď 74.3 %, vyšlo 74.1 %
  80–90 %: n=1234, předpověď 83.5 %, vyšlo 85.0 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1669, log-loss 0.5078, n=44444, četnost 25 %; 284 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1673, log-loss 0.5089, n=44444, četnost 25 %; 289 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5098, n=44444, četnost 25 %; 764 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5096, n=44444, četnost 25 %; 365 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5100, n=44444, četnost 25 %; 382 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5109, n=44444, četnost 25 %; 733 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5104, n=44444, četnost 25 %; 387 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5121, n=44444, četnost 25 %; 855 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5127, n=44444, četnost 25 %; 912 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5132, n=44444, četnost 25 %; 916 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5240, n=44444, četnost 25 %; 445 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5289, n=44444, četnost 25 %; 888 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5466, n=44444, četnost 25 %; 2173 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5531, n=44444, četnost 25 %; 964 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5629, n=44444, četnost 25 %; 1374 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9769, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11604, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7587, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6531, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4432, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2426, předpověď 54.4 %, vyšlo 48.6 %
  60–70 %: n=1362, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=601, předpověď 74.0 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8383, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12137, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8516, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7101, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4635, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2230, předpověď 54.4 %, vyšlo 52.4 %
  60–70 %: n=1158, předpověď 64.3 %, vyšlo 63.2 %
  70–80 %: n=279, předpověď 73.7 %, vyšlo 69.5 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3244, n=44444, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3259, n=44444, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3252, n=44444, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3266, n=44444, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0965, log-loss 0.3261, n=44444, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0967, log-loss 0.3277, n=44444, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3269, n=44444, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3271, n=44444, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3284, n=44444, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3288, n=44444, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3372, n=44444, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3404, n=44444, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=44444, četnost 12 %; 222 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3566, n=44444, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3630, n=44444, četnost 12 %; 201 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25911, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9749, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4936, předpověď 24.4 %, vyšlo 22.9 %
  30–40 %: n=2063, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1143, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=459, předpověď 53.9 %, vyšlo 43.1 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23645, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10729, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=6012, předpověď 24.3 %, vyšlo 22.0 %
  30–40 %: n=2421, předpověď 34.2 %, vyšlo 30.3 %
  40–50 %: n=1186, předpověď 44.3 %, vyšlo 39.6 %
  50–60 %: n=378, předpověď 53.8 %, vyšlo 48.1 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14624, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22205, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6945, vyšlo 47.0 %, model čekal 48.5 % → rozdíl -1.5 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8359, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8353, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15575, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.2 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16071, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13597, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12518, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22239, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=28869, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14624, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22205, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=6945, vyšlo 24.7 %, model čekal 25.9 % → rozdíl -1.1 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8359, vyšlo 20.3 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8353, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15575, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16071, vyšlo 39.1 %, model čekal 39.9 % → rozdíl -0.8 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13597, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12518, vyšlo 23.1 %, model čekal 21.6 % → rozdíl +1.5 b.
- SOG 3+ | venku: n=22239, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=28869, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14624, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22205, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=6945, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8359, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8353, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15575, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16071, vyšlo 21.0 %, model čekal 21.6 % → rozdíl -0.6 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13597, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12518, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.0 b.
- SOG 4+ | venku: n=22239, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.7 b.
- SOG 4+ | útočník: n=28869, vyšlo 14.6 %, model čekal 14.7 % → rozdíl -0.2 b.
